"""Run with Python Playwright and Chromium or local Chrome. All fixtures are offline."""

from pathlib import Path
import unittest

from playwright.sync_api import sync_playwright


DEMO = (Path(__file__).resolve().parents[1] / "assets/before-and-after.html").as_uri()


class Examples(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        driver = sync_playwright().start()
        cls.addClassCleanup(driver.stop)
        options = {} if Path(driver.chromium.executable_path).exists() else {"channel": "chrome"}
        cls.browser = driver.chromium.launch(**options)
        cls.addClassCleanup(cls.browser.close)

    def setUp(self):
        self.page = self.browser.new_page(offline=True)
        self.addCleanup(self.page.close)
        self.page.set_default_timeout(2500)
        self.errors = []
        self.page.on("pageerror", lambda err: self.errors.append(str(err)))
        self.page.on("request", lambda req: self.errors.append(req.url) if req.url.startswith("http") else None)
        self.page.goto(DEMO)

    def tearDown(self):
        self.assertEqual(self.errors, [])

    def test_row_target_cancel_keyboard_and_save(self):
        page = self.page
        page.set_viewport_size({"width": 390, "height": 850})
        row = page.locator(".after .row").filter(has_text="Delayed")
        row.click(position={"x": 4, "y": 5})
        self.assertEqual(page.locator("dialog[open]").count(), 1)
        time = page.get_by_role("combobox", name="Pickup time", exact=True)
        time.select_option(label="5 pm")
        page.keyboard.press("Escape")
        self.assertTrue(row.evaluate("el => el === document.activeElement"))
        self.assertIn("3 pm", row.inner_text())
        page.keyboard.press("Enter")
        self.assertEqual(time.input_value(), "3 pm")
        time.select_option(label="1 pm")
        page.get_by_role("button", name="Save pickup").click()
        self.assertTrue(row.evaluate("el => el === document.activeElement"))
        self.assertIn("1 pm", row.inner_text())
        page.get_by_role("button", name="View Studio Kite").click()
        page.get_by_role("button", name="Edit pickup").click()
        self.assertEqual(page.locator("dialog[open]").count(), 2)
        page.locator("#nested select").select_option(label="5 pm")
        page.get_by_role("button", name="Apply").click()
        page.get_by_role("button", name="Cancel").click()
        self.assertIn("1 pm", row.inner_text())

    def test_loading_comparison(self):
        page = self.page
        page.clock.install()
        page.get_by_role("button", name="Checkout", exact=True).click()
        before = page.locator(".before .pay")
        after = page.locator(".after .pay")

        def top(button):
            return button.evaluate("el => el.getBoundingClientRect().top + scrollY")

        for width in (320, 375, 390, 760, 768, 1180):
            with self.subTest(width=width):
                page.set_viewport_size({"width": width, "height": 880})
                self.assertLessEqual(page.evaluate("document.documentElement.scrollWidth"), width)
                page.locator(".replay:visible").last.click()
                target = top(after)
                self.assertTrue(after.is_disabled())
                page.clock.run_for(800)
                self.assertEqual(top(after), target)
                page.clock.run_for(650)
                jump = top(before)
                self.assertEqual(top(after), target)
                page.clock.run_for(1400)
                self.assertGreater(top(before) - jump, 40)
                self.assertEqual(top(after), target)
                self.assertTrue(after.is_enabled())
                self.assertEqual(page.locator(".after .total + .pay").count(), 1)
        after.click()
        self.assertIn("No order was sent", page.get_by_role("status").inner_text())


if __name__ == "__main__":
    unittest.main()
