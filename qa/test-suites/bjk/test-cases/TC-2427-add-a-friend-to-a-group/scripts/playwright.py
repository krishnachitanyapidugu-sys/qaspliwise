import asyncio
import json
import os
import sys
import traceback
from playwright.async_api import async_playwright, Playwright, expect


TEST_CASE_ID = "TC-2427"  # the test case number from the stage context
BASE_URL = os.environ.get("TEST_BASE_URL") or "http://localhost:5173"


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

        user_email = os.environ.get("TEST_USERNAME", "alice@splitwise.test")
        password = os.environ.get("TEST_PASSWORD", "")
        group_name = os.environ.get("TEST_GROUP_NAME", "adis-tc2428-adis-tc2428-Goa Trip")
        friend_email = (
            os.environ.get("TEST_FRIEND_EMAIL")
            or os.environ.get("TEST_SECOND_USERNAME")
            or "bob@splitwise.test"
        )

        step = "Step 1: Open the group ${TEST_GROUP_NAME}"
        log(result, f"{step}: signing in as {user_email} and opening {group_name}")
        await page.goto(BASE_URL)
        await expect(page.get_by_role("heading", name="Sign in")).to_be_visible()
        await page.get_by_label("Email").fill(user_email)
        await page.get_by_label("Password").fill(password)
        await page.get_by_role("button", name="Sign in").click()
        await expect(page.get_by_test_id("group-card").filter(has_text=group_name)).to_be_visible()
        await page.get_by_test_id("group-card").filter(has_text=group_name).click()
        await expect(page.get_by_role("heading", name=group_name)).to_be_visible()
        log(result, f"PASS: {step}")

        step = "Step 2: Click Add member"
        log(result, f"{step}: opening the add-member form")
        await expect(page.get_by_role("link", name="Add member")).to_be_visible()
        await page.get_by_role("link", name="Add member").click()
        await expect(page.get_by_role("heading", name=f"Add a member to {group_name}")).to_be_visible()
        log(result, f"PASS: {step}")

        step = "Step 3: Choose ${TEST_FRIEND_EMAIL}"
        log(result, f"{step}: selecting {friend_email}")
        await expect(page.get_by_label("Friend")).to_be_visible()
        await page.get_by_label("Friend").select_option(value=friend_email)
        log(result, f"PASS: {step}")

        step = "Step 4: Click Add"
        log(result, f"{step}: submitting the form and verifying the member list")
        await page.get_by_role("button", name="Add").click()
        await expect(page.get_by_role("heading", name=group_name)).to_be_visible()
        await expect(page.get_by_test_id("member-list")).to_contain_text(friend_email)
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
