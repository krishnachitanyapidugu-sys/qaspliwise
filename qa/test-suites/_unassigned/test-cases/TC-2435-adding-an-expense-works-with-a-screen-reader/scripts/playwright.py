import asyncio
import json
import os
import sys
import traceback

from playwright.async_api import async_playwright, Playwright, expect


TEST_CASE_ID = "TC-2435"
BASE_URL = (os.environ.get("TEST_BASE_URL") or "").rstrip("/")
LOGIN_PATH = "/login"
EXPENSE_DESCRIPTION = "Screen reader dinner"
EXPENSE_AMOUNT = "1200.00"
SHARE_AMOUNT = "600.00"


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
        missing = [
            name
            for name, value in (
                ("TEST_BASE_URL", BASE_URL),
                ("TEST_USERNAME", os.environ.get("TEST_USERNAME", "")),
                ("TEST_PASSWORD", os.environ.get("TEST_PASSWORD", "")),
                ("GROUP_ID", os.environ.get("GROUP_ID", "")),
                ("GROUP_NAME", os.environ.get("GROUP_NAME", "")),
                ("TEST_ALICE_NAME", os.environ.get("TEST_ALICE_NAME", "")),
                ("TEST_BOB_NAME", os.environ.get("TEST_BOB_NAME", "")),
            )
            if not value
        ]
        if missing:
            raise AssertionError(
                f"Test data not in place: {', '.join(missing)} has no value — ADIS fills it before the run"
            )

        log(result, f"{step}: all required values are present")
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

        username = os.environ.get("TEST_USERNAME", "")
        password = os.environ.get("TEST_PASSWORD", "")
        group_id = os.environ.get("GROUP_ID", "")
        group_name = os.environ.get("GROUP_NAME", "")
        alice_name = os.environ.get("TEST_ALICE_NAME", "")
        bob_name = os.environ.get("TEST_BOB_NAME", "")
        group_url = f"{BASE_URL}/groups/{group_id}"
        add_expense_url = f"{group_url}/expenses/new"

        step = "Step 1: Open a group with the keyboard only"
        log(result, f"{step}: sign in, open the dashboard, and activate the Goa Trip group card")
        await page.goto(BASE_URL)
        await page.wait_for_load_state("networkidle")
        await expect(page.get_by_role("heading", name="Sign in")).to_be_visible()
        await expect(page.get_by_label("Email")).to_be_visible()
        await page.get_by_label("Email").fill(username)
        await expect(page.get_by_label("Password")).to_be_visible()
        await page.get_by_label("Password").fill(password)
        await page.get_by_label("Password").press("Enter")
        await expect(page).to_have_url(f"{BASE_URL}/")
        await page.wait_for_load_state("networkidle")
        await expect(page.get_by_role("heading", name=f"Welcome, {alice_name}")).to_be_visible()
        group_card = page.get_by_test_id("group-card").filter(has_text=group_name).first
        await expect(group_card).to_be_visible()
        await group_card.press("Enter")
        await expect(page).to_have_url(group_url)
        await page.wait_for_load_state("networkidle")
        await expect(page.get_by_role("heading", name=group_name)).to_be_visible()
        await expect(page.get_by_test_id("member")).to_have_count(2)
        await expect(page.get_by_test_id("member-list")).to_contain_text(bob_name)
        await expect(page.get_by_text("No expenses yet.", exact=True)).to_be_visible()
        log(result, f"PASS: {step}")

        step = "Step 2: Open Add expense"
        log(result, f"{step}: activate the Add expense link")
        add_expense_link = page.get_by_role("link", name="Add expense")
        await expect(add_expense_link).to_be_visible()
        await add_expense_link.press("Enter")
        await expect(page).to_have_url(add_expense_url)
        await page.wait_for_load_state("networkidle")
        await expect(page.get_by_role("heading", name=f"Add an expense to {group_name}")).to_be_visible()
        log(result, f"PASS: {step}")

        step = "Step 3: Move through every field and button with Tab"
        log(result, f"{step}: tab through the expense form and verify each accessible label")
        description = page.get_by_label("Description")
        amount = page.get_by_label("Amount (₹)")
        paid_by = page.get_by_label("Paid by")
        split_equal = page.get_by_role("radio", name="Split equally")
        split_unequal = page.get_by_role("radio", name="Split unequally")
        alice_share = page.get_by_label(f"Share for {alice_name}")
        bob_share = page.get_by_label(f"Share for {bob_name}")
        save_button = page.get_by_role("button", name="Save")
        cancel_link = page.get_by_role("link", name="Cancel")

        await description.focus()
        await expect(description).to_be_focused()
        await expect(description).to_have_accessible_name("Description")
        await description.fill(EXPENSE_DESCRIPTION)

        await page.keyboard.press("Tab")
        await expect(amount).to_be_focused()
        await expect(amount).to_have_accessible_name("Amount (₹)")
        await amount.fill(EXPENSE_AMOUNT)

        await page.keyboard.press("Tab")
        await expect(paid_by).to_be_focused()
        await expect(paid_by).to_have_accessible_name("Paid by")

        await page.keyboard.press("Tab")
        await expect(split_equal).to_be_focused()
        await expect(split_equal).to_have_accessible_name("Split equally")

        await page.keyboard.press("ArrowDown")
        await expect(split_unequal).to_be_focused()
        await expect(split_unequal).to_have_accessible_name("Split unequally")
        await expect(split_unequal).to_be_checked()

        await page.keyboard.press("Tab")
        await expect(alice_share).to_be_focused()
        await expect(alice_share).to_have_accessible_name(f"Share for {alice_name}")
        await alice_share.fill(SHARE_AMOUNT)

        await page.keyboard.press("Tab")
        await expect(bob_share).to_be_focused()
        await expect(bob_share).to_have_accessible_name(f"Share for {bob_name}")
        await bob_share.fill(SHARE_AMOUNT)

        await page.keyboard.press("Tab")
        await expect(save_button).to_be_focused()
        await expect(save_button).to_have_accessible_name("Save")

        await page.keyboard.press("Tab")
        await expect(cancel_link).to_be_focused()
        await expect(cancel_link).to_have_accessible_name("Cancel")

        await page.keyboard.press("Shift+Tab")
        await expect(save_button).to_be_focused()
        log(result, f"PASS: {step}")

        step = "Step 4: Listen to what is announced"
        log(result, f"{step}: submit the form and confirm the saved expense flash and row")
        await save_button.press("Enter")
        await expect(page).to_have_url(group_url)
        await page.wait_for_load_state("networkidle")
        await expect(page.get_by_role("heading", name=group_name)).to_be_visible()
        await expect(page.get_by_role("status")).to_have_text(
            'Expense "Screen reader dinner" of ₹1,200.00 added'
        )
        await expect(page.get_by_test_id("expense-row")).to_have_count(1)
        await expect(page.get_by_test_id("expense-row")).to_contain_text(EXPENSE_DESCRIPTION)
        await expect(page.get_by_test_id("expense-row")).to_contain_text("₹1,200.00")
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
