import asyncio
import json
import os
import re
import sys
import traceback
from playwright.async_api import async_playwright, Playwright, expect


TEST_CASE_ID = "TC-2506"
# No URL fallback: a run with no environment set must stop, not quietly hit some default site.
BASE_URL = (os.environ.get("TEST_BASE_URL") or os.environ.get("qa_site_url") or "").rstrip("/")
USERNAME = os.environ.get("TEST_USERNAME", "")
PASSWORD = os.environ.get("TEST_PASSWORD", "")
GROUP_NAME = "QA Sortability Group"


def log(result: dict, message: str) -> None:
    result["logs"].append(message)
    print(message, flush=True)


async def run(playwright: Playwright) -> dict:
    result = {
        "test_case_id": TEST_CASE_ID,
        "status": "FAIL",
        "execution_status": "COMPLETED",
        "error": None,
        "logs": [],
    }
    browser = None
    context = None
    started = False
    step = "Precondition: test data and parameters"
    try:
        log(result, f"{step}: starting")
        missing = [key for key, value in (
            ("TEST_BASE_URL", BASE_URL),
            ("TEST_USERNAME", USERNAME),
            ("TEST_PASSWORD", PASSWORD),
        ) if not value]
        if missing:
            raise AssertionError(
                f"Test data not in place: {', '.join(missing)} has no value - ADIS fills it before the run"
            )
        log(result, f"PASS: {step}")

        step = "Step 1: Sign in and reach the home dashboard"
        log(result, f"{step}: opening the login page and submitting credentials for the test account")
        browser = await playwright.chromium.launch(
            headless=os.environ.get("HEADLESS", "true").lower() != "false",
            channel=os.environ.get("BROWSER_CHANNEL") or None,
            slow_mo=int(os.environ.get("SLOW_MO") or 0),
        )
        context = await browser.new_context()
        page = await context.new_page()
        started = True
        await page.goto(f"{BASE_URL}/login")
        await page.wait_for_load_state("networkidle")
        await page.get_by_label("Email").fill(USERNAME)
        await page.get_by_label("Password").fill(PASSWORD)
        await page.get_by_role("button", name="Sign in").click()
        await page.wait_for_url(f"{BASE_URL}/")
        await page.wait_for_load_state("networkidle")
        await expect(page.get_by_test_id("current-user")).to_be_visible()
        await expect(page.get_by_role("link", name="New group")).to_be_visible()
        log(result, f"PASS: {step}")

        step = "Step 2: Create a group so the dashboard has a card to inspect"
        log(result, f"{step}: open the new-group form and create {GROUP_NAME!r}")
        await page.get_by_role("link", name="New group").click()
        await page.wait_for_url(f"{BASE_URL}/groups/new")
        await page.wait_for_load_state("networkidle")
        await page.get_by_label("Name").fill(GROUP_NAME)
        await page.get_by_role("button", name="Save").click()
        await page.wait_for_url(re.compile(rf"^{re.escape(BASE_URL)}/groups/\d+$"))
        await page.wait_for_load_state("networkidle")
        await expect(page.locator("[role='status']")).to_have_text(f'Group "{GROUP_NAME}" created')
        await expect(page.get_by_role("heading", name=GROUP_NAME, exact=True)).to_be_visible()
        log(result, f"PASS: {step}")

        step = "Step 3: Verify the home dashboard shows the created group card"
        log(result, f"{step}: return to the dashboard and check the group card by its created name")
        await page.get_by_role("link", name="Dashboard").click()
        await page.wait_for_url(f"{BASE_URL}/")
        await page.wait_for_load_state("networkidle")
        await expect(page.get_by_test_id("group-card").filter(has_text=GROUP_NAME)).to_be_visible()
        log(result, f"PASS: {step}")

        step = "Step 4: Open the balances table and verify its columns"
        log(result, f"{step}: open the created group and inspect the balances table headers")
        await page.get_by_test_id("group-card").filter(has_text=GROUP_NAME).click()
        await page.wait_for_url(re.compile(rf"^{re.escape(BASE_URL)}/groups/\d+$"))
        await page.wait_for_load_state("networkidle")
        await expect(page.get_by_role("heading", name=GROUP_NAME, exact=True)).to_be_visible()
        await page.get_by_role("link", name="Balances").click()
        await page.wait_for_url(re.compile(rf"^{re.escape(BASE_URL)}/groups/\d+/balances$"))
        await page.wait_for_load_state("networkidle")
        await expect(page.get_by_role("columnheader", name="Member")).to_be_visible()
        await expect(page.get_by_role("columnheader", name="Balance")).to_be_visible()
        await expect(page.get_by_test_id("balance-row").first()).to_be_visible()
        log(result, f"PASS: {step}")

        result["status"] = "PASS"
    except AssertionError as e:
        result["error"] = f"{step}: {e}"
        log(result, f"FAIL: {step}: {e}")
        log(result, "Execution stopped: the remaining steps depend on this one.")
    except Exception as e:
        if not started:
            # The test never got going (browser/driver problem) - an execution error, not a test result.
            result["execution_status"] = "ERROR"
        result["error"] = f"{step}: {type(e).__name__}: {e}"
        log(result, f"FAIL: {step}: {type(e).__name__}: {e}")
        log(result, traceback.format_exc())
    finally:
        for name, resource in (("context", context), ("browser", browser)):
            try:
                if resource:
                    await resource.close()
            except Exception as cleanup_error:
                log(result, f"Cleanup warning ({name}): {cleanup_error}")

    log(result, f"TEST RESULT: {result['status']}")
    print("QA_RESULT " + json.dumps({k: v for k, v in result.items() if k != "logs"}), flush=True)
    return result


async def main() -> None:
    async with async_playwright() as playwright:
        result = await run(playwright)
    # The runner's verdict is the exit code: a FAIL must exit non-zero or it is recorded as PASSED.
    sys.exit(0 if result["status"] == "PASS" else 1)


asyncio.run(main())
