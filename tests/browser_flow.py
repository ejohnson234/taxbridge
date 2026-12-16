"""Exercise writes on a disposable development instance."""

import os
from uuid import uuid4

from openpyxl import load_workbook
from playwright.sync_api import expect, sync_playwright

with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path=os.getenv("CHROMIUM") or None)
    page = b.new_page()
    expect.set_options(timeout=15000)
    page.on("pageerror", lambda error: print("Page error", error))
    page.set_default_timeout(15000)
    page.goto(os.getenv("TEST_URL", "http://127.0.0.1:5173"))

    def click(label):
        page.get_by_text(label, exact=True).first.click()

    def fill(name, value):
        page.locator(f'[name="{name}"]:visible').first.fill(value)

    def saved(action):
        expect(page.get_by_role("status")).to_have_text("Saved • " + action)

    expect(page.locator(".metrics")).to_contain_text("$410,000.00")
    fill("name", "Industry fixture")
    fill("reference", "TEST-" + str(uuid4())[:8])
    fill("facts", "Standalone domestic test corporation")
    click("Create engagement")
    saved("new")
    click("Trial balance")
    page.locator("input[type=file]").set_input_files("data/invalid/unbalanced.csv")
    click("Import")
    expect(page.get_by_role("status")).to_contain_text("do not balance")
    page.locator("input[type=file]").set_input_files("data/invalid/unmapped.csv")
    click("Import")
    saved("imports")
    click("Account mapping")
    page.get_by_label("Category 1000").select_option("Balance sheet")
    fill("reason", "Bank reconciliation")
    click("Save")
    saved("mapping")
    click("Adjustments")
    for code, tax in [("5300", "150000"), ("5400", "10000"), ("5800", "0")]:
        page.locator("[name=code]").select_option(code)
        fill("tax", tax)
        fill("basis", "Illustrative example")
        fill("facts", "See sample source " + code)
        if code == "5300":
            page.locator("[name=kind]").select_option("Temporary")
            page.locator("[name=timing]").select_option("Origination")
            fill("reversal", "Lower future assumed deductions")
        click("Record adjustment")
        expect(page.locator("table")).to_contain_text(code)
    click("M-1 preparation")
    expect(page.locator("table").first).to_contain_text("$410,000.00")
    expect(page.get_by_text("Matches the draft", exact=False)).to_contain_text(
        "$3,800,000.00"
    )
    with page.expect_download() as download:
        page.get_by_text("Export Excel", exact=False).click()
    assert download.value.path().stat().st_size > 10000
    with download.value.path().open("rb") as stream:
        sheet = load_workbook(stream)["F-100 M-1 preparation"]
        assert sheet["B10"].value == sheet["B14"].value == 410000
        assert sheet["B11"].value == 0
    b.close()
