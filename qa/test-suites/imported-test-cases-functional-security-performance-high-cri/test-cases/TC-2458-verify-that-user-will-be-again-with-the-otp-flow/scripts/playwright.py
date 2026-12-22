import asyncio
import json
import os
import re
import sys
import traceback
from playwright.async_api import async_playwright, Playwright, expect


TEST_CASE_ID = "TC-2458"
LOGIN_PATH = "/login"
DASHBOARD_PATH = "/"
BASE_URL = (os.environ.get("TEST_BASE_URL") or "").rstrip("/")
USERNAME = os.environ.get("TEST_USERNAME", "")
PASSWORD = os.environ.get("TEST_PASSWORD", "")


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
        log(result, f"{step}: checking environment values")
        missing = [
            name
            for name, value in (
                ("TEST_BASE_URL", BASE_URL),
                ("TEST_USERNAME", USERNAME),
                ("TEST_PASSWORD", PASSWORD),
            )
            if not value
        ]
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
        log(result, f"{step}: opening {BASE_URL}{LOGIN_PATH}")
        await page.goto(f"{BASE_URL}{LOGIN_PATH}")
        await page.wait_for_load_state("networkidle")
        log(result, f"PASS: {step}")

        step = "Step 2: Verify the sign-in form"
        log(result, f"{step}: expecting the Sign in heading, Email and Password fields, and the Sign in button")
        await expect(page.get_by_role("heading", name="Sign in")).to_be_visible()
        await expect(page.get_by_label("Email")).to_be_visible()
        await expect(page.get_by_label("Password")).to_be_visible()
        await expect(page.get_by_role("button", name="Sign in")).to_be_visible()
        log(result, f"PASS: {step}")

        step = "Step 3: Sign in with the provided account"
        log(result, f"{step}: filling Email and Password")
        await page.get_by_label("Email").fill(USERNAME)
        await page.get_by_label("Password").fill(PASSWORD)
        log(result, f"PASS: {step}")

        step = "Step 4: Submit the sign-in form"
        log(result, "Step 4: clicking Sign in and waiting for the dashboard root")
        await page.get_by_role("button", name="Sign in").click()
        await expect(page).to_have_url(re.compile(rf"^{re.escape(BASE_URL)}/?$"))
        log(result, f"PASS: {step}")

        step = "Step 5: Verify the dashboard landing screen"
        log(result, f"{step}: expecting the Welcome heading, current-user badge, and Sign out button")
        await expect(page.get_by_role("heading", name=re.compile(r"^Welcome, "))).to_be_visible()
        await expect(page.get_by_test_id("current-user")).to_be_visible()
        await expect(page.get_by_role("button", name="Sign out")).to_be_visible()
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
