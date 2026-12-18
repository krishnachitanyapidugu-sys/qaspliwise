import asyncio
import json
import os
import sys
import traceback
from playwright.async_api import async_playwright, Playwright, expect


TEST_CASE_ID = "TC-2423"
BASE_URL = os.environ.get("TEST_BASE_URL", "http://localhost:5173").rstrip("/")
LOGIN_URL = f"{BASE_URL}/login"
LOCKOUT_USERNAME = os.environ.get("TEST_LOCKOUT_USERNAME", "dave@splitwise.test")
LOCKOUT_PASSWORD = os.environ.get("TEST_LOCKOUT_PASSWORD", "")
WRONG_PASSWORD = "incorrect-password"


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
        log(result, f"{step}: navigating to {LOGIN_URL}")
        await page.goto(LOGIN_URL)
        await expect(page.get_by_role("heading", name="Sign in")).to_be_visible()
        log(result, f"PASS: {step}")

        step = f"Step 2: Enter {LOCKOUT_USERNAME} in Email"
        log(result, f"{step}: filling the email field")
        await page.get_by_label("Email").fill(LOCKOUT_USERNAME)
        await expect(page.get_by_label("Email")).to_have_value(LOCKOUT_USERNAME)
        log(result, f"PASS: {step}")

        step = "Step 3: Enter a wrong password"
        log(result, f"{step}: filling the password field with a non-matching value")
        await page.get_by_label("Password").fill(WRONG_PASSWORD)
        await expect(page.get_by_label("Password")).to_have_value(WRONG_PASSWORD)
        log(result, f"PASS: {step}")

        step = "Step 4: Click Sign in"
        log(result, f"{step}: submitting the form and expecting the exact error")
        await page.get_by_role("button", name="Sign in").click()
        await expect(page.get_by_test_id("login-error")).to_have_text("Email or password is incorrect")
        await expect(page.get_by_role("heading", name="Sign in")).to_be_visible()
        await expect(page).to_have_url(LOGIN_URL)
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
