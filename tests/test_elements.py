
from pages.elements_page import ElementsPage


def test_checkboxes(page):
    elements = ElementsPage(page)

    elements.open_checkboxes()

    assert elements.checkbox_is_checked(1) == False
    assert elements.checkbox_is_checked(2) == True

    elements.click_checkbox(1)
    elements.click_checkbox(2)

    assert elements.checkbox_is_checked(1) == True
    assert elements.checkbox_is_checked(2) == False


def test_dropdown(page):
    elements = ElementsPage(page)

    elements.open_dropdown()

    assert elements.is_default_option_disabled() == True

    elements.select_option("2")

    assert elements.get_selected_option() == "2"


def test_add_remove_elements(page):
    elements = ElementsPage(page)

    elements.open_add_remove_page()

    for i in range(5):
        elements.add_element()

    assert elements.get_delete_buttons_count() == 5

    elements.delete_element()
    elements.delete_element()

    assert elements.get_delete_buttons_count() == 3
