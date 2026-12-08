import pytest
from pytest_bdd import scenarios, given, when, then

from Utilities import configReader
from Utilities import dataProvider
from Pages.loginPage import LoginPage
from Pages.downloadPDFPage import downloadPDFPage

scenarios('../features/downloadPDF.feature')

@pytest.fixture
def pdf_page(page):
    # One page object shared by all steps in this scenario.
    # Any step that has "pdf_page" as a parameter receives this same object.
    return downloadPDFPage(page)

@given('the user is logged in to the NEETprep platform')
def user_logged_in(page):
    # Open the site(conftest does not not navigate)
    url = configReader.readConfig("common info", "url")
    page.goto(url, wait_until="domcontentloaded")
    assert "neetprep.com" in page.url

    # Fetch login data from Excel/testdata.xlsx, sheet "UserDetail"
    data = dataProvider.get_data("UserDetail")
    if not data:
        pytest.fail("Excel sheet 'UserDetail' is empty or could not be read!")
    mobile, otp = data[0][0], data[0][1]

    # Login through the Page Object, then confirm the dashboard is visible
    home = LoginPage(page).login_with_otp(mobile, otp)
    assert home.is_dashboard_visible(), "User was not redirected to Dashboard!"

@when('I navigate to the Generate Revision page')
def navigate_to_revision_dpp_test(pdf_page):
    # Use the Page Object to navigate to the Custom Practice page
    #pdf_page = downloadPDFPage(page)
    pdf_page.open_custom_practice()

@when('I create a Revision dpp test')
def create_custom_practice_test(pdf_page):
    # Use the Page Object to create a Custom Practice test
    #pdf_page = downloadPDFPage(page)
    pdf_page.create_test()

@when('I select the Download PDF option')
def select_download_pdf(pdf_page):
    # Print PDF opens the booklet in the same tab
    pdf_page.click_download_pdf()


@then('the PDF file should be downloaded successfully')
def verify_pdf_download(pdf_page):
    assert pdf_page.confirm_pdf_download(), "PDF download failed"
