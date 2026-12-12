
from pages.base_page import BasePage


class JavaScriptPage(BasePage):

    def open_alerts_page(self):
        self.open_url("https://the-internet.herokuapp.com/javascript_alerts")

    def click_js_alert(self):
        message = []

        def handle_dialog(dialog):
            message.append(dialog.message)
            dialog.accept()

        self.page.once("dialog", handle_dialog)
        self.page.get_by_role("button", name="Click for JS Alert").click()

        return message[0]

    def click_js_confirm(self):
        message = []

        def handle_dialog(dialog):
            message.append(dialog.message)
            dialog.dismiss()

        self.page.once("dialog", handle_dialog)
        self.page.get_by_role("button", name="Click for JS Confirm").click()

        return message[0]

    def click_js_prompt(self, text):
        message = []

        def handle_dialog(dialog):
            message.append(dialog.message)
            dialog.accept(prompt_text=text)

        self.page.once("dialog", handle_dialog)
        self.page.get_by_role("button", name="Click for JS Prompt").click()

        return message[0]

    def get_result(self):
        return self.page.locator("#result").inner_text()
