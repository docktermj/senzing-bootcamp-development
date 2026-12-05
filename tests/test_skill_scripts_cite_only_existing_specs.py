"""A maintainer script under ``.claude/skills/`` names no ``specs/<name>.md`` that is absent here (#145).

Enforces **INV-475**, registered by the maintainer 2026-12-05. ⚠️ It reads the scripts as text and
the local ``specs/`` only, so it does not establish that a cited spec says what the script claims,
only that the file exists here or is listed in ``ARCHIVED``.

Sibling of ``tests/test_scripts_cite_no_specs_path.py`` (INV-470, #126), which guards the
bootcamper-facing scripts in ``source/scripts/``. This one guards the maintainer tools. The
reader here is a maintainer, so the scan covers docstrings, comments and string literals alike:
``measure_label_occlusion.py`` cited a spec that does not exist in this repository, in a
docstring, and the reason it gave could not be looked up. It now cites ``INV-298, INV-299``.

A path passes when the file exists under this repository's ``specs/``. The scan reads only the
local tree: no network, no archive. ⚠️ It **cannot** see a path assembled at run time, a spec
named without the ``specs/`` prefix, or scripts in other languages or outside
``.claude/skills/``.

``ARCHIVED`` lists the citations that resolve in the archive under the rule in ``specs/README.md``
(a slug absent from this repository's ledger resolves there) or that are placeholders in an
example. Each is pinned to its file, and a stale entry fails, so the list cannot rot.

Line-scoped by design (#145): a citation is one path on one line, and the finding names that
line; the pattern has no phrase-level form that a wrapped line could split.

⛔ **(INV-475) A script under `.claude/skills/` MAY name a `specs/<name>.md` only if the file exists here, or is listed in the guard's `ARCHIVED` map (#145).**

Stdlib only. The scripts are read as text, never imported (INV-108).

Run:  python3 -m unittest discover -s tests
"""

import re
import unittest
from pathlib import Path

from _corpus import corpus_files

REPO_ROOT = Path(__file__).resolve().parent.parent
SKILLS = REPO_ROOT / ".claude" / "skills"
SPECS = REPO_ROOT / "specs"
SPEC_PATH = re.compile(r"specs/([A-Za-z0-9][A-Za-z0-9_-]*\.md)")

ARCHIVED = {
    (".claude/skills/dry-run/coverage_reports.py",
     "mcp-negative-markers-must-name-the-owning-route.md"): "archive slug (specs/README.md)",
    (".claude/skills/compact-dev-environment/widened_scope.py",
     "generalized-invariants-leave-no-pointer-on-the-narrower-rule.md"):
        "archive slug (specs/README.md)",
    (".claude/skills/auto-test/transcript_lint.py",
     "the-one-question-per-turn-rule-is-registered-nowhere.md"):
        "archive slug (specs/README.md)",
    (".claude/skills/feedback-to-issues/feedback_ledger.py", "foo.md"):
        "placeholder in a --help example",
}


def missing_specs(text, rel, spec_dir=SPECS):
    """['<rel>:<line>: specs/<name>.md'] for every cited spec absent from ``spec_dir``."""
    out = []
    for lineno, line in enumerate(text.splitlines(), 1):
        for name in SPEC_PATH.findall(line):
            if not (spec_dir / name).is_file():
                out.append("%s:%d: specs/%s" % (rel, lineno, name))
    return out


def skill_scripts():
    return corpus_files(".claude/skills", suffixes={".py"})


class TheScanItself(unittest.TestCase):
    """Positive and negative controls, so a scan that sees nothing cannot pass for clean."""

    def test_a_missing_path_in_a_docstring_is_found_with_its_line(self):
        text = '"""Doc.\n\nSee `specs/gone.md` for why.\n"""\n'
        self.assertEqual(["x.py:3: specs/gone.md"], missing_specs(text, "x.py"))

    def test_a_missing_path_in_a_comment_or_literal_is_found(self):
        text = '# see specs/gone.md\nX = "specs/also-gone.md"\n'
        self.assertEqual(2, len(missing_specs(text, "x.py")))

    def test_an_existing_path_passes(self):
        self.assertEqual([], missing_specs("# specs/INVARIANTS.md\n", "x.py"))

    def test_a_directory_glob_or_placeholder_is_not_a_path(self):
        self.assertEqual([], missing_specs("# specs/*.md and specs/<spec>.md\n", "x.py"))

    def test_the_scan_has_scripts_to_read(self):
        names = {p.name for p in skill_scripts()}
        self.assertIn("measure_label_occlusion.py", names)
        self.assertIn("citations.py", names)


class NoSkillScriptCitesAMissingSpec(unittest.TestCase):
    def test_every_cited_spec_exists_or_is_listed(self):
        offenders = []
        for path in skill_scripts():
            rel = path.relative_to(REPO_ROOT).as_posix()
            for hit in missing_specs(path.read_text(encoding="utf-8"), rel):
                name = hit.rsplit("specs/", 1)[1]
                if (rel, name) not in ARCHIVED:
                    offenders.append(hit)
        self.assertEqual(
            [], offenders,
            "a script cites a specs/ file that is not in this repository; cite the invariant "
            "(INV-NNN) or the ledger entry instead:\n" + "\n".join(offenders),
        )

    def test_every_archived_entry_is_still_cited_where_it_says(self):
        for (rel, name), why in sorted(ARCHIVED.items()):
            text = (REPO_ROOT / rel).read_text(encoding="utf-8")
            self.assertIn("specs/" + name, text, "stale ARCHIVED entry (%s): %s %s" % (why, rel, name))
            self.assertFalse((SPECS / name).exists(), "%s now exists; drop it from ARCHIVED" % name)

    def test_the_occlusion_note_cites_the_invariants(self):
        text = (SKILLS / "dry-run" / "measure_label_occlusion.py").read_text(encoding="utf-8")
        self.assertIn("a measurement nuisance — INV-298, INV-299.)", text)


if __name__ == "__main__":
    unittest.main()
