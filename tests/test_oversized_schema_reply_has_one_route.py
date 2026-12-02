"""A `response_schemas` reply too large to show has one route, stated once (#98).

Module 7's Discover step 4a requires
`get_sdk_reference(topic='response_schemas', filter='get_entity_by_record_id')` before
relationships are counted. On MCP server 1.47.1 and 1.47.2 (2026-12-01) the Java reply was
54,401 characters and carried five schema documents (`add`, `delete`, `get_entity`,
`get_record`, `with_info`), over the assistant's tool-output limit, so the host saved it to a
file instead of showing it. The guide recovered by searching the saved file, but nothing in the
bootcamp said to. A guide that gives up on the reply falls back to guessing field names, the
silent-blank failure INV-115 exists to prevent.

**One statement (INV-300).** `ground-rules.md` → "Response structures (INV-115)" carries a
"A reply too large to show" paragraph, and no other shipped Markdown restates it: the per-step
sites that require the lookup are unchanged, because the ground rules are read in full before
the first reply (INV-427).

So the checks are:

- `statement_problems`: the INV-115 section states every element of the rule — the trigger,
  the two forms a kept copy takes, searching that copy for the paths the code needs (with
  `RELATED_ENTITIES[].` and `RESOLVED_ENTITY.RECORDS[].` as examples), the several schema
  documents and the one whose `methods` list names the method, never skipping the lookup,
  never guessing a field name, the raw-dump fallback when no copy is kept, saying which route
  produced the paths (INV-125), and INV-115 — and names no shell command for the search, so it
  holds on Linux, macOS and Windows;
- `restatement_sites`: no other block of shipped Markdown (`source/` and `hosts/`) pairs a
  `response_schemas` (or schema lookup or reply) mention with an oversized-reply phrase.

Each check is a pure function over the shipped text, so each runs on a mutated copy as its
negative control and must report what it targets. Phrases are matched over collapsed blocks
(INV-346), so a re-flow cannot turn the guard red and a wrapped regression cannot turn it green.
The rule has no host marker, so reading `source/` holds for every assistant.

⚠️ It reads the shipped prose; it **cannot** establish that a live guide searches the kept copy,
or that any host keeps one.

A `PROPOSED AMENDMENT to INV-115` in `specs/IMPLEMENTED.md` → `oversized-response-schemas-reply-is-searched-not-skipped`
awaits the maintainer's sign-off; until then only this guard holds the rule.

Stdlib only; shipped files are read as text, never imported (INV-108).

Source issue: #98.

Run:  python3 -m unittest discover -s tests
"""

import re
import unittest
from pathlib import Path

from _wrapped_text import collapsed_items, line_of

REPO = Path(__file__).resolve().parent.parent
SOURCE = REPO / "source"
HOSTS = REPO / "hosts"
GROUND_RULES = SOURCE / "skills" / "bootcamp-onboarding" / "ground-rules.md"

#: The INV-115 section: the bullet that opens with this, up to the next top-level bullet.
SECTION_START = "- **Response structures (INV-115).**"

#: Each element the statement must carry, by name, matched over the collapsed section.
ELEMENTS = (
    ("the trigger", r"`response_schemas` reply is too large to show"),
    ("a saved file or a cut-short view", r"as a saved file or as a cut-short view"),
    ("search the kept copy for the paths the code needs",
     r"search that kept copy for the paths the code needs"),
    ("the RELATED_ENTITIES example", r"`RELATED_ENTITIES\[\]\.`"),
    ("the RESOLVED_ENTITY.RECORDS example", r"`RESOLVED_ENTITY\.RECORDS\[\]\.`"),
    ("several schema documents", r"several schema documents"),
    ("the document whose methods list names the method",
     r"the document whose `methods` list names the method"),
    ("never skip the lookup", r"Never skip the lookup"),
    ("never guess a field name", r"never guess a field name"),
    ("the raw-dump fallback when no copy is kept",
     r"no copy of it is kept, dump one raw response"),
    ("say which route produced the paths",
     r"say which route produced the field paths \(INV-125\)"),
    ("INV-115", r"\(INV-115\)\.?$"),
)

#: A search named as a shell command would hold on one platform only.
SHELL_SEARCH = re.compile(r"\b(?:grep|findstr|Select-String|awk|sed)\b")

#: A block that mentions the lookup...
LOOKUP = re.compile(r"response_schemas|schema (?:lookup|reply)", re.I)
#: ...beside a phrase about a reply too large to show is a restatement.
OVERSIZED = re.compile(
    r"too large to show|did not fit|does not fit|doesn't fit|tool[- ]output limit"
    r"|\bcut[- ]short\b|truncat|overflow", re.I)


def read(path):
    return path.read_text(encoding="utf-8")


def section_lines(text):
    """The 1-based line range ``(first, last)`` of the INV-115 section, or None."""
    lines = text.splitlines()
    start = next((i for i, line in enumerate(lines) if line.startswith(SECTION_START)), None)
    if start is None:
        return None
    end = next((i for i in range(start + 1, len(lines))
                if lines[i].startswith("- ") or lines[i].startswith("#")), len(lines))
    return start + 1, end


def section_text(text):
    span = section_lines(text)
    if span is None:
        return None
    lines = text.splitlines()[span[0] - 1:span[1]]
    return " ".join(" ".join(lines).split())


def statement_problems(text):
    """Each element of the oversized-reply rule the INV-115 section lost, by name."""
    section = section_text(text)
    if section is None:
        return ["the INV-115 section (%s) moved" % SECTION_START]
    paragraph = next((flat for flat, _ in collapsed_items(text)
                      if flat.startswith("**A reply too large to show.**")), None)
    if paragraph is None or paragraph not in section:
        return ["the INV-115 section has no \"A reply too large to show\" paragraph"]
    problems = ["the statement lost an element (%s)" % name
                for name, pattern in ELEMENTS if not re.search(pattern, paragraph)]
    shell = SHELL_SEARCH.search(paragraph)
    if shell:
        problems.append("the statement names a shell command (%s)" % shell.group(0))
    return problems


def shipped_markdown():
    """Every shipped Markdown file: the source and each assistant's own fragments."""
    return sorted(list(SOURCE.rglob("*.md")) + list(HOSTS.rglob("*.md")))


def restatement_sites(files):
    """``path:line`` of each block outside the INV-115 section that restates the rule.

    ``files`` maps a path to its text, so a negative control can pass a mutated copy.
    """
    found = []
    for path, text in files.items():
        span = section_lines(text) if path == GROUND_RULES else None
        for flat, origin in collapsed_items(text):
            first = line_of(origin, 0)
            if span and span[0] <= first <= span[1]:
                continue
            if LOOKUP.search(flat) and OVERSIZED.search(flat):
                found.append("%s:%d" % (path.relative_to(REPO), first))
    return found


class TheGroundRulesStateTheRule(unittest.TestCase):
    def setUp(self):
        self.text = read(GROUND_RULES)

    def test_the_section_states_every_element(self):
        self.assertEqual([], statement_problems(self.text))

    def test_each_lost_element_is_caught(self):
        drops = {
            "the trigger": ("reply is too large to show in full", "reply is long"),
            "a saved file or a cut-short view": ("as a saved file or as a cut-short view",
                                                 "somewhere"),
            "search the kept copy for the paths the code needs":
                ("search that kept copy for the paths the code needs", "read it"),
            "the RELATED_ENTITIES example": ("`RELATED_ENTITIES[].` or ", ""),
            "several schema documents": ("several schema documents", "more"),
            "the document whose methods list names the method":
                ("the document whose `methods` list names the method", "any document"),
            "never skip the lookup": ("Never skip the lookup and ", ""),
            "never guess a field name": ("and never guess a field name", ""),
            "the raw-dump fallback when no copy is kept":
                ("dump one raw response", "carry on"),
            "say which route produced the paths":
                ("say which route produced the field paths (INV-125)", "go on"),
            "INV-115": ("(INV-125) (INV-115)", "(INV-125)"),
        }
        for name, (old, new) in drops.items():
            with self.subTest(element=name):
                broken = _replace_wrapped(self.text, old, new)
                self.assertNotEqual(self.text, broken, "%r moved: retarget this test" % old)
                self.assertIn("the statement lost an element (%s)" % name,
                              statement_problems(broken))

    def test_a_shell_command_is_caught(self):
        broken = _replace_wrapped(self.text, "search that kept copy",
                                  "grep that kept copy")
        self.assertNotEqual(self.text, broken)
        self.assertIn("the statement names a shell command (grep)", statement_problems(broken))

    def test_moving_the_paragraph_out_of_the_section_is_caught(self):
        start = self.text.index("  **A reply too large to show.**")
        end = self.text.index("\n- **Defensive parsing.**")
        paragraph = self.text[start:end]
        moved = self.text[:start] + self.text[end:] + "\n\n" + paragraph.strip() + "\n"
        self.assertEqual(["the INV-115 section has no \"A reply too large to show\" paragraph"],
                         statement_problems(moved))

    def test_losing_the_section_is_caught(self):
        broken = self.text.replace(SECTION_START, "- **Response shapes.**")
        self.assertEqual(["the INV-115 section (%s) moved" % SECTION_START],
                         statement_problems(broken))


def _replace_wrapped(text, old, new):
    """``text`` with the first occurrence of ``old`` replaced, matching across a line wrap."""
    pattern = r"\s+".join(re.escape(word) for word in old.split())
    if old.endswith(" "):
        pattern += r"\s+"
    return re.sub(pattern, new.replace("\\", r"\\"), text, count=1)


class NoOtherSiteRestatesIt(unittest.TestCase):
    def setUp(self):
        self.files = {path: read(path) for path in shipped_markdown()}

    def test_the_corpus_is_read(self):
        self.assertIn(GROUND_RULES, self.files)
        self.assertGreater(len(self.files), 50)

    def test_no_other_site_restates_the_rule(self):
        self.assertEqual([], restatement_sites(self.files))

    def test_the_rule_itself_would_be_found_outside_its_section(self):
        """Negative control: the scan sees the statement once the section exclusion is off."""
        text = self.files[GROUND_RULES]
        broken = text.replace(SECTION_START, "- **Response shapes.**")
        sites = restatement_sites({GROUND_RULES: broken})
        self.assertTrue(sites, "the scan no longer sees the statement itself")

    def test_a_restatement_at_a_per_step_site_is_caught(self):
        site = SOURCE / "skills" / "module-07-query-visualize-discover" / "phase2-discover.md"
        self.assertIn(site, self.files)
        broken = dict(self.files)
        broken[site] = (self.files[site] + "\n\nIf the `response_schemas` reply is too large to "
                        "show, search the saved file for `RELATED_ENTITIES[].`.\n")
        sites = restatement_sites(broken)
        self.assertEqual(1, len(sites))
        self.assertTrue(sites[0].startswith(
            "source/skills/module-07-query-visualize-discover/phase2-discover.md:"))

    def test_a_restatement_in_a_host_fragment_is_caught(self):
        fragments = [p for p in self.files if HOSTS in p.parents]
        self.assertTrue(fragments, "no host fragment was read")
        broken = dict(self.files)
        broken[fragments[0]] = (self.files[fragments[0]] + "\n\nA schema reply that did not "
                                "fit is kept in a saved file.\n")
        self.assertEqual(1, len(restatement_sites(broken)))


if __name__ == "__main__":
    unittest.main()
