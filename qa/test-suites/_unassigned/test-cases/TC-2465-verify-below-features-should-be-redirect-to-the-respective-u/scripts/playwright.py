import asyncio
import json
import os
import sys
import traceback
from playwright.async_api import async_playwright, Playwright, expect


TEST_CASE_ID = "TC-2465"
BASE_URL = (os.environ.get("TEST_BASE_URL") or os.environ.get("qa_site_url") or "").rstrip("/")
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
        missing = []
        if not BASE_URL:
            missing.append("TEST_BASE_URL")
        if not DATABASE_URL:
            missing.append("DATABASE_URL")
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

        step = "Step 1: Open the app"
        login_url = f"{BASE_URL}/login"
        log(result, f"{step}: {login_url}")
        await page.goto(login_url)
        await page.wait_for_load_state("networkidle")
        log(result, f"PASS: {step}")

        step = "Step 2: Verify the supported Splitwise sign-in screen"
        log(result, f"{step}: expecting the Sign in heading and button from src/server.js")
        await expect(page.get_by_role("heading", name="Sign in", exact=True)).to_be_visible()
        await expect(page.get_by_role("button", name="Sign in", exact=True)).to_be_visible()
        log(result, f"PASS: {step}")

        step = "Step 3: Report the repository mismatch"
        log(
            result,
            f"{step}: TC-2465 requests invitation, OTP, Google Wallet, GPay, and redirect flows that are not implemented in this repository"
        )
        raise AssertionError(
            "TC-2465 cannot be automated here: src/server.js only implements Splitwise sign-in, groups, balances, settle-up, activity, and /api/groups/:id/balances."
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
