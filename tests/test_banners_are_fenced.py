"""Every banner is emitted inside a `text` fence, and the completion line keeps its lines apart (#107).

Enforces **INV-464**, registered by the maintainer 2026-12-04. ⚠️ It finds the banners by scan and
**cannot** establish that a live guide emits the fence, which a walk observes.

In one session the WELCOME banner reached the Bootcamper as one line instead of three: border,
title, border. Every banner in ``source/`` was given inside a ```` ```text ```` fence, but only as
an example, and no rule said the fence is part of the output. The guide printed the banner as
plain Markdown, where a chat renderer reads consecutive lines as one paragraph and joins them.
The bold module-completion line, which is unfenced on purpose because a fence would show its
``**``, collapsed the same way.

`ground-rules.md` → "Module start banners and transitions" now states the rule once (INV-300):
every pinned banner is emitted inside a `text` code fence, exactly as pinned, and why. Each
banner site points there, each reminder that names a banner says the fence, and the completion
line has a blank line between each `─` rule and its bold line.

What this checks, each a pure function of the text so the negative controls run the SAME check on
a mutated copy (INV-265):

- **Fenced.** Every line of ``source/**/*.md`` holding a run of three or more ``━``, or a ``╔``,
  ``║`` or ``╚``, lies inside a fence opened as ```` ```text ````.
- **The banner set is derived, not listed (INV-246).** A banner is a `text` fence whose first
  and last lines are borders. Each one found must be a banner the rule names, at the file the
  rule names it in, and each banner the rule names must be found, so a new banner fails here
  until the rule covers it.
- **Pointed at.** Each banner site outside `ground-rules.md` points at the section, and says
  `text` fence, in the lines just before its fence; the rule is stated in no other file.
- **The reminders.** Both banner clauses of ``module_start_apparatus.py``, both of
  ``feedback-capture.py`` and the fallback ``module-start-reminder.md`` say the fence.
- **The completion line.** It is still bold and between two ``─`` rules, with a blank line on
  each side of the bold line.

Named exemptions, each with its reason:

- **An inline code span** (`` `━━━` ``) is a mention of the glyph in prose, not a banner, and is
  removed before the fence check reads a line. `module-completion.md` names the banner's
  ``━━━`` that way.
- **A `text` fence that does not open and close on a border** holds a ``━`` line but is not a
  banner: Data Quality, Mapping, and Transformation's assessment block uses ``━`` as rules
  inside an output template. It is still checked for being in a `text` fence.
- **The terminal banner is named in the rule by its role**, "the terminal banner that ends the
  bootcamp", not by its title: `test_graduation_ending_surfaces.py` treats every file holding
  the title as a surface describing graduation's ending (INV-057), and the rule describes none.
- **The ``─`` rule** of the completion line and of Bootcamp preparation's recap is not matched:
  the completion line is bold and must stay unfenced.

These assert that the skill files STATE the rule; they cannot establish that a live guide emits
the fence, which only `dry-run` phase 3 or an `auto-test` walk observes. The text in
``source/`` is copied unchanged into every assistant's package, and no banner sits inside a host
block, so this holds for every assistant. Stdlib only; shipped scripts are parsed with ``ast``,
never imported (INV-108).

Run:  python3 -m unittest discover -s tests
"""
import ast
import re
import unittest
from pathlib import Path

from _corpus import corpus_files

REPO_ROOT = Path(__file__).resolve().parent.parent
PLUGIN = REPO_ROOT / "source"
SKILLS = PLUGIN / "skills"
GROUND_RULES = SKILLS / "bootcamp-onboarding" / "ground-rules.md"
COMPLETION = SKILLS / "bootcamp-onboarding" / "module-completion.md"
APPARATUS = PLUGIN / "scripts" / "module_start_apparatus.py"
FEEDBACK_CAPTURE = PLUGIN / "scripts" / "feedback-capture.py"
FALLBACK = PLUGIN / "hooks" / "fallbacks" / "module-start-reminder.md"

SECTION = "## Module start banners and transitions\n"
RULE_LEAD = ("- ⛔ **Every banner is emitted inside a `text` code fence, exactly as pinned: the "
             "fence is part of the output.**")

#: Every pinned banner: the title its fence shows, and the file (under ``skills/``) it is in.
BANNERS = {
    ("WELCOME TO THE SENZING BOOTCAMP!", "bootcamp-onboarding/onboarding-flow.md"),
    ("BOOTCAMP PREPARATION", "bootcamp-preparation/SKILL.md"),
    ("ENTITY RESOLUTION CONCEPTS", "module-00-entity-resolution-concepts/concepts.md"),
    ("MODULE:", "bootcamp-onboarding/ground-rules.md"),
    ("MODULE:", "module-03b-truthset-visualization/phase1-visualization.md"),
    ("SYSTEM VERIFICATION COMPLETE", "module-03-system-verification/phase2-report-close.md"),
    ("BOOTCAMP GRADUATION", "graduation/SKILL.md"),
    ("END OF SENZING BOOTCAMP", "graduation/SKILL.md"),
    ("BOOTCAMP FEEDBACK", "bootcamp-onboarding/feedback.md"),
    ("FEEDBACK SAVED — BACK TO THE BOOTCAMP", "bootcamp-onboarding/feedback.md"),
    ("BOOTCAMP NOTE", "bootcamp-onboarding/notes.md"),
    ("NOTE SAVED — BACK TO THE BOOTCAMP", "bootcamp-onboarding/notes.md"),
}
TITLES = sorted({title for title, _ in BANNERS}, key=len, reverse=True)

#: How the rule names a banner, where that is not its title. The terminal banner is named by
#: its role: `test_graduation_ending_surfaces.py` treats every file holding its literal title
#: as a surface describing graduation's ending (INV-057), and the rule describes no ending.
RULE_NAMES = {"END OF SENZING BOOTCAMP": "the terminal banner that ends the bootcamp"}

#: What the rule must say, beyond naming each banner.
RULE_ELEMENTS = (
    ("why: the fence keeps the lines apart", re.compile(r"the fence is what keeps a banner's lines apart")),
    ("why: a renderer joins plain lines",
     re.compile(r"a chat renderer joins them into one line")),
    ("a placeholder is filled in", re.compile(r"with any placeholder filled in")),
    ("what follows stays outside", re.compile(r"What follows a banner stays outside the fence")),
    ("no preset removes the fence",
     re.compile(r"No verbosity preset suppresses a banner or removes its fence")),
    ("the completion line keeps its lines apart with blank lines",
     re.compile(r"keeps its three lines apart with blank lines")),
)

#: A banner glyph: a run of heavy rules, or a double-line box edge.
GLYPH = re.compile(r"━{3,}|[╔║╚]")
#: An inline code span, a mention rather than output.
INLINE_CODE = re.compile(r"`[^`\n]+`")
#: A fence line: its first non-blank characters are three backticks or tildes.
FENCE = re.compile(r"^\s*(`{3,}|~{3,})\s*(\S*)")
#: A border line: nothing but heavy rules, or a box's top or bottom edge.
BORDER = re.compile(r"^\s*(?:━{3,}|╔═+╗|╚═+╝)\s*$")
#: The pointer each banner site carries, wrap-aware.
POINTER = re.compile(r"`text` fence as `(?:\.\./bootcamp-onboarding/)?ground-rules\.md` → "
                     r"\"Module start banners and transitions\"")
#: How many lines before a fence its pointer may sit.
POINTER_WINDOW = 6
#: The words each reminder uses for the fence.
REMINDER_FENCE = "inside a `text` code fence"


def flat(text):
    return re.sub(r"\s+", " ", text).strip()


def fences(text):
    """Each fence as ``(info, open_line, content_lines)``, lines 0-based, in order."""
    lines = text.split("\n")
    out, i = [], 0
    while i < len(lines):
        m = FENCE.match(lines[i])
        if not m:
            i += 1
            continue
        marker, info, start = m.group(1), m.group(2), i
        i += 1
        while i < len(lines):
            close = FENCE.match(lines[i])
            if close and close.group(1)[0] == marker[0] and len(close.group(1)) >= len(marker) \
                    and not close.group(2):
                break
            i += 1
        out.append((info, start, list(range(start + 1, min(i, len(lines))))))
        i += 1
    return out


def unfenced_glyphs(text):
    """1-based numbers of lines holding a banner glyph outside a `text` fence."""
    lines = text.split("\n")
    in_text, in_other = set(), set()
    for info, _, content in fences(text):
        (in_text if info == "text" else in_other).update(content)
    bad = []
    for n, line in enumerate(lines):
        if n in in_text:
            continue
        probe = line if n in in_other else INLINE_CODE.sub("", line)
        if GLYPH.search(probe):
            bad.append(n + 1)
    return bad


def banner_fences(text):
    """``(title_or_None, open_line)`` for each `text` fence that opens and closes on a border."""
    lines = text.split("\n")
    out = []
    for info, start, content in fences(text):
        body = [lines[n] for n in content if lines[n].strip()]
        if info != "text" or len(body) < 2 or not BORDER.match(body[0]) or not BORDER.match(body[-1]):
            continue
        joined = "\n".join(body)
        title = next((t for t in TITLES if t in joined), None)
        out.append((title, start))
    return out


def banners_in(texts):
    """Every ``(title, file)`` banner found across ``texts`` (file relative to ``skills/``)."""
    return {(title, rel) for rel, text in texts.items() for title, _ in banner_fences(text)}


def unpointed(rel, text):
    """Titles of the banners in ``text`` with no pointer to the rule just before their fence."""
    if rel == "bootcamp-onboarding/ground-rules.md":
        return []
    lines = text.split("\n")
    bad = []
    for title, start in banner_fences(text):
        before = flat("\n".join(lines[max(0, start - POINTER_WINDOW):start]))
        if not POINTER.search(before):
            bad.append(title)
    return bad


def section(text):
    start = text.index(SECTION)
    end = text.find("\n## ", start + len(SECTION))
    return text[start:end if end != -1 else len(text)]


def rule(text):
    """The rule's bullet in ``text``'s banner section, or ``""`` when absent."""
    body = section(text)
    at = body.find(RULE_LEAD)
    if at == -1:
        return ""
    nxt = body.find("\n- ", at + 1)
    return body[at:nxt if nxt != -1 else len(body)]


def rule_problems(text):
    """What the rule in ``text`` fails to state."""
    found = flat(rule(text))
    if not found:
        return ["the rule is missing from \"Module start banners and transitions\""]
    problems = ["the rule does not name %s" % title for title in TITLES
                if RULE_NAMES.get(title, title) not in found]
    problems += ["the rule does not state %s" % label
                 for label, pattern in RULE_ELEMENTS if not pattern.search(found)]
    return problems


def strings_in(node):
    """Every string constant under ``node``, joined in source order and flattened."""
    parts = [n for n in ast.walk(node) if isinstance(n, ast.Constant) and isinstance(n.value, str)]
    parts.sort(key=lambda n: (n.lineno, n.col_offset))
    return flat("".join(n.value for n in parts))


def apparatus_clauses(source):
    """The text of ``_apparatus`` and ``_graduation_apparatus``, by name."""
    tree = ast.parse(source)
    return {node.name: strings_in(node) for node in tree.body
            if isinstance(node, ast.FunctionDef)
            and node.name in ("_apparatus", "_graduation_apparatus")}


def capture_clauses(source):
    """The feedback and note context text of ``feedback-capture.py``, by branch."""
    tree = ast.parse(source)
    for node in tree.body:
        if isinstance(node, ast.If) and "FEEDBACK.search" in ast.unparse(node.test):
            note = node.orelse[0] if node.orelse and isinstance(node.orelse[0], ast.If) else None
            return {"feedback": flat(" ".join(strings_in(n) for n in node.body)),
                    "note": flat(" ".join(strings_in(n) for n in note.body)) if note else ""}
    return {}


#: The completion line, still bold, with a blank line between each rule and the bold line.
COMPLETION_LINE = re.compile(r"^─{3,}\n\n\*\*✅ Module complete: \{Module name\}\*\*\n\n─{3,}$", re.M)


def shipped_markdown():
    return {path.relative_to(SKILLS).as_posix() if SKILLS in path.parents else
            path.relative_to(PLUGIN).as_posix(): path.read_text(encoding="utf-8")
            for path in corpus_files("source", suffixes={".md"})}


class TestEveryBannerGlyphIsFenced(unittest.TestCase):
    def test_no_banner_glyph_outside_a_text_fence(self):
        texts = shipped_markdown()
        found = {rel: unfenced_glyphs(text) for rel, text in texts.items()}
        found = {rel: lines for rel, lines in found.items() if lines}
        self.assertEqual({}, found, "a banner glyph outside a ```text fence (file: lines)")

    def test_the_scan_is_not_vacuous(self):
        texts = shipped_markdown()
        fenced = sum(1 for text in texts.values() for line in text.split("\n") if GLYPH.search(line))
        self.assertGreaterEqual(fenced, 30, "the glyph scan found almost nothing to check")

    def test_negative_controls(self):
        banner = "```text\n━━━━━━\n🎓  WELCOME  🎓\n━━━━━━\n```\n"
        self.assertEqual([], unfenced_glyphs(banner))
        self.assertEqual([1, 3], unfenced_glyphs("━━━━━━\n🎓  WELCOME  🎓\n━━━━━━\n"))
        self.assertEqual([2, 4], unfenced_glyphs(banner.replace("```text", "```markdown")))
        self.assertEqual([2, 4], unfenced_glyphs(banner.replace("```text", "```")))
        self.assertEqual([1], unfenced_glyphs("╔══════╗\n"))
        self.assertEqual([1], unfenced_glyphs("  ║ COMPLETE ║\n"))
        self.assertEqual([4], unfenced_glyphs("  ```text\n  ━━━━\n  ```\n━━━━\n"))
        # The named exemptions: an inline mention, and the completion line's thin rule.
        self.assertEqual([], unfenced_glyphs("lighter than the banner's `━━━`/emoji triplet\n"))
        self.assertEqual([], unfenced_glyphs("──────\n\n**✅ Module complete: X**\n\n──────\n"))
        # Two glyphs is not a run.
        self.assertEqual([], unfenced_glyphs("a ━━ b\n"))


class TestTheBannerSetIsTheRulesSet(unittest.TestCase):
    def test_every_banner_found_is_named_and_every_named_banner_is_found(self):
        texts = shipped_markdown()
        found = banners_in({rel: text for rel, text in texts.items()})
        unknown = {(t, f) for t, f in found if t is None}
        self.assertEqual(set(), unknown, "a banner whose title the rule does not name")
        self.assertEqual(BANNERS, found)

    def test_a_template_that_does_not_open_on_a_border_is_not_a_banner(self):
        quality = "```text\nData Quality Assessment:\n━━━━━━\nSource: X\n━━━━━━\n```\n"
        self.assertEqual([], banner_fences(quality))
        self.assertEqual([], unfenced_glyphs(quality))

    def test_a_new_banner_is_found(self):
        new = "```text\n━━━━━━\n🧪  SOMETHING NEW  🧪\n━━━━━━\n```\n"
        self.assertEqual([(None, 0)], banner_fences(new))
        box = "```text\n╔════╗\n║ SYSTEM VERIFICATION COMPLETE ║\n╚════╝\n```\n"
        self.assertEqual([("SYSTEM VERIFICATION COMPLETE", 0)], banner_fences(box))


class TestTheRuleIsStatedOnce(unittest.TestCase):
    def setUp(self):
        self.text = GROUND_RULES.read_text(encoding="utf-8")

    def test_the_rule_states_every_element(self):
        self.assertEqual([], rule_problems(self.text))

    def test_the_rule_opens_the_section(self):
        body = section(self.text)
        first = body[len(SECTION):].lstrip("\n")
        self.assertTrue(first.startswith(RULE_LEAD), "the rule is not the section's first bullet")

    def test_the_rule_precedes_the_module_start_banner_in_its_section(self):
        body = section(self.text)
        self.assertLess(body.index(RULE_LEAD), body.index("MODULE: [MODULE NAME IN CAPS]"))

    def test_no_other_file_states_the_rule(self):
        lead = flat(RULE_LEAD[len("- ⛔ "):])
        copies = [rel for rel, text in shipped_markdown().items() if lead in flat(text)]
        self.assertEqual(["bootcamp-onboarding/ground-rules.md"], copies)

    def test_negative_controls(self):
        self.assertEqual(["the rule is missing from \"Module start banners and transitions\""],
                         rule_problems(self.text.replace(RULE_LEAD, "- Banners.")))
        for title in TITLES:
            with self.subTest(title=title):
                name = RULE_NAMES.get(title, title)
                mutant = self.text.replace(rule(self.text),
                                           rule(self.text).replace(name, "SOMETHING ELSE"))
                self.assertIn("the rule does not name %s" % title, rule_problems(mutant))
        for label, pattern in RULE_ELEMENTS:
            with self.subTest(element=label):
                mutant = self.text.replace(rule(self.text), pattern.sub("", rule(self.text)))
                self.assertIn("the rule does not state %s" % label, rule_problems(mutant))


class TestEveryBannerSitePointsAtTheRule(unittest.TestCase):
    def test_every_site_points_at_the_rule(self):
        found = {rel: unpointed(rel, text) for rel, text in shipped_markdown().items()}
        self.assertEqual({}, {rel: titles for rel, titles in found.items() if titles})

    def test_the_pointer_is_found_across_a_wrap(self):
        site = ("Show it, in its `text` fence as `ground-rules.md` → \"Module start\n"
                "banners and transitions\" requires:\n\n```text\n━━━━\n📝  BOOTCAMP FEEDBACK  📝\n━━━━\n```\n")
        self.assertEqual([], unpointed("bootcamp-onboarding/feedback.md", site))

    def test_negative_controls(self):
        site = "Show it verbatim:\n\n```text\n━━━━\n📝  BOOTCAMP FEEDBACK  📝\n━━━━\n```\n"
        self.assertEqual(["BOOTCAMP FEEDBACK"], unpointed("bootcamp-onboarding/feedback.md", site))
        far = ("Show it in its `text` fence as `ground-rules.md` → \"Module start banners and "
               "transitions\" requires.\n" + "filler\n" * POINTER_WINDOW + "\n" + site)
        self.assertEqual(["BOOTCAMP FEEDBACK"], unpointed("bootcamp-onboarding/feedback.md", far))
        for rel, text in shipped_markdown().items():
            if rel == "bootcamp-onboarding/ground-rules.md" or not banner_fences(text):
                continue
            with self.subTest(site=rel):
                mutant = re.sub(r"`text`\s+fence\s+as\s+`(?:\.\./bootcamp-onboarding/)?ground-rules\.md`",
                                "fence", text)
                self.assertTrue(unpointed(rel, mutant))


class TestEveryReminderNamesTheFence(unittest.TestCase):
    def test_the_module_start_reminder_names_the_fence(self):
        clauses = apparatus_clauses(APPARATUS.read_text(encoding="utf-8"))
        self.assertEqual({"_apparatus", "_graduation_apparatus"}, set(clauses))
        self.assertIn("the MODULE: banner with the module's name in caps, never a number "
                      "(INV-079), " + REMINDER_FENCE, clauses["_apparatus"])
        self.assertIn("the BOOTCAMP GRADUATION banner, " + REMINDER_FENCE,
                      clauses["_graduation_apparatus"])

    def test_the_feedback_and_note_reminders_name_the_fence(self):
        clauses = capture_clauses(FEEDBACK_CAPTURE.read_text(encoding="utf-8"))
        self.assertIn("FEEDBACK SAVED exit banner", clauses["feedback"])
        self.assertIn("NOTE SAVED exit banner", clauses["note"])
        for branch in ("feedback", "note"):
            with self.subTest(branch=branch):
                self.assertIn("each " + REMINDER_FENCE, clauses[branch])

    def test_the_fallback_names_the_fence(self):
        text = flat(FALLBACK.read_text(encoding="utf-8"))
        self.assertIn("the banner (" + REMINDER_FENCE + ", so its lines stay apart)", text)

    def test_negative_controls(self):
        # The clauses wrap across string literals, so the mutation drops the fence's name.
        source = APPARATUS.read_text(encoding="utf-8")
        mutant = apparatus_clauses(source.replace("`text` code", "plain"))
        self.assertNotIn(REMINDER_FENCE, mutant["_apparatus"])
        self.assertNotIn(REMINDER_FENCE, mutant["_graduation_apparatus"])
        capture = FEEDBACK_CAPTURE.read_text(encoding="utf-8")
        mutant = capture_clauses(capture.replace("`text`", "plain"))
        self.assertNotIn(REMINDER_FENCE, mutant["feedback"])
        self.assertNotIn(REMINDER_FENCE, mutant["note"])


class TestTheCompletionLineKeepsItsLinesApart(unittest.TestCase):
    def setUp(self):
        self.text = COMPLETION.read_text(encoding="utf-8")

    def test_blank_lines_around_the_bold_line(self):
        self.assertRegex(self.text, COMPLETION_LINE)

    def test_it_stays_unfenced(self):
        lines = self.text.split("\n")
        at = next(n for n, line in enumerate(lines) if "**✅ Module complete: {Module name}**" in line)
        fenced = {n for _, _, content in fences(self.text) for n in content}
        self.assertNotIn(at, fenced)

    def test_negative_controls(self):
        joined = re.sub(r"(─{3,})\n\n(\*\*✅ Module complete)", r"\1\n\2", self.text)
        self.assertNotRegex(joined, COMPLETION_LINE)
        joined = re.sub(r"(\{Module name\}\*\*)\n\n(─{3,})", r"\1\n\2", self.text)
        self.assertNotRegex(joined, COMPLETION_LINE)
        unbold = self.text.replace("**✅ Module complete: {Module name}**",
                                   "✅ Module complete: {Module name}")
        self.assertNotRegex(unbold, COMPLETION_LINE)


if __name__ == "__main__":
    unittest.main()
