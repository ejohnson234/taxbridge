import os

from playwright.sync_api import expect, sync_playwright

host = "127.0.0.1"
with sync_playwright() as pw:
    default_browser = None if os.getenv("GITHUB_ACTIONS") else "/usr/bin/chromium"
    browser = pw.chromium.launch(
        executable_path=os.getenv("CHROMIUM", default_browser) or None
    )
    page = browser.new_page()
    expect.set_options(timeout=15000)
    page.on("pageerror", lambda error: print("Page error", error))
    page.set_default_timeout(15000)
    base = f"http://{host}:5173"
    assert page.request.get(base + "/api/health").json()["database"] == "connected"
    page.goto(base)
    expect(page.locator(".metrics")).to_contain_text("$410,000.00")
    expect(page.locator(".metrics")).to_contain_text("$360,000.00")
    if os.getenv("SCREENSHOT"):
        page.screenshot(path="docs/overview.png", full_page=True)
    page.get_by_text("Trial balance", exact=True).click()
    expect(page.locator("table")).to_contain_text("$7,310,000.00")
    page.get_by_text("History & export").click()
    page.get_by_text("Inspect").last.click()
    expect(page.locator("main")).to_contain_text("NEEDS_INFORMATION")
    page.get_by_text("Return to current", exact=False).click()
    page.get_by_text("Adjustments", exact=True).click()
    # The previous route contains several tables until React commits navigation.
    expect(page.get_by_role("heading", level=1)).to_have_text("Adjustments")
    adjustments = page.get_by_role("table").filter(
        has=page.get_by_role("columnheader", name="Signed change")
    )
    depreciation = adjustments.get_by_role("row").filter(has_text="5300 · Depreciation")
    expect(depreciation).to_have_count(1)
    expect(depreciation.get_by_role("cell").nth(4)).to_have_text("($40,000.00)")
    with page.expect_download() as result:
        page.get_by_text("Export Excel", exact=False).click()
    assert result.value.path().stat().st_size > 10000
    page.goto(f"http://{host}:8000/docs")
    expect(page.locator(".swagger-ui")).to_contain_text("/api/v1/engagements")
    browser.close()
