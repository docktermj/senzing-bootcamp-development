"""Three Module 7 instructions state what to do instead of leaving the guide to guess (#166).

Each was a judgment call on the 2026-09-25 phase-3 walk of Query, Visualize, and Discover:

1. **Where the teardown question goes.** "👉 Ready for me to stop the visualization server?" sat
   inside step 3c, so it read as step 3c's closing question. The walk nearly ended 3c on it, which
   would have put two 👉 questions in one turn next to the Discover opt-in (INV-251). It now has one
   labeled step of its own, after the Query Completeness Gate and before module completion.
2. **"Relationship clusters" in step 4a.** The step asked for "K relationship clusters" but counted
   entities with one or more relationships, so the checkpoint's `relationships` figure (559 on the
   walk) was entities, not clusters. It also counted disclosed relationships only, while step 4d
   demonstrates discovered ones too, so data with only discovered links skipped step 4d.
3. **A 2-degree path with no method.** Step 4d asked for a `find_path` pair "2+ degrees apart if
   available" and gave no way to find one. On address-dense data almost every pair is directly
   linked; the walk tried seven pairs before finding one through a hub's neighbors.

⛔ The negative control for (1) is to put the teardown question back in step 3c: the test must fail.

A fourth came from bootcamper feedback (#86):

4. **The Discover opt-in written from a summary.** The step 3c → step 4 hand-off described the
   opt-in as a choice ("can decline or exit early") and did not quote the pinned question, so a
   guide asked "explore the Discover phase, or move straight to wrapping up?" — two choices joined
   by "or", which a bare "yes" cannot answer (INV-051). The hand-off now says to load
   ``phase2-discover.md`` and ask its step-4 question verbatim (INV-056), and quotes it. The quote
   is a checked copy: the pinned text is read from ``phase2-discover.md``, never restated here.

Stdlib only; nothing under ``source/`` is imported (INV-108).
"""

import re
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
M7 = REPO / "source" / "skills" / "module-07-query-visualize-discover"
PHASE1 = M7 / "phase1-query-visualize.md"
PHASE2 = M7 / "phase2-discover.md"
PHASE2B = M7 / "phase2b-discover.md"

TEARDOWN_QUESTION = "> 👉 **Ready for me to stop the visualization server?**"
TEARDOWN_HEADING = "## Visualization server teardown"
GATE_HEADING = "## Query Completeness Gate"
STEP_3C_HEADING = "### 3c. Visualization offer"
COMPLETION_TEXT = re.compile(r"run the standard \*\*Module Completion\*\*\s+process")
HANDOFF_HEADING = "## Next: Discover phase (step 4)"
OPT_IN_HEADING = "### Introduction and opt-in"
STEP_3C_MENTION = "Do not ask about stopping the server here"
RETIRED_HANDOFF = "can decline or exit early"


def read(path):
    return path.read_text(encoding="utf-8")


def flat(text):
    """Whitespace-collapsed, so an assertion survives a re-wrap of the paragraph."""
    return re.sub(r"\s+", " ", text)


def section(text, heading, level="## "):
    """The text from ``heading`` to the next heading of the same or a higher level."""
    start = text.index(heading)
    stops = ["\n" + "#" * n + " " for n in range(1, level.count("#") + 1)]
    ends = [text.find(stop, start + len(heading)) for stop in stops]
    ends = [e for e in ends if e != -1]
    return text[start:min(ends)] if ends else text[start:]


class TheScanIsNotVacuous(unittest.TestCase):
    def test_every_file_and_anchor_exists(self):
        for path in (PHASE1, PHASE2, PHASE2B):
            with self.subTest(file=path.name):
                self.assertTrue(path.is_file(), "%s moved" % path.relative_to(REPO))
        text = read(PHASE1)
        for anchor in (GATE_HEADING, STEP_3C_HEADING, TEARDOWN_HEADING):
            with self.subTest(anchor=anchor):
                self.assertIn(anchor, text, "the anchor %r moved — retarget this test" % anchor)
        self.assertRegex(text, COMPLETION_TEXT, "the Module Completion text moved")


class TheTeardownQuestionHasOnePlace(unittest.TestCase):
    """(1) After the Completeness Gate, before module completion, and never in step 3c."""

    def setUp(self):
        self.text = read(PHASE1)

    def test_it_is_asked_exactly_once(self):
        self.assertEqual(
            1, self.text.count("stop the visualization server"),
            "the teardown question must appear exactly once in phase1-query-visualize.md; a "
            "second copy is a second place the guide may ask it")
        self.assertEqual(1, self.text.count(TEARDOWN_QUESTION))

    def test_it_sits_after_the_gate_and_before_module_completion(self):
        question = self.text.index(TEARDOWN_QUESTION)
        gate = self.text.index(GATE_HEADING)
        completion = COMPLETION_TEXT.search(self.text).start()
        self.assertLess(
            gate, question,
            "the teardown question must come after the Query Completeness Gate heading; asked "
            "earlier it collides with the Discover opt-in or the gate (INV-251)")
        self.assertLess(
            question, completion,
            "the teardown question must come before the Module Completion process, whose last "
            "act is the graduation offer")

    def test_it_lives_in_its_own_labeled_step(self):
        self.assertIn(
            TEARDOWN_QUESTION, section(self.text, TEARDOWN_HEADING),
            "the teardown question must sit under its own labeled step")

    def test_step_3c_no_longer_asks_it(self):
        step_3c = section(self.text, STEP_3C_HEADING, level="### ")
        self.assertNotIn(
            "stop the visualization server", step_3c,
            "step 3c must not ask the teardown question: it reads as step 3c's closing "
            "question and ends the turn next to the Discover opt-in")

    def test_step_3c_points_forward_to_the_new_step(self):
        step_3c = flat(section(self.text, STEP_3C_HEADING, level="### "))
        self.assertIn("with the server still running", step_3c,
                      "step 3c must keep the leave-it-running hand-off")
        self.assertIn(
            '"Visualization server teardown"', step_3c,
            "step 3c must point forward to the step that asks the question, so a reader of 3c "
            "knows the question exists and where it is")


class TheTeardownStepIsItsOwnTurn(unittest.TestCase):
    """(1) continued: the step's own rules, and what moved with the question."""

    def setUp(self):
        self.step = section(read(PHASE1), TEARDOWN_HEADING)
        self.flat = flat(self.step)

    def test_it_says_the_question_is_its_own_turn(self):
        self.assertRegex(self.flat, r"(?i)this question is its own turn")
        self.assertRegex(
            self.flat, r"(?i)do not combine it with the graduation offer or any other 👉 question",
            "the step must forbid combining the question with the graduation offer or any other "
            "👉 question")
        self.assertIn("INV-251", self.flat)

    def test_it_is_skipped_when_no_server_was_started(self):
        self.assertRegex(
            self.flat, r"(?i)skip this step silently if no server was started",
            "a Bootcamper who declined the visualization has no server to stop and must not be "
            "asked about one")

    def test_the_wording_is_pinned_verbatim(self):
        self.assertIn(TEARDOWN_QUESTION + "\n", self.step,
                      "the pinned wording (INV-056) must be unchanged and on a line of its own")
        self.assertIn("INV-056", self.flat)

    def test_the_no_purge_disclosure_moved_with_it_and_precedes_it(self):
        disclosure = self.step.find("nothing here is\npurged")
        if disclosure == -1:
            disclosure = self.step.find("nothing here is purged")
        self.assertNotEqual(-1, disclosure, "the no-purge disclosure must move with the question")
        question = self.step.find(TEARDOWN_QUESTION)
        self.assertNotEqual(-1, question, "the teardown question is missing from its step")
        self.assertLess(
            disclosure, question,
            "the disclosure informs the answer, so it must precede the question (INV-211)")
        self.assertRegex(self.flat, r"(?i)snapshot keeps every tab except the live")

    def test_the_not_yet_handling_moved_with_it(self):
        self.assertRegex(self.flat, r'(?i)no or not yet')
        self.assertRegex(self.flat, r"(?i)do not re-ask on a loop")
        self.assertRegex(self.flat, r"(?i)say plainly that it is still running and how to stop it")
        self.assertRegex(
            self.flat, r"(?i)no second teardown question is asked",
            "keeping exploring after the graduation offer must not produce a second teardown "
            "question (INV-006)")


class StepFourACountsEntitiesWithRelationships(unittest.TestCase):
    """(2) The wording, the count and the checkpoint all describe the same thing."""

    def test_relationship_clusters_is_gone_from_module_7(self):
        for path in sorted(M7.glob("*.md")):
            with self.subTest(file=path.name):
                self.assertNotRegex(
                    flat(read(path)), r"(?i)relationship clusters?",
                    "step 4a counts entities with relationships; calling them clusters makes "
                    "the checkpoint's figure mean something it does not count")

    def setUp(self):
        text = read(PHASE2)
        start = text.index("### Step 4a")
        self.step_4a = flat(text[start:text.index("### Step 4b", start)])

    def test_it_counts_disclosed_and_discovered_relationships(self):
        self.assertRegex(self.step_4a, r"(?i)entities with relationships")
        self.assertRegex(
            self.step_4a, r"(?i)disclosed or discovered",
            "step 4a must count both kinds: step 4d demonstrates both, and data with only "
            "discovered links would otherwise skip step 4d")
        self.assertIn("INV-115", self.step_4a,
                      "the relationship fields' shape must be read before counting")

    def test_the_checkpoint_keeps_its_key_and_says_it_counts_entities(self):
        self.assertIn('"relationships": K', self.step_4a,
                      "the `relationships` key must keep its name so older progress files match")
        self.assertRegex(
            self.step_4a, r"(?i)K is a count of \*\*entities\*\*, not of clusters",
            "the checkpoint text must say that `relationships` is a count of entities")


class StepFourDGivesAMethodForATwoDegreePath(unittest.TestCase):
    """(3) The hub method, bounded at three hubs, and the 1-degree fallback."""

    def setUp(self):
        text = read(PHASE2B)
        start = text.index("4. **find_path demonstration:**")
        self.item = flat(text[start:text.index("5. **Network structure explanation:**", start)])

    def test_it_names_the_hub_method(self):
        for pattern, why in (
            (r"(?i)entity with the most relationships from step 4a", "the hub is the most-related entity"),
            (r"(?i)two of its neighbors that are \*\*not related to each other\*\*",
             "the pair is two neighbors not related to each other"),
            (r"(?i)confirm with `find_path`", "find_path confirms the pair"),
            (r"(?i)stop after three hubs", "the search is bounded at three hubs"),
        ):
            with self.subTest(rule=why):
                self.assertRegex(self.item, pattern, "step 4d must say: %s" % why)

    def test_the_degree_limit_comes_from_the_reference(self):
        self.assertRegex(
            self.item, r"(?i)degree limit high enough to return a 2-degree path",
            "a degree limit of 1 cannot return the path the method looks for")
        self.assertIn("get_sdk_reference", self.item)

    def test_it_gives_the_one_degree_fallback_and_says_so_plainly(self):
        self.assertRegex(
            self.item, r"(?i)if no 2\+ degree pair is found after three hubs",
            "step 4d must say what to do when the method finds nothing")
        self.assertRegex(self.item, r"(?i)directly linked \(1-degree\) pair")
        self.assertRegex(
            self.item, r"(?i)say plainly that this data has no path of 2\+ degrees to show",
            "a 1-degree demonstration must not pass itself off as a multi-hop path")


def plain_question(line):
    """A question line without its 👉 marker, bold markup or blockquote prefix."""
    line = line.strip()
    if line.startswith(">"):
        line = line[1:]
    return line.replace("👉", "").replace("**", "").strip()


def pinned_opt_in(phase2):
    """The one 👉 line under step 4's "Introduction and opt-in" in ``phase2-discover.md``."""
    lines = [line for line in section(phase2, OPT_IN_HEADING, level="### ").splitlines()
             if line.lstrip().startswith("👉")]
    return plain_question(lines[0]) if len(lines) == 1 else None


def handoff_problems(phase1, phase2):
    """(4) What is wrong with the step 3c → step 4 hand-off; empty when it is right."""
    pinned = pinned_opt_in(phase2)
    if pinned is None:
        return ["phase2-discover.md step 4 no longer has exactly one 👉 opt-in question"]
    if HANDOFF_HEADING not in phase1:
        return ["the %r hand-off moved — retarget this test" % HANDOFF_HEADING]
    handoff = section(phase1, HANDOFF_HEADING)
    problems = []
    if "phase2-discover.md" not in handoff:
        problems.append("the hand-off no longer names phase2-discover.md")
    if "verbatim" not in handoff:
        problems.append("the hand-off no longer says to ask the opt-in verbatim (INV-056)")
    quotes = [plain_question(line) for line in handoff.splitlines() if line.startswith(">")]
    if quotes != [pinned]:
        problems.append("the hand-off's quoted opt-in %r differs from the pinned question %r in "
                        "phase2-discover.md step 4" % (quotes, pinned))
    marked = [line for line in handoff.splitlines() if "👉" in line]
    if marked:
        problems.append("the hand-off has a 👉 line of its own, so it reads as a turn that asks "
                        "(INV-251): %r" % marked)
    if "decline or exit" in flat(handoff):
        problems.append("the hand-off still says \"decline or exit\", which reads as a two-choice "
                        "question to put to the bootcamper (INV-051)")
    if STEP_3C_MENTION not in phase1:
        problems.append("the step-3c mention of the Discover opt-in moved — retarget this test")
    else:
        start = phase1.index(STEP_3C_MENTION)
        mention = flat(phase1[start:phase1.find("\n\n", start)])
        for needed in ("Discover opt-in", "`phase2-discover.md` step 4", "verbatim"):
            if needed not in mention:
                problems.append("the step-3c mention of the Discover opt-in no longer carries "
                                "%r, so it does not point to the pinned question" % needed)
    return problems


class TheDiscoverHandoffAsksThePinnedOptIn(unittest.TestCase):
    """(4) The hand-off points to the pinned question and offers no "X or Y" of its own."""

    def setUp(self):
        self.phase1 = read(PHASE1)
        self.phase2 = read(PHASE2)

    def test_the_pinned_question_is_found(self):
        pinned = pinned_opt_in(self.phase2)
        self.assertIsNotNone(pinned, "phase2-discover.md step 4 must pin exactly one 👉 opt-in")
        self.assertTrue(pinned.endswith("?"), "the pinned opt-in moved: %r" % pinned)

    def test_the_handoff_is_right(self):
        self.assertEqual([], handoff_problems(self.phase1, self.phase2))

    def test_restoring_the_old_sentence_is_reported(self):
        handoff = section(self.phase1, HANDOFF_HEADING)
        broken = self.phase1.replace(
            handoff, handoff.replace(
                "\n\n- Load `phase2-discover.md` for steps 4a",
                " The bootcamper can decline\nor exit early at any demonstration point.\n\n"
                "- Load `phase2-discover.md` for steps 4a", 1), 1)
        self.assertIn(RETIRED_HANDOFF, flat(broken), "the control did not apply")
        self.assertTrue(any("decline or exit" in p for p in handoff_problems(broken, self.phase2)))

    def test_changing_one_word_of_the_quote_is_reported(self):
        quote = "> Would you like to explore Senzing's"
        self.assertEqual(1, self.phase1.count(quote), "the control did not apply")
        broken = self.phase1.replace(quote, "> Would you like to explore Senzing's more", 1)
        self.assertTrue(any("differs from the pinned" in p
                            for p in handoff_problems(broken, self.phase2)))

    def test_changing_one_word_of_the_pinned_question_is_reported(self):
        broken = self.phase2.replace("👉 **Would you like to explore", "👉 **Would you like to try", 1)
        self.assertNotEqual(self.phase2, broken, "the control did not apply")
        self.assertTrue(any("differs from the pinned" in p
                            for p in handoff_problems(self.phase1, broken)))

    def test_dropping_the_source_or_verbatim_is_reported(self):
        handoff = section(self.phase1, HANDOFF_HEADING)
        for word, expected in (("verbatim", "verbatim"), ("phase2-discover.md", "names")):
            with self.subTest(dropped=word):
                broken = self.phase1.replace(handoff, handoff.replace(word, "elsewhere"), 1)
                self.assertTrue(any(expected in p for p in handoff_problems(broken, self.phase2)))

    def test_a_marked_quote_is_reported(self):
        broken = self.phase1.replace("> Would you like", "> 👉 Would you like", 1)
        self.assertNotEqual(self.phase1, broken, "the control did not apply")
        self.assertTrue(any("👉 line" in p for p in handoff_problems(broken, self.phase2)))

    def test_the_step_3c_mention_without_the_pointer_is_reported(self):
        old = "the next question is the Discover opt-in — the pinned question in"
        self.assertEqual(1, self.phase1.count(old), "the control did not apply")
        start = self.phase1.index(old)
        end = self.phase1.index("— and one turn carries", start)
        broken = self.phase1[:start] + "the next question is the Discover opt-in " + self.phase1[end:]
        self.assertTrue(any("step-3c mention" in p for p in handoff_problems(broken, self.phase2)))


if __name__ == "__main__":
    unittest.main()
