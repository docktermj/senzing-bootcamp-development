"""The Gemini host is Google Antigravity (#177): no `gemini` host id or product mention returns.

"Gemini" stays only where it names the model family (``a high-capability Gemini model``), a model
(``Orchestrator Gemini 4 Neon``, #203), a model id such as ``gemini-3-pro``, or Gemini CLI as
Antigravity's predecessor, in the one pattern that recognizes the retired ``senzing-bootcamp-gemini-plugin`` install page, and in
``~/.gemini/config/``, the folder Antigravity itself keeps its plugins and settings in (#178).
This test reads the repository outside ``.git/``, ``dist/`` and ``specs/``, so it holds for every assistant.
"""

import re
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from tools.bootcamp_build.model import host_ids  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
SKIP_DIRS = {".git", "dist", "specs", "__pycache__", "worktrees", "node_modules"}
GEMINI = re.compile(r"gemini", re.IGNORECASE)
#: What a surviving mention may be: the model family, a model id, Gemini CLI as history, the
#: retired install-page name, Antigravity's own configuration folder (#178), or the Antigravity
#: CLI's model ID in `host.json`, which the install page's `agy --model` renders (#226).
ALLOWED = re.compile(
    r"Gemini (?:model|CLI|\d)|a high-capability Gemini|gemini-\d|senzing-bootcamp-\S*gemini-plugin|\|gemini\)-plugin"
    r"|~/\.gemini/config\b|\"model_cli_id\": \"gemini-[a-z0-9-]+\"",
    re.IGNORECASE,
)


def repo_files():
    for path in ROOT.rglob("*"):
        if not path.is_file() or SKIP_DIRS & set(path.relative_to(ROOT).parts):
            continue
        yield path


class GeminiHostIsGone(unittest.TestCase):
    def test_no_gemini_host_id(self):
        self.assertNotIn("gemini", host_ids())
        self.assertIn("antigravity", host_ids())
        self.assertFalse((ROOT / "hosts" / "gemini").exists())

    def test_no_gemini_path_in_the_repository(self):
        found = [str(p.relative_to(ROOT)) for p in repo_files() if GEMINI.search(p.name)]
        self.assertEqual([], found)

    def test_every_gemini_mention_names_the_model_or_the_old_cli(self):
        stray = []
        for path in repo_files():
            if path == Path(__file__).resolve() or path.name == "CHANGELOG.md":
                continue
            try:
                text = path.read_text(encoding="utf-8")
            except (UnicodeDecodeError, OSError):
                continue
            for number, line in enumerate(text.splitlines(), 1):
                if GEMINI.search(ALLOWED.sub("", line)):
                    stray.append(f"{path.relative_to(ROOT)}:{number}: {line.strip()[:100]}")
        self.assertEqual([], stray, "name the product Google Antigravity, not Gemini")


if __name__ == "__main__":
    unittest.main()
