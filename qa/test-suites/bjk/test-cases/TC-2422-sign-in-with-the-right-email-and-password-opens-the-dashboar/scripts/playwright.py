import asyncio
import json
import os
import sys
import traceback
from playwright.async_api import async_playwright, Playwright, expect


TEST_CASE_ID = "TC-2422"
BASE_URL = os.environ.get("TEST_BASE_URL", "http://localhost:5173")
LOGIN_URL = BASE_URL.rstrip("/") + "/login"
TEST_USERNAME = os.environ.get("TEST_USERNAME", "alice@splitwise.test")
TEST_PASSWORD = os.environ.get("TEST_PASSWORD", "")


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
    step = "Launch browser"
    try:
        log(result, f"{step}: starting")
        browser = await playwright.chromium.launch(headless=True)
        context = await browser.new_context()
        page = await context.new_page()
        started = True
        log(result, f"PASS: {step}")

        step = "Step 1: Open the sign-in page"
        log(result, f"{step}: opening {LOGIN_URL}")
        await page.goto(LOGIN_URL)
        await expect(page.get_by_role("heading", name="Sign in", exact=True)).to_be_visible()
        log(result, f"PASS: {step}")

        step = "Step 2: Enter ${TEST_USERNAME} in Email"
        log(result, f"{step}: filling the Email field")
        await page.get_by_label("Email").fill(TEST_USERNAME)
        log(result, f"PASS: {step}")

        step = "Step 3: Enter ${TEST_PASSWORD} in Password"
        log(result, f"{step}: filling the Password field")
        await page.get_by_label("Password").fill(TEST_PASSWORD)
        log(result, f"PASS: {step}")

        step = "Step 4: Click Sign in"
        log(result, f"{step}: submitting the form and expecting the dashboard")
        await page.get_by_role("button", name="Sign in", exact=True).click()
        await expect(page).to_have_url(BASE_URL.rstrip("/") + "/")
        await expect(page.get_by_role("heading", name="Welcome, Alice Sharma", exact=True)).to_be_visible()
        await expect(page.get_by_test_id("current-user")).to_have_text("Alice Sharma")
        log(result, f"PASS: {step}")

        result["status"] = "PASS"
    except AssertionError as e:
        result["error"] = f"{step}: {e}"
        log(result, f"FAIL: {step}: {e}")
        log(result, "Execution stopped: the remaining steps depend on this one.")
    except Exception as e:
        if not started:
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
    sys.exit(0 if result["status"] == "PASS" else 1)


asyncio.run(main())
