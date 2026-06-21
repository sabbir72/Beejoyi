import os
import pytest
from playwright.sync_api import expect, Page

# ------------------ Test ------------------

def test_BeeJoyi_login(page: Page):
    """
    Test safe login to Beejoyi, click profile.
    Captures screenshot on failure automatically.
    """
#test
    try:
        # Navigate to home page
        page.goto("https://beejoyi.com/")
        page.get_by_role("link", name="Sign In").click()

        # Fill login form
        page.get_by_role("textbox", name="* Email").fill("sabbircse72@gmail.com")
        page.get_by_role("textbox", name="* Password").fill("Test@809672")
        page.get_by_role("button", name="Sign In").click()

        # Wait for profile image to appear
        profile = page.get_by_role("img", name="SABBIR")
        expect(profile).to_be_visible(timeout=5000)
        profile.click()

        print("Login and profile click successful ✅")

    except Exception as e:
        # Create screenshots folder if not exists
        screenshot_dir = os.path.join(os.getcwd(), "screenshots")
        os.makedirs(screenshot_dir, exist_ok=True)

        # Screenshot file name based on test function
        file_path = os.path.join(screenshot_dir, f"{pytest.current_test_name}.png")

        # Capture screenshot
        try:
            page.screenshot(path=file_path)
            print(f"[Screenshot captured] {file_path}")
        except Exception as ss_e:
            print(f"[Screenshot failed] {ss_e}")

        # Re-raise original exception to mark test failed
        raise e
