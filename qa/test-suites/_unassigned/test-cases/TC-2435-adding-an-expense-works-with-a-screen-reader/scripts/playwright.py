import asyncio
import json
import os
import sys
import traceback
from playwright.async_api import async_playwright, Playwright, expect


TEST_CASE_ID = "TC-2435"
BASE_URL = (os.environ.get("TEST_BASE_URL") or os.environ.get("qa_site_url") or "").rstrip("/")
LOGIN_PATH = "/login"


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
        username = os.environ.get("TEST_USERNAME", "")
        password = os.environ.get("TEST_PASSWORD", "")
        group_id = os.environ.get("TEST_GROUP_ID", "")
        group_name = os.environ.get("TEST_GROUP_NAME", "")
        alice_name = os.environ.get("TEST_ALICE_NAME", "")
        bob_name = os.environ.get("TEST_BOB_NAME", "")

        missing = [
            key
            for key, value in (
                ("TEST_BASE_URL", BASE_URL),
                ("TEST_USERNAME", username),
                ("TEST_PASSWORD", password),
                ("TEST_GROUP_ID", group_id),
                ("TEST_GROUP_NAME", group_name),
                ("TEST_ALICE_NAME", alice_name),
                ("TEST_BOB_NAME", bob_name),
            )
            if not value
        ]
        if missing:
            raise AssertionError(
                f"Test data not in place: {', '.join(missing)} has no value — ADIS fills it before the run"
            )
        log(result, f"PASS: {step}")

        step = "Step 1: Open the app and sign in"
        log(result, f"{step}: opening {BASE_URL}{LOGIN_PATH} and signing in as the test user")
        browser = await playwright.chromium.launch(
            headless=os.environ.get("HEADLESS", "true").lower() != "false",
            channel=os.environ.get("BROWSER_CHANNEL") or None,
            slow_mo=int(os.environ.get("SLOW_MO") or 0),
        )
        context = await browser.new_context()
        page = await context.new_page()
        started = True
        await page.goto(f"{BASE_URL}{LOGIN_PATH}")
        await page.wait_for_load_state("networkidle")
        await expect(page.get_by_role("heading", name="Sign in")).to_be_visible()
        await page.get_by_label("Email").fill(username)
        await page.get_by_label("Password").fill(password)
        await page.keyboard.press("Tab")
        await expect(page.get_by_role("button", name="Sign in")).to_be_focused()
        await page.keyboard.press("Enter")
        await expect(page).to_have_url(f"{BASE_URL}/")
        await page.wait_for_load_state("networkidle")
        await expect(page.get_by_role("heading", name=f"Welcome, {alice_name}")).to_be_visible()
        await expect(page.get_by_test_id("current-user")).to_have_text(alice_name)
        log(result, f"PASS: {step}")

        step = "Step 2: Open a group with the keyboard only"
        log(result, f"{step}: activating the group card for {group_name} with the keyboard")
        group_card = page.get_by_test_id("group-card").filter(has_text=group_name).first
        await expect(group_card).to_be_visible()
        await group_card.press("Enter")
        await expect(page).to_have_url(f"{BASE_URL}/groups/{group_id}")
        await page.wait_for_load_state("networkidle")
        await expect(page.get_by_role("heading", name=group_name)).to_be_visible()
        log(result, f"PASS: {step}")

        step = "Step 3: Open Add expense"
        log(result, f"{step}: activating the Add expense link with the keyboard")
        add_expense = page.get_by_role("link", name="Add expense")
        await expect(add_expense).to_be_visible()
        await add_expense.press("Enter")
        await expect(page).to_have_url(f"{BASE_URL}/groups/{group_id}/expenses/new")
        await page.wait_for_load_state("networkidle")
        await expect(page.get_by_role("heading", name=f"Add an expense to {group_name}")).to_be_visible()
        log(result, f"PASS: {step}")

        step = "Step 4: Move through every field and button with Tab"
        log(result, f"{step}: tabbing through the labeled controls in the expense form")
        description = "Screen reader lunch"
        amount = "1200.00"
        share_amount = "600.00"

        description_field = page.get_by_label("Description")
        amount_field = page.get_by_label("Amount (\u20b9)")
        paid_by_field = page.get_by_label("Paid by")
        split_equal = page.get_by_label("Split equally")
        split_unequal = page.get_by_label("Split unequally")
        alice_share = page.get_by_label(f"Share for {alice_name}")
        bob_share = page.get_by_label(f"Share for {bob_name}")
        save_button = page.get_by_role("button", name="Save")
        cancel_link = page.get_by_role("link", name="Cancel")

        await page.keyboard.press("Tab")
        await expect(description_field).to_be_focused()
        await description_field.fill(description)

        await page.keyboard.press("Tab")
        await expect(amount_field).to_be_focused()
        await amount_field.fill(amount)

        await page.keyboard.press("Tab")
        await expect(paid_by_field).to_be_focused()

        await page.keyboard.press("Tab")
        await expect(split_equal).to_be_focused()

        await page.keyboard.press("ArrowDown")
        await expect(split_unequal).to_be_focused()

        await page.keyboard.press("Tab")
        await expect(alice_share).to_be_focused()
        await alice_share.fill(share_amount)

        await page.keyboard.press("Tab")
        await expect(bob_share).to_be_focused()
        await bob_share.fill(share_amount)

        await page.keyboard.press("Tab")
        await expect(save_button).to_be_focused()

        await page.keyboard.press("Tab")
        await expect(cancel_link).to_be_focused()

        await page.keyboard.press("Shift+Tab")
        await expect(save_button).to_be_focused()
        log(result, f"PASS: {step}")

        step = "Step 5: Save a valid expense"
        log(result, f"{step}: submitting the form with the keyboard and checking the saved row")
        await page.keyboard.press("Enter")
        await expect(page).to_have_url(f"{BASE_URL}/groups/{group_id}")
        await page.wait_for_load_state("networkidle")
        await expect(page.get_by_role("status")).to_contain_text(
            f'Expense "{description}" of \u20b91,200.00 added'
        )
        expense_rows = page.get_by_test_id("expense-row")
        await expect(expense_rows).to_have_count(1)
        await expect(expense_rows.first).to_contain_text(description)
        await expect(expense_rows.first).to_contain_text(alice_name)
        await expect(expense_rows.first).to_contain_text("\u20b91,200.00")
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
