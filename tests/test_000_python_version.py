"""The test suite stops at once, with one message, on a Python older than it supports (#146).

Enforces **INV-476**, registered by the maintainer 2026-12-05. ⚠️ It reads the workflow as text, so
it does not establish that the CI jobs run or pass, only that the matrix names ``MIN_PYTHON``.

The suite needs Python 3.11 or newer: four files call ``unittest.TestCase.enterContext``, which is
new in 3.11. On the Python 3.9 that macOS ships as ``/usr/bin/python3`` the suite used to run
10,581 tests and report 74 ``AttributeError`` errors that said nothing about the version.

**The guard.** ``unittest discover`` imports test modules in sorted order, and this file's name
sorts before every other ``test_*.py``, so it is imported first. On an interpreter older than
``MIN_PYTHON`` it writes one message to stderr, naming the minimum, the running version and
``sys.executable``, and ends the process with status 2 before any test runs. It calls
``os._exit``, not ``sys.exit``: the loader imports each module inside a bare ``except:``
(``TestLoader._find_test_path``), which catches ``SystemExit``, so ``sys.exit`` would record one
failed import and the run would go on.

The whole file is compiled before the guard runs, so it uses no syntax newer than Python 3.6.
Otherwise an old interpreter would show a ``SyntaxError`` instead of the message. The guard runs
before every import except ``os`` and ``sys``.

⚠️ **What this cannot guard.** A run that bypasses discovery, such as
``python3 -m unittest tests.test_x`` or a single file, does not import this module. The README
documents only the discovery command, and that is accepted (#146).

**The pin.** ``README.md``'s "Everyday commands" section states the version the commands need.
A test here reads that section and fails unless the stated version equals ``MIN_PYTHON``, or if
the section states none. The phrase is prose, so it is matched across a line wrap with
``_wrapped_text`` (INV-346); only the section's bounds are found line by line, because a heading
is a line.

⛔ **(INV-476) The test suite MUST stop before running any test on a Python older than `MIN_PYTHON`, and `README.md`'s "Everyday commands" MUST state that same version (#146).**

Stdlib only (INV-108).

Source issue: #146.

Run:  python3 -m unittest discover -s tests
"""
import os
import sys

MIN_PYTHON = (3, 11)

if sys.version_info[:2] < MIN_PYTHON:
    sys.stderr.write(
        "The test suite needs Python %d.%d or newer, but this is Python %d.%d (%s).\n"
        % (MIN_PYTHON[0], MIN_PYTHON[1], sys.version_info[0], sys.version_info[1],
           sys.executable))
    sys.stderr.flush()
    os._exit(2)

import ast  # noqa: E402  (after the guard, on purpose)
import re  # noqa: E402
import subprocess  # noqa: E402
import unittest  # noqa: E402
from pathlib import Path  # noqa: E402

from _wrapped_text import collapsed_blocks  # noqa: E402

TESTS = Path(__file__).resolve().parent
REPO_ROOT = TESTS.parent
README = REPO_ROOT / "README.md"
SECTION = "## Everyday commands"
STATED = re.compile(r"\bPython (\d+)\.(\d+) or newer\b")


def section(text, heading=SECTION):
    """The text from ``heading`` to the next ``## `` heading outside a code fence, or None."""
    out, inside, fence = [], False, False
    for line in text.splitlines():
        if line.startswith("```"):
            fence = not fence
        if not fence and line.startswith("## "):
            if inside:
                break
            inside = line.rstrip() == heading
            continue
        if inside:
            out.append(line)
    return "\n".join(out) if inside else None


def stated_versions(text):
    """Every ``Python X.Y or newer`` in ``text``, as ``(X, Y)``, matched across line wraps."""
    found = []
    for flat, _origin in collapsed_blocks(text):
        found.extend((int(a), int(b)) for a, b in STATED.findall(flat))
    return found


def run_guard_as(version):
    """Run this file's guard under a faked ``sys.version_info``; return the CompletedProcess."""
    code = (
        "import runpy, sys\n"
        "sys.path.insert(0, %r)\n"
        "sys.version_info = %r\n"
        "runpy.run_path(%r)\n"
        "print('guard passed')\n" % (str(TESTS), version, __file__))
    return subprocess.run([sys.executable, "-c", code], capture_output=True, text=True,
                          timeout=60)


class TheReadmeStatesTheMinimum(unittest.TestCase):
    def test_the_section_states_min_python(self):
        text = section(README.read_text(encoding="utf-8"))
        self.assertIsNotNone(text, "README.md has no %r section" % SECTION)
        found = stated_versions(text)
        self.assertTrue(
            found, "README.md's %r section states no 'Python X.Y or newer'. The suite needs "
            "Python %d.%d, and a maintainer on an older one gets a message instead of results"
            % ((SECTION,) + MIN_PYTHON))
        self.assertEqual(
            [MIN_PYTHON] * len(found), found,
            "README.md's %r section states %s, but the test suite's MIN_PYTHON is %d.%d. "
            "Change them together" % ((SECTION, found) + MIN_PYTHON))

    def test_the_section_no_longer_says_only_python_3(self):
        text = section(README.read_text(encoding="utf-8")) or ""
        flat = " ".join(f for f, _ in collapsed_blocks(text))
        self.assertNotIn("only Python 3", flat)


class CiRunsTheMinimum(unittest.TestCase):
    def test_the_matrix_includes_min_python(self):
        """The floor is only real if CI runs it; 3.12 alone would let a 3.12-only call in."""
        text = (REPO_ROOT / ".github" / "workflows" / "test-suite.yaml").read_text(
            encoding="utf-8")
        axis = re.search(r"^\s*python:\s*\[([^\]]*)\]", text, re.M)
        self.assertIsNotNone(axis, "test-suite.yaml has no `python:` matrix axis")
        versions = re.findall(r"\d+\.\d+", axis.group(1))
        self.assertIn("%d.%d" % MIN_PYTHON, versions,
                      "CI no longer runs the suite on MIN_PYTHON, so nothing proves it")
        self.assertIn("python-version: ${{ matrix.python }}", text,
                      "the matrix axis exists but setup-python does not use it")


class TheReaderIsRight(unittest.TestCase):
    """Negative controls on in-memory text, so the pin cannot pass by reading nothing."""

    def test_a_wrapped_phrase_is_found(self):
        self.assertEqual([(3, 11)], stated_versions("They need Python 3.11\nor newer."))

    def test_a_section_without_a_version_states_none(self):
        self.assertEqual([], stated_versions("They need only Python 3."))

    def test_the_section_ends_at_the_next_heading_outside_a_fence(self):
        text = ("## Everyday commands\n\nNeeds Python 3.11 or newer.\n\n```console\n"
                "## not a heading\n```\n\n## Next\n\nPython 3.9 or newer.\n")
        self.assertEqual([(3, 11)], stated_versions(section(text)))

    def test_a_missing_section_is_none(self):
        self.assertIsNone(section("# Title\n\n## Other\n\ntext\n"))


class TheGuardStopsAnOldPython(unittest.TestCase):
    def test_an_older_python_exits_2_with_one_message(self):
        result = run_guard_as((3, 10, 0, "final", 0))
        self.assertEqual(2, result.returncode, result.stderr)
        self.assertEqual("", result.stdout, "the guard let the run go on")
        lines = result.stderr.strip().splitlines()
        self.assertEqual(1, len(lines), result.stderr)
        for part in ("3.11 or newer", "Python 3.10", sys.executable):
            self.assertIn(part, lines[0])

    def test_the_minimum_passes_silently(self):
        result = run_guard_as(MIN_PYTHON + (0, "final", 0))
        self.assertEqual(0, result.returncode, result.stderr)
        self.assertEqual("", result.stderr)
        self.assertEqual("guard passed", result.stdout.strip())

    def test_the_file_parses_as_old_python(self):
        """A newer syntax would turn the message into a SyntaxError on an old interpreter."""
        ast.parse(Path(__file__).read_text(encoding="utf-8"), feature_version=(3, 7))

    def test_this_file_sorts_first(self):
        names = sorted(p.name for p in TESTS.glob("test*.py"))
        self.assertEqual(Path(__file__).name, names[0],
                         "%s sorts before the guard, so discovery imports it first" % names[0])


if __name__ == "__main__":
    unittest.main()
