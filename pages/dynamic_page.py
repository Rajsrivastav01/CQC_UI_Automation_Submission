
from pages.base_page import BasePage


class DynamicPage(BasePage):

    def open_dynamic_loading(self):
        self.open_url("https://the-internet.herokuapp.com/dynamic_loading/1")

    def click_start(self):
        self.page.locator("#start button").click()

    def is_loading_visible(self):
        return self.page.locator("#loading").is_visible()

    def wait_for_loading(self):
        self.page.locator("#loading").wait_for(state="visible")
        self.page.locator("#loading").wait_for(state="hidden")

    def get_result_text(self):
        return self.page.locator("#finish h4").inner_text()

    def open_dynamic_controls(self):
        self.open_url("https://the-internet.herokuapp.com/dynamic_controls")

    def remove_checkbox(self):
        self.page.get_by_role("button", name="Remove").click()

    def is_checkbox_visible(self):
        return self.page.locator("#checkbox").is_visible()

    def get_message(self):
        return self.page.locator("#message").inner_text()

    def enable_input(self):
        self.page.get_by_role("button", name="Enable").click()

    def is_input_enabled(self):
        return self.page.locator("#input-example input").is_enabled()

    def enter_text(self, text):
        self.page.locator("#input-example input").fill(text)

    def get_input_value(self):
        return self.page.locator("#input-example input").input_value()
