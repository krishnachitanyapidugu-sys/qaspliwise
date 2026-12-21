import asyncio
import json
import os
import sys
import traceback

from playwright.async_api import Playwright, async_playwright, expect


TEST_CASE_ID = "TC-2435"
BASE_URL = (os.environ.get("TEST_BASE_URL") or "").rstrip("/")
LOGIN_PATH = "/login"
DASHBOARD_PATH = "/"
GROUPS_PATH = "/groups"
RUPEE = "\u20b9"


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
        username = os.environ.get("TEST_USERNAME", "")
        password = os.environ.get("TEST_PASSWORD", "")
        group_name = os.environ.get("TEST_GROUP_NAME", "")
        missing = [key for key, value in (
            ("TEST_BASE_URL", BASE_URL),
            ("TEST_USERNAME", username),
            ("TEST_PASSWORD", password),
            ("TEST_GROUP_NAME", group_name),
        ) if not value]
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
        await page.goto(f"{BASE_URL}{LOGIN_PATH}")
        await page.wait_for_load_state("networkidle")
        await expect(page.get_by_role("heading", name="Sign in", exact=True)).to_be_visible()
        await page.get_by_label("Email").fill(username)
        await page.get_by_label("Password").fill(password)
        await page.get_by_role("button", name="Sign in", exact=True).click()
        await page.wait_for_url(f"{BASE_URL}{DASHBOARD_PATH}")
        await page.wait_for_load_state("networkidle")
        await expect(page.get_by_test_id("current-user")).to_be_visible()
        current_user_name = (await page.get_by_test_id("current-user").inner_text()).strip()
        log(result, f"PASS: {step}")

        step = "Step 1: Open a group with the keyboard only"
        log(result, f"{step}: tab to the seeded group card named {group_name!r}")
        await expect(page.get_by_test_id("group-card")).to_contain_text(group_name)
        for _ in range(6):
            await page.keyboard.press("Tab")
        await expect(page.get_by_test_id("group-card")).to_be_focused()
        await page.keyboard.press("Enter")
        await page.wait_for_url("**/groups/*")
        await page.wait_for_load_state("networkidle")
        group_url = page.url
        await expect(page.get_by_role("heading", name=group_name, exact=True)).to_be_visible()
        log(result, f"PASS: {step}")

        step = "Step 2: Open Add expense"
        log(result, f"{step}: tab to the Add expense link and open the form")
        for _ in range(5):
            await page.keyboard.press("Tab")
        await expect(page.get_by_role("link", name="Add expense", exact=True)).to_be_focused()
        await page.keyboard.press("Enter")
        await page.wait_for_url(f"{group_url}/expenses/new")
        await page.wait_for_load_state("networkidle")
        await expect(
            page.get_by_role("heading", name=f"Add an expense to {group_name}", exact=True)
        ).to_be_visible()
        log(result, f"PASS: {step}")

        step = "Step 3: Move through every field and button with Tab"
        log(result, f"{step}: tab through the form and check each control's accessible name")
        description = "Screen reader lunch"
        amount = "12.34"
        description_field = page.get_by_label("Description")
        amount_field = page.get_by_label(f"Amount ({RUPEE})")
        paid_by_field = page.get_by_label("Paid by")
        split_equal = page.get_by_role("radio", name="Split equally", exact=True)
        split_unequal = page.get_by_role("radio", name="Split unequally", exact=True)
        share_field = page.get_by_label(f"Share for {current_user_name}")
        save_button = page.get_by_role("button", name="Save", exact=True)
        cancel_link = page.get_by_role("link", name="Cancel", exact=True)

        await page.keyboard.press("Tab")
        await expect(page.get_by_role("link", name="Splitwise", exact=True)).to_be_focused()
        await page.keyboard.press("Tab")
        await expect(page.get_by_role("link", name="Dashboard", exact=True)).to_be_focused()
        await page.keyboard.press("Tab")
        await expect(page.get_by_role("link", name="Activity", exact=True)).to_be_focused()
        await page.keyboard.press("Tab")
        await expect(page.get_by_role("button", name="Sign out", exact=True)).to_be_focused()
        await page.keyboard.press("Tab")
        await expect(description_field).to_be_focused()
        await expect(description_field).to_have_accessible_name("Description")
        await page.keyboard.type(description)
        await expect(description_field).to_have_value(description)
        await page.keyboard.press("Tab")
        await expect(amount_field).to_be_focused()
        await expect(amount_field).to_have_accessible_name(f"Amount ({RUPEE})")
        await page.keyboard.type(amount)
        await expect(amount_field).to_have_value(amount)
        await page.keyboard.press("Tab")
        await expect(paid_by_field).to_be_focused()
        await expect(paid_by_field).to_have_accessible_name("Paid by")
        await page.keyboard.press("Tab")
        await expect(split_equal).to_be_focused()
        await expect(split_equal).to_have_accessible_name("Split equally")
        await page.keyboard.press("Tab")
        await expect(split_unequal).to_be_focused()
        await expect(split_unequal).to_have_accessible_name("Split unequally")
        await page.keyboard.press("Tab")
        await expect(share_field).to_be_focused()
        await expect(share_field).to_have_accessible_name(f"Share for {current_user_name}")
        await page.keyboard.press("Tab")
        await expect(save_button).to_be_focused()
        await expect(save_button).to_have_accessible_name("Save")
        await page.keyboard.press("Tab")
        await expect(cancel_link).to_be_focused()
        await expect(cancel_link).to_have_accessible_name("Cancel")
        log(result, f"PASS: {step}")

        step = "Step 4: Listen to what is announced"
        log(result, f"{step}: verify the controls that screen readers announce and save the expense")
        await page.keyboard.press("Shift+Tab")
        await expect(save_button).to_be_focused()
        await page.keyboard.press("Enter")
        await page.wait_for_load_state("networkidle")
        await expect(page).to_have_url(group_url)
        await expect(page.locator("[role='status']")).to_have_text(
            f'Expense "{description}" of {RUPEE}12.34 added'
        )
        await expect(page.get_by_test_id("expense-row")).to_contain_text(description)
        await expect(page.get_by_test_id("expense-row")).to_contain_text(f"{RUPEE}12.34")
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
