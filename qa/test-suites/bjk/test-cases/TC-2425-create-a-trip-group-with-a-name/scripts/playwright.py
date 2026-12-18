import asyncio
import json
import os
import re
import sys
import traceback
from playwright.async_api import async_playwright, Playwright, expect


TEST_CASE_ID = "TC-2425"
BASE_URL = os.environ.get("TEST_BASE_URL", "http://localhost:5173")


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

        root_url = BASE_URL.rstrip("/")
        username = os.environ.get("TEST_USERNAME", "alice@splitwise.test")
        password = os.environ.get("TEST_PASSWORD", "")

        step = "Precondition: Sign in as the seeded user"
        log(result, f"{step}: opening {root_url}/login and signing in as {username}")
        await page.goto(f"{root_url}/login")
        await expect(page.get_by_role("heading", name="Sign in", level=1)).to_be_visible()
        await page.get_by_label("Email").fill(username)
        await page.get_by_label("Password").fill(password)
        await page.get_by_role("button", name="Sign in").click()
        await expect(page.get_by_role("heading", name="Welcome, Alice Sharma", level=1)).to_be_visible()
        await expect(page.get_by_role("link", name="New group")).to_be_visible()
        log(result, f"PASS: {step}")

        step = "Step 1: Click New group"
        log(result, f"{step}: opening the new group form")
        await page.get_by_role("link", name="New group").click()
        await expect(page.get_by_role("heading", name="New group", level=1)).to_be_visible()
        log(result, f"PASS: {step}")

        step = 'Step 2: Enter "Goa Trip" in Name'
        log(result, f"{step}: filling the Name field with Goa Trip")
        await page.get_by_label("Name").fill("Goa Trip")
        await expect(page.get_by_label("Name")).to_have_value("Goa Trip")
        log(result, f"PASS: {step}")

        step = "Step 3: Choose Trip as the type"
        log(result, f"{step}: selecting Trip")
        await page.get_by_label("Type").select_option(label="Trip")
        await expect(page.get_by_label("Type")).to_have_value("TRIP")
        log(result, f"PASS: {step}")

        step = "Step 4: Click Save"
        log(result, f"{step}: submitting the form")
        await page.get_by_role("button", name="Save").click()
        await expect(page).to_have_url(re.compile(rf"{re.escape(root_url)}/groups/\d+$"))
        await expect(page.get_by_role("heading", name="Goa Trip", level=1)).to_be_visible()
        await expect(
            page.get_by_test_id("member").filter(has_text="Alice Sharma (alice@splitwise.test)")
        ).to_have_text(re.compile(r"Alice Sharma \(alice@splitwise\.test\).*Admin"))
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
