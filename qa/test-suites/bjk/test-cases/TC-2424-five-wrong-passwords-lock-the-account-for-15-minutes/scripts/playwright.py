import asyncio
import json
import os
import sys
import traceback
from playwright.async_api import async_playwright, Playwright, expect


TEST_CASE_ID = "TC-2424"
BASE_URL = os.environ.get("TEST_BASE_URL") or "http://localhost:5173"
LOCKOUT_USERNAME = os.environ.get("TEST_LOCKOUT_USERNAME", "dave@splitwise.test")
LOCKOUT_PASSWORD = os.environ.get("TEST_LOCKOUT_PASSWORD", "")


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
        login_url = f"{BASE_URL.rstrip('/')}/login"
        log(result, f"{step}: navigating to {login_url}")
        await page.goto(login_url)
        await expect(page.get_by_role("heading", name="Sign in")).to_be_visible()
        log(result, f"PASS: {step}")

        step = "Step 2: Sign in as ${TEST_LOCKOUT_USERNAME} with a wrong password five times"
        log(result, f"{step}: submitting five wrong passwords for {LOCKOUT_USERNAME}")
        for attempt in range(5):
            password = f"wrong-password-{attempt + 1}"
            log(result, f"Attempt {attempt + 1}/5: submitting a wrong password")
            await page.get_by_label("Email").fill(LOCKOUT_USERNAME)
            await page.get_by_label("Password").fill(password)
            await page.get_by_role("button", name="Sign in").click()
        log(result, f"PASS: {step}")

        step = "Step 3: Sign in a sixth time with the right password ${TEST_LOCKOUT_PASSWORD}"
        log(result, f"{step}: submitting the real password for the locked account")
        await page.get_by_label("Email").fill(LOCKOUT_USERNAME)
        await page.get_by_label("Password").fill(LOCKOUT_PASSWORD)
        await page.get_by_role("button", name="Sign in").click()
        await expect(page.get_by_test_id("login-error")).to_have_text("Your account is locked for 15 minutes")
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
    # The runner's verdict is the exit code: a FAIL must exit non-zero or it is recorded as PASSED.
    sys.exit(0 if result["status"] == "PASS" else 1)


asyncio.run(main())
