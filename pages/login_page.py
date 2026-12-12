
from pages.base_page import BasePage


class LoginPage(BasePage):

    def open_home_page(self):
        self.open_url("https://the-internet.herokuapp.com/")

    def open_login_page(self):
        self.page.get_by_role("link", name="Form Authentication").click()

    def enter_username(self, username):
        self.page.locator("#username").fill(username)

    def enter_password(self, password):
        self.page.locator("#password").fill(password)

    def click_login(self):
        self.page.locator("button[type='submit']").click()

    def login(self, username, password):
        self.enter_username(username)
        self.enter_password(password)
        self.click_login()

    def get_message(self):
        return self.page.locator("#flash").inner_text()

    def logout(self):
        self.page.get_by_role("link", name="Logout").click()

    def get_example_links_count(self):
        return self.page.locator("#content ul li a").count()
