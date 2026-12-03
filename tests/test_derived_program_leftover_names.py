"""A program derived from another is checked for the other's names before its first build (#96).

In Query, Visualize, and Discover step 3c the guide built `results_server` by copying the
Bootcamper's Truth Set server and renaming its class, and `javac` failed on one qualified reference
the rename missed (`TruthsetServer::eid`). Nothing told the guide to look for leftover names when
it derives one program from another, and the build is no reliable catch: a Python build never
reports an unresolved name, and a leftover name that still resolves builds cleanly.

**One rule, stated once (INV-300).** `ground-rules.md` → "Building and running a program" carries
the check as one "Every language" bullet, with no single language's syntax and no shell command
(INV-002). Module 7's results-server step points at it and restates none of it.

So the checks are:

- `rule_problems`: the section's "Every language" list carries the bullet once, and the bullet
  says the check applies in every language, Python included, including a copy a script wrote for
  the guide to adapt; when it runs (after the derived file is written and adapted, before its first
  build); how (the guide's own file-search tool, never a shell command); what it searches for (the
  source program's `<name>` and its top-level class, type or module name, in any letter case, with
  `truthset_server` and `TruthsetServer` as the example, and nothing else); what a hit gets
  (renamed, or left only when meant to stay, such as a comment naming the program it was modeled
  on); that no hits go on to the build; that the Bootcamper is told nothing; and that a program
  written fresh is not checked. The bullet carries no fenced block and no code span beyond the
  placeholders and the example names;
- `stated_once_problems`: no shipped Markdown file other than `ground-rules.md` carries the
  rule's own clauses, and `ground-rules.md` carries them once;
- `pointer_problems`: Module 7 step 3c, after it saves the program `results_server` in
  `src/server`, points at the section for the leftover-name check, cites INV-300, says it holds in
  every language, Python included, and restates none of the rule's clauses.

Each check is a pure function over the shipped text, so each runs on a mutated copy as its negative
control and must report the clause it targets. Phrases are matched with `_wrapped_text`
(INV-346), so a re-flow cannot turn the guard red and a wrapped regression cannot turn it green.

⚠️ It reads the shipped prose; it **cannot** establish that a live guide runs the search, finds a
leftover name, or renames it correctly. A guide-run check needs a real derived program and is
`dry-run` phase 3's to exercise.

Establishes a rule recorded as a `DEFERRED INVARIANT` block in `specs/IMPLEMENTED.md`
(`derived-programs-are-checked-for-leftover-names`), for `/review-invariants` (INV-365).

Enforces INV-459 (registered 2026-12-02); it reads the shipped prose and cannot establish
that a live guide runs the search, which is a dry-run observation.

Stdlib only; shipped files are read as text, never imported (INV-108).

Source issue: #96.

Run:  python3 -m unittest discover -s tests
"""

import re
import unittest
from pathlib import Path

from _corpus import corpus_files
from _wrapped_text import collapsed_blocks, collapsed_items

REPO = Path(__file__).resolve().parent.parent
PLUGIN = REPO / "source"
SKILLS = PLUGIN / "skills"
GROUND_RULES = SKILLS / "bootcamp-onboarding" / "ground-rules.md"
MODULE7 = SKILLS / "module-07-query-visualize-discover" / "phase1-query-visualize.md"

SECTION = "## Building and running a program"
EVERY_LANGUAGE = "**Every language:**"
PER_LANGUAGE = "**Per language:**"
LABEL = "⛔ **(INV-459) A derived program is checked for leftover names before its first build.**"

STEP = "### 3c. Visualization offer (single gate)"
SAVE = "Save it as the program `results_server` in `src/server`"
CITATION = '`../bootcamp-onboarding/ground-rules.md` → "Building and running a program"'

#: Each clause the rule must carry, by name, matched on the collapsed bullet.
CLAUSES = (
    ("what a derived program is", r"derived when the guide writes it by copying or adapting "
                                  r"another program"),
    ("a script's copy counts", r"a script wrote the copy for the guide to adapt"),
    ("every language, Python included", r"applies in every language, Python included"),
    ("the build is no reliable catch", r"the build is no reliable catch"),
    ("after the file is adapted, before the first build",
     r"once the derived file is written and adapted, and before its first build"),
    ("the guide's own file-search tool", r"the guide's own file-search tool"),
    ("never a shell command", r"never a shell command"),
    ("the source program's name", r"the source program's `<name>`"),
    ("its top-level class, type or module name", r"top-level class, type or module name"),
    ("any letter case", r"matched in any letter case"),
    ("the example names", r"`truthset_server` and `TruthsetServer`"),
    ("nothing else is searched for", r"Search for nothing else"),
    ("a hit is renamed", r"Rename each hit to the new program's name"),
    ("or left only when meant to stay", r"leave it only when it is meant to stay"),
    ("a comment naming the model may stay",
     r"a comment naming the program the new one was modeled on"),
    ("no hits go on to the build", r"no hits, go on to the build"),
    ("the Bootcamper is told nothing", r"Say nothing to the Bootcamper"),
    ("a fresh program is not checked", r"A program written fresh, derived from no other, is "
                                       r"not checked"),
)

#: The only code spans the bullet may carry: placeholders and the example names, no command.
ALLOWED_SPANS = {"<dir>", "<name>", "truthset_server", "TruthsetServer"}

#: Clauses only the rule states; any other file carrying one has made a second copy.
RULE_ONLY = (
    r"matched in any letter case",
    r"top-level class, type or module name",
    r"`truthset_server` and `TruthsetServer`",
    r"leave it only when it is meant to stay",
    r"Rename each hit",
)


def read(path):
    return path.read_text(encoding="utf-8")


def _between(text, start, end):
    """The text from the line starting ``start`` to the next line starting ``end``, or None."""
    lines = text.split("\n")
    first = next((i for i, line in enumerate(lines) if line.startswith(start)), None)
    if first is None:
        return None
    last = next((i for i in range(first + 1, len(lines)) if lines[i].startswith(end)),
                len(lines))
    return "\n".join(lines[first:last])


def _bullets_with(text, needle):
    """Every collapsed list item of ``text`` holding ``needle``."""
    return [flat for flat, _origin in collapsed_items(text) if needle in flat]


def rule_problems(text):
    """Each way the ground rules lost the leftover-name check, or stated it badly."""
    section = _between(text, SECTION, "## ")
    if section is None:
        return ["ground-rules.md has no %r section" % SECTION]
    every = _between(section, EVERY_LANGUAGE, PER_LANGUAGE)
    if every is None:
        return ["the section lost its %r list" % EVERY_LANGUAGE]
    if text.count(LABEL) != 1:
        return ["ground-rules.md does not state the check once (%d times)" % text.count(LABEL)]
    found = _bullets_with(every, LABEL)
    if len(found) != 1:
        return ["the check is not an \"Every language\" bullet of the section"]
    bullet = found[0]
    problems = []
    for name, pattern in CLAUSES:
        if not re.search(pattern, bullet):
            problems.append("the check lost a clause (%s)" % name)
    lines = every.split("\n")
    start = next(i for i, line in enumerate(lines) if LABEL in line)
    end = next((i for i in range(start + 1, len(lines))
                if lines[i].strip() and not lines[i][0].isspace()), len(lines))
    if any(re.match(r"\s*(```|~~~)", line) for line in lines[start:end]):
        problems.append("the check carries a fenced block")
    for span in re.findall(r"`([^`]+)`", bullet):
        if span not in ALLOWED_SPANS:
            problems.append("the check carries a code span beyond its names: `%s`" % span)
    return problems


def stated_once_problems(texts):
    """Each shipped file other than the ground rules that carries one of the rule's clauses."""
    problems = []
    for path, text in sorted(texts.items()):
        flats = [flat for flat, _origin in collapsed_blocks(text)]
        for pattern in RULE_ONLY:
            hits = sum(len(re.findall(pattern, flat)) for flat in flats)
            allowed = 1 if path == GROUND_RULES else 0
            if hits > allowed:
                problems.append("%s carries %r %d times; the rule states it once (INV-300)"
                                % (path.relative_to(REPO), pattern, hits))
    return problems


def pointer_problems(text):
    """Each way Module 7's results-server step stopped pointing at the check, or restated it."""
    step = _between(text, STEP, "### ")
    if step is None:
        return ["Module 7 lost step %r" % STEP]
    flats = [flat for flat, _origin in collapsed_blocks(step)]
    saved = next((i for i, flat in enumerate(flats) if SAVE in flat), None)
    if saved is None:
        return ["step 3c no longer saves the program `results_server` in `src/server`"]
    pointer = next((flat for flat in flats[saved:]
                    if "leftover-name check" in flat and CITATION in flat), None)
    problems = []
    if pointer is None:
        problems.append("step 3c does not point at the section's leftover-name check after it "
                        "saves the server")
    else:
        if not re.search(r"\bINV-300\b", pointer):
            problems.append("step 3c's pointer does not cite INV-300")
        if "every language, Python included" not in pointer:
            problems.append("step 3c's pointer does not say the check holds in every language, "
                            "Python included")
    for pattern in RULE_ONLY:
        if any(re.search(pattern, flat) for flat in flats):
            problems.append("step 3c restates the check (%s)" % pattern)
    return problems


class TheGroundRulesStateTheCheck(unittest.TestCase):
    def setUp(self):
        self.text = read(GROUND_RULES)

    def _broken(self, old, new):
        broken = self.text.replace(old, new, 1)
        self.assertNotEqual(self.text, broken, "%r moved: retarget this test" % old)
        return broken

    def test_the_section_states_every_clause(self):
        self.assertEqual([], rule_problems(self.text))

    def test_losing_the_check_is_caught(self):
        broken = self._broken(LABEL, "**Something else.**")
        self.assertEqual(["ground-rules.md does not state the check once (0 times)"],
                         rule_problems(broken))

    def test_moving_the_check_out_of_every_language_is_caught(self):
        lines = self.text.split("\n")
        at = next(i for i, line in enumerate(lines) if LABEL in line)
        end = next(i for i in range(at + 1, len(lines)) if lines[i].startswith("- "))
        bullet, rest = lines[at:end], lines[:at] + lines[end:]
        after = next(i for i, line in enumerate(rest) if line.startswith("## Windows"))
        moved = rest[:after] + bullet + [""] + rest[after:]
        self.assertEqual(["the check is not an \"Every language\" bullet of the section"],
                         rule_problems("\n".join(moved)))

    def test_dropping_python_is_caught(self):
        broken = self._broken("applies in every\n  language, Python included",
                              "applies in every\n  compiled language")
        self.assertIn("the check lost a clause (every language, Python included)",
                      rule_problems(broken))

    def test_allowing_a_shell_command_is_caught(self):
        broken = self._broken("never a shell command", "or a shell command")
        self.assertIn("the check lost a clause (never a shell command)", rule_problems(broken))

    def test_dropping_the_letter_case_is_caught(self):
        broken = self._broken("each matched in any letter case", "each matched exactly")
        self.assertIn("the check lost a clause (any letter case)", rule_problems(broken))

    def test_dropping_the_keep_clause_is_caught(self):
        broken = self._broken("or leave it only\n  when it is meant to stay", "always")
        self.assertIn("the check lost a clause (or left only when meant to stay)",
                      rule_problems(broken))

    def test_telling_the_bootcamper_is_caught(self):
        broken = self._broken("Say nothing to the Bootcamper", "Tell the Bootcamper")
        self.assertIn("the check lost a clause (the Bootcamper is told nothing)",
                      rule_problems(broken))

    def test_a_search_command_is_caught(self):
        broken = self._broken("search it with the guide's own file-search",
                              "search it with `grep -ri` or the guide's own file-search")
        self.assertIn("the check carries a code span beyond its names: `grep -ri`",
                      rule_problems(broken))

    def test_a_fenced_command_is_caught(self):
        broken = self._broken("  other, is not checked.\n",
                              "  other, is not checked.\n\n  ```bash\n  grep -ri x\n  ```\n")
        self.assertIn("the check carries a fenced block", rule_problems(broken))

    def test_a_second_statement_is_caught(self):
        lines = self.text.split("\n")
        at = next(i for i, line in enumerate(lines) if LABEL in line)
        doubled = lines[:at] + [lines[at]] + lines[at:]
        self.assertEqual(["ground-rules.md does not state the check once (2 times)"],
                         rule_problems("\n".join(doubled)))


class TheCheckIsStatedOnce(unittest.TestCase):
    def setUp(self):
        self.texts = {path: read(path) for path in corpus_files("source", suffixes={".md"})}

    def test_the_corpus_reaches_both_files(self):
        self.assertIn(GROUND_RULES, self.texts)
        self.assertIn(MODULE7, self.texts)

    def test_no_other_file_states_the_check(self):
        self.assertEqual([], stated_once_problems(self.texts))

    def test_a_copy_elsewhere_is_caught(self):
        texts = dict(self.texts)
        texts[MODULE7] = texts[MODULE7] + "\n\nSearch for each name, matched in any letter case.\n"
        self.assertEqual(
            ["%s carries %r 1 times; the rule states it once (INV-300)"
             % (MODULE7.relative_to(REPO), "matched in any letter case")],
            stated_once_problems(texts))


class Module7PointsAtTheCheck(unittest.TestCase):
    def setUp(self):
        self.text = read(MODULE7)

    def _broken(self, old, new):
        broken = self.text.replace(old, new, 1)
        self.assertNotEqual(self.text, broken, "%r moved: retarget this test" % old)
        return broken

    def test_the_step_points_at_the_check(self):
        self.assertEqual([], pointer_problems(self.text))

    def test_dropping_the_pointer_is_caught(self):
        broken = self._broken("the leftover-name check (INV-459) that", "the check (INV-459) that")
        self.assertIn("step 3c does not point at the section's leftover-name check after it "
                      "saves the server", pointer_problems(broken))

    def test_dropping_the_citation_is_caught(self):
        broken = self._broken('"Building and running a program" states (INV-300)',
                              '"Building and running a program" states')
        self.assertIn("step 3c's pointer does not cite INV-300", pointer_problems(broken))

    def test_dropping_python_is_caught(self):
        broken = self._broken("(INV-300), in\nevery language, Python included,",
                              "(INV-300), in\na compiled language,")
        self.assertIn("step 3c's pointer does not say the check holds in every language, "
                      "Python included", pointer_problems(broken))

    def test_restating_the_check_is_caught(self):
        broken = self._broken("against whichever program it was derived from.",
                              "against whichever program it was derived from. Rename each hit.")
        self.assertIn("step 3c restates the check (Rename each hit)", pointer_problems(broken))


if __name__ == "__main__":
    unittest.main()
