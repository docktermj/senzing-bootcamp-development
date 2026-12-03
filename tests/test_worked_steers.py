"""In each Act 2 hands-on module a failure is classified by its cause before anything is shown (#99).

#484 made the first failure of each Act 2 hands-on module a worked steer, whoever caused it, and
from Data processing on it asked the Bootcamper how to fix code they did not write. A Bootcamper
hit two compile failures that were the guide's own slips (#95, #96): "Compile failures slow me
down and erode trust." INV-352's dated note of 2026-12-01 (#99) replaced that rule: the guide
classifies each trigger first, tells the Bootcamper and asks how to change their choice only when
the failure's own evidence names something they specified, and fixes every other failure in
silence. When unsure, a failure is internal. This file pins the rule as #99 restates it.

**One shared rule, cited (INV-300).** The rule is stated once, in `ground-rules.md` → "Worked
steers" (the section keeps that name and its `worked-steers` anchor, so every pointer still
resolves). Each of the four Act 2 hands-on modules (Data collection; Data Quality, Mapping, and
Transformation; Data processing; Query, Visualize, and Discover) points there from its `SKILL.md`
in a sentence that states the rule, and holds no copy. Act 1 (up to and including Truth Set
visualization) does not cite it.

So the clauses are checked where they live:

- **In the shared section** (`rule_problems`): the triggers, never staged, the classification
  (Bootcamper-caused only on quoted evidence, internal otherwise, internal when unsure, a reversal
  always internal), the Bootcamper-caused notice (its two lines, naming the cause), the pinned 👉,
  the guide writing the code, the "not sure" answer, never asking twice, the question already due,
  minimal verbosity (INV-214), the silent internal fix, the record with `cause` and `asked`, a
  missing `cause` reading as internal, and the resume guard on `asked`.
- **The superseded clauses** (`retired_problems`): "at most one per module, only the first",
  "never dropped", the ask-first 👉, the statement-only form before Data processing, the
  `Worked steer shown:` checkpoint line and the "cannot learn to steer it" rationale. Each is
  reported if it comes back, anywhere in the skill files.
- **Per module** (`citation_problems`): the pointer with INV-300 and INV-352, a sentence stating
  the rule by cause, the names of what it defers to, and no copy of a rule-only clause.
- **At every pointer, derived** (`pointer_citation_problems`, #519): every shipped sentence that
  points at "Worked steers", found by scan rather than from `ACT2` (INV-246), cites INV-352.
- **Act 1** (`act1_problems`): no mention of the rule and no copy of its question.
- **The silent-filing section** (`cross_reference_problems`): #99 deleted its cross-reference
  that made a reversal the module's worked steer, because a reversal is always internal now; the
  filing stays silent.
- **The trigger record (#856)** (`rule_problems`, `filing_mark_problems`): defined once in the
  shared section; the silent-filing section, `feedback.md` → "Silent in-run append" step 4 and
  graduation's Step 0 handle a reversal's `filed` mark. `definition_once_problems` fails a copy
  of the entry's shape in any other skill file. Module completion's Step 0b, which reads the
  record, is pinned in `tests/test_module_completion_step_0.py`.

The checks are pure functions over a file's text, so each also runs on a mutated copy as its
negative control (`TheChecksCatchARegression`). Each mutation must make the check report the
problem it targets, not merely some problem. Among them, the two #99 names: an internal failure
that shows a notice, and a Bootcamper-caused notice that does not name its cause.

**Changed by #99, because they asserted the superseded rule:** every `RULE_REQUIRED` clause on
"at most one", "never dropped", the ask-first 👉 and its answer handling, the statement form, and
the `Worked steer shown:` checkpoint note; `FORM` and the per-module statement and ask-first
checks; `POINTER_NAMES`; and `cross_reference_problems`, which required the cross-reference #99
deletes and now requires its absence. Nothing else was relaxed.

⚠️ **What the derived scan cannot see** (`tests/_pointer_sites.py` says how it reads): a pointer
that names the section in other words, with neither the quoted name "Worked steers" nor the
`ground-rules.md#worked-steers` anchor; a pointer outside `source/` or outside Markdown; the
owner's own cross-references inside `ground-rules.md`, which are excluded; whether INV-352 is
the right invariant for what the sentence says; and a sentence cut early at an abbreviation.

⚠️ **The 👉 counts read single lines on purpose (INV-346).** The pinned question sits on its own
line inside backticks; counting lines that contain the full question keeps prose that mentions
"its 👉" from being counted. Phrase checks use `_wrapped_text.match_lines`, which matches across a
wrap.

⛔ **What this cannot establish:** that a live guide classifies a failure correctly, stays silent
about an internal one, names the cause of a Bootcamper-caused one or asks its question. INV-352
names this file as its enforcer, and passing it is no evidence that a live run obeys it. Those
are properties of a conversation; `auto-test`'s `check_worked_steers` sees only whether a turn
narrated a failure without ending on a 👉, and only `dry-run` phase 3 observes the rest. This pins
that the skill files STATE them.

Stdlib only; shipped markdown read as text (INV-108).

Source issues: #484 (part of #465); the citation at every pointer, #519; the trigger record,
#856; classification by cause, #99.

Run:  python3 -m unittest discover -s tests
"""
import re
import unittest
from pathlib import Path

import _pointer_sites
import _wrapped_text

REPO_ROOT = Path(__file__).resolve().parent.parent
SKILLS = REPO_ROOT / "source" / "skills"
GROUND_RULES = SKILLS / "bootcamp-onboarding" / "ground-rules.md"

RULE_HEADING = "## Worked steers"
SILENT_HEADING = "## Reversed decisions: file them when they happen (silent)"

#: The pinned question for a Bootcamper-caused failure (INV-247), stated once in the shared rule.
QUESTION = "👉 **How do you want to change that choice? Say it in your own words.**"

#: The Act 2 hands-on modules.
ACT2 = ("module-04-data-collection", "module-05-data-quality-mapping",
        "module-06-data-processing", "module-07-query-visualize-discover")
#: Act 1: up to and including Truth Set visualization.
ACT1 = ("module-00-entity-resolution-concepts", "module-01-business-problem",
        "module-02-sdk-setup", "module-03-system-verification",
        "module-03b-truthset-visualization")

#: The pointer every Act 2 module carries instead of a copy (INV-300), citing the rule (INV-352).
CITATION = (r'stated once in `\.\./bootcamp-onboarding/ground-rules\.md` → "Worked steers"; '
            r'follow them there rather than a copy here \(INV-300, INV-352\)')
#: The section every pointer names, its anchor, and the invariant each pointer cites (#519).
SECTION, ANCHOR, INVARIANT = "Worked steers", "worked-steers", "INV-352"
#: The pointer's label (#99 retired "**Worked steer.**").
POINTER_LABEL = "**Failures, by cause.**"
#: What that pointer must name, so a module cannot quietly drop a clause it defers to.
POINTER_NAMES = ("How to classify", "the notice and its 👉", "the record", "the resume rule")
#: The rule, stated in the pointer's own sentence (#99's acceptance criterion).
POINTER_STATES = {
    "classify first": r"classify the cause before showing anything",
    "tell and ask only on the Bootcamper's own input":
        r"only when the failure's own evidence names something the Bootcamper specified, tell "
        r"them and ask how they want to change that choice",
    "fix the rest silently": r"fix every other failure silently",
    "unsure is internal": r"when unsure, it is internal",
    "its 👉 may end an asks-nothing step": r"That 👉 may end a turn in a step this module says "
                                         r"asks nothing",
}

#: Phrases only the shared rule may carry; a module that holds one has forked it (INV-300).
RULE_ONLY = (r"What went wrong: \{", r"Caused by your choice: \{", r"What the AI changed: \{",
             r"never stage a failure", r"The trigger is a named condition",
             re.escape(QUESTION[len("👉 **"):-2]))

#: Clauses #99 superseded. Each is reported if it comes back in any skill file.
RETIRED = {
    "at most one per module, only the first": r"(?i)at most one per module, and only the first",
    "the steer is never dropped": r"(?i)the steer is never dropped",
    "the ask-first 👉": r"What would you ask the AI to change to fix this\?",
    "the statement form before Data processing": r"(?i)the steer is that statement and nothing "
                                                 r"more",
    "the steer's old second line": r"What the AI was asked to change: \{",
    "the Worked steer shown checkpoint line": r"Worked steer shown:",
    "the 'cannot learn to steer it' rationale": r"(?i)cannot learn to steer it",
    "the module's one worked steer": r"(?i)the module's one worked steer",
}

RULE_REQUIRED = {
    "the Act 2 hands-on modules are named":
        r"the Act 2 hands-on modules are Data collection; Data Quality, Mapping, and "
        r"Transformation; Data processing; and Query, Visualize, and Discover",
    "Act 1 shows none": r"Act 1, up to and including Truth Set visualization, keeps its first "
                        r"impressions guarded and shows none",
    "it is the one statement (INV-300)": r"This section is the one statement of how every such "
                                         r"failure is handled, by its cause; each of those "
                                         r"modules points here and holds no copy \(INV-300\)",
    "the name and anchor are kept so pointers resolve":
        r"It keeps the name \"Worked steers\" and its anchor, so every pointer to it still "
        r"resolves",
    "only a Bootcamper-caused failure gets a notice": r"only a Bootcamper-caused failure gets one",
    "the trigger is a named condition": r"⛔ \*\*\(INV-352\) The trigger is a named condition, not a "
                                        r"disposition\.\*\*",
    "trigger 1: generated code fails when run": r"\*\*Code the AI generated fails when it runs:\*\* "
                                                r"a non-zero exit, an exception, or an `EMPTY` "
                                                r"line",
    "trigger 2: an engine-output audit withdraws a decision":
        r"\*\*An audit of the engine's own output withdraws a decision the AI made:\*\* any of "
        r"the three triggers under \"Reversed decisions: file them when they happen \(silent\)\"",
    "an unfixed failure is outside the rule": r"A failure the guide does not fix is outside this "
                                              r"section",
    "a failure is never staged": r"⛔ \*\*\(INV-352\) Never stage a failure\.\*\*",
    # The classification.
    "the cause is classified first": r"⛔ \*\*\(INV-352\) Classify the cause first, before showing "
                                     r"anything\.\*\*",
    "Bootcamper-caused needs the evidence to name their input":
        r"\*\*Bootcamper-caused\*\*, only when the failure's own evidence \(the error text, the "
        r"`EMPTY` line or the audit finding, quoted from the tool's or the engine's own output\) "
        r"names something the Bootcamper specified: their source data, a mapping or other choice "
        r"they made, or a value or requirement they gave",
    "the link is quoted, never inferred (INV-080)":
        r"that link is quoted from the evidence, never inferred from the guide's reasoning "
        r"\(INV-080\)",
    "everything else is internal": r"\*\*Internal\*\*, everything else",
    "a reversal is always internal": r"A reversal \(trigger 2\) is the AI withdrawing its own "
                                     r"decision, so it is always internal",
    "unsure is internal": r"⛔ \*\*\(INV-352\) When unsure, the failure is internal\.\*\*",
    # Bootcamper-caused.
    "Bootcamper-caused: tell, then ask": r"\*\*Bootcamper-caused: tell, then ask\.\*\* In any of "
                                         r"the four modules, before fixing it, show these two "
                                         r"lines",
    "the first line's shape": r"What went wrong: \{what failed, in plain words\} — given away by "
                              r"\{the evidence, quoted from the output",
    "the second line names the cause": r"Caused by your choice: \{the choice of theirs that the "
                                       r"evidence names\}\.",
    "the question is pinned and the only 👉 (INV-247, INV-251)":
        r"pinned here \(INV-247\) and the turn's only 👉 \(INV-251\)",
    "the guide writes the code": r"⛔ \*\*\(INV-352\) The Bootcamper answers in words; the guide "
                                 r"writes every line of code\*\*",
    "the fix is shown as they asked": r"`What the AI changed: \{the change\}, as you asked\.`",
    "not sure is named": r"\*\*Not sure\*\* \(\"not sure\", \"you pick\", \"I don't know\"",
    "not sure makes the smallest change, in one line":
        r"make the smallest change to that choice that fixes the failure, and say what changed "
        r"in one line",
    "not sure asks no second question": r"Ask no second question",
    "never asked twice (INV-006)": r"⛔ \*\*Never ask twice for the same failure\*\* \(INV-006\)",
    "the question already due": r"\*\*A question already due\.\*\* When the failure surfaces on a "
                                r"turn that would end on another 👉 question, this question "
                                r"takes that turn and the other question moves to the next turn",
    "an asks-nothing step may carry it": r"A step its module says \"asks nothing\" can therefore "
                                         r"carry this one 👉",
    "at every verbosity, because it ends on a 👉":
        r"The notice ends on a 👉, and 👉 questions are required output, so it appears at every "
        r"verbosity",
    "minimal merges with '; ' (INV-214)": r"Under \*\*minimal\*\* its two lines merge onto one "
                                          r"line, joined with `; ` \(INV-214\)",
    # Internal.
    "internal is fixed silently": r"⛔ \*\*\(INV-352\) Internal: fix it silently\.\*\* Show no "
                                  r"notice, no question and no narration of the fix",
    "internal names what silence means (INV-012)":
        r"do not quote the error, say what went wrong, say that something was fixed, or "
        r"apologize \(INV-012\)",
    # The record (#856, extended by #99).
    "the triggers are recorded as steer_triggers":
        r"\*\*The trigger record\.\*\* Every trigger in an Act 2 hands-on module, and every "
        r"reversal in any module, is recorded in `config/bootcamp_progress\.json` under "
        r"`steer_triggers\.<module name token>`",
    "the entry's shape": r"`\{\"kind\": \"failure\|reversal\", \"cause\": \"bootcamper\|internal\", "
                         r"\"evidence\": \"<one line, quoted from the tool's or engine's own "
                         r"output>\", \"filed\": true\|false, \"asked\": true\|false\}`",
    "cause is required": r"`cause` is the classification above and is required",
    "a missing cause reads as internal": r"an entry without one, written before it existed, reads "
                                         r"as `internal`",
    "filed is on reversal entries only": r"`filed` is on reversal entries only",
    "filed turns true once the filing lands": r"set to `true` once the silent filing lands",
    "asked is on Bootcamper-caused entries only": r"`asked` is on Bootcamper-caused entries only",
    "asked turns true where the 👉 is asked": r"set to `true` in the write at the step boundary "
                                              r"where its 👉 is asked",
    "it is written at the trigger's step boundary (INV-012)":
        r"Write the entry in the write at the step boundary where the trigger fired "
        r"\(INV-012\)",
    "it never reaches the keepsake": r"never in the checkpoint, so the recap keepsake never shows "
                                     r"a silent filing or an internal failure \(INV-012\)",
    "module completion reads it": r"`module-completion\.md` Step 0b",
    # Resume.
    "a resume never asks again": r"⛔ \*\*\(INV-352\) On a resumed session, a Bootcamper-caused "
                                 r"entry with `asked: true` is never asked about again\.\*\*",
    "the 👉 is an ordinary Q&R line": r"Its 👉 and the answer are an ordinary Questions & "
                                      r"Responses line",
}

#: The entry's shape, which only the shared rule may carry (INV-300, #856).
ENTRY_SHAPE = r"\"kind\": \"failure\|reversal\""


def read(path):
    return path.read_text(encoding="utf-8")


def squash(text):
    return re.sub(r"\s+", " ", text)


def match_lines(text, pattern):
    """`_wrapped_text.match_lines` with ``pattern`` given as a string."""
    return _wrapped_text.match_lines(text, re.compile(pattern))


def section(text, start, end_markers):
    """Text from ``start`` up to the first of ``end_markers`` after it ('' when absent)."""
    i = text.find(start)
    if i < 0:
        return ""
    rest = text[i:]
    cut = [rest.find(m, len(start)) for m in end_markers]
    cut = [c for c in cut if c > 0]
    return rest[:min(cut)] if cut else rest


def question_lines(text):
    """Lines carrying the full pinned question (see the module docstring for why lines)."""
    return [line for line in text.splitlines() if QUESTION in line]


def all_skill_texts():
    return {p: read(p) for p in sorted(SKILLS.rglob("*.md"))}


# --------------------------------------------------------------------------------------------
# The shared rule
# --------------------------------------------------------------------------------------------

def rule_problems(ground_rules):
    rule = section(ground_rules, RULE_HEADING, ("\n## ",))
    if not rule:
        return ["the ground rules have no %r section" % RULE_HEADING]
    problems = []
    if '<a id="worked-steers"></a>' not in ground_rules:
        problems.append("the ground rules do not anchor the section")
    directing = ground_rules.find("## Directing steps")
    gates = ground_rules.find("## Mandatory gates and step order")
    here = ground_rules.find(RULE_HEADING)
    if not 0 <= directing < here < gates:
        problems.append("the section does not sit between \"Directing steps\" and \"Mandatory "
                        "gates and step order\"")
    for what, pattern in RULE_REQUIRED.items():
        if not match_lines(rule, pattern):
            problems.append("the rule does not state that %s" % what)
    if len(question_lines(rule)) != 1:
        problems.append("the rule does not pin its 👉 exactly once (%d)"
                        % len(question_lines(rule)))
    body = QUESTION[len("👉 **"):]
    if re.search(r"\bor\b", body):
        problems.append("the 👉 joins choices with 'or' (INV-051)")
    fence = section(rule, "```text\n", ("\n  ```\n",))
    lines = [line.strip() for line in fence.splitlines()[1:] if line.strip()]
    if len(lines) != 2:
        problems.append("the notice's template is not two lines")
    elif not lines[1].startswith("Caused by your choice:"):
        problems.append("the notice's template does not name the Bootcamper's choice that "
                        "caused it")
    internal = section(rule, "Internal: fix it silently.", ("\n- **",))
    if re.search(r"What went wrong:|👉|Caused by your choice:", internal):
        problems.append("the internal case shows part of the notice")
    return problems


def retired_problems(texts):
    """No skill file carries a clause #99 superseded."""
    problems = []
    for path, text in texts.items():
        for what, pattern in RETIRED.items():
            for line in match_lines(text, pattern):
                problems.append("%s:%d brings back %s, which #99 superseded"
                                % (path.relative_to(SKILLS), line, what))
    return problems


def question_once_problems(texts):
    """The pinned question appears in the shared rule and nowhere else (INV-300, INV-247)."""
    problems = []
    for path, text in texts.items():
        if path.name == "ground-rules.md":
            continue
        if question_lines(text):
            problems.append("%s carries a copy of the 👉" % path.relative_to(SKILLS))
    return problems


# --------------------------------------------------------------------------------------------
# The Act 2 citations and Act 1's absence
# --------------------------------------------------------------------------------------------

def citation_problems(skill, where):
    """A module points at the shared rule, states it by cause, names what it defers to, and
    carries no copy."""
    problems = []
    if not match_lines(skill, CITATION):
        problems.append("%s does not point at the shared rule with INV-300 and %s"
                        % (where, INVARIANT))
    flat = squash(skill)
    start = flat.find(POINTER_LABEL)
    if start < 0:
        problems.append("%s has no %s pointer" % (where, POINTER_LABEL))
    pointer = flat[start:flat.find("(INV-300", start)] if start >= 0 else ""
    for phrase in POINTER_NAMES:
        if phrase not in pointer:
            problems.append("%s's pointer does not name %s" % (where, phrase))
    for what, pattern in POINTER_STATES.items():
        if not re.search(pattern, pointer):
            problems.append("%s's pointer does not state that %s" % (where, what))
    if "**Worked steer.**" in flat:
        problems.append("%s still carries the retired **Worked steer.** pointer" % where)
    return problems


def copy_problems(text, where):
    return ["%s restates the shared rule (%s)" % (where, phrase)
            for phrase in RULE_ONLY if match_lines(text, "(?i)" + phrase)]


def act1_problems(text, where):
    problems = []
    if re.search(r"(?i)worked steer", text) or POINTER_LABEL in text:
        problems.append("%s mentions the rule, which Act 1 does not apply" % where)
    if question_lines(text):
        problems.append("%s carries the 👉" % where)
    return problems


# One-repository migration, 2026-11-14: `source/hooks/fallbacks/` restates each hook's rule for
# assistants without that hook, so its files are exempt from the pointer-citation sweep by name.
FALLBACKS = REPO_ROOT / "source" / "hooks" / "fallbacks"


def shipped_texts():
    """`_pointer_sites.shipped_texts()` without the hook fallbacks."""
    return {path: text for path, text in _pointer_sites.shipped_texts().items()
            if FALLBACKS not in path.parents}


def pointer_citation_problems(texts):
    """Every derived pointer to "Worked steers" cites INV-352 in its own sentence (#519)."""
    return _pointer_sites.uncited_pointers(texts, SECTION, ANCHOR, INVARIANT)


# --------------------------------------------------------------------------------------------
# The silent-filing section
# --------------------------------------------------------------------------------------------

def cross_reference_problems(ground_rules):
    silent = section(ground_rules, SILENT_HEADING, ("\n## ",))
    if not silent:
        return ["the ground rules have no silent-filing section"]
    problems = []
    if match_lines(silent, r"(?i)worked steer\b"):
        problems.append("the silent-filing section still makes a reversal a worked steer, which "
                        "#99 deleted: a reversal is always internal")
    if not match_lines(silent, r"\*\*Silent\.\*\* No banners, no 👉 question, no announcement "
                               r"\(INV-012\)"):
        problems.append("the silent-filing section no longer keeps the filing silent")
    if ground_rules.find(RULE_HEADING) > ground_rules.find(SILENT_HEADING):
        problems.append("\"Worked steers\" is not above the silent-filing section it is cited "
                        "from as \"above\"")
    return problems


# --------------------------------------------------------------------------------------------
# The `filed` mark (#856)
# --------------------------------------------------------------------------------------------

FEEDBACK = SKILLS / "bootcamp-onboarding" / "feedback.md"
GRADUATION = SKILLS / "graduation" / "SKILL.md"


def filing_mark_problems(ground_rules, feedback, graduation):
    """Each place that files a reversal marks it filed, and graduation reads the mark."""
    problems = []
    silent = section(ground_rules, SILENT_HEADING, ("\n## ",))
    for what, pattern in {
        "a reversal is a steer_triggers entry": r"Each reversal is also a `steer_triggers` entry, "
                                                r"written when it fires",
        "once means filed: true": r"\*\*Once\.\*\* Set the entry's `filed` to `true` once the "
                                  r"append lands",
    }.items():
        if not match_lines(silent, pattern):
            problems.append("the silent-filing section does not state that %s" % what)
    if match_lines(silent, r"Note that you filed it"):
        problems.append("the silent-filing section still says only to note the filing")
    append = section(feedback, "## Silent in-run append", ("**Constraints:**",))
    for what, pattern in {
        "step 4 marks it filed": r"4\. \*\*Mark it filed\.\*\* Once step 3's re-read finds the "
                                 r"entry, set that reversal's `filed` to `true`",
        "step 4 points at the record (INV-352)": r"`ground-rules\.md` → \"Worked steers\" "
                                                 r"defines \(INV-352\)",
        "a failed filing stays filed: false": r"A filing that does not land leaves `filed: false`",
    }.items():
        if not match_lines(append, pattern):
            problems.append("feedback.md's silent append does not state that %s" % what)
    if match_lines(append, r"Note that you filed it"):
        problems.append("feedback.md's silent append still says only to note the filing")
    step0 = section(graduation, "## Step 0: Session retrospective", ("## Step 0b",))
    for what, pattern in {
        "filed: true is already filed": r"`steer_triggers` entry in "
                                        r"`config/bootcamp_progress\.json` reads `filed: true` is "
                                        r"already filed",
        "filed: false is filed here": r"one that reads `filed: false` is not, so file it here",
    }.items():
        if not match_lines(step0, pattern):
            problems.append("graduation Step 0 does not state that %s" % what)
    return problems


def definition_once_problems(texts):
    """The entry's shape appears in the shared rule and nowhere else (INV-300)."""
    return ["%s copies the steer_triggers entry's shape" % path.relative_to(SKILLS)
            for path, text in texts.items()
            if path.name != "ground-rules.md" and re.search(ENTRY_SHAPE, squash(text))]


# --------------------------------------------------------------------------------------------
# Tests on the shipped files
# --------------------------------------------------------------------------------------------

class TheSharedRuleIsStatedOnce(unittest.TestCase):
    def test_the_rule_states_every_clause(self):
        self.assertEqual([], rule_problems(read(GROUND_RULES)))

    def test_the_question_is_pinned_only_in_the_rule(self):
        self.assertEqual([], question_once_problems(all_skill_texts()))

    def test_no_other_skill_file_restates_the_rule(self):
        problems = []
        for path, text in all_skill_texts().items():
            if path.name != "ground-rules.md":
                problems += copy_problems(text, str(path.relative_to(SKILLS)))
        self.assertEqual([], problems)


class TheSupersededClausesAreGone(unittest.TestCase):
    def test_no_skill_file_carries_a_superseded_clause(self):
        self.assertEqual([], retired_problems(all_skill_texts()))

    def test_the_example_recap_has_no_worked_steer_line(self):
        example = REPO_ROOT / "source" / "docs" / "examples" / "bootcamp_recap.example.md"
        self.assertNotIn("Worked steer shown:", read(example))


class EachAct2ModuleCitesIt(unittest.TestCase):
    def test_each_act2_module_skill_cites_the_rule(self):
        for module in ACT2:
            with self.subTest(module=module):
                skill = read(SKILLS / module / "SKILL.md")
                self.assertEqual([], citation_problems(skill, module))

    def test_each_act2_module_cites_it_once(self):
        for module in ACT2:
            with self.subTest(module=module):
                count = sum(len(match_lines(read(p), CITATION))
                            for p in sorted((SKILLS / module).glob("*.md")))
                self.assertEqual(1, count)


class EveryPointerCitesTheRule(unittest.TestCase):
    """The pointer sites are derived by scan (INV-246), so a later one without INV-352 fails."""

    def test_every_pointer_cites_inv_352(self):
        self.assertEqual([], pointer_citation_problems(shipped_texts()))

    def test_the_scan_finds_every_act2_pointer(self):
        """Not vacuous: the derived set holds each module's known pointer."""
        found = {path for path, _, _ in _pointer_sites.pointers(
            shipped_texts(), SECTION, ANCHOR)}
        for module in ACT2:
            with self.subTest(module=module):
                self.assertIn(SKILLS / module / "SKILL.md", found)


class Act1KeepsItsBehavior(unittest.TestCase):
    def test_no_act1_module_cites_the_rule(self):
        problems = []
        for module in ACT1:
            files = sorted((SKILLS / module).glob("*.md"))
            self.assertTrue(files, "%s has no skill files: the scan would be vacuous" % module)
            for path in files:
                problems += act1_problems(read(path), str(path.relative_to(SKILLS)))
        self.assertEqual([], problems)

    def test_act1_and_act2_cover_every_module_directory(self):
        """A module added later must be placed in one act, or this guard silently skips it."""
        modules = {p.name for p in SKILLS.iterdir() if p.is_dir() and p.name.startswith("module-")}
        self.assertEqual(modules, set(ACT1) | set(ACT2))


class TheSilentFilingSectionStaysSilent(unittest.TestCase):
    def test_the_cross_reference_is_gone_and_the_filing_silent(self):
        self.assertEqual([], cross_reference_problems(read(GROUND_RULES)))


class TheTriggerRecord(unittest.TestCase):
    def test_every_filing_site_marks_it_filed(self):
        self.assertEqual([], filing_mark_problems(read(GROUND_RULES), read(FEEDBACK),
                                                  read(GRADUATION)))

    def test_the_shape_is_defined_once(self):
        texts = all_skill_texts()
        self.assertEqual([], definition_once_problems(texts))
        self.assertTrue(re.search(ENTRY_SHAPE, squash(texts[GROUND_RULES])),
                        "the shared rule no longer carries the shape the scan looks for")


# --------------------------------------------------------------------------------------------
# Negative controls
# --------------------------------------------------------------------------------------------

class TheChecksCatchARegression(unittest.TestCase):
    """Each mutation must produce the problem it targets."""

    def assertReports(self, problems, needle):
        self.assertTrue(any(needle in p for p in problems),
                        "expected a problem containing %r, got %r" % (needle, problems))

    def mutated(self, old, new, path=GROUND_RULES):
        """``path``'s text with ``old`` replaced once, matching any wrap of it (INV-346)."""
        pattern = r"\s+".join(re.escape(word) for word in old.split())
        text = read(path)
        out = re.sub(pattern, lambda _: new, text, count=1)
        self.assertNotEqual(out, text, "the mutation no longer applies: %r" % old)
        return out

    # --- #99's two named controls ------------------------------------------------------------

    def test_an_internal_failure_that_shows_a_steer(self):
        text = self.mutated(
            "Internal: fix it silently.** Show no notice, no question and no narration of the "
            "fix", "Internal: fix it silently.** Show the notice's first line, `What went wrong: "
            "{…}`, then the fix")
        problems = rule_problems(text)
        self.assertReports(problems, "internal is fixed silently")
        self.assertReports(problems, "the internal case shows part of the notice")

    def test_an_internal_failure_that_asks(self):
        text = self.mutated("Internal: fix it silently.** Show no notice,",
                            "Internal: fix it silently.** Ask 👉 first, show no notice,")
        self.assertReports(rule_problems(text), "the internal case shows part of the notice")

    def test_a_bootcamper_caused_notice_without_its_cause(self):
        text = self.mutated("Caused by your choice: {the choice of theirs that the evidence "
                            "names}.", "What the AI changed: {the change}.")
        problems = rule_problems(text)
        self.assertReports(problems, "the second line names the cause")
        self.assertReports(problems, "does not name the Bootcamper's choice that caused it")

    def test_a_bootcamper_caused_notice_with_its_cause_dropped(self):
        text = read(GROUND_RULES).replace(
            "  Caused by your choice: {the choice of theirs that the evidence names}.\n", "")
        self.assertNotEqual(text, read(GROUND_RULES))
        self.assertReports(rule_problems(text), "not two lines")

    # --- the classification ------------------------------------------------------------------

    def test_classification_by_inference(self):
        text = self.mutated("never inferred from the guide's reasoning (INV-080)",
                            "or inferred from the guide's reasoning")
        self.assertReports(rule_problems(text), "the link is quoted, never inferred")

    def test_unsure_counted_as_bootcamper_caused(self):
        text = self.mutated("When unsure, the failure is internal.",
                            "When unsure, the failure is Bootcamper-caused.")
        self.assertReports(rule_problems(text), "unsure is internal")

    def test_a_reversal_told_to_the_bootcamper(self):
        text = self.mutated("so it is always internal", "so it is shown")
        self.assertReports(rule_problems(text), "a reversal is always internal")

    def test_classification_after_the_notice(self):
        text = self.mutated("Classify the cause first, before showing anything.",
                            "Classify the cause after the fix.")
        self.assertReports(rule_problems(text), "the cause is classified first")

    # --- the record --------------------------------------------------------------------------

    def test_the_record_without_cause(self):
        text = read(GROUND_RULES).replace('"cause": "bootcamper|internal", ', "")
        self.assertNotEqual(text, read(GROUND_RULES))
        self.assertReports(rule_problems(text), "the entry's shape")

    def test_a_missing_cause_read_as_bootcamper_caused(self):
        text = self.mutated("reads as `internal`", "reads as `bootcamper`")
        self.assertReports(rule_problems(text), "a missing cause reads as internal")

    def test_asked_never_set(self):
        text = self.mutated("set to `true` in the write at the step boundary where its 👉 is "
                            "asked", "left `false`")
        self.assertReports(rule_problems(text), "asked turns true where the 👉 is asked")

    def test_resume_asks_again(self):
        text = self.mutated("is never asked about again.", "is asked again.")
        self.assertReports(rule_problems(text), "a resume never asks again")

    def test_rule_without_the_trigger_record(self):
        text = self.mutated("- **The trigger record.** Every trigger",
                            "- **The trigger.** Every trigger")
        self.assertReports(rule_problems(text), "the triggers are recorded as steer_triggers")

    def test_rule_records_only_the_first_trigger(self):
        text = self.mutated("Every trigger in an Act 2 hands-on module, and every reversal",
                            "The first trigger in an Act 2 hands-on module, and every reversal")
        self.assertReports(rule_problems(text), "the triggers are recorded as steer_triggers")

    def test_rule_puts_the_record_in_the_checkpoint(self):
        text = self.mutated("never in the checkpoint, so the recap keepsake never shows a silent "
                            "filing", "and in the checkpoint")
        self.assertReports(rule_problems(text), "it never reaches the keepsake")

    def test_rule_writes_the_record_at_completion(self):
        text = self.mutated("Write the entry in the write at the step boundary where the "
                            "trigger fired", "Write the entry at module completion")
        self.assertReports(rule_problems(text), "written at the trigger's step boundary")

    # --- the Bootcamper-caused flow ----------------------------------------------------------

    def test_rule_with_a_disposition_trigger(self):
        text = self.mutated("The trigger is a named condition, not a disposition.",
                            "Show a notice whenever something seems off.")
        self.assertReports(rule_problems(text), "the trigger is a named condition")

    def test_rule_that_stages_a_failure(self):
        text = self.mutated("Never stage a failure.", "Stage one if none arises.")
        self.assertReports(rule_problems(text), "a failure is never staged")

    def test_rule_dropped_under_minimal(self):
        text = self.mutated("The notice ends on a 👉, and 👉 questions are required output, so "
                            "it appears at every verbosity.", "Under minimal it is dropped.")
        self.assertReports(rule_problems(text), "at every verbosity, because it ends on a 👉")

    def test_rule_asks_twice(self):
        text = self.mutated("Never ask twice for the same failure",
                            "Ask again for the same failure")
        self.assertReports(rule_problems(text), "never asked twice")

    def test_not_sure_asks_again(self):
        text = self.mutated("Ask no second question.", "Ask which change they prefer.")
        self.assertReports(rule_problems(text), "not sure asks no second question")

    def test_rule_without_the_question_already_due(self):
        text = self.mutated("this question takes that turn", "both questions take that turn")
        self.assertReports(rule_problems(text), "the question already due")

    def test_rule_with_a_three_line_template(self):
        text = read(GROUND_RULES).replace(
            "  Caused by your choice: {the choice of theirs that the evidence names}.\n",
            "  Caused by your choice: {the choice of theirs that the evidence names}.\n"
            "  Lesson: {…}.\n")
        self.assertNotEqual(text, read(GROUND_RULES))
        self.assertReports(rule_problems(text), "not two lines")

    def test_rule_moved_after_the_gates(self):
        text = read(GROUND_RULES)
        rule = section(text, "<a id=\"worked-steers\"></a>", ("## Mandatory gates",))
        text = text.replace(rule, "").replace("## File placement", rule + "## File placement")
        self.assertReports(rule_problems(text), "does not sit between")

    def test_question_with_or(self):
        global QUESTION
        saved = QUESTION
        try:
            QUESTION = saved.replace("change that choice?", "change that choice or keep it?")
            text = read(GROUND_RULES).replace(saved, QUESTION)
            self.assertReports(rule_problems(text), "joins choices with 'or'")
        finally:
            QUESTION = saved

    def test_question_copied_into_a_module(self):
        texts = all_skill_texts()
        target = SKILLS / "module-06-data-processing" / "SKILL.md"
        texts[target] = texts[target] + "\n" + QUESTION + "\n"
        self.assertReports(question_once_problems(texts), "carries a copy of the 👉")

    # --- the superseded clauses --------------------------------------------------------------

    def test_each_superseded_clause_put_back(self):
        samples = {
            "at most one per module, only the first": "At most one per module, and only the first.",
            "the steer is never dropped": "The steer is never dropped as explanatory output.",
            "the ask-first 👉": "👉 **What would you ask the AI to change to fix this? Say it.**",
            "the statement form before Data processing": "the steer is that statement and nothing "
                                                         "more.",
            "the steer's old second line": "What the AI was asked to change: {the request}.",
            "the Worked steer shown checkpoint line": "- Worked steer shown: {the steer}",
            "the 'cannot learn to steer it' rationale": "Otherwise they cannot learn to steer it.",
            "the module's one worked steer": "show the module's one worked steer.",
        }
        self.assertEqual(set(RETIRED), set(samples), "a superseded clause has no control")
        for what, sample in samples.items():
            with self.subTest(what=what):
                texts = {GROUND_RULES: read(GROUND_RULES) + "\n\n" + sample + "\n"}
                self.assertReports(retired_problems(texts), "brings back %s" % what)

    # --- the Act 2 citations -----------------------------------------------------------------

    def test_module_pointer_dropped(self):
        skill = self.mutated("there rather than a copy here (INV-300, INV-352).",
                             "there.", SKILLS / "module-04-data-collection" / "SKILL.md")
        self.assertReports(citation_problems(skill, "m4"), "does not point at the shared rule")

    def test_module_pointer_without_inv_352(self):
        skill = read(SKILLS / "module-04-data-collection" / "SKILL.md").replace(
            "(INV-300, INV-352)", "(INV-300)")
        self.assertReports(citation_problems(skill, "m4"), "does not point at the shared rule")

    def test_module_pointer_tells_every_failure(self):
        skill = self.mutated("fix every other failure silently", "tell them about every other "
                             "failure too", SKILLS / "module-05-data-quality-mapping" / "SKILL.md")
        self.assertReports(citation_problems(skill, "m5"), "fix the rest silently")

    def test_module_pointer_without_the_unsure_default(self):
        skill = self.mutated("and when unsure, it is internal.", "",
                             SKILLS / "module-06-data-processing" / "SKILL.md")
        self.assertReports(citation_problems(skill, "m6"), "unsure is internal")

    def test_module_pointer_names_less(self):
        skill = self.mutated("the record and the resume rule", "and the rest",
                             SKILLS / "module-05-data-quality-mapping" / "SKILL.md")
        self.assertReports(citation_problems(skill, "m5"), "does not name the record")

    def test_module_back_to_the_retired_label(self):
        skill = self.mutated("**Failures, by cause.**", "**Worked steer.**",
                             SKILLS / "module-07-query-visualize-discover" / "SKILL.md")
        problems = citation_problems(skill, "m7")
        self.assertReports(problems, "has no **Failures, by cause.** pointer")
        self.assertReports(problems, "still carries the retired")

    def test_module_restates_the_rule(self):
        skill = read(SKILLS / "module-07-query-visualize-discover" / "SKILL.md") + (
            "\nNever stage a failure to have one to show.\n")
        self.assertReports(copy_problems(skill, "m7"), "restates the shared rule")

    def test_module_copies_the_notice(self):
        skill = read(SKILLS / "module-04-data-collection" / "SKILL.md") + (
            "\nCaused by your choice: {the choice}.\n")
        self.assertReports(copy_problems(skill, "m4"), "restates the shared rule")

    # --- the derived pointer sites (#519) ----------------------------------------------------

    def test_each_derived_pointer_loses_its_citation(self):
        """Every shipped pointer (four since #519), in turn, is reported when it drops INV-352."""
        shipped = shipped_texts()
        sites = _pointer_sites.pointers(shipped, SECTION, ANCHOR)
        self.assertGreaterEqual(len(sites), 4, "the scan went blind")
        for path, line, _ in sites:
            with self.subTest(site="%s:%d" % (path.name, line)):
                texts = _pointer_sites.without_citation(shipped, path, line, INVARIANT)
                self.assertReports(pointer_citation_problems(texts),
                                   "%s:%d" % (path.relative_to(REPO_ROOT).as_posix(), line))

    def test_a_new_pointer_site_without_the_citation(self):
        """A site no list names: the scan finds it because it points at the section."""
        texts = shipped_texts()
        texts[SKILLS / "graduation" / "new-step.md"] = (
            "A later step points at `../bootcamp-onboarding/ground-rules.md` → "
            "\"Worked\nsteers\" rather than a copy here (INV-300).\n")
        self.assertReports(pointer_citation_problems(texts), "graduation/new-step.md:1")

    def test_a_new_pointer_by_anchor_without_the_citation(self):
        texts = {SKILLS / "graduation" / "new-step.md":
                 "See [the rule](../bootcamp-onboarding/ground-rules.md#worked-steers) "
                 "(INV-300).\n"}
        self.assertReports(pointer_citation_problems(texts), "without citing INV-352")

    def test_a_rewrapped_citation_still_passes(self):
        """INV-346: the name and the citation may each wrap; the sentence is still one unit."""
        texts = {SKILLS / "graduation" / "new-step.md":
                 "Stated once in `ground-rules.md` → \"Worked\nsteers\"; follow them there "
                 "(INV-300,\nINV-352).\n"}
        self.assertEqual([], pointer_citation_problems(texts))

    def test_a_citation_in_another_sentence_does_not_count(self):
        texts = {SKILLS / "graduation" / "new-step.md":
                 "This is the rule (INV-352). It is stated once in `ground-rules.md` → "
                 "\"Worked steers\" (INV-300).\n"}
        self.assertReports(pointer_citation_problems(texts), "without citing INV-352")

    # --- Act 1 and the silent-filing section -------------------------------------------------

    def test_act1_module_citing_the_rule(self):
        text = read(SKILLS / "module-03-system-verification" / "SKILL.md") + (
            "\n**Failures, by cause.** See the ground rules.\n")
        self.assertReports(act1_problems(text, "m3"), "Act 1 does not apply")

    def test_the_deleted_cross_reference_put_back(self):
        text = read(GROUND_RULES).replace(
            "- **Once.** Set the entry's `filed`",
            "- **The same reversal can also be the module's worked steer** (see \"Worked "
            "steers\" above): the filing stays silent, and the steer is shown.\n"
            "- **Once.** Set the entry's `filed`")
        self.assertNotEqual(text, read(GROUND_RULES))
        self.assertReports(cross_reference_problems(text), "still makes a reversal a worked "
                                                           "steer")

    def test_filing_made_visible(self):
        text = read(GROUND_RULES).replace("- **Silent.** No banners, no 👉 question, no "
                                          "announcement", "- **Shown.** A banner")
        self.assertReports(cross_reference_problems(text), "no longer keeps the filing silent")

    def test_silent_section_back_to_noting_it(self):
        text = self.mutated(
            "- **Once.** Set the entry's `filed` to `true` once the append lands, so neither "
            "module completion nor graduation's retrospective files it again.",
            "- **Once.** Note that you filed it, so graduation's retrospective does not file it "
            "again.")
        problems = filing_mark_problems(text, read(FEEDBACK), read(GRADUATION))
        self.assertReports(problems, "once means filed: true")
        self.assertReports(problems, "still says only to note the filing")

    def test_feedback_step_4_back_to_noting_it(self):
        old = section(read(FEEDBACK), "4. **Mark it filed.**", ("**Constraints:**",))
        text = read(FEEDBACK).replace(old, "4. **Note that you filed it** so graduation's Step 0 "
                                      "does not file the same finding twice.\n\n")
        self.assertNotEqual(text, read(FEEDBACK))
        problems = filing_mark_problems(read(GROUND_RULES), text, read(GRADUATION))
        self.assertReports(problems, "step 4 marks it filed")
        self.assertReports(problems, "feedback.md's silent append still says only to note")

    def test_graduation_refiles_a_filed_reversal(self):
        text = read(GRADUATION).replace("reads `filed: true` is already filed",
                                        "reads `filed: true` is filed again")
        self.assertNotEqual(text, read(GRADUATION))
        self.assertReports(filing_mark_problems(read(GROUND_RULES), read(FEEDBACK), text),
                           "filed: true is already filed")

    def test_the_shape_copied_into_another_file(self):
        texts = dict(all_skill_texts())
        path = SKILLS / "bootcamp-onboarding" / "module-completion.md"
        texts[path] += '\nEach entry is `{"kind": "failure|reversal", "evidence": "…"}`.\n'
        self.assertReports(definition_once_problems(texts), "module-completion.md copies")


if __name__ == "__main__":
    unittest.main()
