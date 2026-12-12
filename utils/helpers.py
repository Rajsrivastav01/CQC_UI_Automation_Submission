
from pathlib import Path


def take_screenshot(page, file_name):
    folder = Path(__file__).resolve().parent.parent / "screenshots"
    folder.mkdir(exist_ok=True)

    file_path = folder / file_name

    page.screenshot(path=str(file_path), full_page=True)

    return file_path
