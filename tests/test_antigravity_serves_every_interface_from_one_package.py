"""One Antigravity package serves the CLI, the IDE and the App, and the page says where hooks run.

Google Antigravity runs a plugin in three interfaces from one plugin format: the Antigravity CLI,
the Antigravity IDE and the Antigravity App. The IDE has no install command and runs no hooks
from a plugin; the CLI and the App run the bundled ones. Issue #178 made the bootcamp support all
three from the one `antigravity` package, and these checks hold what that change states:

- **One package.** Exactly one host profile is an Antigravity one, so no second Antigravity
  package or install page can appear beside it.
- **A path for each interface.** The built Antigravity install page has a path, with steps, for
  the CLI, the IDE and the App. The IDE path copies the plugin into the global plugins folder,
  `~/.gemini/config/plugins/`, because the IDE has no install command. The CLI and App paths
  install it with `agy plugin install`; the App's from the repository URL (#203).
- **Where hooks run.** The page says the bundled hooks run in the CLI and the App and not in
  the IDE.
- **No hook file in the project.** In the IDE the bootcamp relies on the written safeguards in
  `host-rules.md`; the built onboarding text says so and forbids writing a hook file into the
  bootcamper's project in their place.

⛔ **(INV-482) Where an interface runs no hooks from the package, the bootcamp relies on the
written safeguards and writes no hook file into the bootcamper's project; the install page says
where the bundled hooks run.** These checks read the built page and the built onboarding text
only: they cannot establish what a real interface runs, or that a live guide obeys the rule,
which only `dry-run` phase 3 can observe.

Each check is a function of text, and the negative controls feed it planted text.

What these checks cannot establish: that any of the steps work. Only a record in
`hosts/antigravity/checks.json` shows that, for the path and the steps it names.

Source issues: #178, #203.

Run:  python3 -m unittest discover -s tests
"""
import re
import sys
import tempfile
import unittest
from pathlib import Path

from _built import built  # the Antigravity package, built from the current files

REPO_ROOT = Path(__file__).resolve().parents[1]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from tools.bootcamp_build.model import SOURCE_DIR, host_ids, load_declaration, load_hosts  # noqa: E402
from tools.bootcamp_build.site import build_site  # noqa: E402

HOST = "antigravity"
SITE_DIR = REPO_ROOT / "site"
GLOBAL_FOLDER = "~/.gemini/config/plugins/"
APP_INSTALL = "agy plugin install https://github.com/Senzing/bootcamp"
ONBOARDING = Path("skills") / "bootcamp-onboarding" / "onboarding-flow.md"

#: Each interface's path on the page: its `id`, and the text its steps must hold.
PATHS = {
    "antigravity-cli": ("Antigravity CLI", "agy plugin install"),
    "antigravity-ide": ("Antigravity IDE", GLOBAL_FOLDER),
    "antigravity-app": ("Antigravity App", APP_INSTALL),
}

HOOKS_SENTENCE = re.compile(
    r"bundled hooks run in the Antigravity CLI and the Antigravity App\. "
    r"They do not run in the Antigravity IDE")


def collapse(text):
    return re.sub(r"\s+", " ", text).strip()


def path_block(page, path_id):
    """The markup of `<div class="path" id="...">`, up to the next path or the end of the list."""
    match = re.search(r'<div class="path" id="%s">(.*?)(?=<div class="path" id=|<p class="after-steps"|</section>)'
                      % re.escape(path_id), page, re.S)
    return match.group(1) if match else ""


def path_problems(page):
    """Each interface whose path is missing, has no heading by its name, or lacks its route."""
    problems = []
    for path_id, (name, route) in PATHS.items():
        block = path_block(page, path_id)
        if not block:
            problems.append(path_id + ": no path")
            continue
        if "<h3>%s</h3>" % name not in block:
            problems.append(path_id + ": no heading " + name)
        if '<ol class="steps">' not in block:
            problems.append(path_id + ": no steps")
        if route not in block:
            problems.append(path_id + ": no " + route)
    return problems


def says_where_hooks_run(page):
    return bool(HOOKS_SENTENCE.search(collapse(re.sub(r"<[^>]+>", " ", page))))


class OnePackageServesEveryInterface(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        with tempfile.TemporaryDirectory() as scratch:
            out = Path(scratch) / "site"
            build_site(SITE_DIR, load_hosts(), load_declaration(SOURCE_DIR), out)
            cls.page = (out / HOST / "index.html").read_text(encoding="utf-8")
        cls.onboarding = collapse((built(HOST) / ONBOARDING).read_text(encoding="utf-8"))

    def test_one_antigravity_host(self):
        self.assertEqual([HOST], [host for host in host_ids() if "antigravity" in host])

    def test_the_page_has_a_path_for_each_interface(self):
        self.assertEqual([], path_problems(self.page))

    def test_a_missing_path_is_caught(self):
        planted = self.page.replace('id="antigravity-ide"', 'id="antigravity-editor"')
        self.assertEqual(["antigravity-ide: no path"], path_problems(planted))

    def test_a_path_without_the_folder_route_is_caught(self):
        block = path_block(self.page, "antigravity-ide")
        planted = self.page.replace(block, block.replace(GLOBAL_FOLDER, "~/elsewhere/"))
        self.assertEqual(["antigravity-ide: no " + GLOBAL_FOLDER], path_problems(planted))

    def test_an_app_path_without_the_install_command_is_caught(self):
        block = path_block(self.page, "antigravity-app")
        planted = self.page.replace(block, block.replace(APP_INSTALL, "agy plugin install ./bootcamp"))
        self.assertEqual(["antigravity-app: no " + APP_INSTALL], path_problems(planted))

    def test_the_page_says_where_the_hooks_run(self):
        self.assertTrue(says_where_hooks_run(self.page))

    def test_a_page_that_says_hooks_run_everywhere_is_caught(self):
        planted = self.page.replace("They do not run in the Antigravity IDE", "They also run in the Antigravity IDE")
        self.assertFalse(says_where_hooks_run(planted))

    def test_the_package_forbids_a_hook_file_in_the_project(self):
        self.assertIn("not in the Antigravity IDE", self.onboarding)
        self.assertIn("never write a hook file into the bootcamper's project", self.onboarding)


if __name__ == "__main__":
    unittest.main()
