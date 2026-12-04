"""Every headless Chrome run uses a disposable profile, and a failed one says why (#112).

Enforces **INV-466** (the disposable profile) and **INV-467** (the browser's own reason),
registered by the maintainer 2026-12-04. ⚠️ It reads and runs the script with fake browsers and
**cannot** establish that a real Chrome on macOS captures with the profile (#114), nor what a real
Chrome prints when it fails.

On macOS arm64 ``capture_screenshots.py`` found Chrome, every headless capture failed with a
``path_service.cc`` error, and the helper exited 2 with no reason. Two defects, both confirmed in
code: no launch passed ``--user-data-dir``, so Chrome resolved the bootcamper's own default
profile, and every launch captured Chrome's stderr and threw it away, while the exit-2 message
told the reader to "check the browser's own error output", which they could not see.

These tests pin both halves:

* **The profile.** Every Chrome CLI argument list and the Selenium options carry
  ``--user-data-dir=<the run's folder>`` and ``--no-first-run``. ⛔ The launch sites are FOUND
  BY SCANNING the script (INV-246), as ``test_every_capture_path_requests_the_render.py`` scans
  ``url =`` assignments: a guard naming the four sites known today is blind to a fifth. The
  folder is under ``data/temp/`` in the current directory, unique per run, shared by every launch
  in the run, and gone afterwards on success, on a failed capture and when a capture raises.
* **The reason.** A Chrome CLI capture that writes no PNG puts Chrome's own reason in the exit-2
  message and the "no image for: …" line, and ``--verify-scale`` puts it in its error. Exit codes
  0, 1 and 2 keep their INV-122 meanings.

⚠️ **No browser is launched here.** ``subprocess.run`` and Selenium are replaced by fakes, so
these tests hold on a machine with no Chrome, and they cannot establish that a real Chrome on a
real Mac now captures: that is #114. Stdlib only; the script is loaded by path, never imported
from ``source/`` as a package (INV-108).

No phrase-level pattern (#112): it reads the script's Python source with `ast` and reads no prose,
so no wrapped sentence can hide from it (INV-346).

Run:  python3 -m unittest discover -s tests
"""

import ast
import contextlib
import importlib.util
import io
import os
import subprocess
import sys
import tempfile
import types
import unittest
from pathlib import Path
from unittest import mock

REPO_ROOT = Path(__file__).resolve().parent.parent
SCRIPT = REPO_ROOT / "source" / "scripts" / "capture_screenshots.py"

PROFILE_FLAG = "--user-data-dir="
FIRST_RUN_FLAG = "--no-first-run"

# What a Chrome that cannot resolve its profile prints, shaped like the macOS report.
PATH_SERVICE_ERROR = (
    "[1202/101530.123456:ERROR:path_service.cc(63)] Failed to resolve the profile directory"
)
NOISE = "[1202/101530.200000:INFO:CONSOLE(1)] \"a console line\", source: (1)"

TABBED = """<!doctype html><html><head><meta charset="utf-8"><title>Viz</title></head><body>
<nav><button id="navbtn-graph">Entity Graph</button><button id="navbtn-stats">Merge Statistics</button>
<button id="navbtn-overlap">Cross-Source</button></nav>
<section id="tab-graph">GRAPH</section><section id="tab-stats">STATS</section>
<section id="tab-overlap">OVERLAP</section>
</body></html>
"""
PLAIN = "<!doctype html><html><body><h1>Data quality</h1></body></html>\n"


def load_module():
    spec = importlib.util.spec_from_file_location("cap_profile_mod", str(SCRIPT))
    module = importlib.util.module_from_spec(spec)
    sys.modules["cap_profile_mod"] = module
    spec.loader.exec_module(module)
    return module


CAP = load_module()


# --------------------------------------------------------------------------------------------
# The scan: every launch site, found in the source, takes the profile arguments.
# --------------------------------------------------------------------------------------------

def _profile_names(func):
    """Names bound by `with _chrome_profile_args() as <name>` inside ``func``."""
    names = set()
    for node in ast.walk(func):
        if isinstance(node, ast.With):
            for item in node.items:
                call = item.context_expr
                if (isinstance(call, ast.Call) and isinstance(call.func, ast.Name)
                        and call.func.id == "_chrome_profile_args"
                        and isinstance(item.optional_vars, ast.Name)):
                    names.add(item.optional_vars.id)
    return names


def _takes_profile(container, bound):
    """Does this argument list or tuple splice in the profile arguments?"""
    for element in container.elts:
        if not isinstance(element, ast.Starred):
            continue
        value = element.value
        if isinstance(value, ast.Name) and value.id in bound:
            return True
        if "_chrome_profile_args()" in ast.unparse(value):
            return True
    return False


def launch_sites(text):
    """[(function, lineno, takes_profile)] for every Chrome launch in ``text``.

    A launch site is an argument list or tuple holding a ``--headless`` argument, or the list
    passed to ``subprocess.run`` that starts with the browser executable ``exe``. Found with
    ``ast`` so a reformatting cannot hide one.
    """
    tree = ast.parse(text)
    sites = {}
    for func in ast.walk(tree):
        if not isinstance(func, ast.FunctionDef):
            continue
        bound = _profile_names(func)
        for node in ast.walk(func):
            containers = []
            if isinstance(node, (ast.List, ast.Tuple)) and any(
                isinstance(e, ast.Constant) and isinstance(e.value, str)
                and e.value.startswith("--headless") for e in node.elts
            ):
                containers.append(node)
            if (isinstance(node, ast.Call) and ast.unparse(node.func) == "subprocess.run"
                    and node.args and isinstance(node.args[0], ast.List) and node.args[0].elts
                    and isinstance(node.args[0].elts[0], ast.Name)
                    and node.args[0].elts[0].id == "exe"):
                containers.append(node.args[0])
            for container in containers:
                sites[(func.name, container.lineno)] = _takes_profile(container, bound)
    return sorted((name, line, ok) for (name, line), ok in sites.items())


class EveryLaunchSiteTakesTheProfile(unittest.TestCase):
    def setUp(self):
        self.text = SCRIPT.read_text(encoding="utf-8")

    def test_the_scan_finds_the_launch_sites(self):
        """A scan that finds nothing would pass the test below vacuously."""
        found = launch_sites(self.text)
        names = {name for name, _line, _ok in found}
        self.assertGreaterEqual(
            len(found), 4,
            "expected at least the four launches known on 2026-12-02 (measure, capture, "
            "--verify-scale and Selenium). Fewer means the scan stopped seeing them:\n  %r"
            % (found,),
        )
        for expected in ("_measure_chrome_cli", "_capture_chrome_cli", "_scale_dom",
                         "_capture_selenium"):
            with self.subTest(site=expected):
                self.assertIn(expected, names)

    def test_every_site_takes_the_profile_arguments(self):
        offenders = ["capture_screenshots.py:%d in %s()" % (line, name)
                     for name, line, ok in launch_sites(self.text) if not ok]
        self.assertEqual(
            [], offenders,
            "a headless Chrome launch does not splice in `_chrome_profile_args()`, so Chrome "
            "resolves the bootcamper's own default profile (#112). Hold the arguments in "
            "`with _chrome_profile_args() as profile_args:` and add `*profile_args`:\n  "
            + "\n  ".join(offenders),
        )

    def test_a_site_without_the_profile_is_caught(self):
        """Negative control: drop the splice from one site and the scan must flag it."""
        self.assertIn("*profile_args,", self.text)
        mutated = self.text.replace("*profile_args,", "", 1)
        self.assertTrue(any(not ok for _n, _l, ok in launch_sites(mutated)))

    def test_a_new_launch_site_is_found(self):
        """Negative control: a fifth launch with no profile is found and flagged."""
        mutated = self.text + (
            "\n\ndef _a_fifth_launch(exe, url):\n"
            "    return subprocess.run([exe, '--headless=new', '--dump-dom', url], timeout=9)\n"
        )
        self.assertIn(("_a_fifth_launch", False),
                      {(name, ok) for name, _line, ok in launch_sites(mutated)})


# --------------------------------------------------------------------------------------------
# Fakes: no browser is launched.
# --------------------------------------------------------------------------------------------

@contextlib.contextmanager
def in_dir(path):
    saved = os.getcwd()
    os.chdir(str(path))
    try:
        yield
    finally:
        os.chdir(saved)


def flag_value(argv, flag):
    for arg in argv:
        if str(arg).startswith(flag):
            return str(arg)[len(flag):]
    return None


class FakeChrome:
    """Stands in for `subprocess.run`. Records every launch, checks the profile exists while
    Chrome "runs", and writes a PNG for the tabs in ``capture`` only."""

    def __init__(self, capture=(), stderr=b"", raise_exc=None, stdout=b""):
        self.capture = capture
        self.stderr = stderr
        self.raise_exc = raise_exc
        self.stdout = stdout
        self.launches = []

    def __call__(self, argv, **kwargs):
        profile = flag_value(argv, PROFILE_FLAG)
        self.launches.append({
            "argv": list(argv),
            "profile": profile,
            "existed": bool(profile) and Path(profile).is_dir(),
        })
        if self.raise_exc is not None:
            raise self.raise_exc
        shot = flag_value(argv, "--screenshot=")
        if shot and any(Path(shot).name.endswith("-%s.png" % slug) or Path(shot).stem == slug
                        for slug in self.capture):
            Path(shot).write_bytes(b"\x89PNG fake " + Path(shot).name.encode())
        return subprocess.CompletedProcess(argv, 0 if shot else 1, self.stdout, self.stderr)


def run_main(argv, chrome, backends=None):
    """Run `main()` with Chrome faked; return (code, stdout, stderr)."""
    out, err = io.StringIO(), io.StringIO()
    with mock.patch.object(CAP, "_chrome_exe", return_value="/fake/chrome"), \
            mock.patch.object(CAP.subprocess, "run", side_effect=chrome), \
            mock.patch.object(CAP, "_BACKENDS", backends or (CAP._capture_chrome_cli,)), \
            contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
        code = CAP.main(argv)
    return code, out.getvalue(), err.getvalue()


class _InATempProject(unittest.TestCase):
    """Each test runs with the current directory set to an empty temporary project."""

    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        self.root = Path(os.path.realpath(self._tmp.name))
        self._cwd = in_dir(self.root)
        self._cwd.__enter__()
        self.addCleanup(self._cwd.__exit__, None, None, None)
        self.page = self.root / "page.html"
        self.page.write_text(PLAIN, encoding="utf-8")
        self.tabbed = self.root / "viz.html"
        self.tabbed.write_text(TABBED, encoding="utf-8")
        self.out = self.root / "shots"

    def temp_dir(self):
        return self.root / "data" / "temp"

    def assert_profile_under_data_temp(self, profile):
        self.assertIsNotNone(profile, "the launch carried no --user-data-dir")
        self.assertEqual(self.temp_dir(), Path(os.path.realpath(profile)).parent)

    def single(self):
        return ["--html", str(self.page), "--out-dir", str(self.out), "--name", "dq", "--single"]

    def tabs(self, tabs="graph,stats,overlap"):
        return ["--html", str(self.tabbed), "--out-dir", str(self.out), "--name", "viz",
                "--tabs", tabs]


# --------------------------------------------------------------------------------------------
# Each launch carries the profile (behavior, beside the scan above).
# --------------------------------------------------------------------------------------------

class EachLaunchCarriesTheProfile(_InATempProject):

    def check(self, launch):
        self.assert_profile_under_data_temp(launch["profile"])
        self.assertIn(FIRST_RUN_FLAG, launch["argv"])
        self.assertTrue(launch["existed"], "the profile folder did not exist while Chrome ran")

    def test_the_measure_pass(self):
        chrome = FakeChrome()
        with mock.patch.object(CAP.subprocess, "run", side_effect=chrome):
            CAP._measure_chrome_cli("/fake/chrome", self.page.as_uri())
        self.assertEqual(1, len(chrome.launches))
        self.check(chrome.launches[0])

    def test_the_capture(self):
        chrome = FakeChrome()
        with mock.patch.object(CAP, "_chrome_exe", return_value="/fake/chrome"), \
                mock.patch.object(CAP.subprocess, "run", side_effect=chrome):
            CAP._capture_chrome_cli(self.page.as_uri(), self.root / "x.png")
        self.check(chrome.launches[0])

    def test_the_scale_check(self):
        chrome = FakeChrome(stdout=b"<html></html>")
        with mock.patch.object(CAP.subprocess, "run", side_effect=chrome):
            CAP._scale_dom("/fake/chrome", self.page)
        self.check(chrome.launches[0])

    def test_the_selenium_options(self):
        seen = {}

        class Options:
            def __init__(self):
                self.arguments = []

            def add_argument(self, arg):
                self.arguments.append(arg)

        def chrome(options=None):
            seen["arguments"] = list(options.arguments)
            profile = flag_value(options.arguments, PROFILE_FLAG)
            seen["existed"] = bool(profile) and Path(profile).is_dir()
            raise RuntimeError("no driver here")

        selenium = types.ModuleType("selenium")
        webdriver = types.ModuleType("selenium.webdriver")
        webdriver.Chrome = chrome
        chrome_pkg = types.ModuleType("selenium.webdriver.chrome")
        options = types.ModuleType("selenium.webdriver.chrome.options")
        options.Options = Options
        selenium.webdriver = webdriver
        webdriver.chrome = chrome_pkg
        chrome_pkg.options = options
        fakes = {"selenium": selenium, "selenium.webdriver": webdriver,
                 "selenium.webdriver.chrome": chrome_pkg,
                 "selenium.webdriver.chrome.options": options}
        with mock.patch.dict(sys.modules, fakes):
            self.assertFalse(CAP._capture_selenium(self.page.as_uri(), self.root / "x.png"))
        self.assert_profile_under_data_temp(flag_value(seen["arguments"], PROFILE_FLAG))
        self.assertIn(FIRST_RUN_FLAG, seen["arguments"])
        self.assertIn("--headless=new", seen["arguments"])
        self.assertTrue(seen["existed"])
        self.assertFalse(self.temp_dir().exists(), "a launch outside a run left its folder behind")

    def test_a_launch_outside_a_run_cleans_up_after_itself(self):
        chrome = FakeChrome(stdout=b"<html></html>")
        with mock.patch.object(CAP.subprocess, "run", side_effect=chrome):
            CAP._scale_dom("/fake/chrome", self.page)
        self.assertFalse(Path(chrome.launches[0]["profile"]).exists())
        self.assertFalse((self.root / "data").exists(),
                         "the folders made on the way to the profile were left behind")


# --------------------------------------------------------------------------------------------
# The folder's lifetime across one run.
# --------------------------------------------------------------------------------------------

class TheProfileLivesForOneRun(_InATempProject):

    def test_success_shares_one_folder_and_removes_it(self):
        chrome = FakeChrome(capture=("dq",))
        code, out, _err = run_main(self.single(), chrome)
        self.assertEqual(0, code)
        self.assertIn("dq.png", out)
        self.assertEqual(2, len(chrome.launches), "expected the measure pass and the capture")
        profiles = {launch["profile"] for launch in chrome.launches}
        self.assertEqual(1, len(profiles), "every launch in one run must share one folder")
        profile = profiles.pop()
        self.assert_profile_under_data_temp(profile)
        self.assertFalse(Path(profile).exists(), "the profile folder outlived the run")
        self.assertFalse((self.root / "data").exists())

    def test_each_run_gets_its_own_folder(self):
        first, second = FakeChrome(capture=("dq",)), FakeChrome(capture=("dq",))
        run_main(self.single(), first)
        run_main(self.single(), second)
        self.assertNotEqual(first.launches[0]["profile"], second.launches[0]["profile"])

    def test_a_failed_capture_removes_it(self):
        chrome = FakeChrome(stderr=PATH_SERVICE_ERROR.encode())
        code, _out, _err = run_main(self.single(), chrome)
        self.assertEqual(2, code)
        self.assertFalse(Path(chrome.launches[0]["profile"]).exists())
        self.assertFalse((self.root / "data").exists())

    def test_a_capture_that_raises_removes_it(self):
        made = {}

        def raising_backend(url, out):
            made["args"] = CAP._profile_args()
            raise RuntimeError("a backend blew up")

        with self.assertRaises(RuntimeError):
            run_main(self.single(), FakeChrome(), backends=(raising_backend,))
        profile = flag_value(made["args"], PROFILE_FLAG)
        self.assert_profile_under_data_temp(profile)
        self.assertFalse(Path(profile).exists(), "the profile outlived a run that raised")

    def test_a_projects_own_data_temp_is_kept(self):
        self.temp_dir().mkdir(parents=True)
        keep = self.temp_dir() / "keep.txt"
        keep.write_text("mine", encoding="utf-8")
        chrome = FakeChrome(capture=("dq",))
        self.assertEqual(0, run_main(self.single(), chrome)[0])
        self.assertTrue(keep.is_file())
        self.assertEqual(["keep.txt"], sorted(p.name for p in self.temp_dir().iterdir()))

    def test_an_uncreatable_data_temp_continues_without_the_profile(self):
        (self.root / "data").write_text("a file where the folder should be", encoding="utf-8")
        chrome = FakeChrome(capture=("dq",))
        code, out, err = run_main(self.single(), chrome)
        self.assertEqual(0, code, "capture is best-effort (INV-122): the run goes on")
        self.assertIn("dq.png", out)
        for launch in chrome.launches:
            self.assertIsNone(launch["profile"])
            self.assertIn(FIRST_RUN_FLAG, launch["argv"])
        self.assertEqual(1, err.count("could not create a disposable browser profile"),
                         "say so once per run, not once per launch:\n" + err)
        self.assertIn("without --user-data-dir", err)

    def test_a_failed_removal_warns_once_and_keeps_the_exit_code(self):
        real_rmtree = CAP.shutil.rmtree
        chrome = FakeChrome(capture=("dq",))
        with mock.patch.object(CAP, "_PROFILE_REMOVE_PAUSE_S", 0), \
                mock.patch.object(CAP.shutil, "rmtree",
                                  side_effect=PermissionError("held by another process")):
            code, _out, err = run_main(self.single(), chrome)
        profile = chrome.launches[0]["profile"]
        self.addCleanup(real_rmtree, profile, True)
        self.assertEqual(0, code)
        self.assertEqual(1, err.count("could not remove the temporary browser profile"), err)
        self.assertIn(profile, err)


# --------------------------------------------------------------------------------------------
# The reason.
# --------------------------------------------------------------------------------------------

class TheReasonIsChromesOwnLine(unittest.TestCase):

    def test_the_last_error_or_fatal_line_wins(self):
        stderr = "\n".join(["[x:ERROR:first.cc] first", PATH_SERVICE_ERROR, NOISE, ""])
        self.assertEqual(PATH_SERVICE_ERROR, CAP._chrome_reason(stderr.encode()))
        self.assertEqual("[y:FATAL:z.cc] dead", CAP._chrome_reason(b"[x:ERROR:a.cc] a\n[y:FATAL:z.cc] dead\nok"))

    def test_without_one_the_last_non_empty_line(self):
        self.assertEqual("last words", CAP._chrome_reason(b"first\nlast words\n\n  \n"))

    def test_it_is_cut_to_about_300_characters(self):
        reason = CAP._chrome_reason(("[x:ERROR:a.cc] " + "y" * 900).encode())
        self.assertLessEqual(len(reason), 300)
        self.assertTrue(reason.startswith("[x:ERROR:a.cc] y"))

    def test_empty_stderr_is_said_in_words(self):
        for empty in (b"", b"\n  \n", None, mock.MagicMock()):
            with self.subTest(stderr=empty):
                self.assertIn("printed no error output", CAP._chrome_reason(empty))


class AFailedCaptureSaysWhy(_InATempProject):

    def test_the_exit_two_message_carries_the_reason(self):
        chrome = FakeChrome(stderr=("\n".join([PATH_SERVICE_ERROR, NOISE])).encode())
        code, _out, err = run_main(self.single(), chrome)
        self.assertEqual(2, code, "a found browser that wrote nothing still exits 2 (INV-122)")
        self.assertIn("A browser was found (/fake/chrome)", err)
        self.assertIn("The browser's reason: " + PATH_SERVICE_ERROR, err)
        self.assertNotIn("check the browser's own error output", err,
                         "the message must not send the reader to output they cannot see")

    def test_a_timeout_is_said_in_words(self):
        chrome = FakeChrome(raise_exc=subprocess.TimeoutExpired("chrome", 90))
        code, _out, err = run_main(self.single(), chrome)
        self.assertEqual(2, code)
        self.assertIn("The browser's reason: timed out after 90 s", err)

    def test_empty_stderr_is_said_in_words(self):
        code, _out, err = run_main(self.single(), FakeChrome(stderr=b""))
        self.assertEqual(2, code)
        self.assertIn("The browser's reason: the browser printed no error output", err)

    def test_the_no_image_line_carries_the_reason_once(self):
        """Two tabs fail for the same reason: it is printed once, and the run exits 0."""
        chrome = FakeChrome(capture=("entity-graph",), stderr=PATH_SERVICE_ERROR.encode())
        code, out, err = run_main(self.tabs(), chrome)
        self.assertEqual(0, code, "a partial capture keeps exit 0 (INV-122)")
        self.assertIn("viz-entity-graph.png", out)
        line = [l for l in err.splitlines() if "no image for:" in l]
        self.assertEqual(1, len(line), err)
        self.assertIn("Captured 1/3 tabs; no image for: stats, overlap.", line[0])
        self.assertEqual(1, line[0].count(PATH_SERVICE_ERROR), line[0])

    def test_different_reasons_are_each_kept(self):
        reasons = {"merge-statistics": b"[a:ERROR:gpu.cc] stats broke",
                   "cross-source": b"[b:FATAL:net.cc] overlap broke"}

        class Split(FakeChrome):
            def __call__(self, argv, **kwargs):
                shot = flag_value(argv, "--screenshot=") or ""
                for slug, text in reasons.items():
                    if shot.endswith("-%s.png" % slug):
                        self.stderr = text
                return super().__call__(argv, **kwargs)

        code, _out, err = run_main(self.tabs(), Split(capture=("entity-graph",)))
        self.assertEqual(0, code)
        line = [l for l in err.splitlines() if "no image for:" in l][0]
        self.assertIn("stats: [a:ERROR:gpu.cc] stats broke", line)
        self.assertIn("overlap: [b:FATAL:net.cc] overlap broke", line)


class TheScaleCheckSaysWhy(_InATempProject):

    def scale(self, chrome):
        return run_main(["--html", str(self.page), "--verify-scale"], chrome)

    def test_a_failed_browser_run_reports_the_reason(self):
        code, out, _err = self.scale(FakeChrome(stderr=PATH_SERVICE_ERROR.encode()))
        self.assertEqual(CAP.SCALE_EXIT_NOT_EXERCISED, code, "a failed run is never a pass")
        rows = [l for l in out.splitlines() if l.startswith("scale-check:")]
        self.assertTrue(rows)
        for row in rows:
            self.assertIn("The browser's reason: " + PATH_SERVICE_ERROR, row)

    def test_a_timeout_reports_600_seconds(self):
        code, out, _err = self.scale(
            FakeChrome(raise_exc=subprocess.TimeoutExpired("chrome", 600)))
        self.assertEqual(CAP.SCALE_EXIT_NOT_EXERCISED, code)
        self.assertIn("timed out after 600 s", out)

    def test_the_profile_is_used_and_removed(self):
        chrome = FakeChrome(stderr=PATH_SERVICE_ERROR.encode())
        self.scale(chrome)
        self.assert_profile_under_data_temp(chrome.launches[0]["profile"])
        self.assertFalse((self.root / "data").exists())


if __name__ == "__main__":
    unittest.main()
