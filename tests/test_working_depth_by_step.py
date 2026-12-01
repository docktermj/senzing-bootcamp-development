"""Effort follows the step as well as the stage: named steps override their stage's level (#92).

`ground-rules.md` → "Working depth by stage" gives each stage one effort level (#4, tested by
`test_working_depth_by_stage.py`). Effort needs vary more within a stage than between stages, so
issue #92 added "Working depth by step" directly under the stage table: each row names one step
by its skill file (a path under `skills/`) and its exact heading, and gives it one level. A
step the table names works to the row's level until the step ends, then the stage's level
resumes; every other step works to its stage's level, as before.

What must hold:

1. **The table is where the guide reads it,** directly under the stage table, with the rows
   issue #92 settled.
2. **No row dangles.** Its skill file exists under `source/skills/`, and a Markdown heading in
   it matches the row's heading text exactly. A renamed heading fails here until the row is
   updated, so a row never silently stops applying.
3. **Every row has one level the stage table's instructions define,** with no condition, no
   second branch and no model.
4. **No row is a no-op.** A row's level differs from the level of the stage that owns its file.
   `bootcamp-onboarding/module-completion.md` runs at the end of every module, in every stage,
   so it has no one owning stage and is exempt.
5. **No step has two rows.**
6. **The rule is stated wherever the guide is told to work to its stage's level:** the stage
   instruction, the module-start reminder in every package, and the reminder's fallback text.
   Each still says to apply it silently and to ask nothing about the model or the effort.

Every check is a function over the rows, and each has a negative control that feeds it the
shipped table with one thing broken (INV-265).

Enforces INV-457 (registered 2026-12-01). It pins the table and the stated rule; it does not
show that a live guide obeys it, which only a `dry-run` phase 3 run can observe.

⚠️ **What this cannot establish:** that a guide works differently at an overridden step. An
instruction is guidance; whether it changes the work is observable only in a live run.

Line-scoped by design (#92): a Markdown table row is one line.

Run:  python3 -m unittest discover -s tests
"""
import importlib.util
import re
import unittest

from _built import REPO_ROOT, built
from _model_effort import (GROUND_RULES, HOSTS, STEP_TABLE_HEADER, capable_model, depth_block,
                           depth_instructions, depth_rows, flat, skill_text, step_rows)

SOURCE_SKILLS = REPO_ROOT / "source" / "skills"

#: The rows issue #92 settled, in the table's order.
SETTLED = (
    ("bootcamp-onboarding/module-completion.md",
     "Module Completion (run at the end of every module)", "medium"),
    ("module-07-query-visualize-discover/phase1-query-visualize.md",
     "Visualization server teardown (its own turn)", "medium"),
    ("module-04-data-collection/SKILL.md", "3. Verify data was received", "high"),
    ("module-04-data-collection/SKILL.md", "7. Verify data quality at a glance", "high"),
)

#: Files that run in every stage, so no one stage owns them and a row there is never a no-op.
EVERY_STAGE = frozenset({"bootcamp-onboarding/module-completion.md"})

#: Model families no level may name, beside each assistant's own `model_capable` value.
MODEL_FAMILIES = re.compile(r"(?i)opus|sonnet|fable|haiku")

#: An ATX heading: its text without the leading `#`s and without an optional closing sequence.
HEADING = re.compile(r"^ {0,3}#{1,6}[ \t]+(.*?)(?:[ \t]+#+)?[ \t]*$")
FENCE = re.compile(r"^ {0,3}(`{3,}|~{3,})")

#: A row of Bootcamp preparation's module table, with its skill-directory column.
MODULE_ROW = re.compile(r"^\|\s*\d+\s*\|\s*([^|]+?)\s*\|\s*[^|]+?\s*\|\s*`[a-z_]+`\s*\|\s*([^|]+?)\s*\|",
                        re.M)


def source_block():
    return depth_block((SOURCE_SKILLS / GROUND_RULES).read_text(encoding="utf-8"))


def headings(text):
    """Every Markdown heading's text in ``text``, outside fenced code blocks."""
    found, fence = [], None
    for line in text.splitlines():
        opened = FENCE.match(line)
        if fence:
            if opened and opened.group(1)[0] == fence[0] and len(opened.group(1)) >= len(fence):
                fence = None
            continue
        if opened:
            fence = opened.group(1)
            continue
        match = HEADING.match(line)
        if match:
            found.append(match.group(1))
    return found


def owning_stages():
    """``{skill directory: stage}`` from Bootcamp preparation's module table, plus Onboarding."""
    text = (SOURCE_SKILLS / "bootcamp-preparation" / "SKILL.md").read_text(encoding="utf-8")
    owners = {"bootcamp-onboarding": "Onboarding"}
    for stage, directory in MODULE_ROW.findall(text):
        directory = directory.strip("`")
        owners["bootcamp-preparation" if directory == "this module" else directory] = stage
    return owners


def dangling(rows, root=SOURCE_SKILLS):
    """The rows whose skill file is missing, or holds no heading with the row's exact text."""
    problems = []
    for skill_file, heading, _level in rows:
        path = root / skill_file
        if not skill_file or not path.is_file():
            problems.append("%s: no such skill file under source/skills/" % skill_file)
        elif heading not in headings(path.read_text(encoding="utf-8")):
            problems.append("%s: no heading reads exactly %r" % (skill_file, heading))
    return problems


def invalid_levels(rows, levels):
    """The rows whose level is not one defined level: a condition, two branches or a model."""
    models = {capable_model(host) for host in HOSTS}
    problems = []
    for skill_file, heading, level in rows:
        if (level not in levels or not re.fullmatch(r"[a-z]+", level)
                or MODEL_FAMILIES.search(level) or any(m in level for m in models)):
            problems.append("%s → %s: %r is not one of %s" % (skill_file, heading, level,
                                                              sorted(levels)))
    return problems


def no_ops(rows, stage_levels, owners):
    """The rows whose level is the level of the stage that owns their file already."""
    problems = []
    for skill_file, heading, level in rows:
        if skill_file in EVERY_STAGE:
            continue
        stage = owners.get(skill_file.split("/", 1)[0])
        if stage is None:
            problems.append("%s: no stage owns this file" % skill_file)
        elif stage_levels.get(stage) == level:
            problems.append("%s → %s: %r is already %s's level" % (skill_file, heading, level,
                                                                     stage))
    return problems


def duplicates(rows):
    """The (skill file, heading) pairs named by more than one row."""
    steps = [(skill_file, heading) for skill_file, heading, _level in rows]
    return sorted({step for step in steps if steps.count(step) > 1})


class TheTableIsWhereTheGuideReadsIt(unittest.TestCase):
    def test_the_rows_are_the_ones_settled(self):
        self.assertEqual(list(SETTLED), step_rows(source_block()))

    def test_it_sits_directly_under_the_stage_table(self):
        lines = [line.strip() for line in source_block().splitlines()]
        stage_end = max(i for i, line in enumerate(lines) if line == "| Bootcamp graduation | high |")
        step_start = lines.index(STEP_TABLE_HEADER)
        between = [line for line in lines[stage_end + 1:step_start] if line]
        self.assertTrue(between and between[0].startswith("**Working depth by step.**"),
                        "the step table's own paragraph must follow the stage table: %r"
                        % between[:1])
        self.assertEqual([], [line for line in between if line.startswith("|")],
                         "nothing but the step table's paragraph sits between the two tables")
        self.assertLess(step_start, lines.index("Each level is one instruction to you:"))

    def test_the_stage_table_still_parses_without_the_step_rows(self):
        """The step rows begin with a backtick, so the stage parser never reads one as a stage."""
        stages = [stage for stage, _level in depth_rows(source_block())]
        self.assertEqual(12, len(stages))
        self.assertFalse([stage for stage in stages if "`" in stage or "/" in stage])

    def test_every_package_carries_the_same_rows(self):
        for host in HOSTS:
            with self.subTest(host=host):
                self.assertEqual(list(SETTLED),
                                 step_rows(depth_block(skill_text(host, GROUND_RULES))))


class NoRowDangles(unittest.TestCase):
    def test_every_row_names_a_file_and_a_heading_that_exist(self):
        self.assertEqual([], dangling(step_rows(source_block())))

    def test_a_missing_file_is_seen(self):
        rows = [("module-04-data-collection/NOPE.md", "3. Verify data was received", "high")]
        self.assertEqual(1, len(dangling(rows)))

    def test_a_renamed_heading_is_seen(self):
        rows = [("module-04-data-collection/SKILL.md", "3. Verify the data was received", "high")]
        self.assertEqual(1, len(dangling(rows)))

    def test_a_partial_heading_is_seen(self):
        rows = [("bootcamp-onboarding/module-completion.md", "Module Completion", "medium")]
        self.assertEqual(1, len(dangling(rows)), "the heading must match exactly, not by prefix")

    def test_a_heading_inside_a_code_fence_does_not_count(self):
        text = "# Real\n\n```text\n## Fenced\n```\n\n~~~\n### Tilde\n~~~\n## After ##\n"
        self.assertEqual(["Real", "After"], headings(text))


class EveryRowHasOneDefinedLevel(unittest.TestCase):
    def setUp(self):
        self.levels = {level for level, _text in depth_instructions(source_block())}
        self.row = list(SETTLED[2])

    def test_every_level_is_one_the_instructions_define(self):
        self.assertEqual({"medium", "high"}, self.levels)
        self.assertEqual([], invalid_levels(step_rows(source_block()), self.levels))

    def test_an_undefined_level_is_seen(self):
        self.row[2] = "low"
        self.assertEqual(1, len(invalid_levels([tuple(self.row)], self.levels)))

    def test_a_conditional_level_is_seen(self):
        self.row[2] = "high (medium if the files are small)"
        self.assertEqual(1, len(invalid_levels([tuple(self.row)], self.levels)))

    def test_a_two_branch_level_is_seen(self):
        rows = step_rows(source_block().replace("| `3. Verify data was received` | high |",
                                                "| `3. Verify data was received` | high | medium |"))
        self.assertIn("high | medium", [level for _f, _h, level in rows])
        self.assertEqual(1, len(invalid_levels(rows, self.levels)))

    def test_a_model_is_seen(self):
        for model in ["Opus"] + [capable_model(host) for host in HOSTS]:
            with self.subTest(model=model):
                self.row[2] = model
                self.assertEqual(1, len(invalid_levels([tuple(self.row)], self.levels)))


class NoRowIsANoOp(unittest.TestCase):
    def setUp(self):
        self.stage_levels = dict(depth_rows(source_block()))
        self.owners = owning_stages()

    def test_every_skill_directory_has_an_owning_stage(self):
        for directory in sorted(path.name for path in SOURCE_SKILLS.iterdir() if path.is_dir()):
            with self.subTest(directory=directory):
                self.assertIn(self.owners.get(directory), self.stage_levels)

    def test_no_row_repeats_its_stage_level(self):
        self.assertEqual([], no_ops(step_rows(source_block()), self.stage_levels, self.owners))

    def test_a_no_op_row_is_seen(self):
        rows = [("module-04-data-collection/SKILL.md", "3. Verify data was received", "medium")]
        self.assertEqual("medium", self.stage_levels["Data collection"])
        self.assertEqual(1, len(no_ops(rows, self.stage_levels, self.owners)))

    def test_module_completion_is_exempt(self):
        rows = [("bootcamp-onboarding/module-completion.md",
                 "Module Completion (run at the end of every module)", "high")]
        self.assertEqual([], no_ops(rows, self.stage_levels, self.owners))

    def test_another_onboarding_file_is_not_exempt(self):
        rows = [("bootcamp-onboarding/onboarding-flow.md", "Anything", "medium")]
        self.assertEqual(1, len(no_ops(rows, self.stage_levels, self.owners)))


class NoStepHasTwoRows(unittest.TestCase):
    def test_no_step_is_named_twice(self):
        self.assertEqual([], duplicates(step_rows(source_block())))

    def test_a_doubled_row_is_seen(self):
        row = "  | `module-04-data-collection/SKILL.md` | `7. Verify data quality at a glance` | high |\n"
        text = source_block()
        self.assertIn(row, text)
        doubled = step_rows(text.replace(row, row + row.replace("high", "medium")))
        self.assertEqual([("module-04-data-collection/SKILL.md",
                           "7. Verify data quality at a glance")], duplicates(doubled))


def apparatus(host):
    """``host``'s built `module_start_apparatus` module, loaded under a name of its own."""
    path = next(built(host).rglob("module_start_apparatus.py"))
    spec = importlib.util.spec_from_file_location("module_start_apparatus_%s" % host, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class TheRuleIsStatedWhereverTheStageLevelIs(unittest.TestCase):
    def test_the_stage_instruction_states_it(self):
        self.assertIn("work to that level's instruction until the stage ends, except at a step "
                      "that \"Working depth by step\" below names: there, work to that row's "
                      "level until the step ends, then return to the stage's level.",
                      flat(source_block()))

    def test_the_step_paragraph_says_where_a_step_ends(self):
        text = flat(source_block())
        self.assertIn("The step covers that heading and the sub-headings under it, and ends at "
                      "the next heading of the same or a higher level.", text)
        self.assertIn("the rules below hold for a step's level as for a stage's", text)

    def test_the_reminder_states_it_in_every_package(self):
        for host in HOSTS:
            with self.subTest(host=host):
                module = apparatus(host)
                for module_name in ("SDK setup", "graduation"):
                    reminder = flat(module.reminder(module_name))
                    self.assertIn("at a step that \"Working depth by step\" names, work to that "
                                  "row's level the same way until the step ends, then return to "
                                  "the stage's level", reminder)
                    self.assertIn("without showing or mentioning it", reminder)
                    self.assertIn("ask and say nothing about the model or the reasoning effort",
                                  reminder)

    def test_the_fallback_states_it(self):
        text = flat((REPO_ROOT / "source" / "hooks" / "fallbacks" / "module-start-reminder.md")
                    .read_text(encoding="utf-8"))
        self.assertIn("except at a step its \"Working depth by step\" table names: there, work "
                      "to that row's level until the step ends, then return to the stage's "
                      "level.", text)
        self.assertIn("without showing or mentioning it, and ask nothing about the model or the "
                      "reasoning effort", text)

    def test_the_step_table_names_no_assistant_and_has_no_host_marker(self):
        block = source_block()
        self.assertNotIn("{{", block)
        self.assertNotIn("<!-- host:", block)


if __name__ == "__main__":
    unittest.main()
