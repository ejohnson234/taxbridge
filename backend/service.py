from datetime import UTC, datetime
from hashlib import sha256

from fastapi import HTTPException
from sqlalchemy import select

from .corporate import Submission, evaluate
from .db import allocation, batch, company, engagement, ledger, run
from .domain import RULES, SCOPE, Entry, Facts, Mapping, adjust, calculate
from .ingest import parse


def create(db, p):
    cid = db.scalar(select(company.c.id).where(company.c.name == p.name))
    if not cid:
        cid = db.scalar(company.insert().values(name=p.name).returning(company.c.id))
    return db.scalar(
        engagement.insert()
        .values(company=cid, reference=p.reference, year=p.year, facts=p.facts)
        .returning(engagement.c.id)
    )


def profiles():
    return select(engagement, company.c.name).join(company).order_by(engagement.c.id)


def lock(db, eid):
    p = (
        db.execute(
            profiles().where(engagement.c.id == eid).with_for_update(of=engagement)
        )
        .mappings()
        .first()
    )
    if not p:
        raise HTTPException(404, "Engagement not found")
    return {
        "id": eid,
        "name": p.name,
        "reference": p.reference,
        "year": p.year,
        "facts": p.facts,
        "scope": SCOPE,
    }


def runs(eid):
    return (
        select(run)
        .join(batch)
        .where(batch.c.engagement == eid)
        .order_by(run.c.id.desc())
    )


def current(db, eid, rid=None):
    query = runs(eid)
    if rid:
        query = query.where(run.c.id == rid)
    r = db.execute(query.limit(1)).mappings().first()
    if not r:
        raise HTTPException(404, "No matching calculation")
    return dict(r.snapshot, revision=r.id)


def save(db, state, event):
    state.pop("revision", None)
    state.update(calculate(state["rows"], state["entries"]))
    state.update(
        time=datetime.now(UTC).isoformat(),
        event=event,
        method="Bridge v1 • exact cents, no rounding",
        actor="Local preparer",
    )
    if "corporate" in state:
        state.update(
            method=state["corporate"]["version"] + " • half-up cents",
            limitations=[
                "Limited 2025 draft • review required",
                "Regular tax only. No liability, credits, CAMT or filing.",
            ],
            rules=state["corporate"]["rules"],
        )
    rid = db.scalar(
        run.insert()
        .values(batch=state["batch"], event=event, snapshot=state)
        .returning(run.c.id)
    )

    if state["entries"]:
        db.execute(
            allocation.insert(),
            [
                {
                    "run": rid,
                    "code": a["code"],
                    "book": a["book"],
                    "tax": a["tax"],
                    "delta": a["delta"],
                }
                for a in state["entries"].values()
            ],
        )
    return rid


def ingest(db, eid, name, data, revision):
    rows = parse(name, data)
    p = lock(db, eid)
    last = db.scalar(runs(eid).with_only_columns(run.c.id).select_from(run).limit(1))
    if (last or 0) != revision:
        raise HTTPException(409, "Refresh before importing")
    if last:
        p = current(db, eid)["profile"]
    digest = sha256(data).hexdigest()
    bid = db.scalar(
        batch.insert()
        .values(engagement=eid, filename=name, digest=digest, original=data)
        .returning(batch.c.id)
    )
    db.execute(
        ledger.insert(),
        [
            {
                "batch": bid,
                "code": r["code"],
                "debit": r["debit"],
                "credit": r["credit"],
                "detail": r,
            }
            for r in rows
        ],
    )
    return save(
        db,
        {
            "profile": p,
            "batch": bid,
            "filename": name,
            "digest": digest,
            "rows": rows,
            "entries": {},
            "rules": RULES,
        },
        "Import",
    )


def change(db, eid, item):
    lock(db, eid)
    s = current(db, eid)
    if s["revision"] != item.revision:
        raise HTTPException(409, "Stale revision. Refresh and retry.")
    if isinstance(item, Submission):
        if any(a["origin"].startswith("Manual") for a in s["entries"].values()):
            raise HTTPException(
                409,
                "Remove manual allocations before switching to automated computation",
            )
        s["entries"], s["corporate"] = evaluate(s["rows"], item.plan, item.revision)
        return save(db, s, "Compute 2025 M-1, 4562 and 1120")
    if "corporate" in s:
        if not isinstance(item, (Mapping, Facts)):
            raise HTTPException(
                409, "Revise the corporate plan or change facts to start a manual draft"
            )
        s.pop("corporate")
        s["entries"] = {}
        s["rules"] = RULES
    if isinstance(item, Facts):
        s["profile"]["facts"] = item.facts
        s["entries"] = {}
        return save(db, s, "Facts revised • re-evaluate all entries")
    row = next((r for r in s["rows"] if r["code"] == item.code), None)
    if not row:
        raise ValueError("Unknown source")
    if isinstance(item, Mapping):
        if item.category not in row["options"]:
            raise ValueError("Invalid category")
        row.update(
            category=item.category,
            reason=item.reason,
            version=row["version"] + 1,
            actor="Local preparer",
            mapped_at=datetime.now(UTC).isoformat(),
        )
        s["entries"].pop(item.code, None)
        return save(db, s, "Mapping " + item.code)
    if isinstance(item, Entry):
        if item.code in s["entries"]:
            raise HTTPException(409, "Already allocated. Remove before replacing.")
        s["entries"][item.code] = adjust(row, item)
        return save(db, s, "Adjustment " + item.code)
    if not s["entries"].pop(item.code, None):
        raise ValueError("No allocation")
    return save(db, s, "Remove " + item.code)
