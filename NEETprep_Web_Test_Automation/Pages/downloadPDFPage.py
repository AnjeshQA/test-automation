from Pages.BasePage import BasePage


class downloadPDFPage(BasePage):
    def __init__(self, page):
        # Pass the Playwright page up to BasePage (stored as self.page)
        super().__init__(page)

    def open_custom_practice(self):
        # Click the CPF button
        self.click("generateRevisionDPP_XPATH")
        # locate the unfinishTest_close_XPATH close button and click on it
        self.click("customChapterTest_XPATH")

    def create_test(self):
        self.click("selectDppTopic_XPATH")
        self.click("createFullTestButton_XPATH")

    def click_download_pdf(self):
        #locate the pdf download button and click on it then a new tab will open and generate  and load the pdf file
        self.click("printPDF_button_XPATH")

    def confirm_pdf_download(self):
        #is_pdf_downloaded = self.is_element_displayed("pdfDownload_success_Test_Code_XPATH")
        #assert is_pdf_downloaded, "PDF download failed"
        # Stay on the
        return self.is_element_displayed("verifyDppPdf_XPATH")