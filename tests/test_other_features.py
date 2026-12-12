
from pathlib import Path

from pages.other_features_page import OtherFeaturesPage
from utils.helpers import take_screenshot


def test_nested_frames(page):
    features = OtherFeaturesPage(page)

    features.open_frames()

    assert features.get_middle_frame_text() == "MIDDLE"
    assert features.get_bottom_frame_text() == "BOTTOM"


def test_multiple_windows(page):
    features = OtherFeaturesPage(page)

    features.open_windows()

    assert features.get_window_heading() == "Opening a new window"

    new_page = features.open_new_window()

    assert new_page.locator("h3").inner_text() == "New Window"
    assert len(page.context.pages) == 2

    new_page.close()

    assert len(page.context.pages) == 1
    assert features.get_window_heading() == "Opening a new window"


def test_mouse_hover(page):
    features = OtherFeaturesPage(page)

    features.open_hovers()

    caption = features.get_hover_caption()

    assert caption.is_visible() == False

    features.hover_first_avatar()

    assert caption.is_visible()
    assert "name: user1" in caption.inner_text()
    assert caption.get_by_role("link", name="View profile").is_visible()


def test_drag_and_drop(page):
    features = OtherFeaturesPage(page)

    features.open_drag_drop()

    assert features.get_block_text("column-a") == "A"
    assert features.get_block_text("column-b") == "B"

    features.drag_block_a_to_b()

    assert features.get_block_text("column-a") == "B"
    assert features.get_block_text("column-b") == "A"


def test_key_presses(page):
    features = OtherFeaturesPage(page)

    features.open_key_presses()

    features.press_key("Escape")

    assert features.get_key_result() == "You entered: ESCAPE"

    features.press_key("Tab")

    assert features.get_key_result() == "You entered: TAB"


def test_tables(page):
    features = OtherFeaturesPage(page)

    features.open_tables()

    details = features.get_conway_details()

    assert details["first_name"] == "Tim"
    assert details["email"] == "tconway@earthlink.net"
    assert details["due"] == "$50.00"

    features.sort_last_names()

    page.wait_for_function("""
    () => {
        const names = Array.from(
            document.querySelectorAll("#table1 tbody tr td:first-child")
        ).map(cell => cell.innerText);

        return names.join(",") === "Bach,Conway,Doe,Smith";
    }
""")

    assert features.get_last_names() == [
    "Bach", "Conway", "Doe", "Smith"
]


def test_file_upload(page):
    features = OtherFeaturesPage(page)

    features.open_upload()

    file_path = Path(__file__).resolve().parent.parent / "test_data" / "test_upload.txt"

    assert file_path.exists()

    features.upload_file(str(file_path))
    features.click_upload()

    assert features.get_upload_heading() == "File Uploaded!"
    assert features.get_uploaded_file_name() == "test_upload.txt"


def test_broken_images(page):
    features = OtherFeaturesPage(page)

    features.open_broken_images()

    assert features.get_image_count() == 3
    assert features.get_broken_image_count() == 2

    take_screenshot(page, "broken_images.png")
