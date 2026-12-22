import asyncio
import json
import os
import sys
import traceback
from playwright.async_api import async_playwright, Playwright, expect


TEST_CASE_ID = "TC-2458"
BASE_URL = (os.environ.get("TEST_BASE_URL") or os.environ.get("qa_site_url") or "").rstrip("/")
LOGIN_PATH = "/login"
SIGN_IN_HEADING = "Sign in"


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
        if not BASE_URL:
            raise AssertionError("Test data not in place: TEST_BASE_URL has no value — ADIS fills it before the run")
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

        step = "Step 1: Click on invite"
        log(result, f"{step}: opening the implemented sign-in page at {BASE_URL}{LOGIN_PATH}")
        await page.goto(f"{BASE_URL}{LOGIN_PATH}")
        await page.wait_for_load_state("networkidle")
        await expect(page.get_by_role("heading", name=SIGN_IN_HEADING)).to_be_visible()
        log(result, f"PASS: {step}")

        step = "Step 2: Enter a membership and password"
        log(result, f"{step}: blocked because this repository does not implement invite, membership, card, cache-clearing, or OTP flow")
        raise AssertionError(
            "This repository only implements Splitwise sign-in, groups, expenses, balances, settle-up, and the balances API; "
            "no invite/card/cache-clearing/OTP flow exists to automate."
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
    # The runner's verdict is the exit code: a FAIL must exit non-zero or it is recorded as PASSED.
    sys.exit(0 if result["status"] == "PASS" else 1)


asyncio.run(main())
