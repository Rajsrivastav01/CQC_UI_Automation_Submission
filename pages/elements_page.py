
from pages.base_page import BasePage


class ElementsPage(BasePage):

    def open_checkboxes(self):
        self.open_url("https://the-internet.herokuapp.com/checkboxes")

    def get_checkbox(self, number):
        return self.page.locator("input[type='checkbox']").nth(number - 1)

    def checkbox_is_checked(self, number):
        return self.get_checkbox(number).is_checked()

    def click_checkbox(self, number):
        self.get_checkbox(number).click()

    def open_dropdown(self):
        self.open_url("https://the-internet.herokuapp.com/dropdown")

    def select_option(self, value):
        self.page.locator("#dropdown").select_option(value)

    def get_selected_option(self):
        return self.page.locator("#dropdown").input_value()

    def is_default_option_disabled(self):
        return self.page.locator("#dropdown option").first.is_disabled()

    def open_add_remove_page(self):
        self.open_url("https://the-internet.herokuapp.com/add_remove_elements/")

    def add_element(self):
        self.page.get_by_role("button", name="Add Element").click()

    def delete_element(self, number=1):
        self.page.get_by_role("button", name="Delete").nth(number - 1).click()

    def get_delete_buttons_count(self):
        return self.page.get_by_role("button", name="Delete").count()
