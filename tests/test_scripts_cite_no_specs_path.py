"""No message a bundled script can print names a ``specs/`` path (#126).

Enforces **INV-470**, registered by the maintainer 2026-12-04. ⚠️ It **cannot** see a path assembled
at run time from parts that do not each contain ``specs/``, nor scripts outside ``source/scripts/``
or in other languages. Its sibling for the maintainer scripts under ``.claude/skills/``, where
docstrings are scanned too, is ``tests/test_skill_scripts_cite_only_existing_specs.py`` (INV-475).

``specs/`` lives in this development repository only. A bootcamper's project has no ``specs/``
folder, and a script that tells the reader to "see specs/<file>.md" sends them to a file they
cannot open. The ``unsettled`` capture warning in ``capture_screenshots.py`` did exactly that,
naming a spec that does not exist even here (seen on a real Mac in #114). It now cites the
invariants instead, ``(INV-298, INV-299)``.

The scan parses every ``source/scripts/*.py`` with ``ast`` and fails on any string literal that
contains ``specs/`` and is not a docstring, naming the file and line:

* f-strings and implicitly concatenated literals are covered: ``ast`` gives each literal part as
  a ``Constant``.
* A docstring is the first statement of a module, class or function body, when that statement
  is a plain string; only those are exempt, because they are for maintainers.
* Comments never reach ``ast``, so they are exempt without a rule.

Stdlib only. The scripts are parsed, never imported (INV-108).

Run:  python3 -m unittest discover -s tests
"""

import ast
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
SCRIPTS = REPO_ROOT / "source" / "scripts"
NEEDLE = "specs/"
UNSETTLED = "BEFORE the layout reported itself settled"
CITATION = "(INV-298, INV-299).\n"

_BODIES = (ast.Module, ast.ClassDef, ast.FunctionDef, ast.AsyncFunctionDef)


def _docstring_nodes(tree):
    """The ids of the ``Constant`` nodes that are docstrings in ``tree``."""
    ids = set()
    for node in ast.walk(tree):
        if not isinstance(node, _BODIES) or not node.body:
            continue
        first = node.body[0]
        if (
            isinstance(first, ast.Expr)
            and isinstance(first.value, ast.Constant)
            and isinstance(first.value.value, str)
        ):
            ids.add(id(first.value))
    return ids


def string_literals(text):
    """[(lineno, value)] for every non-docstring string literal in ``text``."""
    tree = ast.parse(text)
    docstrings = _docstring_nodes(tree)
    found = []
    for node in ast.walk(tree):
        if not isinstance(node, ast.Constant) or id(node) in docstrings:
            continue
        value = node.value
        if isinstance(value, bytes):
            value = value.decode("utf-8", "replace")
        if isinstance(value, str):
            found.append((node.lineno, value))
    return found


def specs_paths(text, name="<text>"):
    """['<name>:<line>: <literal>'] for every non-docstring literal that names ``specs/``."""
    return [
        "%s:%d: %r" % (name, lineno, value)
        for lineno, value in sorted(string_literals(text))
        if NEEDLE in value
    ]


def script_files():
    return sorted(SCRIPTS.glob("*.py"))


class TheScanItself(unittest.TestCase):
    """Negative and positive controls, so a scan that sees nothing cannot pass for clean."""

    def test_a_plain_literal_is_found_with_its_line(self):
        text = 'import sys\n\nsys.stderr.write("see specs/missing.md\\n")\n'
        self.assertEqual(["x.py:3: 'see specs/missing.md\\n'"], specs_paths(text, "x.py"))

    def test_an_implicitly_concatenated_literal_is_found(self):
        text = 'MSG = (\n    "first part "\n    "(specs/missing.md)"\n)\n'
        self.assertEqual(1, len(specs_paths(text)))

    def test_an_f_string_part_is_found(self):
        text = 'def f(x):\n    """Doc."""\n    return f"{x} see specs/missing.md"\n'
        self.assertEqual(1, len(specs_paths(text)))

    def test_bytes_are_found(self):
        self.assertEqual(1, len(specs_paths('B = b"specs/missing.md"\n')))

    def test_module_class_and_function_docstrings_are_exempt(self):
        text = (
            '"""Module: see specs/a.md."""\n'
            "class C:\n"
            '    """Class: see specs/b.md."""\n'
            "    def m(self):\n"
            '        """Method: see specs/c.md."""\n'
            "async def g():\n"
            '    """Coroutine: see specs/d.md."""\n'
        )
        self.assertEqual([], specs_paths(text))

    def test_comments_are_exempt(self):
        self.assertEqual([], specs_paths("X = 1  # see specs/a.md\n"))

    def test_a_string_statement_after_the_docstring_is_not_a_docstring(self):
        text = 'def f():\n    """Doc."""\n    "see specs/a.md"\n'
        self.assertEqual(1, len(specs_paths(text)))

    def test_an_f_string_in_docstring_position_is_not_exempt(self):
        # Python does not treat an f-string as a docstring, so neither does the scan.
        text = 'def f(x):\n    f"{x} see specs/a.md"\n'
        self.assertEqual(1, len(specs_paths(text)))

    def test_the_scan_has_scripts_to_read(self):
        names = {p.name for p in script_files()}
        self.assertIn("capture_screenshots.py", names)


class NoScriptMessageNamesASpecsPath(unittest.TestCase):
    def test_no_non_docstring_literal_in_source_scripts_names_specs(self):
        offenders = []
        for path in script_files():
            rel = path.relative_to(REPO_ROOT).as_posix()
            offenders += specs_paths(path.read_text(encoding="utf-8"), rel)
        self.assertEqual(
            [], offenders,
            "a bootcamper's project has no specs/ folder, so a message a script can print "
            "must not send the reader there; cite the invariant (INV-NNN) instead:\n"
            + "\n".join(offenders),
        )

    def test_the_unsettled_warning_cites_the_invariants(self):
        text = (SCRIPTS / "capture_screenshots.py").read_text(encoding="utf-8")
        warnings = [v for _, v in string_literals(text) if UNSETTLED in v]
        self.assertEqual(1, len(warnings), "expected exactly one unsettled warning literal")
        self.assertTrue(
            warnings[0].endswith(CITATION),
            "the unsettled warning must end with %r:\n%r" % (CITATION, warnings[0]),
        )


if __name__ == "__main__":
    unittest.main()
