"""Module 7 counts a total number of relationships one way, stated once (#165).

A Discover run reported "3,464 disclosed and 1,331 discovered relationship pairs", and its recap
later said "6,928 disclosed and 2,662 discovered link-ends". One relationship can appear in the
``RELATED_ENTITIES`` of each of its two entities, so a sum over every entity counts it twice, and
nothing in step 4a said how to count a total or what to call its unit.

Step 4a of ``phase2-discover.md`` now states the rule once, under the anchor
``relationship-total``: a total counts each unordered pair of entity IDs once, and its unit is
"relationships". The data-discoveries deliverable section and the Module 7 recap paragraphs in
``phase1-query-visualize.md`` link to that anchor and do not restate the rule (INV-300).

⛔ The negative controls drop the rule, the anchor or a link, or put a second copy of the rule
into a linking section: each must be reported.

Stdlib only; nothing under ``source/`` is imported (INV-108).
"""

import re
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
M7 = REPO / "source" / "skills" / "module-07-query-visualize-discover"
PHASE1 = M7 / "phase1-query-visualize.md"
PHASE2 = M7 / "phase2-discover.md"

ANCHOR = '<a id="relationship-total"></a>'
LINK = "(phase2-discover.md#relationship-total)"
DELIVERABLE_HEADING = "## Data-discoveries deliverable (produced on every path)"
COMPLETION_HEADING = "## Module completion"
STEP_4A = "### Step 4a"
STEP_4B = "### Step 4b"

# Wording that belongs only to the rule itself. A linking section that carries any of it is a
# second copy of the rule (INV-300).
RULE_WORDING = (r"(?i)unordered pair", r"(?i)entity IDs once", r"(?i)link-ends")


def read(path):
    return path.read_text(encoding="utf-8")


def flat(text):
    """Whitespace-collapsed, so an assertion survives a re-wrap of the paragraph."""
    return re.sub(r"\s+", " ", text)


def section(text, heading):
    """The text from a ``## `` heading to the next ``## `` or ``# `` heading."""
    start = text.index(heading)
    ends = [text.find(stop, start + len(heading)) for stop in ("\n## ", "\n# ")]
    ends = [e for e in ends if e != -1]
    return text[start:min(ends)] if ends else text[start:]


def rule_paragraph(phase2):
    """The paragraph after the anchor, inside step 4a; None when the anchor is not there."""
    if STEP_4A not in phase2 or STEP_4B not in phase2:
        return None
    start = phase2.index(STEP_4A)
    step = phase2[start:phase2.index(STEP_4B, start)]
    if step.count(ANCHOR) != 1:
        return None
    after = step[step.index(ANCHOR) + len(ANCHOR):].lstrip("\n")
    return flat(after.split("\n\n", 1)[0])


def problems(phase1, phase2):
    """What is wrong with the rule and its links; empty when they are right."""
    found = []
    if phase2.count(ANCHOR) != 1:
        found.append("phase2-discover.md must carry the relationship-total anchor exactly once")
    rule = rule_paragraph(phase2)
    if rule is None:
        found.append("step 4a no longer carries the relationship-total anchor and its rule")
    else:
        for needed, why in (
                (r"(?i)each unordered pair of entity IDs once", "the de-duplication rule"),
                (r"(?i)call the unit \"relationships\"", "the unit"),
                (r"INV-300", "the INV-300 citation"),
                (r"(?i)console output", "the console output it governs"),
                (r"(?i)recap", "the recap it governs"),
                (r"bootcamp_data_discoveries\.md", "the discoveries document it governs")):
            if not re.search(needed, rule):
                found.append("step 4a's counting rule lost %s" % why)
    for name, text in (("phase2-discover.md", phase2), ("phase1-query-visualize.md", phase1)):
        copies = len(re.findall(r"(?i)each unordered pair of entity IDs once", flat(text)))
        allowed = 1 if name == "phase2-discover.md" else 0
        if copies != allowed:
            found.append("%s states the counting rule %d times; it is stated once, in step 4a "
                         "(INV-300)" % (name, copies))
    for heading in (DELIVERABLE_HEADING, COMPLETION_HEADING):
        if heading not in phase1:
            found.append("the %r section moved — retarget this test" % heading)
            continue
        body = section(phase1, heading)
        if LINK not in body:
            found.append("%r no longer links to step 4a's counting rule" % heading)
        elif "INV-300" not in flat(body[body.index(LINK):][:200]):
            found.append("%r's link to the counting rule no longer cites INV-300" % heading)
        for wording in RULE_WORDING:
            if re.search(wording, flat(body)):
                found.append("%r restates the counting rule (%s) instead of linking to it "
                             "(INV-300)" % (heading, wording))
    return found


class TheRuleIsStatedOnceAndLinked(unittest.TestCase):
    def setUp(self):
        self.phase1 = read(PHASE1)
        self.phase2 = read(PHASE2)

    def test_the_files_exist(self):
        for path in (PHASE1, PHASE2):
            with self.subTest(file=path.name):
                self.assertTrue(path.is_file(), "%s moved" % path.relative_to(REPO))

    def test_the_rule_and_its_links_are_right(self):
        self.assertEqual([], problems(self.phase1, self.phase2))

    def test_the_rule_is_inside_step_4a(self):
        self.assertIsNotNone(rule_paragraph(self.phase2))

    def test_the_rule_keeps_k_a_count_of_entities(self):
        rule = rule_paragraph(self.phase2)
        self.assertRegex(rule, r"(?i)checkpoint's K below are not totals",
                         "the rule must leave the checkpoint's K, a count of entities, alone")


class TheNegativeControlsAreReported(unittest.TestCase):
    def setUp(self):
        self.phase1 = read(PHASE1)
        self.phase2 = read(PHASE2)

    def test_dropping_the_anchor_is_reported(self):
        broken = self.phase2.replace(ANCHOR, "", 1)
        self.assertNotEqual(self.phase2, broken, "the control did not apply")
        self.assertTrue(any("anchor" in p for p in problems(self.phase1, broken)))

    def test_dropping_the_rule_is_reported(self):
        broken = re.sub(r"each unordered pair of\s+entity IDs once", "each relationship",
                        self.phase2, count=1)
        self.assertNotEqual(self.phase2, broken, "the control did not apply")
        self.assertTrue(any("de-duplication" in p for p in problems(self.phase1, broken)))

    def test_dropping_the_unit_is_reported(self):
        broken = self.phase2.replace('call the unit "relationships"', "name the unit", 1)
        self.assertNotEqual(self.phase2, broken, "the control did not apply")
        self.assertTrue(any("the unit" in p for p in problems(self.phase1, broken)))

    def test_dropping_either_link_is_reported(self):
        for heading in (DELIVERABLE_HEADING, COMPLETION_HEADING):
            with self.subTest(section=heading):
                body = section(self.phase1, heading)
                self.assertIn(LINK, body, "the control did not apply")
                broken = self.phase1.replace(body, body.replace(LINK, "(phase2-discover.md)"), 1)
                self.assertTrue(any("no longer links" in p and heading in p
                                    for p in problems(broken, self.phase2)))

    def test_a_second_copy_in_either_section_is_reported(self):
        copy = ("\n\nCount each unordered pair of entity IDs once, and call the unit "
                "\"relationships\".\n")
        for heading in (DELIVERABLE_HEADING, COMPLETION_HEADING):
            with self.subTest(section=heading):
                body = section(self.phase1, heading)
                broken = self.phase1.replace(body, body.rstrip("\n") + copy, 1)
                self.assertNotEqual(self.phase1, broken, "the control did not apply")
                found = problems(broken, self.phase2)
                self.assertTrue(any("restates" in p and heading in p for p in found))
                self.assertTrue(any("states the counting rule 1 times" in p for p in found))


if __name__ == "__main__":
    unittest.main()
