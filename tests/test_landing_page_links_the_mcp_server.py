"""The landing page's "Network access to the Senzing MCP server" requirement links to the server.

Issue #199. The words "Senzing MCP server" in that requirement are a link to
``https://mcp.senzing.com/``, inside the item's ``<strong>``, with the sentence otherwise
unchanged. The test reads the landing page as the build renders it. It cannot establish that the
address is reachable, and it does not read the assistant pages, which keep their own link to
``https://mcp.senzing.com/mcp``.
"""

import sys
import tempfile
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO_ROOT))

from tools.bootcamp_build.model import SOURCE_DIR, load_declaration, load_hosts  # noqa: E402
from tools.bootcamp_build.site import build_site  # noqa: E402

SITE_DIR = REPO_ROOT / "site"
LINKED = '<strong>Network access to the <a href="https://mcp.senzing.com/">Senzing MCP server</a>.</strong>'
PLAIN = "<strong>Network access to the Senzing MCP server.</strong>"


def requirement_problems(page: str) -> list[str]:
    """What is wrong with the landing page's MCP-server requirement, one line each."""
    if LINKED in page:
        return []
    if PLAIN in page:
        return ["the words Senzing MCP server are not a link"]
    return ["the requirement is missing, or its link does not point to https://mcp.senzing.com/"]


class LandingPageLinksTheMcpServer(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.scratch = tempfile.TemporaryDirectory()
        out = Path(cls.scratch.name) / "site"
        build_site(SITE_DIR, load_hosts(), load_declaration(SOURCE_DIR), out)
        cls.page = (out / "index.html").read_text(encoding="utf-8")

    @classmethod
    def tearDownClass(cls):
        cls.scratch.cleanup()

    def test_the_built_landing_page_links_the_server(self):
        self.assertEqual(requirement_problems(self.page), [])

    def test_the_link_is_the_only_change_to_the_sentence(self):
        self.assertIn("</strong> It generates SDK code, looks up Senzing facts", self.page)

    def test_a_page_without_the_link_is_reported(self):
        self.assertEqual(
            requirement_problems(self.page.replace(LINKED, PLAIN)),
            ["the words Senzing MCP server are not a link"],
        )

    def test_a_link_to_another_address_is_reported(self):
        wrong = self.page.replace("https://mcp.senzing.com/\">Senzing MCP", "https://mcp.senzing.com/mcp\">Senzing MCP")
        self.assertNotEqual(wrong, self.page)
        self.assertEqual(len(requirement_problems(wrong)), 1)


if __name__ == "__main__":
    unittest.main()
