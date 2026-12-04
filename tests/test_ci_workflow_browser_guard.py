"""⛔ **(INV-472) Every CI leg proves it found a browser before the suite runs (#131).**

Enforces **INV-472**, registered by the maintainer 2026-12-04. ⚠️ It reads the workflow as text and
**cannot** show that the runner has a browser or that the step passed; each CI run's log shows that.

Eight test files skip their browser classes with `@skipUnless(has_browser())`, where
`has_browser()` is `capture_screenshots._chrome_exe() is not None`. A skip is silent in the
suite's output, so a runner image that dropped its browser, or a lookup that stopped matching
it, would turn every browser test into a skip while CI still reported green. #128 assumed CI
had no browser at all; GitHub's `ubuntu-latest` image ships Chrome, Chromium and Edge, but no
log proved the tests found one.

The step "Confirm a headless browser is found" in `.github/workflows/test-suite.yaml` closes
that gap. This file keeps it there and keeps it honest: it runs in both legs, before the suite,
looks the browser up exactly as the tests do, prints the path and its `--version`, and fails
the job through `::error::` when nothing is found or the browser will not run.

⚠️ Like `test_ci_workflow_guards_the_fpdf2_matrix.py`, this reads the workflow as TEXT (stdlib
only, INV-108). It does not establish that the runner has a browser or that the step passed:
the step's own log on each CI run shows that.

Source issue: #131.

No phrase-level pattern (#131): its reads are of a YAML workflow and of
`capture_screenshots.py`, a Python module, not of Markdown prose (INV-346).

Run:  python3 -m unittest discover -s tests
"""
import re
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
TEST_WORKFLOW = REPO_ROOT / ".github" / "workflows" / "test-suite.yaml"
CAPTURE = REPO_ROOT / "source" / "scripts" / "capture_screenshots.py"

STEP_NAME = "Confirm a headless browser is found"
SUITE_STEP = "Run the test suite"


def step_names():
    return re.findall(r"^\s+- name:\s*(.+?)\s*$", TEST_WORKFLOW.read_text(encoding="utf-8"), re.M)


def step(name):
    """The text of the step called `name`, up to the next step."""
    for part in re.split(r"\n\s+- name:", TEST_WORKFLOW.read_text(encoding="utf-8"))[1:]:
        if part.split("\n", 1)[0].strip() == name:
            return part
    return None


class TheBrowserStepExists(unittest.TestCase):
    def test_the_step_is_in_the_workflow(self):
        self.assertIsNotNone(step(STEP_NAME), "no step named %r in %s" % (STEP_NAME, TEST_WORKFLOW))

    def test_it_runs_in_both_legs(self):
        self.assertNotRegex(step(STEP_NAME) or "", r"(?m)^\s+if:",
                            "an `if:` would limit the browser check to one fpdf2 leg")

    def test_it_runs_before_the_suite(self):
        names = step_names()
        self.assertIn(STEP_NAME, names)
        self.assertIn(SUITE_STEP, names)
        self.assertLess(names.index(STEP_NAME), names.index(SUITE_STEP))


class ItLooksTheBrowserUpAsTheTestsDo(unittest.TestCase):
    def setUp(self):
        self.text = step(STEP_NAME) or ""

    def test_it_loads_capture_screenshots_from_its_path(self):
        self.assertIn("source/scripts/capture_screenshots.py", self.text)
        self.assertIn("spec_from_file_location", self.text)

    def test_it_calls_the_same_lookup_the_tests_gate_on(self):
        self.assertIn("_chrome_exe()", self.text)

    def test_the_lookup_still_exists_in_the_script(self):
        self.assertIn("def _chrome_exe(", CAPTURE.read_text(encoding="utf-8"))


class ItFailsLoudlyAndRecordsTheBrowser(unittest.TestCase):
    def setUp(self):
        self.text = step(STEP_NAME) or ""

    def test_it_declares_bash(self):
        self.assertRegex(self.text, r"(?m)^\s+shell:\s*bash\s*$")

    def test_no_browser_is_an_error(self):
        self.assertRegex(self.text, r'if \[ -z "\$browser" \]; then\s+echo "::error::')
        self.assertIn("exit 1", self.text)

    def test_it_prints_the_path_and_version(self):
        self.assertIn('echo "Browser: $browser"', self.text)
        self.assertIn('"$browser" --version', self.text)

    def test_a_browser_that_will_not_run_is_an_error(self):
        self.assertRegex(self.text, r'if ! "\$browser" --version; then\s+echo "::error::')

    def test_it_adds_no_action(self):
        self.assertNotRegex(self.text, r"(?m)^\s+uses:")


if __name__ == "__main__":
    unittest.main()
