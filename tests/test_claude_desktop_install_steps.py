"""The Claude Desktop install steps match the Claude Desktop the steps were last walked in.

Issue #211 (2026-12-18): Claude Desktop no longer offers an **auto** mode, the plugin search
happens in the *Plugins* pane, and the empty folder is chosen from the right-most drop-down
under the chat. These tests read the built Claude install page's Claude Desktop path only. The
Claude Code CLI path keeps ``--permission-mode auto`` (INV-428), so it is checked to still have
it rather than being swept up by the Desktop rule.
"""

import re
import sys
import tempfile
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO_ROOT))

from tools.bootcamp_build.model import SOURCE_DIR, load_declaration, load_hosts  # noqa: E402
from tools.bootcamp_build.site import build_site  # noqa: E402

SITE_DIR = REPO_ROOT / "site"


def path_section(page: str, path_id: str, next_id: str) -> str:
    """The text of the install path ``path_id``, up to the element with id ``next_id``."""
    start = page.index(f'id="{path_id}"')
    return page[start:page.index(f'id="{next_id}"', start)]


class ClaudeDesktopInstallSteps(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.scratch = tempfile.TemporaryDirectory()
        out = Path(cls.scratch.name) / "site"
        build_site(SITE_DIR, load_hosts(), load_declaration(SOURCE_DIR), out)
        page = (out / "claude" / "index.html").read_text(encoding="utf-8")
        cls.desktop = path_section(page, "claude-desktop", "claude-code-cli")
        cls.cli = path_section(page, "claude-code-cli", "other-claude-code-clients")

    @classmethod
    def tearDownClass(cls):
        cls.scratch.cleanup()

    def test_the_plugin_search_happens_in_the_plugins_pane(self):
        self.assertIn(
            "In the <em>Plugins</em> pane, search for <strong>Senzing bootcamp</strong>", self.desktop
        )

    def test_the_folder_is_opened_from_the_right_most_drop_down(self):
        self.assertIn(
            "Near the bottom of Claude's agentic chat, in the right-most drop-down, choose "
            "<strong>Open a Folder</strong> and select or create an empty folder.",
            self.desktop,
        )

    def test_the_desktop_path_has_no_auto_mode_step(self):
        self.assertIsNone(
            re.search(r"mode\s*<strong>\s*auto\s*</strong>", self.desktop, re.IGNORECASE),
            "Claude Desktop has no auto mode (#211); the Desktop path must not ask for it",
        )

    def test_the_cli_path_keeps_its_auto_permission_mode(self):
        self.assertIn("--permission-mode auto", self.cli)


if __name__ == "__main__":
    unittest.main()
