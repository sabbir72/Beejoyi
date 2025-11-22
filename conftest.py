import pytest
import os
from playwright.sync_api import sync_playwright

# ================= Browser Fixture =================

@pytest.fixture(scope="session")
def browser():
    """Launch browser once per session"""
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        yield browser
        browser.close()

# ================= Page Fixture =================

@pytest.fixture()
def page(browser, request):
    """Create new page for each test"""
    context = browser.new_context()
    page = context.new_page()
    yield page

    # ============ Teardown with safe exception handling ============
    try:
        if hasattr(request.node, "rep_call") and request.node.rep_call.failed:
            # screenshot folder
            screenshot_dir = os.path.join(os.getcwd(), "screenshots")
            os.makedirs(screenshot_dir, exist_ok=True)
            file_path = os.path.join(screenshot_dir, f"{request.node.name}.png")
            try:
                page.screenshot(path=file_path)
                print(f"[Screenshot captured] {file_path}")
            except Exception as e:
                print(f"[Screenshot failed] {e}")
    except Exception as e:
        print(f"[Error accessing test result] {e}")

    # Close context safely
    try:
        context.close()
    except Exception as e:
        print(f"[Context close failed] {e}")


# ================= Hook for capturing test result =================

@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()
    setattr(item, "rep_" + rep.when, rep)
