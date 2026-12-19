"""One Antigravity package serves the App and the CLI, and the page says where hooks run.

Google Antigravity runs a plugin in the Antigravity App and the Antigravity CLI from one plugin
format. Issue #178 made the bootcamp support its interfaces from the one `antigravity` package;
#226 dropped the Antigravity IDE, so the page now offers the App first, then the CLI. These checks
hold what those changes state:

- **One package.** Exactly one host profile is an Antigravity one, so no second Antigravity
  package or install page can appear beside it.
- **A path for each interface, App first.** The built Antigravity install page has a path, with
  steps, for the App and then the CLI, and both install the plugin with
  `agy plugin install https://github.com/Senzing/bootcamp` (#203, #226). No path, link or
  sentence on the page names the Antigravity IDE.
- **The CLI starts on the bootcamp's model.** The CLI path starts `agy --model <ID>`, the ID
  rendered from `model_cli_id` in `hosts/antigravity/host.json`, never typed in the fragment.
  This enforces INV-428's dated correction of 2026-12-18 (#226), registered that day; it
  cannot establish that the ID names a model the CLI offers.
- **Where hooks run.** The page says the bundled hooks run in the CLI and the App.
- **No hook file in the project.** The built onboarding text forbids writing a hook file into
  the bootcamper's project.

⛔ **(INV-482) Where an interface runs no hooks from the package, the bootcamp relies on the
written safeguards and writes no hook file into the bootcamper's project; the install page says
where the bundled hooks run.** These checks read the built page and the built onboarding text
only: they cannot establish what a real interface runs, or that a live guide obeys the rule,
which only `dry-run` phase 3 can observe.

Each check is a function of text, and the negative controls feed it planted text.

What these checks cannot establish: that any of the steps work. Only a record in
`hosts/antigravity/checks.json` shows that, for the path and the steps it names.

Source issues: #178, #203, #226.

Run:  python3 -m unittest discover -s tests
"""
import json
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
HOST_JSON = REPO_ROOT / "hosts" / HOST / "host.json"
INSTALL_SOURCE = REPO_ROOT / "hosts" / HOST / "fragments" / "site-install.html"
APP_INSTALL = "agy plugin install https://github.com/Senzing/bootcamp"
ONBOARDING = Path("skills") / "bootcamp-onboarding" / "onboarding-flow.md"

#: Each interface's path on the page, in page order: its `id`, and the text its steps must hold.
PATHS = {
    "antigravity-app": ("Antigravity App", APP_INSTALL),
    "antigravity-cli": ("Antigravity CLI", APP_INSTALL),
}

HOOKS_SENTENCE = re.compile(r"bundled hooks run in the Antigravity CLI and the Antigravity App\.")
CLI_START = "agy --model {{host.model_cli_id}}"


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


def path_order(page):
    """The ids of the page's paths, in the order the page gives them."""
    return re.findall(r'<div class="path" id="([^"]+)">', page)


def names_the_ide(page):
    return "Antigravity IDE" in page or "antigravity-ide" in page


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

    def test_the_app_path_comes_first_then_the_cli(self):
        self.assertEqual(list(PATHS), path_order(self.page))

    def test_a_reordered_page_is_caught(self):
        app, cli = path_block(self.page, "antigravity-app"), path_block(self.page, "antigravity-cli")
        planted = self.page.replace(app, "\x00").replace(cli, app).replace("\x00", cli)
        planted = planted.replace('id="antigravity-app"', 'id="\x01"').replace(
            'id="antigravity-cli"', 'id="antigravity-app"').replace('id="\x01"', 'id="antigravity-cli"')
        self.assertNotEqual(list(PATHS), path_order(planted))

    def test_the_page_never_names_the_ide(self):
        self.assertFalse(names_the_ide(self.page))

    def test_a_page_that_names_the_ide_is_caught(self):
        self.assertTrue(names_the_ide(self.page.replace("Antigravity CLI</h3>", "Antigravity IDE</h3>", 1)))

    def test_a_missing_path_is_caught(self):
        planted = self.page.replace('id="antigravity-cli"', 'id="antigravity-terminal"')
        self.assertEqual(["antigravity-cli: no path"], path_problems(planted))

    def test_an_app_path_without_the_install_command_is_caught(self):
        block = path_block(self.page, "antigravity-app")
        planted = self.page.replace(block, block.replace(APP_INSTALL, "agy plugin install ./bootcamp"))
        self.assertEqual(["antigravity-app: no " + APP_INSTALL], path_problems(planted))

    def test_a_cli_path_that_installs_from_a_clone_is_caught(self):
        block = path_block(self.page, "antigravity-cli")
        planted = self.page.replace(block, block.replace(APP_INSTALL, "agy plugin install ./senzing-bootcamp-plugins"))
        self.assertEqual(["antigravity-cli: no " + APP_INSTALL], path_problems(planted))

    def test_the_cli_starts_on_the_model_id_from_host_json(self):
        model_id = json.loads(HOST_JSON.read_text(encoding="utf-8"))["vars"]["model_cli_id"]
        self.assertIn(CLI_START, INSTALL_SOURCE.read_text(encoding="utf-8"))
        self.assertIn("agy --model " + model_id, path_block(self.page, "antigravity-cli"))
        self.assertNotIn(model_id, INSTALL_SOURCE.read_text(encoding="utf-8"))

    def test_the_page_says_where_the_hooks_run(self):
        self.assertTrue(says_where_hooks_run(self.page))

    def test_a_page_that_drops_where_hooks_run_is_caught(self):
        planted = self.page.replace("run in the Antigravity CLI and the Antigravity App.", "run in the Antigravity CLI.")
        self.assertFalse(says_where_hooks_run(planted))

    def test_the_package_forbids_a_hook_file_in_the_project(self):
        self.assertIn("never write a hook file into the bootcamper's project", self.onboarding)


if __name__ == "__main__":
    unittest.main()
