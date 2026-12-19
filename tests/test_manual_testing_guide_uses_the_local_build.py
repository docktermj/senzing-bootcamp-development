"""The manual-testing guide installs the local build, and every path it names is one the build writes.

`docs/manual-testing.md` tells a maintainer how to test this repository's build by hand in each
assistant. It is only useful while two things hold:

- **Every `dist/...` path and catalog it names exists in a fresh build.** A renamed package
  folder or catalog would otherwise leave the guide pointing at nothing, and a tester would
  improvise, which is how a run ends up on the published copy instead.
- **It never installs from GitHub.** The published release is `Senzing/bootcamp`; a step that
  installs from it, or from any GitHub URL, tests the release instead of the change. The guide
  may name `Senzing/bootcamp` only to say not to use it or to remove it, and may link only to
  the install pages on hub.senzing.com, as references.

The build runs once, into a scratch directory, with `python3 -m tools.bootcamp_build build
--out`, because `dist/` in the working tree may be stale or absent.

Each check is a function of the guide's text, so the negative controls feed it planted text and
assert it fails.

Source issue: #84.

Run:  python3 -m unittest discover -s tests
"""
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
GUIDE = REPO_ROOT / "docs" / "manual-testing.md"
DEV_DOCS = REPO_ROOT / "docs" / "development.md"

#: The surfaces the guide covers, by section heading (issue #84, spec revision 1; the
#: Antigravity surfaces from #177 and #178, less the IDE that #226 dropped).
SURFACES = (
    "Claude Code CLI",
    "Claude Desktop",
    "Kiro IDE",
    "Copilot CLI",
    "GitHub Copilot desktop app",
    "ChatGPT/Codex desktop app",
    "Antigravity CLI",
    "Antigravity App",
)

#: A path under the build output, as the guide writes it (bare or after `$DEV/`).
DIST_PATH = re.compile(r"\bdist/[A-Za-z0-9._/-]*[A-Za-z0-9_-]")
#: A catalog the guide names relative to `dist/`.
CATALOG = re.compile(r"`(\.[A-Za-z0-9_-]+/[A-Za-z0-9_/-]*marketplace\.json)`")
#: A fenced code block.
FENCE = re.compile(r"^```[^\n]*\n(.*?)^```", re.M | re.S)
#: Any web address.
URL = re.compile(r"https?://[^\s)>\]]+")
#: A GitHub address used as a source. A local clone's path (`~/github.com/...`) is not one.
GITHUB = re.compile(r"https?://github\.com|(?<![/~\w])github\.com/")
#: Words that make a mention of the published repository a warning rather than a source.
NEGATION = re.compile(r"\b(?:Never|never|not|Remove|remove)\b")


def dist_paths(text):
    return sorted(set(DIST_PATH.findall(text)))


def missing_paths(text, build_root):
    """Each `dist/...` path or catalog the guide names that the build did not write."""
    missing = []
    for path in dist_paths(text):
        if not (build_root / path[len("dist/"):]).exists():
            missing.append(path)
    for catalog in sorted(set(CATALOG.findall(text))):
        if not (build_root / catalog).is_file():
            missing.append(catalog)
    return missing


def github_sources(text):
    """Places the guide could install from GitHub instead of the local build."""
    problems = []
    # Line-scoped by design (#84): each line of a code block is one command, and a command
    # that names GitHub is a GitHub source whatever surrounds it.
    for block in FENCE.findall(text):
        for line in block.splitlines():
            if GITHUB.search(line) or "Senzing/bootcamp" in line:
                problems.append("command: " + line.strip())
    # Prose is read a sentence at a time, wrap-aware, so a warning wrapped across two lines
    # ("Never install from / `Senzing/bootcamp`") keeps its negation.
    prose = " ".join(FENCE.sub("", text).split())
    for sentence in re.split(r"(?<=[.!?])\s+", prose):
        if "Senzing/bootcamp" in sentence and not NEGATION.search(sentence):
            problems.append("prose: " + sentence)
    for url in URL.findall(prose):
        if not url.startswith("https://hub.senzing.com/"):
            problems.append("link: " + url)
    return problems


class TheGuideExists(unittest.TestCase):

    def test_the_guide_covers_every_surface(self):
        text = GUIDE.read_text(encoding="utf-8")
        headings = set(re.findall(r"^## (.+)$", text, re.M))
        for surface in SURFACES:
            self.assertIn(surface, headings, "docs/manual-testing.md has no section for " + surface)

    def test_development_md_links_to_it(self):
        self.assertIn("(manual-testing.md)", DEV_DOCS.read_text(encoding="utf-8"))


class EveryPathIsBuilt(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.scratch = Path(tempfile.mkdtemp(prefix="manual-testing-build-"))
        cls.addClassCleanup(shutil.rmtree, cls.scratch, ignore_errors=True)
        cls.out = cls.scratch / "dist"
        subprocess.run(
            [sys.executable, "-m", "tools.bootcamp_build", "build", "--out", str(cls.out)],
            cwd=REPO_ROOT, check=True, capture_output=True, text=True)
        cls.text = GUIDE.read_text(encoding="utf-8")

    def test_the_guide_names_paths(self):
        # INV-265: an empty set would make the comparison below pass trivially.
        self.assertIn("dist/plugins/kiro/senzing-bootcamp", dist_paths(self.text))
        self.assertGreaterEqual(len(CATALOG.findall(self.text)), 3)

    def test_every_named_path_is_built(self):
        self.assertEqual([], missing_paths(self.text, self.out))

    def test_a_path_the_build_does_not_write_is_caught(self):
        planted = self.text + "\n`$DEV/dist/plugins/claude/senzing-bootcamp-old`\n"
        self.assertEqual(["dist/plugins/claude/senzing-bootcamp-old"],
                         missing_paths(planted, self.out))

    def test_a_catalog_the_build_does_not_write_is_caught(self):
        planted = self.text + "\n`.cursor-plugin/marketplace.json`\n"
        self.assertEqual([".cursor-plugin/marketplace.json"], missing_paths(planted, self.out))


class NothingInstallsFromGitHub(unittest.TestCase):

    def setUp(self):
        self.text = GUIDE.read_text(encoding="utf-8")

    def test_the_guide_names_no_github_source(self):
        self.assertEqual([], github_sources(self.text))

    def test_the_guide_does_warn_against_the_published_repository(self):
        # The prose rule must have something to check, or it passes vacuously.
        self.assertIn("Senzing/bootcamp", FENCE.sub("", self.text))

    def test_a_marketplace_command_from_github_is_caught(self):
        planted = self.text + "\n```console\nclaude plugin marketplace add Senzing/bootcamp\n```\n"
        self.assertEqual(["command: claude plugin marketplace add Senzing/bootcamp"],
                         github_sources(planted))

    def test_a_github_url_as_a_source_is_caught(self):
        planted = self.text + "\nFor **URL**, enter https://github.com/Senzing/bootcamp.\n"
        problems = github_sources(planted)
        self.assertTrue(any(p.startswith("prose:") for p in problems), problems)
        self.assertTrue(any(p.startswith("link: https://github.com/") for p in problems), problems)


if __name__ == "__main__":
    unittest.main()
