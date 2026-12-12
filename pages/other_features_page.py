
from pages.base_page import BasePage


class OtherFeaturesPage(BasePage):

    def open_frames(self):
        self.open_url("https://the-internet.herokuapp.com/nested_frames")

    def get_middle_frame_text(self):
        frame = self.page.frame_locator("frame[name='frame-top']")
        middle = frame.frame_locator("frame[name='frame-middle']")
        return middle.locator("body").inner_text()

    def get_bottom_frame_text(self):
        frame = self.page.frame_locator("frame[name='frame-bottom']")
        return frame.locator("body").inner_text()

    def open_windows(self):
        self.open_url("https://the-internet.herokuapp.com/windows")

    def open_new_window(self):
        with self.page.expect_popup() as popup_info:
            self.page.get_by_role("link", name="Click Here").click()

        return popup_info.value

    def get_window_heading(self):
        return self.page.locator("h3").inner_text()

    def open_hovers(self):
        self.open_url("https://the-internet.herokuapp.com/hovers")

    def hover_first_avatar(self):
        self.page.locator(".figure").first.hover()

    def get_hover_caption(self):
        return self.page.locator(".figure").first.locator(".figcaption")

    def open_drag_drop(self):
        self.open_url("https://the-internet.herokuapp.com/drag_and_drop")

    def drag_block_a_to_b(self):
        self.page.locator("#column-a").drag_to(
            self.page.locator("#column-b")
        )

    def get_block_text(self, block):
        return self.page.locator(f"#{block} header").inner_text()

    def open_key_presses(self):
        self.open_url("https://the-internet.herokuapp.com/key_presses")

    def press_key(self, key):
        self.page.locator("#target").focus()
        self.page.keyboard.press(key)

    def get_key_result(self):
        return self.page.locator("#result").inner_text()

    def open_tables(self):
        self.open_url("https://the-internet.herokuapp.com/tables")

    def get_conway_details(self):
        row = self.page.locator("#table1 tbody tr").filter(
            has=self.page.get_by_role("cell", name="Conway", exact=True)
        )

        return {
            "first_name": row.locator("td").nth(1).inner_text(),
            "email": row.locator("td").nth(2).inner_text(),
            "due": row.locator("td").nth(3).inner_text()
        }

    
    
    def sort_last_names(self):
        self.page.locator("#table1").get_by_role(
        "columnheader",
        name="Last Name",
        exact=True
    ).click()



    def get_last_names(self):
        return self.page.locator(
        "#table1 tbody tr td:nth-child(1)"
    ).all_inner_texts()

    def open_upload(self):
        self.open_url("https://the-internet.herokuapp.com/upload")

    def upload_file(self, file_path):
        self.page.locator("#file-upload").set_input_files(file_path)

    def click_upload(self):
        self.page.locator("#file-submit").click()

    def get_upload_heading(self):
        return self.page.locator("h3").inner_text()

    def get_uploaded_file_name(self):
        return self.page.locator("#uploaded-files").inner_text()

    def open_broken_images(self):
        self.open_url("https://the-internet.herokuapp.com/broken_images")

    
    def get_image_count(self):
        return self.page.locator("#content img").count()

    def get_broken_image_count(self):
        return self.page.locator("#content img").evaluate_all("""
        async (images) => {
            await Promise.all(
                images.map(image => image.decode().catch(() => {}))
            );

            return images.filter(
                image => image.naturalWidth === 0
            ).length;
        }
    """)