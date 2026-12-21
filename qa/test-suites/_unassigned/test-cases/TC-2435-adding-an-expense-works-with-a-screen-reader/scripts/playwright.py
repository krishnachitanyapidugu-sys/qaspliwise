import asyncio
import json
import os
import re
import sys
import traceback

from playwright.async_api import Playwright, async_playwright, expect


TEST_CASE_ID = "TC-2435"
BASE_URL = (os.environ.get("TEST_BASE_URL") or "").rstrip("/")


def log(result: dict, message: str) -> None:
    result["logs"].append(message)
    print(message, flush=True)


def member_name(text: str) -> str:
    return text.split(" (", 1)[0].strip()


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
        username = os.environ.get("TEST_USERNAME", "")
        password = os.environ.get("TEST_PASSWORD", "")
        missing = [
            key
            for key, value in (
                ("TEST_BASE_URL", BASE_URL),
                ("TEST_USERNAME", username),
                ("TEST_PASSWORD", password),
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

        step = "Step 0: Sign in as the test user"
        log(result, f"{step}: open the sign-in page and submit the test credentials")
        await page.goto(f"{BASE_URL}/login")
        await page.wait_for_load_state("networkidle")
        await expect(page.get_by_role("heading", name="Sign in", exact=True)).to_be_visible()
        await page.get_by_label("Email").fill(username)
        await page.get_by_label("Password").fill(password)
        await page.get_by_role("button", name="Sign in", exact=True).click()
        await page.wait_for_url(f"{BASE_URL}/")
        await page.wait_for_load_state("networkidle")
        await expect(page.get_by_test_id("current-user")).to_be_visible()
        log(result, f"PASS: {step}")

        step = "Step 1: Open a group with the keyboard only"
        log(result, f"{step}: tab to the first group card and open it")
        first_group_card = page.get_by_test_id("group-card").first
        await expect(first_group_card).to_be_visible()
        for _ in range(5):
            await page.keyboard.press("Tab")
        await expect(first_group_card).to_be_focused()
        await page.keyboard.press("Enter")
        await page.wait_for_url(re.compile(r".*/groups/\d+$"))
        await page.wait_for_load_state("networkidle")
        await expect(page.get_by_test_id("member").first).to_be_visible()
        log(result, f"PASS: {step}")

        current_user = (await page.get_by_test_id("current-user").text_content() or "").strip()
        if not current_user:
            raise AssertionError("Could not read the signed-in user name")
        member_names = [
            member_name(text)
            for text in await page.get_by_test_id("member").all_text_contents()
        ]
        other_member = next((name for name in member_names if name != current_user), "")
        if not other_member:
            raise AssertionError("Could not identify the second group member from the member list")

        step = "Step 2: Open Add expense"
        log(result, f"{step}: tab to the Add expense link and open the form")
        add_expense_link = page.get_by_role("link", name="Add expense", exact=True)
        await expect(add_expense_link).to_be_visible()
        for _ in range(5):
            await page.keyboard.press("Tab")
        await expect(add_expense_link).to_be_focused()
        await expect(add_expense_link).to_have_accessible_name("Add expense")
        await page.keyboard.press("Enter")
        await page.wait_for_url(re.compile(r".*/groups/\d+/expenses/new$"))
        await page.wait_for_load_state("networkidle")
        description = page.get_by_label("Description")
        await expect(description).to_be_visible()
        log(result, f"PASS: {step}")

        step = "Step 3: Move through every field and button with Tab"
        log(result, f"{step}: tab through the form and confirm each control's accessible name")
        amount = page.get_by_label("Amount (₹)")
        paid_by = page.get_by_label("Paid by")
        split_equal = page.get_by_role("radio", name="Split equally", exact=True)
        split_unequal = page.get_by_role("radio", name="Split unequally", exact=True)
        save_button = page.get_by_role("button", name="Save", exact=True)
        cancel_link = page.get_by_role("link", name="Cancel", exact=True)

        for _ in range(5):
            await page.keyboard.press("Tab")
        await expect(description).to_be_focused()
        await expect(description).to_have_accessible_name("Description")
        await description.fill("Screen reader lunch")

        await page.keyboard.press("Tab")
        await expect(amount).to_be_focused()
        await expect(amount).to_have_accessible_name("Amount (₹)")
        await amount.fill("12.34")

        await page.keyboard.press("Tab")
        await expect(paid_by).to_be_focused()
        await expect(paid_by).to_have_accessible_name("Paid by")

        await page.keyboard.press("Tab")
        await expect(split_equal).to_be_focused()
        await expect(split_equal).to_have_accessible_name("Split equally")

        await page.keyboard.press("Tab")
        await expect(split_unequal).to_be_focused()
        await expect(split_unequal).to_have_accessible_name("Split unequally")

        for member in (current_user, other_member):
            field = page.get_by_label(f"Share for {member}")
            await page.keyboard.press("Tab")
            await expect(field).to_be_focused()
            await expect(field).to_have_accessible_name(f"Share for {member}")

        await page.keyboard.press("Tab")
        await expect(save_button).to_be_focused()
        await expect(save_button).to_have_accessible_name("Save")

        await page.keyboard.press("Tab")
        await expect(cancel_link).to_be_focused()
        await expect(cancel_link).to_have_accessible_name("Cancel")
        log(result, f"PASS: {step}")

        step = "Step 4: Listen to what is announced"
        log(result, f"{step}: return to Save with the keyboard and submit the expense")
        await page.keyboard.press("Shift+Tab")
        await expect(save_button).to_be_focused()
        await page.keyboard.press("Enter")
        await page.wait_for_url(re.compile(r".*/groups/\d+$"))
        await page.wait_for_load_state("networkidle")
        await expect(page.get_by_role("status")).to_have_text('Expense "Screen reader lunch" of ₹12.34 added')
        await expect(page.get_by_role("link", name="Add expense", exact=True)).to_be_visible()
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
    # The runner's verdict is the exit code: a FAIL must exit non-zero or it is recorded as PASSED.
    sys.exit(0 if result["status"] == "PASS" else 1)


asyncio.run(main())
