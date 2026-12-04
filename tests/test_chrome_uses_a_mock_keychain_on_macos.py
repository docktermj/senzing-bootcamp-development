"""Every Chrome launch on macOS passes ``--use-mock-keychain`` (#132).

Enforces **INV-469**, registered by the maintainer 2026-12-04. ⚠️ It finds the launch sites by
scanning and **cannot** establish that the flag prevents every keychain stall on a real Mac.

Headless Chrome on macOS can block on the login keychain, most visibly when ``HOME`` is an
empty or test directory, as in the local CI mirror: a full-suite run under an empty ``HOME``
hung with a half-built profile left in ``data/temp/`` (#128). ``_chrome_platform_args()`` in
``capture_screenshots.py`` returns the flag on macOS and nothing elsewhere, and every launch
takes its arguments from it.

⚠️ **Playwright is a launch site too.** ``p.chromium.launch()`` carries no ``--headless``
argument, so the scan in ``test_chrome_runs_on_a_disposable_profile.py`` cannot see it. This
scan adds ``.launch(`` calls, and Playwright gets the flag explicitly through ``args=`` rather
than through a library default this repository cannot test.

Stdlib only. The script is loaded by path; nothing under ``source/`` is imported as a package
(INV-108).

Run:  python3 -m unittest discover -s tests
"""

import ast
import importlib.util
import sys
import unittest
from pathlib import Path
from unittest import mock

REPO_ROOT = Path(__file__).resolve().parent.parent
SCRIPTS = REPO_ROOT / "source" / "scripts"
SCRIPT = SCRIPTS / "capture_screenshots.py"
HELPER = "_chrome_platform_args"
FLAG = "--use-mock-keychain"


def load_module():
    spec = importlib.util.spec_from_file_location("cap_keychain_mod", str(SCRIPT))
    module = importlib.util.module_from_spec(spec)
    sys.modules["cap_keychain_mod"] = module
    spec.loader.exec_module(module)
    return module


CAP = load_module()


def _uses_helper(node):
    return (HELPER + "()") in ast.unparse(node)


def launch_sites(text):
    """[(function, lineno, uses_helper)] for every Chrome launch in ``text``.

    A launch site is an argument list or tuple holding a ``--headless`` argument, a call to a
    ``.launch(`` method (Playwright), or a ``ChromeOptions(`` call (Selenium's other spelling).
    Found with ``ast`` so a reformatting cannot hide one.
    """
    tree = ast.parse(text)
    sites = {}
    for func in ast.walk(tree):
        if not isinstance(func, ast.FunctionDef):
            continue
        for node in ast.walk(func):
            if isinstance(node, (ast.List, ast.Tuple)) and any(
                isinstance(e, ast.Constant) and isinstance(e.value, str)
                and e.value.startswith("--headless") for e in node.elts
            ):
                sites[(func.name, node.lineno)] = _uses_helper(node)
            elif isinstance(node, ast.Call) and (
                (isinstance(node.func, ast.Attribute) and node.func.attr == "launch")
                or ast.unparse(node.func).endswith("ChromeOptions")
            ):
                sites[(func.name, node.lineno)] = _uses_helper(node)
    return sorted((name, line, ok) for (name, line), ok in sites.items())


class TheHelperIsPlatformSpecific(unittest.TestCase):
    def test_macos_gets_the_mock_keychain(self):
        with mock.patch.object(CAP.sys, "platform", "darwin"):
            self.assertEqual([FLAG], CAP._chrome_platform_args())

    def test_linux_gets_nothing(self):
        with mock.patch.object(CAP.sys, "platform", "linux"):
            self.assertEqual([], CAP._chrome_platform_args())

    def test_windows_gets_nothing(self):
        with mock.patch.object(CAP.sys, "platform", "win32"):
            self.assertEqual([], CAP._chrome_platform_args())


class EveryLaunchSiteUsesTheHelper(unittest.TestCase):
    def setUp(self):
        self.text = SCRIPT.read_text(encoding="utf-8")

    def test_the_scan_finds_every_known_launch(self):
        """A scan that finds nothing would pass the test below vacuously."""
        names = {name for name, _line, _ok in launch_sites(self.text)}
        for expected in ("_capture_playwright", "_capture_selenium", "_measure_chrome_cli",
                         "_capture_chrome_cli", "_scale_dom"):
            with self.subTest(site=expected):
                self.assertIn(expected, names)

    def test_every_site_uses_the_helper(self):
        offenders = []
        for path in sorted(SCRIPTS.glob("*.py")):
            for name, line, ok in launch_sites(path.read_text(encoding="utf-8")):
                if not ok:
                    offenders.append("%s:%d in %s()" % (path.name, line, name))
        self.assertEqual(
            [], offenders,
            "a Chrome launch does not take `%s()`, so on macOS it can block on the login "
            "keychain (#132). Splice `*%s()` into its arguments, or pass "
            "`args=%s()` to Playwright:\n  " % (HELPER, HELPER, HELPER)
            + "\n  ".join(offenders),
        )

    def test_a_site_without_the_helper_is_caught(self):
        """Negative control: drop the splice from one command line and the scan flags it."""
        splice = "*_chrome_platform_args(),"
        self.assertIn(splice, self.text)
        mutated = self.text.replace(splice, "", 1)
        self.assertTrue(any(not ok for _n, _l, ok in launch_sites(mutated)))

    def test_playwright_without_the_helper_is_caught(self):
        """Negative control: a bare `launch()` is a launch site, not invisible."""
        mutated = self.text.replace("p.chromium.launch(args=_chrome_platform_args())",
                                    "p.chromium.launch()", 1)
        self.assertNotEqual(self.text, mutated)
        self.assertIn(("_capture_playwright", False),
                      {(name, ok) for name, _line, ok in launch_sites(mutated)})

    def test_a_planted_launch_is_found(self):
        """Negative control: a new launch that skips the helper is found and flagged."""
        mutated = self.text + (
            "\n\ndef _a_planted_launch(exe, url):\n"
            "    return subprocess.run([exe, '--headless=new', '--dump-dom', url], timeout=9)\n"
        )
        self.assertIn(("_a_planted_launch", False),
                      {(name, ok) for name, _line, ok in launch_sites(mutated)})


if __name__ == "__main__":
    unittest.main()
