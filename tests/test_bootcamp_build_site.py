"""The published pages: one landing page, and one install page per assistant from one template.

A host cannot have a package without a page, and no page can point a bootcamper at one of the
retired per-assistant repositories.

⛔ **(INV-433) Every assistant's install page states the Python requirement its package relies on: `python3` on the `PATH`.**

Enforces **INV-433** (registered 2026-11-18) and **INV-488** (registered 2026-12-18: the
"Before you start" items every assistant shares are written once and appear in one order; the
test reads the built pages' words and order and cannot establish that an assistant's policies,
hooks or marketplace behave as the page says), and **INV-489** (registered 2026-12-18: each
page's main app path opens with the download step and starts the app with the sign-in step;
the test reads the built pages' steps and cannot establish that an app asks for a sign-in, or
that a link still points where it says). It reads each built page's words and cannot
establish that `python3` is on a bootcamper's `PATH`.

Every package runs the bundled scripts as ``python3``, so a page that accepts another command
name promises a bootcamp that then fails at its first script. Until issue #42 the Kiro page
said "Python 3.10 or later" and "Any command name works (`python3`, `python` or `py`)", while
the Kiro package and the other four pages required ``python3``. The rule is drafted as a
deferred invariant in the ``specs/IMPLEMENTED.md`` entry for issue #42 and awaits the
maintainer. The test reads each page's words. It cannot establish that ``python3`` is on any
bootcamper's ``PATH``, and it states no minimum Python version, because none is recorded for
the bootcamp's own scripts.
"""

import re
import sys
import tempfile
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO_ROOT))

from tools.bootcamp_build.model import SOURCE_DIR, host_ids, load_declaration, load_hosts  # noqa: E402
from tools.bootcamp_build.site import build_site, site_hosts  # noqa: E402

SITE_DIR = REPO_ROOT / "site"
RETIRED = re.compile(r"senzing-bootcamp-(?:claude|copilot|chatgpt|gemini)-plugin|senzing-bootcamp-kiro-power")
FRAGMENTS = ("site-before.html", "site-install.html", "site-tips.html")
PYTHON_ON_PATH = "<code>python3</code> on the <code>PATH</code>"
ANY_COMMAND_NAME = "Any command name works"
KIRO_PYTHON_ITEM = (
    "<li><strong>Python 3</strong>, available as <code>python3</code> on the <code>PATH</code>. The "
    "bootcamp's graduation recap and its optional hooks run on it. On Windows, if only <code>python</code> "
    "or <code>py</code> is installed, add a <code>python3</code> entry to the <code>PATH</code>.</li>"
)


class Site(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.scratch = tempfile.TemporaryDirectory()
        cls.out = Path(cls.scratch.name) / "site"
        cls.hosts = load_hosts()
        cls.files = build_site(SITE_DIR, cls.hosts, load_declaration(SOURCE_DIR), cls.out)

    @classmethod
    def tearDownClass(cls):
        cls.scratch.cleanup()

    def page(self, relative):
        return (self.out / relative).read_text(encoding="utf-8")

    def test_every_host_has_a_page_and_its_fragments(self):
        self.assertEqual([host.id for host in site_hosts(self.hosts)] and
                         sorted(host.id for host in site_hosts(self.hosts)), host_ids())
        for host in self.hosts:
            with self.subTest(host=host.id):
                self.assertIn(f"{host.id}/index.html", self.files)
                for name in FRAGMENTS:
                    self.assertTrue(host.fragment_path(name).is_file(), name)

    def test_no_page_keeps_an_unrendered_marker(self):
        for relative in self.files:
            if relative.endswith(".html"):
                with self.subTest(page=relative):
                    text = self.page(relative)
                    self.assertNotIn("{{", text)
                    self.assertNotRegex(text, r"<!--\s*(?:host|site):")

    def test_no_install_page_shows_a_verification_note(self):
        """Issue #211: the maintainer removed the Preview / "Checked end to end" note from every
        install page. The check records in ``hosts/<id>/checks.json`` still gate promotion."""
        for host in site_hosts(self.hosts):
            with self.subTest(host=host.id):
                self.assertNotIn('class="note note--', self.page(f"{host.id}/index.html"))

    def test_the_landing_page_links_to_every_assistant_and_counts_them(self):
        landing = self.page("index.html")
        for host in self.hosts:
            with self.subTest(host=host.id):
                self.assertIn(f'id="platform-{host.id}"', landing)
                self.assertIn(f'href="{host.id}/"', landing)
        words = {1: "one", 2: "two", 3: "three", 4: "four", 5: "five", 6: "six", 7: "seven"}
        self.assertIn(f"Same bootcamp, {words[len(self.hosts)]} AI assistants", landing)

    def test_each_install_page_offers_every_other_assistant(self):
        for host in self.hosts:
            text = self.page(f"{host.id}/index.html")
            for other in self.hosts:
                with self.subTest(page=host.id, other=other.id):
                    link = f'href="../{other.id}/"'
                    (self.assertNotIn if other.id == host.id else self.assertIn)(link, text)

    def test_every_page_installs_from_the_one_public_repository(self):
        for relative in self.files:
            if relative.endswith(".html"):
                with self.subTest(page=relative):
                    self.assertIsNone(RETIRED.search(self.page(relative)))
        for host in self.hosts:
            with self.subTest(host=host.id):
                self.assertRegex(self.page(f"{host.id}/index.html"), r"Senzing/bootcamp")

    def test_every_install_page_has_the_same_sections_in_the_same_order(self):
        outlines = {
            host.id: re.findall(r'<section[^>]*id="([^"]+)"', self.page(f"{host.id}/index.html"))
            for host in self.hosts
        }
        self.assertEqual(len({tuple(outline) for outline in outlines.values()}), 1, outlines)

    def test_the_feedback_file_is_named_the_same_for_every_assistant(self):
        for host in self.hosts:
            with self.subTest(host=host.id):
                self.assertIn("docs/feedback/SENZING_BOOTCAMP_FEEDBACK.md", self.page(f"{host.id}/index.html"))

    def test_every_install_page_states_the_python_requirement_its_package_relies_on(self):
        self.assertTrue(self.hosts, "no assistant was read")
        for host in self.hosts:
            with self.subTest(host=host.id):
                text = self.page(f"{host.id}/index.html")
                self.assertIn(PYTHON_ON_PATH, text)
                self.assertNotIn(ANY_COMMAND_NAME, text)

    def test_the_kiro_page_states_python3_on_the_path_and_no_version_floor(self):
        text = self.page("kiro/index.html")
        self.assertEqual(text.count(KIRO_PYTHON_ITEM), 1)
        self.assertNotIn("3.10 or later", text)
        self.assertNotIn(ANY_COMMAND_NAME, text)

    def test_every_install_page_lists_the_shared_before_you_start_items_in_one_order(self):
        # ⛔ (INV-488) The "Before you start" items every assistant shares are written once, in site/_install.html, and appear on every install page in one order; no fragment's site-before.html repeats one.
        self.assertTrue(self.hosts, "no assistant was read")
        for host in self.hosts:
            with self.subTest(host=host.id):
                text = self.page(f"{host.id}/index.html")
                noun = "Power" if host.id == "kiro" else "plugin"
                permission = (
                    f"<li><strong>Permission to install a {noun}.</strong> "
                    "Organization or enterprise policies can restrict installing one.</li>"
                )
                review = (
                    f"<li><strong>Review before trusting.</strong> The {noun} can run local Python commands "
                    "through its hooks. Inspect its skills, scripts and hooks first if your policy asks you to.</li>"
                )
                self.assertEqual(text.count(permission), 1)
                self.assertEqual(text.count(review), 1)
                for item in (permission, review):
                    self.assertNotIn("marketplace", item)
                    self.assertNotIn("always run", item)
                positions = [
                    text.index("<strong>Plan:</strong>"),
                    text.index("<strong>Python 3</strong>"),
                    text.index(permission),
                    text.index("<strong>Network access to the"),
                    text.index("<strong>A new, empty folder</strong>"),
                    text.index(review),
                    text.index('<span class="tag">Recommended</span>'),
                ]
                self.assertEqual(positions, sorted(positions))
                fragment = host.fragment_path("site-before.html").read_text(encoding="utf-8")
                for item in ("Permission to", "Review before trusting", "Network access", "A new, empty folder",
                             "Recommended"):
                    self.assertNotIn(item, fragment)

    def test_every_python_item_uses_the_shared_sentence(self):
        shared = (
            "The bootcamp's hooks and its graduation recap run on it. On Windows, if only <code>python</code> "
            "or <code>py</code> is installed, add a <code>python3</code> entry to the <code>PATH</code>.</li>"
        )
        for host in self.hosts:
            with self.subTest(host=host.id):
                fragment = host.fragment_path("site-before.html").read_text(encoding="utf-8")
                if host.id == "kiro":
                    self.assertIn(KIRO_PYTHON_ITEM, fragment)
                else:
                    self.assertIn(shared, fragment)
                self.assertNotIn("alias alone", fragment)

    def test_every_main_app_path_downloads_then_starts_and_signs_in(self):
        # ⛔ (INV-489) Every install page's main app path opens with "Download and install <app> from <link>." and starts the app with "Start <app> and sign in with your <account> account.", the account linked to the assistant's plans page.
        self.assertEqual(sorted(MAIN_APP_STEPS), sorted(host.id for host in self.hosts))
        for host in self.hosts:
            with self.subTest(host=host.id):
                self.assertEqual([], main_app_step_problems(host.id, self.page(f"{host.id}/index.html")))

    def test_a_reverted_start_step_is_caught(self):
        text = self.page("kiro/index.html")
        _, _, start, _ = MAIN_APP_STEPS["kiro"]
        planted = text.replace(start, "<li>Start Kiro.</li>")
        self.assertNotEqual(text, planted)
        self.assertEqual(["kiro: step 2 is not the start step"], main_app_step_problems("kiro", planted))

    def test_a_moved_download_step_is_caught(self):
        text = self.page("chatgpt/index.html")
        _, download, _, _ = MAIN_APP_STEPS["chatgpt"]
        planted = text.replace(download, "<li>Install Codex.</li>")
        self.assertNotEqual(text, planted)
        self.assertEqual(["chatgpt: step 1 is not the download step"], main_app_step_problems("chatgpt", planted))


#: Each assistant's main app path (#214): the `id` of its path block, or None where the page has
#: one path; the download step; the start step's opening; and the start step's number.
MAIN_APP_STEPS = {
    "claude": (
        "claude-desktop",
        '<li>Download and install Claude Desktop from <a href="https://claude.com/download">claude.com/download</a>.</li>',
        '<li>\n                Start Claude Desktop and sign in with your <a href="https://claude.com/pricing">Claude</a> account.',
        2,
    ),
    "kiro": (
        None,
        '<li>Download and install Kiro from <a href="https://kiro.dev">kiro.dev</a>.</li>',
        '<li>Start Kiro and sign in with your <a href="https://kiro.dev/pricing">Kiro</a> account.</li>',
        2,
    ),
    "chatgpt": (
        None,
        '<li>Download and install Codex from <a href="https://chatgpt.com/codex">chatgpt.com/codex</a>.</li>',
        '<li>Start Codex and sign in with your <a href="https://chatgpt.com/codex/pricing">ChatGPT</a> account.</li>',
        2,
    ),
    "copilot": (
        "copilot-app",
        '<li>Download and install GitHub Copilot from '
        '<a href="https://github.com/features/copilot">github.com/features/copilot</a>.</li>',
        '<li>Start GitHub Copilot and sign in with your '
        '<a href="https://github.com/features/copilot/plans">GitHub Copilot</a> account.</li>',
        2,
    ),
    "antigravity": (
        "antigravity-app",
        '<li>Download and install the Google Antigravity App from '
        '<a href="https://antigravity.google/download">antigravity.google/download</a>.</li>',
        '<li>Start the Antigravity App and sign in with your '
        '<a href="https://antigravity.google/pricing">Google Antigravity</a> account.</li>',
        # The CLI install and `agy plugin install` come before the App starts (#203).
        4,
    ),
}
STEP_TAG = re.compile(r"</?(?:ol|li)\b[^>]*>")


def top_level_steps(text, path_id):
    """The HTML of each top-level step in the path's `<ol class="steps">`, in order."""
    start = text.index(f'id="{path_id}"') if path_id else text.index('id="install"')
    start = text.index('<ol class="steps">', start)
    steps, depth, opened = [], 0, None
    for tag in STEP_TAG.finditer(text, start):
        name = tag.group(0)
        if name.startswith("<ol"):
            depth += 1
        elif name == "</ol>":
            depth -= 1
            if depth == 0:
                return steps
        elif name.startswith("<li") and depth == 1:
            opened = tag.start()
        elif name == "</li>" and depth == 1:
            steps.append(text[opened:tag.end()])
    return steps


def main_app_step_problems(host_id, text):
    path_id, download, start, number = MAIN_APP_STEPS[host_id]
    steps = top_level_steps(text, path_id)
    problems = []
    if not steps or steps[0] != download:
        problems.append(f"{host_id}: step 1 is not the download step")
    if len(steps) < number or not steps[number - 1].startswith(start):
        problems.append(f"{host_id}: step {number} is not the start step")
    return problems


if __name__ == "__main__":
    unittest.main()
