"""End-to-end corporate preparation with one explicitly edited election."""

import os
from uuid import uuid4

from openpyxl import load_workbook
from playwright.sync_api import expect, sync_playwright

with sync_playwright() as pw:
    browser = pw.chromium.launch(executable_path=os.getenv("CHROMIUM") or None)
    page = browser.new_page(viewport={"width": 1440, "height": 1000})
    page.set_default_timeout(12000)
    expect.set_options(timeout=12000)
    page.on("pageerror", lambda error: print("Page error", error))
    page.goto(os.getenv("TEST_URL", "http://127.0.0.1:5173"))

    def nav(name):
        page.get_by_role("link", name=name, exact=True).click()
        expect(page.get_by_role("heading", level=1)).to_have_text(name)

    def button(name):
        page.get_by_role("button", name=name, exact=True).click()

    def shot(name):
        if os.getenv("SCREENSHOT"):
            page.screenshot(path=f"docs/{name}.png", full_page=True)

    expect(page.locator(".metrics")).to_contain_text("$410,000.00")
    page.get_by_label("Engagement", exact=True).select_option(
        label="HR-2025 · Harbor Ridge Supply Inc."
    )
    expect(page.get_by_text("Regular federal tax", exact=False)).to_contain_text(
        "$52,164.00"
    )
    nav("Federal tax")
    expect(page.locator("table")).to_contain_text("$445,000.00")
    shot("corporate")
    nav("Overview")
    page.get_by_label("Company", exact=True).fill("Harbor Ridge Supply Inc.")
    page.get_by_label("Unique reference").fill("HR-TEST-" + str(uuid4())[:8])
    page.get_by_label("Taxpayer facts", exact=True).fill(
        "Calendar 2025 wholesale distributor. Synthetic test case."
    )
    button("Create engagement")
    expect(page.get_by_role("status")).to_have_text("Saved • new")
    nav("Trial balance")
    with page.expect_download() as sample:
        page.get_by_role("link", name="Corporate CSV").click()
    page.locator("input[type=file]").set_input_files(
        {
            "name": "corporate.csv",
            "mimeType": "text/csv",
            "buffer": sample.value.path().read_bytes(),
        }
    )
    button("Import")
    expect(page.get_by_role("status")).to_have_text("Saved • imports")
    nav("Account mapping")
    expect(page.get_by_text("30 / 30 mapped")).to_be_visible()
    nav("Taxpayer eligibility")
    button("Load synthetic facts and elections")
    button("Assess filing")
    expect(page.get_by_text("Form 1120 required", exact=False)).to_be_visible()
    nav("Automatic rules")
    page.get_by_text("5400 · Customer meals", exact=False).click()
    checkbox = page.get_by_label("Ordinary substantiated", exact=False)
    checkbox.uncheck()
    button("Compute 2025 return")
    expect(page.get_by_role("alert")).to_contain_text("5400")
    checkbox.check()
    nav("Fixed assets")
    page.get_by_role("combobox", name="Special allowance").select_option("Elect out")
    button("Compute 2025 return")
    expect(page.locator("table")).to_contain_text("$91,140.00")
    nav("Fixed assets")
    page.get_by_role("combobox", name="Special allowance").select_option(
        "40% transition"
    )
    button("Compute 2025 return")
    expect(page.locator("table")).to_contain_text("$52,164.00")
    nav("Schedule M-1")
    expect(page.locator("table")).to_contain_text("$248,400.00")
    page.get_by_text("Travel and entertainment", exact=True).click()
    expect(
        page.locator("details[open]").get_by_text("5400 · Row", exact=False)
    ).to_contain_text("§274")
    nav("Form 1120")
    expect(page.locator("table")).to_contain_text("$1,461,600.00")
    nav("Timing rollforward")
    expect(page.locator("main")).to_contain_text("($211,600.00)")
    with page.expect_download() as download:
        button_link = page.get_by_role("link", name="Export Excel", exact=False)
        button_link.click()
    if os.getenv("WORKBOOK"):
        download.value.save_as(os.environ["WORKBOOK"])
    with download.value.path().open("rb") as stream:
        workbook = load_workbook(stream)
        assert workbook["F-130 Regular tax"]["C10"].value == 52164
        assert workbook["F-130 Regular tax"]["C11"].value == 0
    nav("History & export")
    page.get_by_role("button", name="Inspect").nth(1).click()
    expect(page.get_by_text("Return to current", exact=False)).to_be_visible()
    nav("Federal tax")
    expect(page.locator("table")).to_contain_text("$91,140.00")
    browser.close()
