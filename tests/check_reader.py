"""Run against the same static files that GitHub Pages serves."""
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from threading import Thread
import json
import os
import re
import unittest
from pathlib import Path

from playwright.sync_api import expect, sync_playwright

ROOT = Path(__file__).resolve().parents[1]
INDEX = ROOT / "index.html"
DATA = json.loads(re.search(r"^const DATA = (.*);$", INDEX.read_text(encoding="utf8"), re.M)[1])
ENTRIES = DATA["entries"]


class ReaderTests(unittest.TestCase):
    def test_audio(self):
        paths = set(DATA["wordAudio"].values())
        for entry in ENTRIES:
            self.assertEqual(len(entry["blocks"]), len(entry["audio"]), entry["id"])
            paths.update(entry["audio"])
        for path in sorted(paths):
            with self.subTest(path=path):
                self.assertRegex(path, r"^audio/[\w.-]+\.mp3$")
                with (ROOT / path).open("rb") as stream:
                    head = stream.read(3)
                    self.assertTrue(head == b"ID3" or int.from_bytes(head[:2], "big") & 0xffe0 == 0xffe0)
                    self.assertGreater(stream.seek(0, 2), 128)
        print(f"{len(paths)} audio files checked")

    def test_navigation(self):
        server = ThreadingHTTPServer(("127.0.0.1", 0), partial(SimpleHTTPRequestHandler, directory=ROOT))
        self.addCleanup(server.server_close)
        self.addCleanup(server.shutdown)
        Thread(target=server.serve_forever, daemon=True).start()
        url = f"http://127.0.0.1:{server.server_port}/"
        with sync_playwright() as pw:
            browser = pw.chromium.launch(executable_path=os.getenv("CHROMIUM_PATH"))
            page = browser.new_page(viewport={"width": 390, "height": 844})
            page.set_default_timeout(4000)
            errors = []
            page.on("pageerror", lambda error: errors.append(str(error)))
            page.goto(url)
            links = page.locator(".entry-link")
            expect(links).to_have_count(len(ENTRIES))
            routes = page.eval_on_selector_all(".entry-link", "links => links.map(a => a.hash)")
            self.assertEqual(len(set(routes)), len(ENTRIES))
            for entry in ENTRIES:
                route = f"#/{entry['kind']}/{entry['id']}"
                self.assertIn(route, routes)
                page.evaluate("hash => location.hash = hash", route)
                expect(page.locator(".article-title")).to_have_text(entry["title"])
                expect(page.locator(".play-block")).to_have_count(len(entry["blocks"]))
            print(f"{len(routes)} routes checked")
            page.locator("#back").click()
            page.locator('a[href^="#/reading/"]').first.click()
            toggle = page.locator(".translation-toggle").first
            panel = page.locator("#" + toggle.get_attribute("aria-controls"))
            expect(panel).to_be_hidden()
            toggle.click()
            expect(panel).to_be_visible()
            toggle.click()
            expect(panel).to_be_hidden()
            page.locator(".w").first.click()
            expect(page.locator("#word-card")).to_be_visible()
            expect(page.locator("#card-zh")).not_to_be_empty()
            page.locator("#card-close").click()
            expect(page.locator("#word-card")).to_be_hidden()
            page.goto(url + "#/unknown")
            expect(links).to_have_count(len(ENTRIES))
            self.assertEqual(errors, [])
            browser.close()


if __name__ == "__main__":
    unittest.main(verbosity=2)
