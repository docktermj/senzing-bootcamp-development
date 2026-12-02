"""A composite flag's representation rule is stated once, in the ground rules, and reached early (INV-268).

INV-268 says: before composing a flag set, read the flags parameter's type for the chosen
binding, and merge a collection-typed composite into the set rather than listing it among its
members. Until #95 the rule lived only in Module 7 step 2. Module 7 loads after Data processing,
so in Data processing step 21 the guide composed a Java flag set without having read it, listed
`SzFlag.SZ_ENTITY_INCLUDE_ALL_RELATIONS` among enum constants, and the program did not compile.

The rule now lives in `ground-rules.md` → "Flag representation (INV-268)", which every module
reads first, and every site that composes a flag set before or in Module 7 points there with no
second copy (INV-300). This guard checks:

- the rule's opening line appears exactly once in `source/`, in `ground-rules.md`;
- the bullet sits immediately before "Response structures (INV-115)" and holds the whole moved
  block, including its `MCP-NEGATIVE` comment, stated as a binding-shape property with Java as the
  worked illustration (INV-002);
- each of the four pointer sites carries the pointer and no copy of the rule's opening line, and
  each pointer sentence cites INV-300.

Negative controls plant a second copy of the opening line and remove each pointer in turn.

⚠️ **What this guard cannot see:** a copy reworded so its opening line differs (INV-300's own
text says a drifted copy is what an exact scan cannot see), a new site that composes a flag set
and carries no pointer, and whether a pointer is placed before the flag set it governs.

Stdlib only; shipped files are read as text, never imported (INV-108).

Source issue: #95. Enforces: INV-268 (single statement), INV-300 (pointer sites).

Run:  python3 -m unittest discover -s tests
"""
import re
import unittest
from pathlib import Path

import _corpus
import _pointer_sites

REPO_ROOT = Path(__file__).resolve().parent.parent
SKILLS = REPO_ROOT / "source" / "skills"
OWNER = SKILLS / "bootcamp-onboarding" / "ground-rules.md"

#: The rule's opening line, as the issue's acceptance criteria name it.
OPENING = "⛔ **(INV-268) Confirm a composite's *representation*"

SECTION = "Flag representation (INV-268)"
BULLET_HEAD = "- **Flag representation (INV-268).**"
NEXT_BULLET_HEAD = "- **Response structures (INV-115).**"

#: The pointer each site carries, whitespace-collapsed.
POINTER = '`../bootcamp-onboarding/ground-rules.md` → "Flag representation (INV-268)"'

#: The moved `MCP-NEGATIVE` comment, found by its rationale. Its marker prefix is not written
#: here, so the marker scanner does not read this file as carrying a marker of its own.
NEGATIVE_RATIONALE = ("get_sdk_reference(topic='flags', filter='SZ_ENTITY_INCLUDE_ALL_RELATIONS', "
                      "language='java') — no field on any returned row names a binding")

#: Every part of the block moved out of Module 7 step 2, which must sit inside the bullet.
MOVED_BLOCK = (
    OPENING,
    "get_sdk_reference(topic='parameters', filter='<method>', language='<chosen_language>')",
    "**The parameter is a scalar/bitmask**",
    "**The parameter is a collection**",
    NEGATIVE_RATIONALE,
    "⚠️ **`topic='flags'` cannot answer this",
    "**Worked example — Java, which has both shapes under one name.**",
    "flags.addAll(SzFlag.SZ_ENTITY_INCLUDE_ALL_RELATIONS);",
    "⛔ **(INV-268) Do not reach for the plural class to escape this.**",
    "⚠️ **This sits directly on the path the reference itself recommends.**",
)

#: (name, file, section start, section end): every site that composes a flag set and points here.
SITES = (
    ("Module 7 step 2",
     SKILLS / "module-07-query-visualize-discover" / "phase1-query-visualize.md",
     "## 2. Create query programs", "## 3. Run exploratory queries"),
    ("Module 6 step 21",
     SKILLS / "module-06-data-processing" / "phaseD-validation.md",
     "## 21. Validate match accuracy", "## 22. Run basic UAT for single-source"),
    ("Module 6 Match-key audit",
     SKILLS / "module-06-data-processing" / "phaseD-validation.md",
     "## Match-key audit", "## How-state audit"),
    ("Module 3b API Endpoints",
     SKILLS / "module-03b-truthset-visualization" / "visualization-api-reference.md",
     "## API Endpoints", "### Defaults at production scale"),
)


def collapse(text):
    return " ".join(text.split())


def source_texts():
    """``{path: text}`` for every Markdown file under ``source/``."""
    return {p: p.read_text(encoding="utf-8")
            for p in _corpus.corpus_files("source", suffixes={".md"})}


def files_stating_the_rule(texts):
    """``{path: count}`` of the opening line, wrap-aware, for every file that holds it."""
    found = {}
    for path, text in texts.items():
        count = collapse(text).count(OPENING)
        if count:
            found[path] = count
    return found


def bullet(text):
    """The owner's "Flag representation (INV-268)" bullet, up to the next top-level bullet."""
    lines = text.split("\n")
    start = next(i for i, line in enumerate(lines) if line.startswith(BULLET_HEAD))
    end = next(i for i in range(start + 1, len(lines)) if lines[i].startswith("- "))
    return "\n".join(lines[start:end]), lines[end]


def section(text, start, end):
    begin = text.index(start)
    return text[begin:text.index(end, begin)]


def site_problems(texts):
    """A message for each site that lacks the pointer or holds a copy of the rule."""
    problems = []
    for name, path, start, end in SITES:
        body = collapse(section(texts[path], start, end))
        if POINTER not in body:
            problems.append("%s carries no pointer %s" % (name, POINTER))
        if OPENING in body:
            problems.append("%s holds a copy of the rule's opening line" % name)
    return problems


class TheRuleIsStatedOnceInTheGroundRules(unittest.TestCase):
    def setUp(self):
        self.texts = source_texts()

    def test_the_opening_line_appears_once_in_source_in_ground_rules(self):
        self.assertEqual({OWNER: 1}, files_stating_the_rule(self.texts))

    def test_the_bullet_sits_immediately_before_response_structures(self):
        _body, following = bullet(self.texts[OWNER])
        self.assertTrue(following.startswith(NEXT_BULLET_HEAD), following[:80])

    def test_the_bullet_holds_the_whole_moved_block(self):
        body, _following = bullet(self.texts[OWNER])
        body = collapse(body)
        for part in MOVED_BLOCK:
            with self.subTest(part=part[:48]):
                self.assertIn(collapse(part), body)

    def test_the_mcp_negative_comment_moved_and_was_not_copied(self):
        holders = {p: t.count(NEGATIVE_RATIONALE) for p, t in self.texts.items()
                   if NEGATIVE_RATIONALE in t}
        self.assertEqual({OWNER: 1}, holders)

    def test_the_section_name_resolves_in_the_owner(self):
        self.assertTrue(_pointer_sites.names_a_section(self.texts[OWNER], SECTION))


class EveryFlagComposingSitePointsThere(unittest.TestCase):
    def setUp(self):
        self.texts = source_texts()

    def test_each_site_carries_the_pointer_and_no_copy(self):
        self.assertEqual([], site_problems(self.texts))

    def test_each_pointer_sentence_cites_inv_300(self):
        texts = {p: t for p, t in self.texts.items() if p != OWNER}
        found = _pointer_sites.pointers(texts, SECTION, "flag-representation-inv-268")
        self.assertGreaterEqual(len(found), len(SITES))
        for path, line, sentence in found:
            with self.subTest(site="%s:%d" % (path.name, line)):
                self.assertRegex(sentence, r"\bINV-300\b")

    def test_the_record_data_paragraph_stays_in_module_7(self):
        """Out of scope for the move: the flag→field mapping is a search/network rule."""
        _name, path, start, end = SITES[0]
        self.assertIn("And the flag→field mapping that makes the consequence exact",
                      section(self.texts[path], start, end))


class NegativeControls(unittest.TestCase):
    """Each check must fail on the defect it exists to catch."""

    def setUp(self):
        self.texts = source_texts()

    def test_a_second_copy_of_the_opening_line_is_caught(self):
        _name, path, _start, _end = SITES[1]
        planted = dict(self.texts)
        planted[path] = planted[path] + "\n\n" + OPENING + " for the chosen binding.**\n"
        stated = files_stating_the_rule(planted)
        self.assertNotEqual({OWNER: 1}, stated)
        self.assertIn(path, stated)

    def test_a_wrapped_second_copy_is_caught(self):
        _name, path, _start, _end = SITES[3]
        planted = dict(self.texts)
        planted[path] = planted[path] + "\n\n⛔ **(INV-268) Confirm a\ncomposite's *representation*\n"
        self.assertIn(path, files_stating_the_rule(planted))

    def test_a_copy_inside_a_site_is_caught(self):
        name, path, start, _end = SITES[2]
        planted = dict(self.texts)
        planted[path] = planted[path].replace(start, start + "\n\n" + OPENING + "**\n", 1)
        self.assertIn("%s holds a copy of the rule's opening line" % name,
                      site_problems(planted))

    def test_removing_each_pointer_is_caught(self):
        for name, path, start, end in SITES:
            with self.subTest(site=name):
                planted = dict(self.texts)
                text = planted[path]
                begin = text.index(start)
                stop = text.index(end, begin)
                body = re.sub(r"`\.\./bootcamp-onboarding/ground-rules\.md`\s+→\s+"
                              r"\"Flag\s+representation\s+\(INV-268\)\"",
                              "the ground rules", text[begin:stop])
                planted[path] = text[:begin] + body + text[stop:]
                self.assertIn("%s carries no pointer %s" % (name, POINTER),
                              site_problems(planted))


if __name__ == "__main__":
    unittest.main()
