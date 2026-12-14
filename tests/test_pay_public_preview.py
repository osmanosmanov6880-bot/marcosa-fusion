"""Public PAY information page: no financial or account functionality."""
from html.parser import HTMLParser
from pathlib import Path
import ast
import unittest

ROOT = Path(__file__).resolve().parents[1]
ISSUE = "https://github.com/osmanosmanov6880-bot/marcosa-fusion/issues/170"

class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.tags = []
        self.links = []
        self.anchors = set()
        self.csp = None

    def handle_starttag(self, tag, attrs):
        self.tags.append(tag)
        a = dict(attrs)
        if any(k.startswith("on") for k in a):
            raise AssertionError("event handler forbidden")
        if "id" in a:
            self.anchors.add(a["id"])
        if tag == "a":
            self.links.append(a.get("href"))
        if tag == "meta" and a.get("http-equiv", "").lower() == "content-security-policy":
            self.csp = a.get("content", "")

class PayPublicPreviewTests(unittest.TestCase):
    def test_exact_static_page_boundary(self):
        page = Page()
        page.feed((ROOT / "site/pay.html").read_text(encoding="utf-8"))
        self.assertFalse(set(page.tags) & {"script", "iframe", "form", "input", "object", "embed"})
        self.assertIsNotNone(page.csp)
        for token in ("default-src 'none'", "connect-src 'none'", "form-action 'none'", "base-uri 'none'"):
            self.assertIn(token, page.csp)
        self.assertGreaterEqual(page.links.count(ISSUE), 2)
        for link in page.links:
            if link.startswith("#"):
                self.assertIn(link[1:], page.anchors)
            else:
                self.assertIn(link, {ISSUE, "./index.html", "./ecosystem.html"})

    def test_exact_build_and_discovery_contract(self):
        builder = ast.parse((ROOT / "tools/build_webroot.py").read_text(encoding="utf-8"))
        allow = next(ast.literal_eval(n.value) for n in builder.body
                     if isinstance(n, ast.Assign) and any(isinstance(t, ast.Name) and t.id == "PUBLIC_FILES" for t in n.targets))
        self.assertEqual(allow.count("pay.html"), 1)
        self.assertIn('href="./pay.html"', (ROOT / "site/ecosystem.html").read_text(encoding="utf-8"))
        source = (ROOT / "site/pay.html").read_text(encoding="utf-8")
        self.assertIn("public-information-only; production-no-go", source)
        self.assertIn("Платёжная инфраструктура и реальные продажи ещё не открыты", source)
        self.assertIn("Комментарии в GitHub публичны", source)
