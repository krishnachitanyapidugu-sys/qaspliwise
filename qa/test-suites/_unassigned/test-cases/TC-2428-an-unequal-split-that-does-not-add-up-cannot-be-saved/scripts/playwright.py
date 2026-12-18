import asyncio
import json
import os
import sys
import traceback

from playwright.async_api import async_playwright, Playwright, expect


TEST_CASE_ID = "TC-2428"
BASE_URL = os.environ.get("TEST_BASE_URL", "http://localhost:5173")
TEST_USERNAME = os.environ.get("TEST_USERNAME", "alice@splitwise.test")
TEST_PASSWORD = os.environ.get("TEST_PASSWORD", "")
TEST_GROUP_NAME = os.environ.get("TEST_GROUP_NAME", "adis-tc2418-Goa Trip")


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

        step = "Step 0: Sign in as test user"
        log(result, f"{step}: opening {BASE_URL} and signing in as {TEST_USERNAME}")
        await page.goto(BASE_URL)
        await expect(page.get_by_label("Email")).to_be_visible()
        await page.get_by_label("Email").fill(TEST_USERNAME)
        await page.get_by_label("Password").fill(TEST_PASSWORD)
        await page.get_by_role("button", name="Sign in").click()
        await expect(page.get_by_test_id("current-user")).to_have_text("Alice Sharma")
        log(result, f"PASS: {step}")

        step = "Step 1: Open the group"
        group_card = page.get_by_test_id("group-card").filter(has_text=TEST_GROUP_NAME)
        log(result, f"{step}: opening group card for {TEST_GROUP_NAME}")
        await expect(group_card).to_be_visible()
        await group_card.click()
        await expect(page.get_by_role("heading", name=TEST_GROUP_NAME)).to_be_visible()
        await expect(page.get_by_test_id("member-list")).to_contain_text("Alice Sharma (alice@splitwise.test)")
        await expect(page.get_by_test_id("member-list")).to_contain_text("Bob Iyer (bob@splitwise.test)")
        log(result, f"PASS: {step}")

        step = "Step 2: Click Add expense"
        log(result, f"{step}: opening the add-expense form")
        await page.get_by_role("link", name="Add expense").click()
        await expect(page.get_by_role("heading", name=f"Add an expense to {TEST_GROUP_NAME}")).to_be_visible()
        log(result, f"PASS: {step}")

        step = "Step 3: Enter \"Hotel\" and 1000.00"
        log(result, f"{step}: filling the description and amount fields")
        await page.get_by_label("Description").fill("Hotel")
        await page.get_by_label("Amount (₹)").fill("1000.00")
        log(result, f"PASS: {step}")

        step = "Step 4: Choose Split unequally"
        log(result, f"{step}: selecting the unequal split option")
        await page.get_by_role("radio", name="Split unequally").check()
        log(result, f"PASS: {step}")

        step = "Step 5: Give the user 400.00 and Bob Iyer 500.00"
        log(result, f"{step}: filling the unequal shares")
        await page.get_by_label("Share for Alice Sharma").fill("400.00")
        await page.get_by_label("Share for Bob Iyer").fill("500.00")
        log(result, f"PASS: {step}")

        step = "Step 6: Click Save"
        log(result, f"{step}: submitting the expense form")
        await page.get_by_role("button", name="Save").click()
        await expect(page.get_by_test_id("expense-error")).to_have_text("Shares are 100.00 short of 1000.00")
        await expect(page.get_by_role("heading", name=f"Add an expense to {TEST_GROUP_NAME}")).to_be_visible()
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
