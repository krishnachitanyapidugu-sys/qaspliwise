import asyncio
import json
import os
import sys
import traceback
from playwright.async_api import async_playwright, Playwright, expect


TEST_CASE_ID = "TC-2541"
LOGIN_PATH = "/login"
BASE_URL = (os.environ.get("TEST_BASE_URL") or "").rstrip("/")
USERNAME = os.environ.get("TEST_USERNAME", "")
PASSWORD = os.environ.get("TEST_PASSWORD", "")
DATABASE_URL = os.environ.get("DATABASE_URL", "")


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
        missing = [
            key
            for key, value in (
                ("TEST_BASE_URL", BASE_URL),
                ("TEST_USERNAME", USERNAME),
                ("TEST_PASSWORD", PASSWORD),
                ("DATABASE_URL", DATABASE_URL),
            )
            if not value
        ]
        if missing:
            raise AssertionError(
                f"Test data not in place: {', '.join(missing)} has no value — ADIS fills it before the run"
            )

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
        log(result, f"{step}: {BASE_URL}{LOGIN_PATH}")
        await page.goto(f"{BASE_URL}{LOGIN_PATH}")
        await page.wait_for_load_state("networkidle")
        await expect(page.get_by_role("heading", name="Sign in")).to_be_visible()
        log(result, f"PASS: {step}")

        step = "Step 2: Sign in with the provided account"
        log(result, f"{step}: filling the Email and Password fields from the environment")
        await page.get_by_label("Email").fill(USERNAME)
        await page.get_by_label("Password").fill(PASSWORD)
        await page.get_by_role("button", name="Sign in").click()
        await page.wait_for_url(f"{BASE_URL}/")
        await page.wait_for_load_state("networkidle")
        await expect(page.get_by_role("heading", level=1)).to_contain_text("Welcome,")
        log(result, f"PASS: {step}")

        step = "Step 3: Verify the membership-card masking flow exists"
        log(
            result,
            "The repository only implements login, groups, expenses, balances, settle-up, activity, API balances, and dev mailbox routes.",
        )
        raise AssertionError(
            "Invite link, OTP, Google Wallet, and membership-card masking are not implemented in this repository"
        )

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
