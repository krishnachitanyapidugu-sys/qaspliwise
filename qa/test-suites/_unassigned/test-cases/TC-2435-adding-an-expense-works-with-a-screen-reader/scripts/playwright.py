import asyncio
import json
import os
import re
import sys
import traceback

from playwright.async_api import Playwright, async_playwright, expect


TEST_CASE_ID = "TC-2435"
BASE_URL = (os.environ.get("TEST_BASE_URL") or "").rstrip("/")
TEST_USERNAME = os.environ.get("TEST_USERNAME", "")
TEST_PASSWORD = os.environ.get("TEST_PASSWORD", "")


def log(result: dict, message: str) -> None:
    result["logs"].append(message)
    print(message, flush=True)


def parse_member_name(text: str) -> str:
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
        log(result, f"{step}: checking the required environment values")
        missing = [
            key
            for key, value in (
                ("TEST_BASE_URL", BASE_URL),
                ("TEST_USERNAME", TEST_USERNAME),
                ("TEST_PASSWORD", TEST_PASSWORD),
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

        step = "Step 1: Open the app and sign in"
        log(result, f"{step}: opening the login page and submitting the configured credentials")
        await page.goto(f"{BASE_URL}/login")
        await page.wait_for_load_state("networkidle")
        await expect(page.get_by_role("heading", name="Sign in")).to_be_visible()
        await page.get_by_label("Email").fill(TEST_USERNAME)
        await page.get_by_label("Password").fill(TEST_PASSWORD)
        await page.get_by_label("Password").press("Enter")
        await page.wait_for_url(re.compile(rf"^{re.escape(BASE_URL)}/?$"))
        await page.wait_for_load_state("networkidle")
        await expect(page.get_by_test_id("group-card").first).to_be_visible()
        log(result, f"PASS: {step}")

        step = "Step 2: Open a group with the keyboard only"
        log(result, f"{step}: opening the seeded dashboard group without using the mouse")
        group_card = page.get_by_test_id("group-card").first
        group_name = (await group_card.locator("strong").inner_text()).strip()
        await group_card.press("Enter")
        await page.wait_for_url(re.compile(rf"^{re.escape(BASE_URL)}/groups/\d+/?$"))
        await page.wait_for_load_state("networkidle")
        group_url = page.url
        group_match = re.search(r"/groups/(\d+)/?$", group_url)
        if not group_match:
            raise AssertionError(f"Could not resolve the group id from {group_url}")
        group_id = group_match.group(1)
        await expect(page.get_by_role("heading", name=group_name)).to_be_visible()
        member_items = page.get_by_test_id("member")
        await expect(member_items).to_have_count(2)
        member_texts = await member_items.all_inner_texts()
        actor_name = parse_member_name(member_texts[0])
        friend_name = parse_member_name(member_texts[1])
        log(result, f"PASS: {step}")

        step = "Step 3: Open Add expense"
        log(result, f"{step}: activating the Add expense link from the group page")
        await page.get_by_role("link", name="Add expense").press("Enter")
        await page.wait_for_url(re.compile(rf"^{re.escape(BASE_URL)}/groups/{group_id}/expenses/new/?$"))
        await page.wait_for_load_state("networkidle")
        await expect(page.get_by_role("heading", name=f"Add an expense to {group_name}")).to_be_visible()
        log(result, f"PASS: {step}")

        step = "Step 4: Move through every field and button with Tab"
        log(
            result,
            f"{step}: tabbing through Description, Amount (₹), Paid by, Split equally, both Share fields, Save, and Cancel",
        )
        description = page.get_by_label("Description")
        amount = page.get_by_label("Amount (₹)")
        paid_by = page.get_by_label("Paid by")
        split_equal = page.get_by_role("radio", name="Split equally")
        split_unequal = page.get_by_role("radio", name="Split unequally")
        share_actor = page.get_by_label(f"Share for {actor_name}")
        share_friend = page.get_by_label(f"Share for {friend_name}")
        save_button = page.get_by_role("button", name="Save")
        cancel_link = page.get_by_role("link", name="Cancel")

        await description.wait_for(state="visible")
        while True:
            if await description.is_focused():
                break
            await page.keyboard.press("Tab")

        await expect(description).to_have_accessible_name("Description")
        await description.type("Lunch")

        await page.keyboard.press("Tab")
        await expect(amount).to_be_focused()
        await expect(amount).to_have_accessible_name("Amount (₹)")
        await amount.type("120.00")

        await page.keyboard.press("Tab")
        await expect(paid_by).to_be_focused()
        await expect(paid_by).to_have_accessible_name("Paid by")

        await page.keyboard.press("Tab")
        await expect(split_equal).to_be_focused()
        await expect(split_equal).to_have_accessible_name("Split equally")
        await expect(split_unequal).to_have_accessible_name("Split unequally")

        await page.keyboard.press("Tab")
        await expect(share_actor).to_be_focused()
        await expect(share_actor).to_have_accessible_name(f"Share for {actor_name}")

        await page.keyboard.press("Tab")
        await expect(share_friend).to_be_focused()
        await expect(share_friend).to_have_accessible_name(f"Share for {friend_name}")

        await page.keyboard.press("Tab")
        await expect(save_button).to_be_focused()
        await expect(save_button).to_have_accessible_name("Save")

        await page.keyboard.press("Tab")
        await expect(cancel_link).to_be_focused()
        await expect(cancel_link).to_have_accessible_name("Cancel")
        log(result, f"PASS: {step}")

        step = "Step 5: Save the expense without a mouse"
        log(result, f"{step}: tabbing back to Save and submitting the form with Enter")
        await page.keyboard.press("Shift+Tab")
        await expect(save_button).to_be_focused()
        await save_button.press("Enter")
        await page.wait_for_url(re.compile(rf"^{re.escape(BASE_URL)}/groups/{group_id}/?$"))
        await page.wait_for_load_state("networkidle")
        await expect(page.locator("[role='status']")).to_have_text('Expense "Lunch" of ₹120.00 added')
        await expect(page.get_by_test_id("expense-row")).to_have_count(1)
        await expect(page.get_by_test_id("expense-row").first).to_contain_text("Lunch")
        await expect(page.get_by_test_id("expense-row").first).to_contain_text(actor_name)
        await expect(page.get_by_test_id("expense-row").first).to_contain_text("₹120.00")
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
