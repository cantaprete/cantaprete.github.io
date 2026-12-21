import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch
from urllib.error import HTTPError

import indexnow as ix


@patch("indexnow.urlopen")
class IndexNowTest(unittest.TestCase):
    def setUp(self):
        temp = TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.site = Path(temp.name)
        self.key = self.site / (ix.KEY + ".txt")
        self.key.write_bytes(ix.KEY.encode())
        self.page("")
        self.sitemap("")
        self.previous = ix.publish(self.site, None)

    def page(self, slug, body="", head=""):
        url = ix.ROOT + slug
        file = self.site / slug / "index.html"
        file.parent.mkdir(exist_ok=True)
        file.write_text(f'<link rel=canonical href="{url}">{head}<main>{body}</main>')

    def sitemap(self, *slugs):
        entries = "".join(f"<url><loc>{ix.ROOT}{slug}</loc></url>" for slug in slugs)
        (self.site / "sitemap.xml").write_text(f"<urlset>{entries}</urlset>")

    def test_initial_unchanged_and_excluded(self, post):
        self.page("alias/", head="<meta http-equiv=refresh>")
        self.page("private/", head='<meta name=robots content="NOINDEX, follow">')
        self.sitemap("", "alias/", "private/", "404.html", "file.pdf", "servicetopics/")
        self.assertEqual(ix.publish(self.site, None, True), self.previous)
        self.assertEqual(ix.publish(self.site, self.previous, True), self.previous)
        post.assert_not_called()

    def test_payload_and_retry(self, post):
        self.previous["pages"][ix.ROOT + "deleted/"] = "old"
        self.page("", "template aggiornato")
        self.page("new/")
        self.sitemap("", "new/")
        urls = [ix.ROOT, ix.ROOT + "deleted/", ix.ROOT + "new/"]
        post.side_effect = HTTPError(ix.ENDPOINT, 429, "Too Many Requests", {}, None)
        state = ix.publish(self.site, self.previous, True)
        self.assertEqual(state["pending"], urls)
        request = post.call_args.args[0]
        self.assertEqual(request.full_url, "https://api.indexnow.org/indexnow")
        self.assertEqual(request.get_method(), "POST")
        self.assertEqual(json.loads(request.data), {
            "host": "www.jacopodonati.it", "key": ix.KEY,
            "keyLocation": ix.ROOT + self.key.name, "urlList": urls})
        post.side_effect = TimeoutError()
        state = ix.publish(self.site, state, True)
        self.assertEqual(state["pending"], urls)
        post.side_effect = None
        post.return_value.__enter__.return_value.status = 202
        state = ix.publish(self.site, state, True)
        self.assertEqual(state["pending"], [])
        self.assertEqual(ix.publish(self.site, state, True), state)
        self.assertEqual(post.call_count, 3)

    def test_footer_year_and_editorial_date(self, post):
        def footer(year):
            return f"<footer><div><div><p>© {year} Jacopo Donati</p></div></div></footer>"

        file = self.site / "index.html"
        html = file.read_text()
        file.write_text(html + footer(2026))
        state = ix.publish(self.site, None, True)
        file.write_text(html + footer(2027))
        ix.publish(self.site, state, True)
        post.assert_not_called()
        file.write_text(html + "<time>2027</time>" + footer(2027))
        post.return_value.__enter__.return_value.status = 200
        self.assertEqual(ix.publish(self.site, state, True)["pending"], [])
        post.assert_called_once()

    def test_foreign_url(self, post):
        self.previous["pending"] = ["https://www.jacopodonati.it.example.org/"]
        with self.assertRaises(ValueError):
            ix.publish(self.site, self.previous, True)
        post.assert_not_called()

    def test_invalid_key(self, post):
        self.key.write_text("invalid")
        with self.assertRaises(ValueError):
            ix.publish(self.site, self.previous, True)
        post.assert_not_called()

    def test_old_url_becomes_alias(self, post):
        self.previous["pages"][ix.ROOT + "old/"] = "old"
        self.page("old/", head="<meta http-equiv=refresh>")
        ix.publish(self.site, self.previous, True)
        post.assert_not_called()
