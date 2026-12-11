"""A live visualization server's URL is shown as visible text, never only behind a link label (#172).

Twice in one bootcamp the guide gave the live visualization as a link labeled "Open the live app".
The address was the link's destination and nowhere in the visible reply, so the bootcamper, who
wanted to paste it into an external browser, had to ask for it. The shipped text asked for the URL
but never said how to show it, so rewriting it into a labeled link broke no rule.

**One rule, stated once (INV-300).** `visualization-api-reference.md` → "Server lifetime" carries an
anchored passage (`#live-url`) beside step 2 of the sequence ("Hand the URL to the bootcamper"): the
complete URL goes in a code span, `http://localhost:<port>` or `http://localhost:<host_port>` on the
container route, with no trailing slash; a link is allowed only with the URL as its label, never a
descriptive label; and at the hand-over the guide says once that the address can be pasted into any
browser. The teardown URL rule (`#teardown-url`, #87) and both modules' hand-overs point at it.

So the checks are:

- `contract_problems`: the passage sits in "Server lifetime", after step 2, and carries every
  clause; the teardown URL rule links it;
- `handover_problems`: in each module, the paragraph introducing the hand-over links the passage,
  the hand-over line shows the URL in a code span and says it can be pasted into any browser, it
  shows no labeled link, and neither restates a clause the contract owns.

Each check is a pure function over the shipped text, so each runs on a mutated copy as its negative
control and must report the clause it targets. Phrases are matched with `_wrapped_text` (INV-346),
so a re-flow cannot turn the guard red and a wrapped regression cannot turn it green.

⚠️ It reads the shipped prose; it **cannot** establish that a live guide renders the URL as text, nor
how any assistant's chat displays a code span or a link.

Establishes no invariant: the issue scopes one out, and the rule applies INV-211, INV-387 and
INV-300.

Stdlib only; shipped files are read as text, never imported (INV-108).

Source issue: #172.

Run:  python3 -m unittest discover -s tests
"""

import re
import unittest
from pathlib import Path

from _wrapped_text import collapsed_blocks

REPO = Path(__file__).resolve().parent.parent
SKILLS = REPO / "source" / "skills"
CONTRACT = SKILLS / "module-03b-truthset-visualization" / "visualization-api-reference.md"
TRUTHSET = SKILLS / "module-03b-truthset-visualization" / "phase1-visualization.md"
MODULE7 = SKILLS / "module-07-query-visualize-discover" / "phase1-query-visualize.md"

ANCHOR = '<a id="live-url"></a>'
LINK = "visualization-api-reference.md#live-url"
SECTION = "## Server lifetime"
STEP_2 = "2. Hand the URL to the bootcamper"
TEARDOWN_ANCHOR = '<a id="teardown-url"></a>'
HAND_OVER = "Your visualization is running at"

#: Each clause the passage must carry: (name, regex over the collapsed passage).
CLAUSES = (
    ("visible text, never only a link label",
     r"visible text, never only behind a link label"),
    ("in a code span", r"complete URL in a code span"),
    ("the port URL", r"`http://localhost:<port>`"),
    ("the container route's host_port URL",
     r"`http://localhost:<host_port>` on SDK setup's container route"),
    ("points at the teardown URL rule for the choice", r"\(#teardown-url\)"),
    ("no trailing slash", r"no trailing slash"),
    ("a link only with the URL as its label", r"only when its label is the URL itself"),
    ("a descriptive label never replaces the address",
     r"descriptive label such as \"Open the live app\" never\s+replaces the address"),
    ("covers the teardown and its reply", r"teardown disclosure and its \"no\" / \"not yet\" reply"),
    ("covers the bootcamper asking", r"when\s+the bootcamper asks"),
    ("paste into any browser, at the hand-over",
     r"At the\s+hand-over, say once that the address can be pasted into any browser"),
    ("INV-211", r"INV-211"),
    ("INV-387", r"INV-387"),
    ("INV-300", r"INV-300"),
)

#: Clauses only the contract states: a hand-over carrying one has copied the rule.
CONTRACT_ONLY = (r"trailing slash", r"descriptive label", r"its label is the URL")

#: A Markdown link whose label is not a URL, pointing at localhost: what the rule forbids.
LABELED_LINK = re.compile(r"\[(?!https?://)[^\]]+\]\(https?://localhost[^)]*\)")

HANDOVERS = {
    "truthset": TRUTHSET,
    "module7": MODULE7,
}


def read(path):
    return path.read_text(encoding="utf-8")


def _block_with(text, needle):
    """The collapsed block holding ``needle``, or None."""
    for flat, _origin in collapsed_blocks(text):
        if needle in flat:
            return flat
    return None


def contract_problems(text):
    """Each clause of the live-URL rule the contract lost, by name."""
    if ANCHOR not in text:
        return ["the contract has no %s passage" % ANCHOR]
    lines = text.splitlines()
    anchor_at = next(i for i, line in enumerate(lines) if ANCHOR in line)
    section_at = next((i for i, line in enumerate(lines) if line.startswith(SECTION)), None)
    step_at = next((i for i, line in enumerate(lines) if line.startswith(STEP_2)), None)
    next_section = next((i for i in range(anchor_at, len(lines))
                         if lines[i].startswith("## ")), len(lines))
    problems = []
    if (section_at is None or step_at is None
            or not section_at < step_at < anchor_at < next_section
            or any(lines[i].startswith("## ") for i in range(section_at + 1, anchor_at))):
        problems.append("the passage is not in Server lifetime, after step 2")
    passage = _block_with(text, ANCHOR)
    for name, pattern in CLAUSES:
        if not re.search(pattern, passage):
            problems.append("the passage lost a clause (%s)" % name)
    teardown = _block_with(text, TEARDOWN_ANCHOR)
    if teardown is None or "(#live-url)" not in teardown:
        problems.append("the teardown URL rule does not link the passage")
    return problems


def handover_problems(name, text):
    """Each way a module's hand-over stopped pointing at the rule, hid the URL, or restated it."""
    blocks = [flat for flat, _origin in collapsed_blocks(text)]
    at = [i for i, flat in enumerate(blocks) if HAND_OVER in flat]
    if len(at) != 1:
        return ["%s: the hand-over line is not there once" % name]
    handover = blocks[at[0]]
    intro = blocks[at[0] - 1] if at[0] else ""
    problems = []
    if LINK not in intro:
        problems.append("%s: the hand-over does not link the rule" % name)
    if not re.search(r"running at `http://localhost:<port>`", handover):
        problems.append("%s: the hand-over line does not show the URL in a code span" % name)
    if not re.search(r"paste\s+that address into any browser", handover):
        problems.append("%s: the hand-over line does not say the address can be pasted" % name)
    if LABELED_LINK.search(intro + "\n" + handover):
        problems.append("%s: the hand-over shows the URL behind a link label" % name)
    for pattern in CONTRACT_ONLY:
        if re.search(pattern, intro + "\n" + handover):
            problems.append("%s restates the rule (%s)" % (name, pattern))
    return problems


class TheContractStatesTheRule(unittest.TestCase):
    def setUp(self):
        self.text = read(CONTRACT)

    def mutated(self, old, new):
        changed = self.text.replace(old, new, 1)
        self.assertNotEqual(self.text, changed, "retarget this test: %r is gone" % old)
        return changed

    def test_the_contract_states_every_clause(self):
        self.assertEqual([], contract_problems(self.text))

    def test_a_missing_anchor_is_reported(self):
        self.assertEqual(["the contract has no %s passage" % ANCHOR],
                         contract_problems(self.mutated(ANCHOR, "")))

    def test_each_dropped_clause_is_reported(self):
        cases = (
            ("no trailing slash", "a trailing slash", "no trailing slash"),
            ("only when its label is the URL itself", "whenever useful",
             "a link only with the URL as its label"),
            ('never\nreplaces the address', 'may\nreplace the address',
             "a descriptive label never replaces the address"),
            ("say once that the address can be pasted into any browser", "say nothing more",
             "paste into any browser, at the hand-over"),
            ("`http://localhost:<host_port>` on SDK setup's container route",
             "the URL on SDK setup's container route", "the container route's host_port URL"),
        )
        for old, new, clause in cases:
            with self.subTest(clause=clause):
                self.assertIn("the passage lost a clause (%s)" % clause,
                              contract_problems(self.mutated(old, new)))

    def test_a_passage_moved_out_of_server_lifetime_is_reported(self):
        passage = self.text[self.text.index(ANCHOR):]
        passage = passage[:passage.index("\n\n")]
        moved = self.mutated(passage + "\n\n", "") + "\n\n## Elsewhere\n\n" + passage + "\n"
        self.assertIn("the passage is not in Server lifetime, after step 2",
                      contract_problems(moved))

    def test_a_teardown_rule_without_the_link_is_reported(self):
        changed = self.mutated("[live URL rule](#live-url)", "live URL rule")
        self.assertEqual(["the teardown URL rule does not link the passage"],
                         contract_problems(changed))


class EachHandOverPointsAtTheRule(unittest.TestCase):
    def setUp(self):
        self.texts = {name: read(path) for name, path in HANDOVERS.items()}

    def mutated(self, name, old, new):
        text = self.texts[name]
        changed = text.replace(old, new, 1)
        self.assertNotEqual(text, changed, "retarget this test: %r is gone" % old)
        return changed

    def test_every_hand_over_follows_the_rule(self):
        for name, text in self.texts.items():
            with self.subTest(module=name):
                self.assertEqual([], handover_problems(name, text))

    def test_a_dropped_link_is_reported(self):
        for name in self.texts:
            with self.subTest(module=name):
                changed = self.mutated(name, "#live-url)", ")")
                self.assertIn("%s: the hand-over does not link the rule" % name,
                              handover_problems(name, changed))

    def test_a_url_behind_a_label_is_reported(self):
        for name in self.texts:
            with self.subTest(module=name):
                changed = self.mutated(name, "running at `http://localhost:<port>`",
                                       "running at [Open the live app](http://localhost:<port>)")
                problems = handover_problems(name, changed)
                self.assertIn("%s: the hand-over shows the URL behind a link label" % name,
                              problems)
                self.assertIn("%s: the hand-over line does not show the URL in a code span"
                              % name, problems)

    def test_a_dropped_paste_sentence_is_reported(self):
        for name in self.texts:
            with self.subTest(module=name):
                changed = self.mutated(name, "or paste\n  that address into any browser you like",
                                       "now")
                self.assertIn("%s: the hand-over line does not say the address can be pasted"
                              % name, handover_problems(name, changed))

    def test_a_restated_rule_is_reported(self):
        for name in self.texts:
            with self.subTest(module=name):
                changed = self.mutated(name, "only behind a link label.",
                                       "only behind a link label, with no trailing slash.")
                self.assertIn("%s restates the rule (trailing slash)" % name,
                              handover_problems(name, changed))


if __name__ == "__main__":
    unittest.main()
