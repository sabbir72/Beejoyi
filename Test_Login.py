
import re
from playwright.sync_api import sync_playwright

from conftest import browser, page


def test_BeeJoyi_side(page) :
        page.goto("https://beejoyi.com/")
        page.get_by_role("link", name="Sign In").click()
        # login process
        USER= page.get_by_role("textbox", name="* Email")
        USER.click()
        USER.fill("sabbircse72@gmail.com")

        PASSWORD = page.get_by_role("textbox", name="* Password")
        PASSWORD.click()
        PASSWORD.fill("Test@809672")

        LOGIN_BUTTON = page.get_by_role("button", name="Sign In")
        LOGIN_BUTTON.click()    
        print("Login Successful")


        # navigation Manu 
        ProfileClick=page.get_by_role("img", name="SABBIR")
        ProfileClick.click()
        print("Profile Clicked Successfully")

        AdminButton=page.get_by_role("link", name="Admin panel icon Admin")
        AdminButton.click()
        print("Admin Panel Clicked Successfully")

        ContestsOption=page.get_by_text('Contests', exact=True)
        ContestsOption.click()
        print("Contests Clicked Successfully")

        Contest=page.get_by_role("link", name="Contest Create")
        Contest.click()
        print("Contest Create Clicked Successfully")

        # Filling the Contest Create Form
        Title=page.get_by_role("textbox", name="* Title")
        Title.click()
        Title.fill("Art Creativity Contest 2025")

        Category=page.get_by_role("combobox", name="* Category")
        Category.click()
        page.get_by_text("ART").wait_for()
        page.get_by_text("ART").click()


        Enrollment_Type= page.get_by_role("combobox", name="* Enrollment Type")
        Enrollment_Type.click()
        page.get_by_text("Free", exact=True).wait_for()
        page.get_by_text("Free", exact=True).click()

        # Contest_Deadline===============================
        Contest_Deadline = page.get_by_role('textbox', name='Contest Deadline')
        Contest_Deadline.click()

        StartDate= page.get_by_text('24', exact=True).nth(1)
        StartDate.click()

        EndDateClick=page.get_by_role('textbox', name='End date').nth(0)
        EndDateClick.click()

        EndDate= page.locator("//td[@title='2025-12-25']//div")
        EndDate.click()

        # Enrollment_Deadline===============================
        # Enrollment_Deadline = page.locator('#enrollmentDateRange')
        # Enrollment_Deadline.click()

        # ED_SDate= page.locator("/html[1]/body[1]/div[5]/div[1]/div[1]/div[2]/div[1]/div[1]/div[1]/div[1]/div[1]/div[2]/table[1]/tbody[1]/tr[5]/td[2]/div[1]")
        # ED_SDate.click()

        # ED_EndDateClick= page.get_by_role("textbox", name="End date").nth(1)
        # ED_EndDateClick.click()

        # ED_EndDate= page.locator("//td[@title='2025-12-10']//div")
        # ED_EndDate.click()
        

        TotalRound= page.get_by_role("spinbutton", name="* Total Rounds")
        TotalRound.click()
        TotalRound.fill("1")

        Rewards=page.get_by_role("textbox", name="* Total Rewards")
        Rewards.click()
        Rewards.fill("Books")

        ShortDescription= page.get_by_role("textbox", name="* Short Description")
        ShortDescription.click()
        ShortDescription.fill("hello")

       
        Description=page.locator(".ql-editor")
        Description.click()
        Description.fill("Hello for learn")

        Eligibility=page.get_by_role("textbox", name="* Eligibility")
        Eligibility.click()
        Eligibility.fill("Open for Everyonehgdkjlsldkshdlsdks")

         # Enrollment_Deadline===============================
        Enrollment_Deadline = page.locator('#enrollmentDateRange')
        Enrollment_Deadline.scroll_into_view_if_needed()
        Enrollment_Deadline.click()

        ED_SDate= page.locator("/html[1]/body[1]/div[5]/div[1]/div[1]/div[2]/div[1]/div[1]/div[1]/div[1]/div[1]/div[2]/table[1]/tbody[1]/tr[5]/td[2]/div[1]")
        ED_SDate.click()

        ED_EndDateClick= page.get_by_role("textbox", name="End date").nth(1)
        ED_EndDateClick.click()

        ED_EndDate= page.locator("//td[@title='2025-12-10']//div")
        ED_EndDate.click()

        # page.get_by_text("21", exact=True).nth(3).click()
        # page.get_by_role("textbox", name="End date").nth(1).click()
        # page.get_by_text("21", exact=True).nth(3).click()
        # page.get_by_role("textbox", name="* Total Rewards").click()
        # page.get_by_role("textbox", name="* Total Rewards").fill("Books")
        # page.get_by_role("textbox", name="* Short Description").click()
        # page.get_by_role("textbox", name="* Short Description").fill("hello test")
        # page.get_by_role("paragraph").filter(has_text=re.compile(r"^$")).click()
        # page.locator(".ql-editor").fill("hello for lean")
        # page.get_by_role("textbox", name="* Eligibility").click()
        # page.get_by_role("textbox", name="* Eligibility").fill("Open for Everyone hello")
        # page.locator("div").filter(has_text=re.compile(r"^Upload Contest Image$")).nth(5).click()
        # page.get_by_text("Create New Contest - Admin Panel | BeeJoyiOpen navigation").set_input_files("pexels-pok-rie-33563-295813.jpg")
        # page.get_by_role("switch", name="Is featured :").click()
        # page.get_by_role("switch", name="Is extended enrollment :").click()
        # page.get_by_role("button", name="Create Contest").click()
        # page.goto("https://beejoyi.com/admin/competitions")
        page.screenshot(path="final_screenshot.png")
        print("f Screenshot Taken: final_screenshot.png")


        input("Press ENTER to close the browser...")
        print("Browser Closed Successfully!")