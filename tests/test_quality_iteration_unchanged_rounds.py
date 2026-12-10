"""A quality-iteration gate must not recommend repeating a round that changed nothing (#163).

Enforces **INV-480**, registered by the maintainer 2026-12-10. ⚠️ It reads the shipped text and runs
the helper; it **cannot** establish that a live guide runs the helper or reads its line correctly.

Data Processing's Phase D gate (UAT 100%, match accuracy 86%) sent a Bootcamper back through four
remap-and-reload rounds. No round changed the figures the gate presented, and each time the gate
offered "Iterate now" again, marked *(recommended)*, until the Bootcamper asked whether they were
going in circles. Both gates that offer the quality-iteration route (Module 6 Phase D and Module 7
step 3b) record each round's `before` and `after`, and neither read them back before asking.

The fix states the unchanged test once, in Module 7 step 3b's "The quality-iteration route"
(INV-300), backed by the bundled helper `quality_iteration_rounds.py`, which reads the gate's own
list in `config/bootcamp_progress.json` and prints `unchanged <N>`, `changed` or `none`. Both
gates link the test and restate none of it. On `unchanged <N>`, Module 6's gate moves
*(recommended)* from option 1 to option 2 on every branch that asks; Module 7's two questions
carry no marker and gain none. The questions keep a neutral lead and two numbered options
(INV-051/INV-056), and the return is still offered with no cap (INV-284). Module 7 now records
`after` before the verdict is presented, so its gate has something to compare.

What these tests pin:

1. The helper: unchanged, an unchanged streak, changed, a missing file, no entries, a latest
   entry with no `after`, each gate reading only its own list, and its command line.
2. The text: the one statement of the test in the route section, both gates linking it, each
   gate flipping *(recommended)* or declining to, Module 7's `after` timing, and no restatement.
   Each text check has a negative control that removes its site and must fail (INV-265), and
   every check holds on re-wrapped text (INV-346).
3. The build ships the helper in every assistant's package.

Run:  python3 -m unittest discover -s tests
"""
import importlib.util
import json
import os
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
SCRIPT = REPO_ROOT / "source" / "scripts" / "quality_iteration_rounds.py"
SKILLS = REPO_ROOT / "source" / "skills"
FILES = {
    "phase_d": SKILLS / "module-06-data-processing" / "phaseD-validation.md",
    "phase1": SKILLS / "module-07-query-visualize-discover" / "phase1-query-visualize.md",
}

ROUTE_ANCHOR = '<a id="the-quality-iteration-route"></a>'
TEST_ANCHOR = '<a id="the-unchanged-test"></a>'
TEST_LINK_M6 = "../module-07-query-visualize-discover/phase1-query-visualize.md#the-unchanged-test"
TEST_LINK_M7 = "(#the-unchanged-test)"
#: The one statement of the test. Its key clause must appear exactly once in source/skills.
RULE = "A round is unchanged when its `after` equals its `before` on every field `before` holds"
#: Phrases only a restatement of the test would carry.
RESTATEMENT = ["equals its `before`", "consecutive unchanged rounds", "by exact equality"]
M6_QUESTION = "👉 Most tests pass but there are gaps. What would you like to do? Reply with a number:"
M7_QUESTION = ("👉 Some of these near-misses point at the mapping. What would you like to do? "
               "Reply with a number:")


def load_module():
    """Import the helper by path, as a bundled script is imported."""
    spec = importlib.util.spec_from_file_location("quality_iteration_rounds_under_test", SCRIPT)
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


ROUNDS = load_module()


def plain(text):
    return text.replace("**", "")


def flat(text):
    return re.sub(r"\s+", " ", plain(text)).strip()


def section(text, start, end):
    """`text` from `start` up to `end`, both found in the flattened text; None when absent."""
    f = flat(text)
    i = f.find(flat(start))
    if i == -1:
        return None
    j = f.find(flat(end), i + len(flat(start)))
    return f[i:j if j != -1 else len(f)]


def read_all():
    return {key: path.read_text(encoding="utf-8") for key, path in FILES.items()}


# ---------------------------------------------------------------------------------- checks


def route_problems(phase1):
    """The route states the test once, names the helper, keeps no cap, and times `after` early."""
    problems = []
    route = section(phase1, ROUTE_ANCHOR, "Outcomes 2 and 3 of")
    if route is None:
        return ["the quality-iteration route is missing"]
    test = section(phase1, TEST_ANCHOR, "Outcomes 2 and 3 of")
    if test is None or test not in route:
        return ["the unchanged test is not in the route's section"]
    for needle in [
        "(INV-300) This is the one statement of the test, for both return points",
        RULE,
        "N counts the consecutive unchanged rounds at the end of the list",
        'python3 "{{host.scripts_dir}}/quality_iteration_rounds.py" <return_to>',
        "`{{host.scripts_relative}}/quality_iteration_rounds.py`",
        "`unchanged <N>`:",
        "The last N rounds didn't change your results.",
        "a different source or attribute, or adjusted expectations",
        "`changed` or `none`: no statement",
        "the return is still offered with no cap",
        "no third option is added",
    ]:
        if flat(needle) not in test:
            problems.append("the unchanged test does not say %r" % needle)
    if "step 3b's checkpoint" in flat(phase1):
        problems.append("the route still records Module 7's `after` at step 3b's checkpoint")
    if flat("Before presenting the verdict, record the new indicators as `after` on the latest "
            "`module_7_query.quality_iterations` entry") not in route:
        problems.append("the route does not record Module 7's `after` before the verdict")
    return problems


def module_6_problems(phase_d):
    """Module 6's gate links the test and flips *(recommended)* on every asking branch."""
    problems = []
    gate = section(phase_d, "After a round that changed nothing.", "Handling each answer")
    if gate is None:
        return ["Phase D's gate has no unchanged-round paragraph"]
    for needle in [
        "[the unchanged test](%s)" % TEST_LINK_M6,
        "with `module_6_phase_d`",
        "Before asking this question or the UAT-not-established question",
        "before the 👉",
        "on every branch that asks, option 1 carries no *(recommended)* and option 2 carries it",
        "On `changed` or `none`, each question reads as above",
    ]:
        if flat(needle) not in gate:
            problems.append("Phase D's gate does not say %r" % needle)
    if flat(phase_d).count(flat(M6_QUESTION)) != 1:
        problems.append("Phase D's pinned gate question is not asked word for word once")
    return problems


def module_7_problems(phase1):
    """Module 7's Poor and Marginal questions link the test and gain no marker."""
    problems = []
    outcome = section(phase1, "1. Mapping-actionable", "2. Not mapping-actionable")
    if outcome is None:
        return ["the cause check's outcome 1 is missing"]
    for needle in [
        "run [the unchanged test]%s with `module_7_step_3b`" % TEST_LINK_M7,
        "Before either question",
        "give its statement and line before the 👉",
        "Neither question gains a *(recommended)* marker",
    ]:
        if flat(needle) not in outcome:
            problems.append("step 3b's outcome 1 does not say %r" % needle)
    question = section(phase1, M7_QUESTION, "Handling each answer")
    if question is None:
        problems.append("the Marginal question is missing")
    elif "(recommended)" in question:
        problems.append("the Marginal question carries a *(recommended)* marker")
    return problems


def restatement_problems(texts):
    """The rule appears once in source/skills; no gate restates the test."""
    problems = []
    skills = {p: p.read_text(encoding="utf-8") for p in SKILLS.rglob("*.md")}
    for key, path in FILES.items():
        skills[path] = texts[key]
    hits = sum(flat(t).count(flat(RULE)) for t in skills.values())
    if hits != 1:
        problems.append("the unchanged test is stated %d times, not once" % hits)
    gate_6 = flat(texts["phase_d"])
    outside_route = flat(texts["phase1"]).replace(
        section(texts["phase1"], TEST_ANCHOR, "Outcomes 2 and 3 of") or "", "")
    for where, text in (("Phase D", gate_6), ("step 3b outside the route", outside_route)):
        for phrase in RESTATEMENT:
            if flat(phrase) in text:
                problems.append("%s restates the test (%r)" % (where, phrase))
    return problems


# ------------------------------------------------------------------------------- the helper


class Project:
    """A temp project root holding `config/bootcamp_progress.json`, or none."""

    def __init__(self, progress=None, raw=None):
        self.progress, self.raw = progress, raw

    def __enter__(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = self.tmp.name
        self.path = os.path.join(self.root, "config", "bootcamp_progress.json")
        if self.progress is not None or self.raw is not None:
            os.makedirs(os.path.dirname(self.path))
            with open(self.path, "w", encoding="utf-8") as fh:
                fh.write(self.raw if self.raw is not None
                         else json.dumps(self.progress, ensure_ascii=False))
        return self

    def __exit__(self, *exc):
        self.tmp.cleanup()

    def verdict(self, gate):
        return ROUNDS.verdict(gate, self.path)


M6_BEFORE = {"uat_pct": 100, "match_accuracy_pct": 86, "match_key_audit": "finding",
             "how_state_audit": "no finding"}


def m6(*rounds):
    return {"module_6_processing": {"quality_iterations": list(rounds)}}


def entry(before, after=None):
    record = {"return_to": "module_6_phase_d", "sources": ["CUSTOMERS"],
              "from_verdict": "uat_90_accuracy_below_90", "started_at": "2026-12-09T10:00:00Z",
              "before": before}
    if after is not None:
        record["after"] = after
    return record


class TheHelperReadsTheGatesOwnList(unittest.TestCase):

    def test_an_unchanged_round(self):
        with Project(m6(entry(M6_BEFORE, dict(M6_BEFORE)))) as p:
            self.assertEqual("unchanged 1", p.verdict("module_6_phase_d"))

    def test_consecutive_unchanged_rounds_are_counted(self):
        changed = dict(M6_BEFORE, match_accuracy_pct=80)
        rounds = [entry(changed, M6_BEFORE)] + [entry(M6_BEFORE, dict(M6_BEFORE))] * 3
        with Project(m6(*rounds)) as p:
            self.assertEqual("unchanged 3", p.verdict("module_6_phase_d"))

    def test_a_changed_latest_round_decides(self):
        after = dict(M6_BEFORE, match_accuracy_pct=87)
        with Project(m6(entry(M6_BEFORE, dict(M6_BEFORE)), entry(M6_BEFORE, after))) as p:
            self.assertEqual("changed", p.verdict("module_6_phase_d"))

    def test_a_field_missing_from_after_is_a_change(self):
        after = {k: v for k, v in M6_BEFORE.items() if k != "how_state_audit"}
        with Project(m6(entry(M6_BEFORE, after))) as p:
            self.assertEqual("changed", p.verdict("module_6_phase_d"))

    def test_only_the_fields_before_holds_are_compared(self):
        """The 5-record round: a figure `before` never held does not make a change."""
        after = dict(M6_BEFORE, mapped_records_changed=5)
        with Project(m6(entry(M6_BEFORE, after))) as p:
            self.assertEqual("unchanged 1", p.verdict("module_6_phase_d"))

    def test_a_missing_file_is_no_comparison(self):
        with Project() as p:
            self.assertFalse(os.path.exists(p.path))
            self.assertEqual("none", p.verdict("module_6_phase_d"))

    def test_an_unreadable_file_is_no_comparison(self):
        with Project(raw="{not json") as p:
            self.assertEqual("none", p.verdict("module_6_phase_d"))

    def test_no_entries_is_no_comparison(self):
        for progress in ({}, {"module_6_processing": {}}, m6()):
            with self.subTest(progress=progress), Project(progress) as p:
                self.assertEqual("none", p.verdict("module_6_phase_d"))

    def test_a_latest_entry_with_no_after_is_no_comparison(self):
        with Project(m6(entry(M6_BEFORE, dict(M6_BEFORE)), entry(M6_BEFORE))) as p:
            self.assertEqual("none", p.verdict("module_6_phase_d"))

    def test_each_gate_reads_only_its_own_list(self):
        indicators = {"possible_match_pct": 12.5, "multi_source_pct": 40, "largest_entity": 9}
        progress = m6(entry(M6_BEFORE, dict(M6_BEFORE, uat_pct=90)))
        progress["module_7_query"] = {"quality_iterations": [entry(indicators, dict(indicators))]}
        with Project(progress) as p:
            self.assertEqual("changed", p.verdict("module_6_phase_d"))
            self.assertEqual("unchanged 1", p.verdict("module_7_step_3b"))

    def test_non_ascii_text_reads_as_utf8(self):
        before = dict(M6_BEFORE, match_key_audit="suppressor: NAME+ADDRESS — ÅSA")
        with Project(m6(entry(before, dict(before)))) as p:
            self.assertEqual("unchanged 1", p.verdict("module_6_phase_d"))

    def test_the_command_line_runs_from_the_project_root(self):
        with Project(m6(entry(M6_BEFORE, dict(M6_BEFORE)))) as p:
            done = subprocess.run([sys.executable, str(SCRIPT), "module_6_phase_d"], cwd=p.root,
                                  capture_output=True, text=True, encoding="utf-8")
            self.assertEqual(0, done.returncode, done.stderr)
            self.assertEqual("unchanged 1\n", done.stdout.replace("\r\n", "\n"))

    def test_an_unknown_gate_is_refused(self):
        with Project() as p:
            done = subprocess.run([sys.executable, str(SCRIPT), "module_5_step_7"], cwd=p.root,
                                  capture_output=True, text=True, encoding="utf-8")
            self.assertEqual(2, done.returncode)

    def test_the_gate_names_are_the_routes_return_to_values(self):
        phase1 = flat(FILES["phase1"].read_text(encoding="utf-8"))
        self.assertIn('"return_to": "module_7_step_3b | module_6_phase_d"', phase1)
        self.assertEqual({"module_6_phase_d", "module_7_step_3b"}, set(ROUNDS.GATES))


# ---------------------------------------------------------------------------------- the text


class TheLiveFilesMeetEveryCriterion(unittest.TestCase):

    def setUp(self):
        self.texts = read_all()

    def test_the_route_states_the_test_once(self):
        self.assertEqual([], route_problems(self.texts["phase1"]))

    def test_module_6_links_the_test_and_flips_recommended(self):
        self.assertEqual([], module_6_problems(self.texts["phase_d"]))

    def test_module_7_links_the_test_and_adds_no_marker(self):
        self.assertEqual([], module_7_problems(self.texts["phase1"]))

    def test_no_gate_restates_the_test(self):
        self.assertEqual([], restatement_problems(self.texts))

    def test_the_helper_the_route_names_is_bundled(self):
        self.assertTrue(SCRIPT.is_file())


class EachCheckFailsWhenItsSiteIsRemoved(unittest.TestCase):
    """Negative controls (INV-265): each mutation must make its check report a problem."""

    def setUp(self):
        self.texts = read_all()

    def mutated(self, key, old, new=""):
        self.assertIn(old, self.texts[key], "negative control is stale: %r is gone" % old[:60])
        texts = dict(self.texts)
        texts[key] = texts[key].replace(old, new, 1)
        return texts

    def test_removing_the_module_6_link_fails(self):
        texts = self.mutated("phase_d", TEST_LINK_M6, "#nowhere")
        self.assertTrue(module_6_problems(texts["phase_d"]))

    def test_keeping_option_1_recommended_fails(self):
        texts = self.mutated("phase_d", "option 1\ncarries no *(recommended)* and option 2 carries it",
                             "option 1 keeps *(recommended)*")
        self.assertTrue(module_6_problems(texts["phase_d"]))

    def test_removing_the_module_7_link_fails(self):
        texts = self.mutated("phase1", "run [the unchanged test](#the-unchanged-test) with",
                             "run the check with")
        self.assertTrue(module_7_problems(texts["phase1"]))

    def test_adding_a_marker_to_the_marginal_question_fails(self):
        texts = self.mutated("phase1", "1. Proceed to the visualizations with the results as they are.",
                             "1. Proceed to the visualizations with the results as they are. "
                             "*(recommended)*")
        self.assertTrue(module_7_problems(texts["phase1"]))

    def test_restating_the_test_in_module_6_fails(self):
        texts = self.mutated("phase_d", "**After a round that changed nothing.**",
                             "**After a round that changed nothing.** A round is unchanged when "
                             "its `after` equals its `before` on every field `before` holds.")
        self.assertTrue(restatement_problems(texts))

    def test_restating_the_test_in_step_3b_fails(self):
        texts = self.mutated("phase1", "Neither\n   question gains",
                             "A round's `after` equals its `before`. Neither\n   question gains")
        self.assertTrue(restatement_problems(texts))

    def test_removing_the_one_statement_fails(self):
        texts = self.mutated("phase1", "A round is **unchanged** when", "A round is **flat** when")
        self.assertTrue(route_problems(texts["phase1"]))
        self.assertTrue(restatement_problems(texts))

    def test_moving_the_test_out_of_the_route_fails(self):
        texts = self.mutated("phase1", ROUTE_ANCHOR, "")
        self.assertTrue(route_problems(texts["phase1"]))

    def test_restoring_the_checkpoint_timing_fails(self):
        texts = self.mutated("phase1", "Before presenting the verdict, record the\n   new indicators",
                             "At step 3b's checkpoint, record the\n   new indicators")
        self.assertTrue(route_problems(texts["phase1"]))

    def test_a_cap_on_rounds_fails(self):
        texts = self.mutated("phase1", "the return is still\noffered with no cap",
                             "the return is offered at most three times")
        self.assertTrue(route_problems(texts["phase1"]))


class ReWrapping(unittest.TestCase):
    """Every text check holds when the prose is re-wrapped to one word per line (INV-346)."""

    def test_rewrapped_files_pass(self):
        texts = {k: re.sub(r"(?<=\S) (?=\S)", "\n", v) for k, v in read_all().items()}
        self.assertEqual([], route_problems(texts["phase1"]))
        self.assertEqual([], module_6_problems(texts["phase_d"]))
        self.assertEqual([], module_7_problems(texts["phase1"]))


# ---------------------------------------------------------------------------------- the build


class EveryPackageShipsTheHelper(unittest.TestCase):

    def test_each_assistant_package_carries_the_helper(self):
        from _built import built, host_ids

        for host in host_ids():
            with self.subTest(host=host):
                found = list(built(host).rglob(SCRIPT.name))
                self.assertEqual(1, len(found), "%s ships %d copies" % (host, len(found)))


if __name__ == "__main__":
    unittest.main()
