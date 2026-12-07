"""Project setup creates the five project directories, with one command, before any file write (#152).

Enforces **INV-478**, registered by the maintainer 2026-12-07. ⚠️ It reads `source/`; it **cannot**
see that a live guide runs the command first, or that the PowerShell form behaves so on Windows
PowerShell 5.1. Only a recorded run on a real assistant would show that.

Starting the bootcamp in an empty folder, the first writes of `config/bootcamp_preferences.yaml`
and `config/bootcamp_progress.json` failed with "Parent directory does not exist": the agent's
file tool did not create the missing parent, and "1. Project setup" described the directories in
prose, with no command, so the model wrote the config files first. It then ran `mkdir -p` and
retried, which worked, but setup opened with two failed tool calls and depended on the model
recovering.

These tests read `source/`, so they hold for every assistant's package: the step carries no host
marker, and the same command and failure rule ship to each.

1. **One command, both platforms.** Step 1 of "1. Project setup" holds one POSIX command and one
   Windows PowerShell command, each naming all five directories in one call, and each succeeding
   when a directory already exists (`mkdir -p`, `New-Item -Force`).
2. **The order.** The directory command, and the instruction to confirm it succeeded, come before
   the step that writes the config files, and that step is conditioned on step 1's success.
3. **The failure rule** (spec revision 2): one retry, then stop setup, write no config file, and
   tell the bootcamper in plain words what failed.

Each check returns its problems, and a negative control feeds it broken text and sees it
reported.

It does **not** establish that a live guide runs the command first, or that the PowerShell form
behaves as described on Windows PowerShell 5.1: no assistant and no Windows host runs in this
suite. A real run is recorded in `hosts/<assistant>/checks.json` only when it happened.

Run:  python3 -m unittest discover -s tests
"""
import re
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
ONBOARDING = REPO_ROOT / "source" / "skills" / "bootcamp-onboarding" / "onboarding-flow.md"

DIRECTORIES = ("src", "data", "docs", "config", "database")
CONFIG_FILES = ("config/bootcamp_progress.json", "config/bootcamp_preferences.yaml")
FENCE = re.compile(r"^\s*```(\w*)\s*$")


def read(path):
    return path.read_text(encoding="utf-8")


def squash(text):
    return re.sub(r"\s+", " ", text)


def project_setup_section(text):
    start = text.index("## 1. Project setup")
    end = text.index("## 2. Prerequisite check", start)
    return text[start:end]


def fenced_commands(section):
    """``[(lang, offset, body)]`` for each fenced block in ``section``, in order."""
    out, lines, i = [], section.split("\n"), 0
    starts = []
    pos = 0
    for line in lines:
        starts.append(pos)
        pos += len(line) + 1
    while i < len(lines):
        mark = FENCE.match(lines[i])
        if mark and mark.group(1):
            j = i + 1
            while j < len(lines) and not FENCE.match(lines[j]):
                j += 1
            out.append((mark.group(1).lower(), starts[i],
                        " ".join(line.strip() for line in lines[i + 1:j]).strip()))
            i = j + 1
        else:
            i += 1
    return out


def command_problems(section):
    """The POSIX and PowerShell commands exist, name all five directories, and tolerate existing ones."""
    problems = []
    blocks = {lang: body for lang, _, body in fenced_commands(section)}
    posix = blocks.get("bash") or blocks.get("sh")
    powershell = blocks.get("powershell")
    if posix is None:
        problems.append("no POSIX (bash/sh) command in project setup")
    elif not re.fullmatch(r"mkdir -p " + " ".join(DIRECTORIES), posix):
        problems.append("the POSIX command is not one `mkdir -p` of all five directories: %r" % posix)
    if powershell is None:
        problems.append("no Windows PowerShell command in project setup")
    else:
        if not re.search(r"\bNew-Item\b.*-ItemType Directory", powershell):
            problems.append("the PowerShell command does not create directories with New-Item")
        if "-Force" not in powershell:
            problems.append("the PowerShell command fails on an existing directory (no -Force)")
        if "&&" in powershell or "||" in powershell:
            problems.append("the PowerShell command chains with &&/||, which 5.1 cannot parse")
        named = re.search(r"-Path\s+([\w, ]+?)(?:\s+-|\s*\||$)", powershell)
        got = tuple(p.strip() for p in named.group(1).split(",")) if named else ()
        if got != DIRECTORIES:
            problems.append("the PowerShell command does not name all five directories in one "
                            "call: %r" % (got,))
    return problems


def order_problems(section):
    """The directory command and its confirmation come before the config-file write."""
    problems = []
    blocks = fenced_commands(section)
    if not blocks:
        return ["project setup has no directory command"]
    first_command = min(offset for _, offset, _ in blocks)
    confirm = re.search(r"(?i)\*\*Confirm the command succeeded\*\*", section)
    config_at = [section.find(name) for name in CONFIG_FILES]
    if min(config_at) < 0:
        return ["project setup no longer names both config files"]
    config_step = min(config_at)
    if first_command > config_step:
        problems.append("the config files are named before the directory command")
    if confirm is None:
        problems.append("nothing says to confirm the directory command succeeded")
    elif confirm.start() > config_step:
        problems.append("the confirmation comes after the config-file step")
    if not re.search(r"(?i)before (?:step 2 )?writ\w* any file", squash(section)):
        problems.append("nothing says the directories come before any file write")
    if not re.search(r"(?i)Only after step 1 succeeded: Create `config/", squash(section)):
        problems.append("the config-file step is not conditioned on step 1's success")
    return problems


def failure_problems(section):
    """Spec revision 2: retry once, then stop, write no config file, and report in plain words."""
    flat = squash(section)
    rules = (
        (r"(?i)If the command fails\b.*?run it once more", "one retry"),
        (r"(?i)If the retry fails too, stop project setup", "stop after the retry fails"),
        (r"(?i)write no config file", "no config file written"),
        (r"(?i)tell the bootcamper in plain words what failed", "report to the bootcamper"),
    )
    return ["the failure rule is missing: %s" % name
            for pattern, name in rules if not re.search(pattern, flat)]


class TheScanIsNotVacuous(unittest.TestCase):
    def test_the_section_is_locatable(self):
        section = project_setup_section(read(ONBOARDING))
        for name in CONFIG_FILES:
            with self.subTest(file=name):
                self.assertIn(name, section)

    def test_the_section_still_runs_silently(self):
        """INV-012: project setup is administrative; only its failure speaks."""
        self.assertIn("Do this silently:", project_setup_section(read(ONBOARDING)))


class ProjectSetupCreatesTheDirectoriesFirst(unittest.TestCase):
    def setUp(self):
        self.section = project_setup_section(read(ONBOARDING))

    def test_one_command_per_platform_names_all_five(self):
        self.assertEqual([], command_problems(self.section))

    def test_the_directory_step_comes_before_the_config_files(self):
        self.assertEqual([], order_problems(self.section))

    def test_a_failure_is_retried_once_then_stops_and_reports(self):
        self.assertEqual([], failure_problems(self.section))


class NegativeControls(unittest.TestCase):
    def setUp(self):
        self.section = project_setup_section(read(ONBOARDING))

    def test_a_config_write_before_the_command_is_reported(self):
        moved = self.section.replace(
            "1. **(INV-478) Create the five project directories first",
            "0. Create `config/bootcamp_progress.json`.\n1. **(INV-478) Create the five project directories first",
            1)
        self.assertNotEqual(moved, self.section)
        self.assertTrue(order_problems(moved))

    def test_a_missing_directory_is_reported(self):
        broken = self.section.replace("mkdir -p src data docs config database",
                                      "mkdir -p src data docs database", 1)
        self.assertTrue(command_problems(broken))
        broken = self.section.replace("src, data, docs, config, database",
                                      "src, data, docs, database", 1)
        self.assertTrue(command_problems(broken))

    def test_a_powershell_form_without_force_is_reported(self):
        broken = self.section.replace("-Force ", "", 1)
        self.assertNotEqual(broken, self.section)
        self.assertTrue(command_problems(broken))

    def test_prose_without_a_command_is_reported(self):
        prose = re.sub(r"```\w+\n.*?\n\s*```", "", self.section, flags=re.S)
        self.assertTrue(command_problems(prose))
        self.assertTrue(order_problems(prose))

    def test_a_dropped_retry_is_reported(self):
        broken = squash(self.section).replace("run it once more", "report it", 1)
        self.assertNotEqual(broken, squash(self.section))
        self.assertTrue(failure_problems(broken))

    def test_a_failure_that_still_writes_config_is_reported(self):
        broken = squash(self.section).replace("write no config file", "write the config files", 1)
        self.assertNotEqual(broken, squash(self.section))
        self.assertTrue(failure_problems(broken))


if __name__ == "__main__":
    unittest.main()
