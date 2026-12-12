
class BasePage:

    def __init__(self, page):
        self.page = page

    def open_url(self, url):
        self.page.goto(
            url,
            wait_until="domcontentloaded",
            timeout=60000
        )

    def get_title(self):
        return self.page.title()

    def get_heading(self):
        return self.page.locator("h1").inner_text()
