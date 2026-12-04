"""A recap section headed with a module's retired name still counts as that module (#109).

Enforces **INV-461**, registered by the maintainer 2026-12-04. ⚠️ It **cannot** establish that
a future rename adds its alias; it checks only that the aliases already listed resolve.

The module "Query, Visualize and Discover" was renamed "Query, Visualize, and Discover", so
every module name with three or more items uses the serial comma. The recap belongs to the
Bootcamper and is never rewritten, so a bootcamp in progress at the rename keeps a section
headed `## Query, Visualize and Discover`. `generate_recap_pdf.py` compares recap headings
with module names in three places, and each one goes through one shared alias,
`MODULE_TITLE_ALIASES`:

- `--check --expect-modules` finds the old-headed section under the new name;
- the "You directed" check (`directed_line_problems`) looks the section up by its
  `DISPLAY_NAMES` name, and still runs against the old-headed section rather than skipping it;
- duplicate-section detection counts one section under each heading as the same module, so it
  is reported instead of rendering twice.

The alias maps only the exact retired name, in any case and spacing; a name differing in
other punctuation is still a missing module. `--check` runs as a subprocess in a scratch
project, and the alias is read from the script's source with `ast`; nothing under `source/` is
imported (INV-108). Every negative case has a twin that passes.

This holds `generate_recap_pdf.py`'s parsing only. It cannot establish that a live guide
writes new sections under the new name; only a walk observes that.

Run:  python3 -m unittest discover -s tests
"""
import ast
import json
import os
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
SCRIPTS = REPO_ROOT / "source" / "scripts"
RECAP_PDF = SCRIPTS / "generate_recap_pdf.py"
APPARATUS = SCRIPTS / "module_start_apparatus.py"
PREP = REPO_ROOT / "source" / "skills" / "bootcamp-preparation" / "SKILL.md"

OLD = "Query, Visualize and Discover"
NEW = "Query, Visualize, and Discover"
M6 = "Data processing"
EXPECT = "%s;%s" % (M6, NEW)

PARAPHRASE = "**You directed:** I looked at the results and they were fine."
PINNED_NONE = ("**You directed:** nothing this module. The queries ran as written, so there "
               "was no step to hand over.")


def section(name, directed_line=None):
    lines = ["## %s — 2026-12-02" % name, "", "### Information Shared", "- x", "",
             "### Questions & Responses", "- **Q:** q", "    - **R:** r", "",
             "### Actions Taken", "- y", "", "### End-of-Module Summary",
             "**What you accomplished:**", "- a", "", "**Files produced:**", "- `f` — g", "",
             "**Why it matters:** it matters."]
    if directed_line:
        lines.append(directed_line)
    return "\n".join(lines) + "\n\n"


def recap(*sections):
    return "# Bootcamp recap\n\n" + "".join(sections)


def check(test, recap_text, expect=None, steps=None):
    """``(exit code, INCOMPLETE lines)`` from ``--check`` run in a scratch project."""
    tmp = tempfile.TemporaryDirectory()
    test.addCleanup(tmp.cleanup)
    root = Path(tmp.name)
    (root / "docs").mkdir()
    (root / "config").mkdir()
    (root / "docs" / "bootcamp_recap.md").write_text(recap_text, encoding="utf-8")
    if steps is not None:
        (root / "config" / "bootcamp_progress.json").write_text(
            json.dumps({"directing_steps": steps}), encoding="utf-8")
    args = [sys.executable, str(RECAP_PDF), "--check"]
    if expect is not None:
        args += ["--expect-modules", expect]
    env = dict(os.environ, PYTHONIOENCODING="utf-8")
    proc = subprocess.run(args, capture_output=True, cwd=str(root), env=env, timeout=120)
    err = proc.stderr.decode("utf-8")
    return proc.returncode, [line for line in err.splitlines()
                             if line.startswith("INCOMPLETE:")]


def missing(problems):
    return [p for p in problems if "has no recap section at all" in p]


def duplicates(problems):
    return [p for p in problems if "has more than one recap section" in p]


def directed(problems):
    return [p for p in problems if "You directed:" in p]


def dict_literal(path, name):
    """The dict literal assigned to ``name`` at the top level of ``path``."""
    tree = ast.parse(path.read_text(encoding="utf-8"))
    for node in tree.body:
        if isinstance(node, ast.Assign) and any(
                getattr(t, "id", "") == name for t in node.targets):
            return ast.literal_eval(node.value)
    raise AssertionError("%s is gone from %s" % (name, path.name))


class TheOldHeadingStillCountsAsTheModule(unittest.TestCase):

    def test_expect_modules_finds_the_old_heading(self):
        code, problems = check(self, recap(section(M6), section(OLD)), EXPECT)
        self.assertEqual([], problems)
        self.assertEqual(0, code)

    def test_the_new_heading_passes_too(self):
        code, problems = check(self, recap(section(M6), section(NEW)), EXPECT)
        self.assertEqual([], problems)
        self.assertEqual(0, code)

    def test_case_and_spacing_do_not_matter(self):
        _, problems = check(self, recap(section(M6), section("query,  visualize AND discover")),
                            EXPECT)
        self.assertEqual([], missing(problems))

    def test_another_spelling_is_still_missing(self):
        """Must-not-pass: the alias is the exact retired name, not a punctuation rule."""
        _, problems = check(self, recap(section(M6), section("Query Visualize and Discover")),
                            EXPECT)
        self.assertEqual(1, len(missing(problems)), problems)
        self.assertIn(NEW, missing(problems)[0])

    def test_with_no_section_the_module_is_missing(self):
        _, problems = check(self, recap(section(M6)), EXPECT)
        self.assertEqual(1, len(missing(problems)), problems)


class TheYouDirectedCheckRunsOnTheOldHeading(unittest.TestCase):

    def test_a_paraphrase_under_the_old_heading_is_reported(self):
        """Not skipped: without the alias, the renamed display name finds no section."""
        _, problems = check(self, recap(section(OLD, PARAPHRASE)),
                            steps={"query_visualize_discover": "none"})
        self.assertEqual(1, len(directed(problems)), problems)

    def test_a_missing_line_under_the_old_heading_is_reported(self):
        _, problems = check(self, recap(section(OLD)), steps={"query_visualize_discover": "none"})
        self.assertEqual(1, len(directed(problems)), problems)

    def test_the_pinned_form_under_the_old_heading_passes(self):
        _, problems = check(self, recap(section(OLD, PINNED_NONE)),
                            steps={"query_visualize_discover": "none"})
        self.assertEqual([], directed(problems))


class BothHeadingsAreOneModule(unittest.TestCase):

    def test_one_section_under_each_heading_is_a_duplicate(self):
        _, problems = check(self, recap(section(OLD), section(NEW)), EXPECT)
        self.assertEqual(1, len(duplicates(problems)), problems)

    def test_either_order_is_a_duplicate(self):
        _, problems = check(self, recap(section(NEW), section(OLD)))
        self.assertEqual(1, len(duplicates(problems)), problems)

    def test_two_different_modules_are_not(self):
        _, problems = check(self, recap(section(M6), section(NEW)))
        self.assertEqual([], duplicates(problems))


class TheAliasPointsAtTheCurrentName(unittest.TestCase):
    """A later rename that forgets the alias, or retires a name still in use, fails here."""

    def table_names(self):
        """Line-scoped by design (#109): a module-table row is one line."""
        names = []
        for line in PREP.read_text(encoding="utf-8").splitlines():
            m = re.match(r"^\|\s*\d+\s*\|\s*([^|]+?)\s*\|", line)
            if m:
                names.append(m.group(1))
        return names

    def test_each_alias_maps_a_retired_name_to_a_current_one(self):
        aliases = dict_literal(RECAP_PDF, "MODULE_TITLE_ALIASES")
        self.assertEqual({OLD: NEW}, aliases)
        current = set(dict_literal(APPARATUS, "DISPLAY_NAMES").values())
        table = set(self.table_names())
        for old, new in aliases.items():
            with self.subTest(old=old):
                self.assertIn(new, current)
                self.assertIn(new, table)
                self.assertNotIn(old, current)
                self.assertNotIn(old, table)


if __name__ == "__main__":
    unittest.main()
