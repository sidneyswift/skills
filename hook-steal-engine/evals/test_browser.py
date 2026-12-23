"""Optional browser regression. Run with Playwright and Chromium or local Chrome installed."""

import unittest
from pathlib import Path

from test_shelf import ShelfFixture, post, review

try:
    from playwright.sync_api import sync_playwright
except ImportError:
    sync_playwright = None


@unittest.skipUnless(sync_playwright, "Playwright is optional")
class Browser(ShelfFixture):
    def test_local_feedback_round_trip(self):
        self.batch(
            [post("A"), post("B", "studio")],
            [review("A"), review("B", name="The second voice", family="Mute one track")],
        )
        with sync_playwright() as p:
            if Path(p.chromium.executable_path).is_file():
                browser = p.chromium.launch()
            elif Path("/Applications/Google Chrome.app").exists():
                browser = p.chromium.launch(channel="chrome")
            else:
                self.skipTest("No local test browser")
            page = browser.new_page(offline=True, viewport={"width": 390, "height": 840})
            page.set_default_timeout(4000)
            errors, external = [], []
            page.on("pageerror", lambda exc: errors.append(str(exc)))
            page.on(
                "request", lambda req: external.append(req.url) if req.url.startswith("http") else None
            )
            page.goto((self.out / "hook-shelf.html").as_uri())
            self.assertEqual(page.evaluate("document.body.scrollWidth"), 390)
            card = page.locator('article[data-id="B"]')
            self.assertEqual(card.locator("a").get_attribute("href"), "https://www.instagram.com/p/B/")
            card.locator(".hook input").first.fill("the bass")
            self.assertEqual(card.locator(".hook input").last.input_value(), "the bass")
            card.locator(".star").click()
            card.locator(".queue").click()
            page.reload()
            self.assertEqual(page.locator("article").first.get_attribute("data-id"), "B")
            self.assertEqual(
                card.locator(".live").inner_text(), "Solo the bass. Can you hear the bass now?"
            )
            page.locator('[data-id="A"] .tail .subtle').click()
            page.locator("dialog .primary").click()
            page.locator("#export").click()
            block = page.locator("textarea").input_value()
            (self.root / "reply.txt").write_text(block)
            self.run_cli("apply", "reply.txt")
            page.reload()
            self.assertEqual(page.locator("article").count(), 1)
            self.assertEqual(
                self.load("shoot-queue.json")[0]["draft"], card.locator(".live").inner_text()
            )
            self.assertEqual(self.load()["blocked"], ["isolate the cause"])
            self.assertEqual(errors, [])
            self.assertEqual(external, [])
            browser.close()
