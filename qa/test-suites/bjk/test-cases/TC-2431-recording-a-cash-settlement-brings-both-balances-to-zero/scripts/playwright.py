import asyncio
import json
import os
import sys
import traceback
from playwright.async_api import async_playwright, Playwright, expect


TEST_CASE_ID = "TC-2431"
BASE_URL = os.environ.get("TEST_BASE_URL") or os.environ.get("qa_site_url") or "http://localhost:5173"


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

        group_name = os.environ.get("TEST_GROUP_NAME", "adis-tc2427-adis-tc2428-adis-tc2428-Goa Trip")
        username = os.environ.get("TEST_USERNAME", "alice@splitwise.test")
        password = os.environ.get("TEST_PASSWORD", "")
        friend_email = os.environ.get("TEST_FRIEND_EMAIL", os.environ.get("TEST_SECOND_USERNAME", "bob@splitwise.test"))

        step = "Step 1: Open the group"
        log(result, f"{step}: signing in as {username} and opening {group_name}")
        await page.goto(f"{BASE_URL}/login")
        await expect(page.get_by_label("Email")).to_be_visible()
        await page.get_by_label("Email").fill(username)
        await page.get_by_label("Password").fill(password)
        await page.get_by_role("button", name="Sign in").click()
        await expect(page.get_by_test_id("current-user")).to_be_visible()
        await expect(page.get_by_test_id("group-card").filter(has_text=group_name)).to_be_visible()
        await page.get_by_test_id("group-card").filter(has_text=group_name).click()
        await expect(page.get_by_role("heading", name=group_name)).to_be_visible()
        friend_row = page.get_by_test_id("member").filter(has_text=friend_email).first
        await expect(friend_row).to_be_visible()
        friend_text = (await friend_row.inner_text()).strip()
        friend_name = friend_text.split(" (", 1)[0].strip()
        user_name = (await page.get_by_test_id("current-user").inner_text()).strip()
        log(result, f"PASS: {step}")

        step = "Step 2: Click Settle up"
        log(result, f"{step}: opening the settle form")
        await page.get_by_role("link", name="Settle up").click()
        await expect(page.get_by_role("heading", name=f"Settle up in {group_name}")).to_be_visible()
        log(result, f"PASS: {step}")

        step = f"Step 3: Choose {friend_email} paid you, Cash, 600.00"
        log(result, f"{step}: selecting {friend_name} as payer, {user_name} as payee, Cash, and 600.00")
        payer_select = page.get_by_label("Who paid")
        payee_select = page.get_by_label("Paid to")
        method_select = page.get_by_label("Method")
        amount_input = page.get_by_label("Amount (₹)")
        payer_value = (await payer_select.select_option(label=friend_name))[0]
        payee_value = (await payee_select.select_option(label=f"{user_name} (you)"))[0]
        await method_select.select_option(label="Cash")
        await amount_input.fill("600.00")
        await expect(payer_select).to_have_value(payer_value)
        await expect(payee_select).to_have_value(payee_value)
        await expect(method_select).to_have_value("Cash")
        await expect(amount_input).to_have_value("600.00")
        log(result, f"PASS: {step}")

        step = "Step 4: Click Save"
        log(result, f"{step}: submitting the settlement")
        await page.get_by_role("button", name="Save").click()
        await expect(page.get_by_role("status")).to_contain_text("Settlement of ₹600.00 recorded")
        log(result, f"PASS: {step}")

        step = "Step 5: Open Balances"
        log(result, f"{step}: verifying both balances are zero")
        await expect(page.get_by_role("heading", name=f"Balances in {group_name}")).to_be_visible()
        balance_rows = page.get_by_test_id("balance-row")
        await expect(balance_rows).to_have_count(2)
        await expect(balance_rows.filter(has_text=user_name)).to_contain_text("settled up (₹0.00)")
        await expect(balance_rows.filter(has_text=friend_name)).to_contain_text("settled up (₹0.00)")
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
