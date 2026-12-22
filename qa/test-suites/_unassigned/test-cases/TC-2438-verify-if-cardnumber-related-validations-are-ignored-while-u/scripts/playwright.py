import asyncio
import json
import os
import sys
import traceback
from playwright.async_api import async_playwright, Playwright, expect


TEST_CASE_ID = "TC-2438"
# No URL fallback: a run with no environment set must stop, not quietly hit some default site.
BASE_URL = (os.environ.get("TEST_BASE_URL") or "").rstrip("/")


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
        if missing:
            raise AssertionError(
                f"Test data not in place: {', '.join(missing)} has no value — ADIS fills it before the run"
            )
        log(result, f"PASS: {step}")

        browser = await playwright.chromium.launch(
            headless=os.environ.get("HEADLESS", "true").lower() != "false",
            channel=os.environ.get("BROWSER_CHANNEL") or None,
            slow_mo=int(os.environ.get("SLOW_MO") or 0),
        )
        context = await browser.new_context()
        page = await context.new_page()
        started = True

        step = "Step 1: login into cmt"
        log(result, f"{step}: opening {BASE_URL} and waiting for the Splitwise sign-in page")
        await page.goto(BASE_URL)
        # Wait for the app to hydrate before asserting: client-rendered content can arrive after the initial HTML.
        await page.wait_for_load_state("networkidle")
        await expect(page).to_have_url(f"{BASE_URL}/login")
        await expect(page.get_by_role("heading", name="Sign in")).to_be_visible()
        await expect(page.get_by_role("button", name="Sign in")).to_be_visible()
        log(result, f"PASS: {step}")

        step = "Step 2: upload campaign data"
        log(result, f"{step}: checking whether this repository contains the requested campaign upload flow")
        raise AssertionError(
            "TC-2438 cannot be automated from this repository: src/server.js only defines Splitwise "
            "pages (/login, /groups, /groups/:id/expenses/new, /groups/:id/balances, /groups/:id/settle, "
            "/activity, /api/groups/:id/balances) and has no campaign upload screen or CardNumber validation."
        )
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
