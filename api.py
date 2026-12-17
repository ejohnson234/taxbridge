import os
from hashlib import sha256
from pathlib import Path

from fastapi import APIRouter, FastAPI, HTTPException, Request, Response, UploadFile
from fastapi.middleware.cors import CORSMiddleware
from fastapi.openapi.docs import get_swagger_ui_html
from fastapi.responses import FileResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from sqlalchemy import select, text
from sqlalchemy.exc import IntegrityError, SQLAlchemyError

from backend.authority import SCOPE_FACTS
from backend.authority import library as active_rules
from backend.corporate import Filing, Plan, Submission, assess
from backend.db import engagement, engine, root, run
from backend.domain import (
    RULES,
    Change,
    Entry,
    Facts,
    Mapping,
    Profile,
    recognition_check,
)
from backend.export import workbook
from backend.ingest import LIMIT
from backend.responses import CompanyEngagement, Research, Workspace
from backend.service import change, create, current, ingest, lock, profiles, runs

app = FastAPI(title="TaxBridge", docs_url=None, redoc_url=None)
app.mount(
    "/swagger",
    StaticFiles(directory=Path(__file__).parent / "node_modules/swagger-ui-dist"),
    name="swagger",
)
origins = os.getenv("CORS_ORIGINS", "http://localhost:5173,http://127.0.0.1:5173")
app.add_middleware(
    CORSMiddleware,
    allow_origins=[s.strip() for s in origins.split(",")],
    allow_methods=["GET", "POST"],
    allow_headers=["Content-Type", "X-TaxBridge"],
)


@app.get("/docs", include_in_schema=False)
def docs():
    return get_swagger_ui_html(
        openapi_url="/openapi.json",
        title="TaxBridge API",
        swagger_js_url="/swagger/swagger-ui-bundle.js",
        swagger_css_url="/swagger/swagger-ui.css",
    )


router = APIRouter(prefix="/api/v1")


@app.middleware("http")
async def guard(request: Request, call_next):
    if request.method == "POST":
        size = request.headers.get("content-length", "")
        if not size.isdigit() or int(size) > LIMIT + 8192:
            return JSONResponse({"detail": "Size required, max 2 MB"}, 413)
        if (
            request.headers.get("origin")
            and request.headers.get("x-taxbridge") != "1"
            and request.headers.get("sec-fetch-site") != "same-origin"
        ):
            return JSONResponse({"detail": "Cross-origin write refused"}, 403)
    return await call_next(request)


@app.exception_handler(ValueError)
async def invalid(request, exc):
    return JSONResponse({"detail": str(exc)}, 422)


@app.exception_handler(IntegrityError)
async def duplicate(request, exc):
    return JSONResponse(
        {"detail": "Duplicate engagement reference or file in this engagement"}, 409
    )


@app.get("/api/health")
def health():
    try:
        with engine.connect() as db:
            db.execute(text("SELECT 1 FROM engagement LIMIT 1"))
    except SQLAlchemyError:
        raise HTTPException(503, "Database or migration unavailable") from None
    return {"status": "ok", "database": "connected"}


@router.get("/samples/{kind}")
def sample(kind: str):
    if kind not in ("csv", "xlsx"):
        raise HTTPException(404)
    return FileResponse(root / "data" / ("sample." + kind), filename="sample." + kind)


@router.get("/corporate")
def corporate_config():
    return {
        "rules": active_rules(),
        "facts": SCOPE_FACTS,
        "example": Plan.model_validate_json(
            (root / "data/corporate.json").read_bytes()
        ),
        "digest": sha256((root / "data/corporate.csv").read_bytes()).hexdigest(),
    }


@router.post("/eligibility")
def eligibility(item: Filing):
    return assess(item)


@router.post("/engagements/{eid}/corporate")
def corporate(eid: int, item: Submission) -> int:
    with engine.begin() as db:
        return change(db, eid, item)


@router.get("/samples/corporate/csv")
def corporate_sample():
    return FileResponse(root / "data/corporate.csv", filename="corporate.csv")


@router.get(
    "/rules",
    deprecated=True,
    description="Archived manual draft rule placeholders. Use /api/v1/corporate for active rules.",
)
def library() -> list[Research]:
    return RULES


@router.get("/engagements")
def index() -> list[CompanyEngagement]:
    with engine.connect() as db:
        return [dict(r) for r in db.execute(profiles()).mappings()]


@router.post("/engagements", status_code=201)
def new(item: Profile) -> dict[str, int]:
    with engine.begin() as db:
        return {"id": create(db, item)}


@router.get("/engagements/{eid}")
def workspace(eid: int, rid: int | None = None) -> Workspace:
    with engine.begin() as db:
        p = lock(db, eid)
        history = (
            db.execute(
                runs(eid).with_only_columns(
                    run.c.id, run.c.event, run.c.created, run.c.batch
                )
            )
            .mappings()
            .all()
        )
        if rid is not None and (rid < 1 or not history):
            raise HTTPException(404, "No matching calculation")
        state = current(db, eid, rid) if history else None
        return {
            "profile": state["profile"] if state else p,
            "state": state,
            "recognition": recognition_check(
                state["rows"], state["entries"], state["totals"]["bridge"]
            )
            if state
            else None,
            "history": [dict(h) for h in history],
        }


@router.post("/engagements/{eid}/imports")
def upload(eid: int, file: UploadFile, revision: int = 0) -> int:
    if not file.filename or len(file.filename) > 160 or not file.filename.isprintable():
        raise ValueError("Invalid filename")
    with engine.begin() as db:
        return ingest(db, eid, file.filename, file.file.read(LIMIT + 1), revision)


@router.post("/engagements/{eid}/mapping")
def mapping(eid: int, item: Mapping) -> int:
    with engine.begin() as db:
        return change(db, eid, item)


@router.post("/engagements/{eid}/facts")
def facts(eid: int, item: Facts) -> int:
    with engine.begin() as db:
        return change(db, eid, item)


@router.post("/engagements/{eid}/adjustments")
def adjustment(eid: int, item: Entry) -> int:
    with engine.begin() as db:
        return change(db, eid, item)


@router.post("/engagements/{eid}/remove")
def remove(eid: int, item: Change) -> int:
    with engine.begin() as db:
        return change(db, eid, item)


@router.get("/engagements/{eid}/export/{rid}")
def export(eid: int, rid: int):
    if rid < 1:
        raise HTTPException(404)
    with engine.connect() as db:
        state = current(db, eid, rid)
        history = db.execute(
            runs(eid)
            .where(run.c.id <= rid)
            .with_only_columns(run.c.id, run.c.event, run.c.created, run.c.batch)
        ).all()
    return Response(
        workbook(state, history),
        media_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        headers={"Content-Disposition": f"attachment; filename=TaxBridge-{rid}.xlsx"},
    )


app.include_router(router)


def seed_manual():
    with engine.begin() as db:
        if db.scalar(
            select(engagement.c.id).where(engagement.c.reference == "JR-2025")
        ):
            return
        eid = create(
            db,
            Profile(
                name="Juniper Ridge Industrial Supply Inc.",
                reference="JR-2025",
                facts="Fictional domestic wholesaler. No foreign operations or consolidated group. No distributions. All ordinary lines assumed equal for book and tax solely for arithmetic testing. Eligibility unverified.",
            ),
        )
        rev = ingest(db, eid, "sample.csv", (root / "data/sample.csv").read_bytes(), 0)
        for code, tax, facts in [
            ("5800", "0", "TX 1 • Federal book provision of 80000"),
            ("5400", "10000", "ME 1 • Client meetings, 20000 in receipts"),
            ("5300", "150000", "FA 3 • Equipment pool in service, 110000 book charge"),
        ]:
            temp = code == "5300"
            rev = change(
                db,
                eid,
                Entry(
                    code=code,
                    revision=rev,
                    tax=tax,
                    facts=facts,
                    kind="Temporary" if temp else "Permanent",
                    basis="Illustrative manual recognition only, no legal determination",
                    timing="Origination" if temp else "N/A",
                    reversal="Future book charges exceed remaining assumed tax basis by 40000"
                    if temp
                    else "",
                ),
            )


def seed():
    seed_manual()
    with engine.begin() as db:
        if db.scalar(
            select(engagement.c.id).where(engagement.c.reference == "HR-2025")
        ):
            return
        eid = create(
            db,
            Profile(
                name="Harbor Ridge Supply Inc.",
                reference="HR-2025",
                facts="Fictional US distributor. Calendar 2025, standalone domestic accrual C corporation. See corporate workpapers for attestations and elections.",
            ),
        )
        rev = ingest(
            db, eid, "corporate.csv", (root / "data/corporate.csv").read_bytes(), 0
        )
        plan = Plan.model_validate_json((root / "data/corporate.json").read_bytes())
        change(db, eid, Submission(revision=rev, plan=plan))


if __name__ == "__main__":
    seed()
