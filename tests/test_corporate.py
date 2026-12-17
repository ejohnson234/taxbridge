from datetime import date
from decimal import Decimal as D
from io import BytesIO
from uuid import uuid4

import pytest
from openpyxl import load_workbook
from sqlalchemy import text

from backend.corporate import (
    Plan,
    assess,
    asset_schedule,
    evaluate,
    form1120,
    form4562,
    reconcile,
)
from backend.db import root
from backend.ingest import parse

csv = (root / "data/corporate.csv").read_bytes()


@pytest.fixture
def scenario():
    return parse("c.csv", csv), Plan.model_validate_json(
        (root / "data/corporate.json").read_bytes()
    )


@pytest.mark.parametrize(
    ("values", "outcome"),
    [
        (
            {"assets": "249999.99", "receipts": "249999.99", "question13": True},
            "Exempt from M-1",
        ),
        ({"assets": "250000", "receipts": "0"}, "M-1"),
        ({"assets": "249999", "receipts": "250000"}, "M-1"),
        ({"assets": "9999999.99"}, "M-1"),
        ({"assets": "10000000"}, "M-3"),
        ({"assets": "50000000"}, "M-3"),
        ({"voluntary_m3": True}, "M-3"),
        ({"year": 2024}, "Review"),
        ({"exempt": True}, "Review"),
        ({"entity": "S corporation"}, "Review"),
        ({"period": "Short year"}, "Review"),
        ({"consolidated": True}, "Review"),
        ({"special_return": True}, "Review"),
        ({"question13": True}, "Review"),
    ],
)
def test_eligibility(scenario, values, outcome):
    rows, plan = scenario
    plan.filing = plan.filing.model_copy(update=values)
    status = assess(plan.filing)
    assert status["schedule"] == outcome
    assert status["supported"] == (outcome == "M-1")
    if not status["supported"]:
        with pytest.raises(ValueError):
            evaluate(rows, plan, 1)


def test_reference(scenario):
    rows, plan = scenario
    entries, result = evaluate(rows, plan, 11)
    schedules = result["schedules"]
    expected = {
        "4200": ("-5000.00", "7"),
        "5300": ("-211600.00", "8a"),
        "5400": ("10000.00", "5c"),
        "5500": ("6000.00", "5c"),
        "5510": ("4000.00", "5-other"),
        "5600": ("10000.00", "5-other"),
        "5700": ("30000.00", "5-other"),
        "5800": ("80000.00", "2"),
        "5900": ("-40000.00", "8-other"),
    }
    assert {k: (v["delta"], v["m1"]) for k, v in entries.items()} == expected
    assert all(
        e["authority"] and e["origin"] == "US-C-2025.1" for e in entries.values()
    )
    assert schedules["m1"] == {
        k: f"{v}.00"
        for k, v in {
            "1": 365000,
            "2": 80000,
            "3": 0,
            "4": 0,
            "5a": 0,
            "5b": 0,
            "5c": 16000,
            "5-other": 44000,
            "5": 60000,
            "6": 505000,
            "7": 5000,
            "8a": 211600,
            "8b": 0,
            "8-other": 40000,
            "8": 251600,
            "9": 256600,
            "10": 248400,
        }.items()
    }
    assert schedules["tax"] == {
        "book": "365000.00",
        "pretax": "445000.00",
        "provision": "80000.00",
        "reconciled": "248400.00",
        "taxable": "248400.00",
        "regular": "52164.00",
        "variance": "0.00",
    }
    for key, value in {
        "1a": 4200000,
        "2": 2500000,
        "3": 1700000,
        "5": 10000,
        "11": 1710000,
        "12": 100000,
        "13": 640000,
        "20": 321600,
        "26": 400000,
        "27": 1461600,
        "28": 248400,
        "29c": 0,
        "30": 248400,
    }.items():
        assert schedules["return"][key] == f"{value}.00"
    assert len(result["roll"]) == 4
    assert sum(D(r["closing"]) for r in result["roll"]) == D(-211600)
    assert schedules["4562"]["11"] == "258400.00"
    assert schedules["4562"]["12"] == "20000.00"
    assert schedules["4562"]["14"] == "232000.00"
    assert schedules["4562"]["19b"] == "69600.00"
    assert schedules["4562"]["22"] == "321600.00"


@pytest.mark.parametrize(
    "key", ["4200", "5300", "5400", "5500", "5510", "5600", "5700", "5800", "5900"]
)
def test_exception_or_absent_facts(scenario, key):
    rows, p = scenario
    p.sources[key].confirmed.pop()
    with pytest.raises(ValueError, match="incomplete facts"):
        evaluate(rows, p, 2)


@pytest.mark.parametrize(
    "flag",
    ["nol", "special", "complete", "regimes", "assets", "interest", "timing", "active"],
)
def test_no_silent_zeros(scenario, flag):
    rows, p = scenario
    p.confirmations.remove(flag)
    with pytest.raises(ValueError, match=flag):
        evaluate(rows, p, 2)


@pytest.mark.parametrize(
    ("values", "tax"),
    [
        ({"bonus": "100%", "election": "0"}, "600000.00"),
        ({"bonus": "Elect out", "election": "0"}, "120000.00"),
        (
            {"bonus": "Elect out", "election": "0", "property": "Office furniture"},
            "85740.00",
        ),
        ({"bonus": "40% transition"}, "321600.00"),
    ],
)
def test_asset(scenario, values, tax):
    a = scenario[1].sources["5300"].assets[0].model_copy(update=values)
    r = asset_schedule(a)
    assert r["book"] == "110000.00" and r["tax"] == tax
    assert D(r["remaining"]) == D(600000) - D(tax)


@pytest.mark.parametrize(
    "values",
    [
        {"service": date(2025, 10, 1)},
        {"acquired": date(2025, 1, 19)},
        {"use": "50"},
        {"basis": "500000"},
        {"election": "600001"},
        {"life": 4},
        {"accumulated_account": "1110"},
    ],
)
def test_asset_limits(scenario, values):
    rows, p = scenario
    p.sources["5300"].assets[0] = p.sources["5300"].assets[0].model_copy(update=values)
    with pytest.raises(ValueError):
        evaluate(rows, p, 2)


def test_income_limit_and_consistency(scenario):
    item = scenario[1].sources["5300"].assets[0]
    a = asset_schedule(item)
    with pytest.raises(ValueError, match="carryforward"):
        form4562([a], {"28": D(-1), "5": D(0)})
    with pytest.raises(ValueError, match="Inconsistent"):
        form4562([a, dict(a, bonus="100%")], {})
    with pytest.raises(ValueError, match="dollar limit"):
        form4562([dict(a, cost="5000000", election="1800000")], {})


def test_independent_page():
    page = form1120(
        [
            {"line": k, "recognized": str(v)}
            for k, v in [
                ("1a", 1000),
                ("1b", 50),
                ("2", 250),
                ("10", 100),
                ("16", 100),
                ("17", 10),
                ("18", 20),
            ]
        ]
    )
    assert page["3"] == 700 and page["28"] == 670
    assert reconcile({"10": D(670)}, page) == D("140.70")
    with pytest.raises(ValueError, match="differs"):
        reconcile({"10": D("670.01")}, page)
    loss = form1120([{"line": "13", "recognized": "200"}])
    assert loss["30"] == -200 and reconcile({"10": D(-200)}, loss) == 0


def test_reversal(scenario):
    rows, p = scenario
    r = next(r for r in rows if r["code"] == "5900")
    from backend.authority import RULES

    p.sources[r["code"]] = p.sources["5900"].model_copy(
        update={
            "rule": "writeoff",
            "related": None,
            "opening": "10000",
            "confirmed": RULES["writeoff"]["conditions"],
            "evidence": "Bankruptcy • loss established",
            "reversal": "Charge-off",
        }
    )
    _, result = evaluate(rows, p, 1)
    x = next(x for x in result["roll"] if x["code"] == "5900")
    assert (
        x["opening"] == "10000.00"
        and x["closing"] == "0.00"
        and x["reversal"] == "-10000.00"
    )


def test_api_snapshots(client, scenario):
    c, db = client
    create = c.post(
        "/api/v1/engagements",
        json={
            "name": "Automated fixture",
            "reference": str(uuid4()),
            "facts": "Documented example",
        },
    )
    path = f"/api/v1/engagements/{create.json()['id']}"
    rev = c.post(path + "/imports", files={"file": ("test.csv", csv)}).json()
    plan = scenario[1].model_dump(mode="json")

    def post(revision):
        return c.post(path + "/corporate", json={"revision": revision, "plan": plan})

    assert c.post("/api/v1/eligibility", json=plan["filing"]).json()["supported"]
    plan["filing"]["receipts"] = "4209999.99"
    assert post(rev).status_code == 422
    assert c.get(path).json()["state"]["revision"] == rev
    plan["filing"]["receipts"] = "4210000"
    first = post(rev).json()
    assert post(rev).status_code == 409
    old = c.get(path).json()["state"]
    assert old["corporate"]["schedules"]["tax"]["regular"] == "52164.00"
    assert db.scalar(
        text("select sum(delta) from allocation where run=:rid"), {"rid": first}
    ) == D(-116600)
    plan["sources"]["5300"]["assets"][0]["bonus"] = "Elect out"
    second = post(first).json()
    assert second > first
    assert (
        c.get(path).json()["state"]["corporate"]["schedules"]["tax"]["regular"]
        == "91140.00"
    )
    assert c.get(path + f"?rid={first}").json()["state"] == old
    book = load_workbook(BytesIO(c.get(path + f"/export/{first}").content))
    for name, key in [
        ("F-110 Schedule M-1", "m1"),
        ("F-120 Form 1120", "return"),
        ("D-110 Form 4562", "4562"),
        ("F-130 Regular tax", "tax"),
    ]:
        assert {line: f"{v:.2f}" for line, _, v in list(book[name].values)[4:]} == old[
            "corporate"
        ]["schedules"][key]
    assert book["C-130 Timing"].max_row == 8
    assert book["D-100 Assets"]["R5"].value == 321600
    assert not any(
        cell.data_type in ("e", "f") for sheet in book for row in sheet for cell in row
    )
    c.post(
        path + "/facts", json={"revision": second, "facts": "Facts changed"}
    ).raise_for_status()
    state = c.get(path).json()["state"]
    assert not state["corporate"] and not state["entries"]


def test_offsetting_timing_rows_survive(scenario):
    rows, plan = scenario
    plan.sources["5300"].assets[0].bonus = "Elect out"
    for row in rows:
        if row["code"] == "5700":
            row["debit"] = "56000.00"
        if row["code"] == "2110":
            row["credit"] = "56000.00"
    _, result = evaluate(rows, plan, 1)
    assert len(result["roll"]) == 4
    assert sum(D(r["closing"]) for r in result["roll"]) == 0


def test_contra_revenue_and_rounding(scenario):
    rows, p = scenario
    rows.append(dict(rows[15], code="4010", debit="100.01", credit="0.00", row=32))
    rows[0]["debit"] = "554899.99"
    p.filing.assets = "3014899.99"
    p.sources["4010"] = p.sources["4000"].model_copy(update={"rule": "1b"})
    _, result = evaluate(rows, p, 1)
    assert result["schedules"]["return"]["1c"] == "4199899.99"
    assert result["schedules"]["tax"]["regular"] == "52143.00"


def test_meal_rounding_and_depreciation_addback(scenario):
    rows, p = scenario
    for row in rows:
        if row["code"] == "5400":
            row["debit"] = "20000.01"
        if row["code"] == "5200":
            row["debit"] = "349999.99"
    a = p.sources["5300"].assets[0]
    a.bonus = "Elect out"
    a.property = "Office furniture"
    a.description = "Office desks"
    entries, r = evaluate(rows, p, 1)
    assert entries["5400"]["tax"] == "10000.01"
    assert r["schedules"]["m1"]["5a"] == "7118.00"
    assert r["schedules"]["m1"]["8a"] == "0.00"
