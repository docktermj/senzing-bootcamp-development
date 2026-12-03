"""A pair the engine holds apart takes its outcome from the stored relationship (#97).

For the data-discoveries near-miss, a guide called `why_entities` on two entities that the export
and `find_network` showed as an ambiguous `POSSIBLY_SAME` relationship. The why result read
`MATCH_LEVEL_CODE RESOLVED`. Read on its own, that says the two merged, the opposite of what a
near-miss shows. The guide got it right only because it already held the relationship. Three
sites in Query, Visualize, and Discover invited the wrong reading: the near-miss instruction did not
say where the outcome comes from, the quality-verdict sampling showed "the match key that joined
them" for possible-match pairs the engine did not join, and Discover introduced `why_entities` as
explaining "why they are (or are not) the same".

**One rule, stated once (INV-300).** The near-miss instruction, item 4 of the discoveries
document's findings sections in `phase1-query-visualize.md`, carries an anchored passage
(`#held-apart-outcome`) holding every clause. The quality-verdict sampling and Discover's
`why_entities` introduction each state, for their own use, that the outcome is the stored
relationship and the why result only explains it, and link the passage.

So the checks are:

- `near_miss_problems`: the anchored passage sits inside item 4, after the near-miss label and
  before item 5, and carries each clause: a pair with a stored relationship (Review queue,
  `RELATED_ENTITIES`, `find_network`), none without one; the relationship's match level and
  ambiguity beside the why result, with the outcome taken from the relationship; both stated when
  they disagree, the relationship named as what the engine stored; and an ambiguous pair's other
  links named as "also ambiguously linked to", never as the cause;
- `sampling_problems`: the "sample and show" paragraph shows each possible-match pair's stored
  match level and match key as the outcome, keeps the why result's `MATCH_LEVEL_CODE` out of the
  outcome, and links the passage;
- `discover_problems`: the `why_entities` bullet no longer says it explains "why they are (or are
  not) the same", says its result is the explanation and not the outcome, names the stored
  relationship, and links the passage.

Each check is a pure function over the shipped text, so each runs on a mutated copy as its negative
control and must report the clause it targets. Phrases are matched with `_wrapped_text`
(INV-346), so a re-flow cannot turn the guard red and a wrapped regression cannot turn it green.

Enforces INV-458 (registered 2026-12-02). ⚠️ It reads the shipped prose; it **cannot** establish that a live guide follows it, reads the
relationship before the why result, or words an ambiguous pair as written. That is a dry-run
observation.

Stdlib only; shipped files are read as text, never imported (INV-108).

Source issue: #97.

Run:  python3 -m unittest discover -s tests
"""

import re
import unittest
from pathlib import Path

from _wrapped_text import collapsed_blocks

REPO = Path(__file__).resolve().parent.parent
MODULE7 = REPO / "source" / "skills" / "module-07-query-visualize-discover"
QUERY = MODULE7 / "phase1-query-visualize.md"
DISCOVER = MODULE7 / "phase2-discover.md"

ANCHOR = '<a id="held-apart-outcome"></a>'
NEAR_MISS_LABEL = "`**Near-miss (the one that teaches more):**`"
ITEM_5 = "5. **`## Relationship networks`**"
SAMPLE_HEAD = "⛔ **Before stating any of the three verdicts, sample and show.**"
DISCOVER_BULLET = "- `why_entities`: compares two resolved entities"
SAME_FILE_LINK = "(#held-apart-outcome)"
CROSS_FILE_LINK = "(phase1-query-visualize.md#held-apart-outcome)"

#: Each clause the anchored passage must carry, by name.
NEAR_MISS_CLAUSES = (
    ("a pair with a stored relationship",
     r"Choose a pair with a stored relationship:\*\* a row of the `## Review queue`, an entry in "
     r"either entity's `RELATED_ENTITIES\[\]`, or a `find_network` link"),
    ("no stored relationship is not eligible",
     r"no stored relationship is not eligible as the near-miss"),
    ("the relationship beside the why result",
     r"Read the relationship first, and show it beside the why result:\*\* its match level"),
    ("the ambiguity marker", r"`IS_AMBIGUOUS` is 1, or the match key ends in `\(Ambiguous\)`"),
    ("the paths are looked up", r"get_sdk_reference\(topic='response_schemas'\)[^.]*INV-115"),
    ("the outcome from the relationship", r"State the outcome from the relationship\."),
    ("the why result explains only",
     r"`why_entities` result supplies the explanation only: its why key and its feature scores"),
    ("agreeing: stated once", r"When the two agree,\*\* state the outcome once, from the "
                              r"relationship"),
    ("disagreeing: state both, the relationship is what was stored",
     r"`MATCH_LEVEL_CODE` differs from the relationship's match level\*\*[^.]*state both, and "
     r"say that the relationship is what the engine stored"),
    ("no reason offered for the difference", r"Do not offer a reason for the difference"),
    ("also ambiguously linked to", r'"also ambiguously linked to \[entity\]"'),
    ("never the cause", r"Never word them as the cause of the ambiguity"),
)

#: Each clause the quality-verdict sampling must carry, by name.
SAMPLING_CLAUSES = (
    ("each possible-match pair, not joined",
     r"For each possible-match pair, which the engine did \*\*not\*\* join"),
    ("the stored match level and match key as the outcome",
     r"the stored relationship's match level and match key \(`RELATED_ENTITIES\[\]"
     r"\.MATCH_LEVEL_CODE` and `\.MATCH_KEY`[^)]*\) as the outcome"),
    ("the why result only explains", r"`why_entities` result only explains that outcome"),
    ("the why's match level is not the outcome",
     r"its own `MATCH_LEVEL_CODE` is never stated as the outcome"),
    ("the link", re.escape(SAME_FILE_LINK)),
)

#: Each clause Discover's `why_entities` bullet must carry, by name.
DISCOVER_CLAUSES = (
    ("explanation, not outcome", r"Its result is the explanation, not the outcome"),
    ("the stored relationship is the outcome",
     r"the outcome is the pair's stored relationship \(`RELATED_ENTITIES\[\]`"),
    ("the why's match level is not the outcome",
     r"the why result's own `MATCH_LEVEL_CODE` is never stated as the outcome"),
    ("the link", re.escape(CROSS_FILE_LINK)),
)

#: The wording the issue retired: it reads the why result as the verdict.
RETIRED_DISCOVER = r"explains why they are \(or are not\) the same"


def read(path):
    return path.read_text(encoding="utf-8")


def flat(text):
    """The whole text, each Markdown block collapsed, blocks joined by a blank line."""
    return "\n\n".join(block for block, _origin in collapsed_blocks(text))


def _missing(text, clauses):
    return ["missing clause: %s" % name for name, pattern in clauses
            if not re.search(pattern, text)]


def near_miss_problems(text):
    """Each clause of the held-apart rule the near-miss passage lost, by name."""
    if ANCHOR not in text:
        return ["no %s anchor" % ANCHOR]
    if NEAR_MISS_LABEL not in text or ITEM_5 not in text:
        return ["item 4's near-miss label or item 5 is gone, so the passage cannot be placed"]
    at = text.index(ANCHOR)
    problems = []
    if not text.index(NEAR_MISS_LABEL) < at < text.index(ITEM_5):
        problems.append("the anchor is not inside item 4, after the near-miss label and before "
                        "item 5")
    stop = text.find(ITEM_5, at)
    passage = flat(text[at:stop] if stop >= 0 else text[at:])
    return problems + _missing(passage, NEAR_MISS_CLAUSES)


def sampling_problems(text):
    """Each clause the quality-verdict sampling paragraph lost, by name."""
    for block, _origin in collapsed_blocks(text):
        if block.startswith(SAMPLE_HEAD):
            return _missing(block, SAMPLING_CLAUSES)
    return ["no paragraph opening %s" % SAMPLE_HEAD]


def discover_problems(text):
    """Each clause Discover's `why_entities` introduction lost, or the retired wording, by name."""
    collapsed = flat(text)
    start = collapsed.find(DISCOVER_BULLET)
    if start < 0:
        return ["no `why_entities` bullet in the SDK method introduction"]
    end = collapsed.find("\n\n", start)
    # The bullet is the text up to the next list item or the end of the block.
    rest = collapsed[start + len(DISCOVER_BULLET):end if end >= 0 else None]
    nxt = re.search(r" (?:- |\d+\. )", rest)
    bullet = DISCOVER_BULLET + (rest[:nxt.start()] if nxt else rest)
    problems = _missing(bullet, DISCOVER_CLAUSES)
    if re.search(RETIRED_DISCOVER, collapsed):
        problems.append("the retired wording is back: 'explains why they are (or are not) the "
                        "same' reads the why result as the outcome")
    return problems


class TheNearMissTakesItsOutcomeFromTheRelationship(unittest.TestCase):
    def test_the_shipped_passage_carries_every_clause(self):
        self.assertEqual([], near_miss_problems(read(QUERY)))

    def test_negative_control_each_clause_is_reported_when_removed(self):
        text = flat(read(QUERY))
        for name, pattern in NEAR_MISS_CLAUSES:
            with self.subTest(clause=name):
                mutated = re.sub(pattern, "XXXX", text, count=1)
                self.assertIn("missing clause: %s" % name, near_miss_problems(mutated))

    def test_negative_control_the_anchor_must_be_inside_item_4(self):
        text = read(QUERY)
        moved = text.replace(ANCHOR, "", 1).replace(ITEM_5, ITEM_5 + " " + ANCHOR, 1)
        self.assertTrue(any("not inside item 4" in p for p in near_miss_problems(moved)))
        self.assertTrue(near_miss_problems(text.replace(ANCHOR, "", 1)))


class TheQualitySamplingShowsTheStoredRelationship(unittest.TestCase):
    def test_the_shipped_paragraph_carries_every_clause(self):
        self.assertEqual([], sampling_problems(read(QUERY)))

    def test_negative_control_each_clause_is_reported_when_removed(self):
        text = flat(read(QUERY))
        for name, pattern in SAMPLING_CLAUSES:
            with self.subTest(clause=name):
                mutated = re.sub(pattern, "XXXX", text, count=1)
                self.assertIn("missing clause: %s" % name, sampling_problems(mutated))

    def test_the_link_resolves_to_the_passage_in_the_same_file(self):
        text = read(QUERY)
        self.assertIn(SAME_FILE_LINK, text)
        self.assertIn(ANCHOR, text)


class DiscoverDoesNotReadTheWhyAsTheOutcome(unittest.TestCase):
    def test_the_shipped_bullet_carries_every_clause(self):
        self.assertEqual([], discover_problems(read(DISCOVER)))

    def test_negative_control_each_clause_is_reported_when_removed(self):
        text = flat(read(DISCOVER))
        for name, pattern in DISCOVER_CLAUSES:
            with self.subTest(clause=name):
                mutated = re.sub(pattern, "XXXX", text, count=1)
                self.assertIn("missing clause: %s" % name, discover_problems(mutated))

    def test_negative_control_the_retired_wording_is_reported(self):
        text = read(DISCOVER).replace(
            "- `why_entities`: compares two resolved entities",
            "- `why_entities`: compares two resolved entities and explains why they are (or are "
            "not) the same; it",
            1,
        )
        self.assertTrue(any("retired wording" in p for p in discover_problems(text)))

    def test_the_cross_file_link_names_a_passage_that_exists(self):
        self.assertIn(CROSS_FILE_LINK, read(DISCOVER))
        self.assertIn(ANCHOR, read(QUERY))


if __name__ == "__main__":
    unittest.main()
