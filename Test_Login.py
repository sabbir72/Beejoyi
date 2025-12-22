
from os import name
import re
from playwright.sync_api import sync_playwright

from conftest import browser, page


def test_BeeJoyi_side(page) :
        page.goto("https://beejoyi.vercel.app/")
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
        page.get_by_role('img', name='SABBIR').click()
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
        Enrollment_Deadline = page.locator('#enrollmentDateRange')
        Enrollment_Deadline.click()

        ED_SDate= page.get_by_role("textbox", name="Enrollment Deadline")
        ED_SDate.fill("2025-12-27")

        ED_EndDateClick= page.get_by_role("textbox", name="End date").nth(1)
        ED_EndDateClick.click()

        ED_EndDate= page.get_by_role('textbox', name='End date').nth(1)
        ED_EndDate.fill("2025-12-27")
        
        # rounds======================================= 
        TotalRound= page.get_by_role("spinbutton", name="* Total Rounds")
        TotalRound.click()
        TotalRound.fill("1")

        # Rewards=======================================

        Rewards=page.get_by_role("textbox", name="* Total Rewards")
        Rewards.click()
        Rewards.fill("Books")

        # Description Section Filling =======================

        ShortDescription= page.get_by_role("textbox", name="* Short Description")
        ShortDescription.click()
        ShortDescription.fill("hello")

        # Description Section Filling =======================
        Description=page.locator(".ql-editor")
        Description.click()
        Description.fill("Hello for learn")

        # Eligibility Section Filling =======================

        Eligibility=page.get_by_role("textbox", name="* Eligibility")
        Eligibility.click()
        Eligibility.scroll_into_view_if_needed()
        Eligibility.fill("Open for Everyonehgdkjlsldkshdlsdks")

        # Upload Thumbnail Image =======================
        Thumbnail = page.locator(
        'div.flex.flex-col.items-center.justify-center.gap-2'
        )

        Thumbnail.scroll_into_view_if_needed()

        with page.expect_file_chooser() as fc:
            Thumbnail.click()

        file_chooser = fc.value
        file_chooser.set_files(r"F:\playwriteProject\Beejoyi\Image\test.png")

        # Submit the Form
        print("Browser Closed Successfully!")


        Featured=page.locator('#isFeatured > span.ant-switch-inner')
        Featured.click()

        Extend=page.locator('#isExtendedEnrollment > span.ant-switch-inner')
        Extend.click()


        SubmitButton=page.get_by_role("button", name="Create Contest")
        SubmitButton.click()