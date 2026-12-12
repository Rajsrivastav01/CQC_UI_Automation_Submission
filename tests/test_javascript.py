
from pages.javascript_page import JavaScriptPage


def test_js_alert(page):
    js = JavaScriptPage(page)
    js.open_alerts_page()

    alert_text = js.click_js_alert()

    assert alert_text == "I am a JS Alert"
    assert js.get_result() == "You successfully clicked an alert"


def test_js_confirm(page):
    js = JavaScriptPage(page)
    js.open_alerts_page()

    confirm_text = js.click_js_confirm()

    assert confirm_text == "I am a JS Confirm"
    assert js.get_result() == "You clicked: Cancel"


def test_js_prompt(page):
    js = JavaScriptPage(page)
    js.open_alerts_page()

    prompt_text = js.click_js_prompt("Selenium")

    assert prompt_text == "I am a JS prompt"
    assert js.get_result() == "You entered: Selenium"
