
from pages.dynamic_page import DynamicPage


def test_dynamic_loading(page):
    dynamic = DynamicPage(page)

    dynamic.open_dynamic_loading()

    dynamic.click_start()

    dynamic.wait_for_loading()

    assert dynamic.get_result_text() == "Hello World!"


def test_dynamic_controls(page):
    dynamic = DynamicPage(page)

    dynamic.open_dynamic_controls()

    dynamic.remove_checkbox()

    page.locator("#checkbox").wait_for(state="hidden")

    assert "It's gone!" in dynamic.get_message()
    assert dynamic.is_checkbox_visible() == False

    dynamic.enable_input()

    page.locator("#input-example input").wait_for(state="visible")
    page.locator("#input-example input").wait_for(state="attached")

    page.wait_for_function(
        "() => document.querySelector('#input-example input').disabled === false"
    )

    assert "It's enabled!" in dynamic.get_message()
    assert dynamic.is_input_enabled() == True

    dynamic.enter_text("Selenium")

    assert dynamic.get_input_value() == "Selenium"
