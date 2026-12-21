import asyncio
import json
import os
import sys
import traceback
from playwright.async_api import async_playwright, Playwright, expect


TEST_CASE_ID = "TC-2504"
# No URL fallback: a run with no environment set must stop, not quietly hit some default site.
BASE_URL = (os.environ.get("TEST_BASE_URL") or os.environ.get("qa_site_url") or "").rstrip("/")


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
        username = os.environ.get("TEST_USERNAME", "")
        password = os.environ.get("TEST_PASSWORD", "")
        account_name = os.environ.get("TEST_ACCOUNT_NAME", "")
        group_name = os.environ.get("TEST_GROUP_NAME", "")
        missing = []
        for key, value in (
            ("TEST_BASE_URL", BASE_URL),
            ("TEST_USERNAME", username),
            ("TEST_PASSWORD", password),
            ("TEST_ACCOUNT_NAME", account_name),
            ("TEST_GROUP_NAME", group_name),
        ):
            if not value:
                missing.append(key)
        if missing:
            raise AssertionError(
                f"Test data not in place: {', '.join(missing)} has no value — ADIS fills it before the run"
            )
        log(result, f"PASS: {step}")

        step = "Launch browser"
        log(result, f"{step}: starting")
        browser = await playwright.chromium.launch(
            headless=os.environ.get("HEADLESS", "true").lower() != "false",
            channel=os.environ.get("BROWSER_CHANNEL") or None,
            slow_mo=int(os.environ.get("SLOW_MO") or 0),
        )
        context = await browser.new_context()
        page = await context.new_page()
        started = True
        log(result, f"PASS: {step}")

        step = "Step 1: Open the sign-in page"
        log(result, f"{step}: {BASE_URL}/login")
        await page.goto(f"{BASE_URL}/login")
        await page.wait_for_load_state("networkidle")
        await expect(page.get_by_role("heading", name="Sign in", level=1)).to_be_visible()
        log(result, f"PASS: {step}")

        step = "Step 2: Sign in with the test account"
        log(result, f"{step}: submitting the login form")
        await page.get_by_label("Email").fill(username)
        await page.get_by_label("Password").fill(password)
        await page.get_by_role("button", name="Sign in").click()
        await page.wait_for_url(f"{BASE_URL}/")
        await page.wait_for_load_state("networkidle")
        await expect(page.get_by_test_id("current-user")).to_have_text(account_name)
        await expect(page.get_by_role("heading", name=f"Welcome, {account_name}", level=1)).to_be_visible()
        log(result, f"PASS: {step}")

        step = "Step 3: Verify the signed-in header"
        log(result, f"{step}: checking the dashboard navigation and sign-out control")
        await expect(page.get_by_role("navigation", name="Main")).to_be_visible()
        await expect(page.get_by_role("link", name="Dashboard")).to_be_visible()
        await expect(page.get_by_role("link", name="Activity")).to_be_visible()
        await expect(page.get_by_role("button", name="Sign out")).to_be_visible()
        log(result, f"PASS: {step}")

        step = "Step 4: Verify the home screen group list"
        log(result, f"{step}: checking the seeded group card")
        await expect(page.get_by_role("heading", name="Your groups", level=2)).to_be_visible()
        await expect(page.get_by_test_id("group-card")).to_have_count(1)
        await expect(page.get_by_test_id("group-card")).to_contain_text(group_name)
        await expect(page.get_by_test_id("group-card")).to_contain_text("Home")
        await expect(page.get_by_test_id("group-card")).to_contain_text("You settled up (₹0.00)")
        log(result, f"PASS: {step}")

        result["status"] = "PASS"
    except AssertionError as e:
        result["error"] = f"{step}: {e}"
        log(result, f"FAIL: {step}: {e}")
        log(result, "Execution stopped: the remaining steps depend on this one.")
    except Exception as e:
        if not started:
            # The test never got going (browser/driver problem) — an execution error, not a test result.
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
