"""Graduation never silently produces the plain recap PDF (#193).

A bootcamper reached graduation without `fpdf2`, was never asked whether to install it, and
got the plainer stdlib PDF: no cover page, no table of contents, no color-coded sections and
`embedded 0 of 16 images`. Step 1b said "offer to install it" as prose, with no 👉 question,
no ⛔ rule and nothing after the render that noticed the fallback ran. These tests pin, in
`graduation/SKILL.md` Step 1b:

* **The availability check** reads both interpreters: `python3`, and the
  `data/temp/recap-venv/` Python (POSIX and Windows paths) when that venv exists, so an
  earlier install is never offered again.
* **The pre-render gate**: a ⛔ rule and a pinned 👉 install question, placed before the first
  generator command, that ends the turn and is asked once per graduation (INV-006). It says
  what the bootcamper gets (cover page, table of contents, color-coded sections, screenshots)
  and what it costs (an install into the project-local venv, INV-066).
* **The post-render check** reads the `renderer:` field of the `PDF generated:` line. On
  `renderer: stdlib` it names what the PDF lacks, adds the screenshot sentence only when the
  recap references images, and splits three cases: the offer never made (make it once now),
  the offer declined or the install failed (a statement, never a second question), and
  `fpdf2` available but the render still fell back (no offer; read stderr and report why).
* **The success-line guidance** reads `embedded 0 of M` under `renderer: stdlib` as the
  fallback, not as a broken image path.
* **The signals are real**: every generator output the skill quotes (`renderer:`, the three
  stderr lines and `(the stdlib renderer embeds no images)`) is one the generator prints.
* **Graceful degradation stays**: a no or a failed install still renders (INV-048).

Each property is a function that returns its problems for a given text; the negative controls
run the same check over a copy of the skill with one piece removed or moved and confirm it
fails (INV-265). The tests read `source/`, so they hold for every assistant. They assert what
the skill states; only a live run can show a guide following it.

Enforces INV-485. It does **not** establish that a live guide asks the install question or
reads the `renderer:` field; only a live run (`dry-run` phase 3) can observe that.

Source issue: #193.

Run:  python3 -m unittest discover -s tests
"""
import re
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
GRADUATION = REPO_ROOT / "source" / "skills" / "graduation" / "SKILL.md"
GENERATOR = REPO_ROOT / "source" / "scripts" / "generate_recap_pdf.py"

QUESTION = "👉 **May I install `fpdf2` so your recap PDF gets the designed layout?**"
READ_RENDERER = "**(INV-485) Read which renderer ran (required after every render).**"

#: Generator output the skill quotes, each of which the generator must actually print.
GENERATOR_SIGNALS = {
    "renderer: stdlib": 'used = "stdlib"',
    "renderer: fpdf2": 'used = "fpdf2"',
    "PDF generated:": 'PDF generated: {out} (renderer: {used}, {note})',
    "fpdf2 render failed: …": "fpdf2 render failed: {exc}",
    "fpdf2 is not installed for <python>": "fpdf2 is not installed for {sys.executable}",
    "fpdf2 is installed for <python> but could not be imported: …":
        "fpdf2 is installed for {sys.executable} but could not be ",
    "(the stdlib renderer embeds no images)": "(the stdlib renderer embeds no images)",
}


def step_1b(text):
    """The text of Step 1b, from its heading to the next `### ` heading."""
    match = re.search(r"^### 1b\. Render the PDF\n(.*?)(?=^### )", text, re.S | re.M)
    return match.group(1) if match else ""


def renderer_item(section):
    """The "Read which renderer ran" item, up to the next top-level bullet."""
    start = section.find(READ_RENDERER)
    if start < 0:
        return ""
    end = section.find("\n- **", start + 1)
    return section[start:] if end < 0 else section[start:end]


def availability_problems(text):
    section = step_1b(text)
    problems = []
    for needle in (
        '`python3 -c "import fpdf"`',
        '`data/temp/recap-venv/bin/python -c "import fpdf"`',
        '`data/temp/recap-venv/Scripts/python -c "import fpdf"`',
        "Render with whichever interpreter\n   imports it, and make no offer.",
        "never offered again",
    ):
        if needle not in section:
            problems.append(f"Step 1b's availability check lacks {needle!r}")
    return problems


def gate_problems(text):
    section = step_1b(text)
    problems = []
    gate = section.find("⛔ **(INV-485) When neither imports `fpdf2`, ask before the first render.**")
    question = section.find(QUESTION)
    first_render = section.find('generate_recap_pdf.py"')
    if gate < 0:
        problems.append("Step 1b has no ⛔ pre-render gate")
    if question < 0:
        return problems + ["Step 1b has no pinned 👉 fpdf2 install question"]
    if gate >= 0 and not gate < question:
        problems.append("the ⛔ gate does not precede the question")
    if first_render < 0 or not question < first_render:
        problems.append("the install question does not come before the first generator command")
    lead = section[gate:question] if gate >= 0 else ""
    for needle in ("End the turn on this", "pinned question", "only after the bootcamper answers",
                   "once per\n   graduation", "INV-006"):
        if needle not in lead:
            problems.append(f"the gate's lead lacks {needle!r}")
    line = section[question:section.find("\n", question)]
    for needle in ("cover page", "table of contents", "color-coded", "screenshots",
                   "`data/temp/recap-venv/`", "Reply no"):
        if needle not in line:
            problems.append(f"the install question lacks {needle!r}")
    return problems


def post_render_problems(text):
    item = renderer_item(step_1b(text))
    if not item:
        return ["Step 1b has no 'Read which renderer ran' item"]
    problems = []
    for needle in (
        "`renderer: stdlib`",
        "⛔ On `renderer: stdlib`, never hand the PDF over in silence",
        "no cover page, no table of contents and no color-coded sections",
        "the screenshots are missing because the plainer renderer embeds no images",
        "when it references none, leave that sentence out",
        # The offer never made: make it once now.
        "the install question above was never asked in this graduation",
        "ask it now, once",
        "re-render with the venv's Python",
        # Declined or failed: a statement, never a second question.
        "already asked and declined, or the install failed",
        "say it as a statement, not a question",
        "Never ask the install question a second time (INV-006)",
        # Available, yet stdlib: no offer, read stderr.
        "`fpdf2` is available, yet the line reads `renderer: stdlib`",
        "make no install offer",
        "Read the generator's stderr",
        "the designed render failed and why",
        "keep the stdlib PDF",
    ):
        if needle not in item:
            problems.append(f"the post-render check lacks {needle!r}")
    return problems


def success_line_problems(text):
    section = step_1b(text)
    needle = ("With `renderer: stdlib`, `embedded 0 of M` means the fallback ran, "
              "not that an image path is wrong")
    problems = []
    if needle not in section:
        problems.append("the success-line guidance still reads every shortfall as a bad path")
    if "With `renderer: fpdf2`, any shortfall means an image path did not resolve" not in section:
        problems.append("the success-line guidance lost the fpdf2 image-path reading")
    return problems


def degrade_problems(text):
    section = step_1b(text)
    if "**Degrade gracefully.**" in section and "never blocks graduation" in section:
        return []
    return ["Step 1b no longer degrades gracefully to the stdlib PDF"]


PROPERTIES = (availability_problems, gate_problems, post_render_problems,
              success_line_problems, degrade_problems)


class Fpdf2OfferBeforeRender(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.text = GRADUATION.read_text(encoding="utf-8")

    def test_step_1b_is_found(self):
        self.assertIn("1. **Check whether `fpdf2` is available.**", step_1b(self.text))

    def test_every_property_holds(self):
        for check in PROPERTIES:
            with self.subTest(check=check.__name__):
                self.assertEqual(check(self.text), [])

    def test_generator_prints_every_signal_the_skill_quotes(self):
        generator = GENERATOR.read_text(encoding="utf-8")
        section = step_1b(self.text)
        for quoted, printed in GENERATOR_SIGNALS.items():
            with self.subTest(quoted=quoted):
                self.assertIn(quoted, section)
                self.assertIn(printed, generator)

    # Negative controls (INV-265): each check fails when its piece is removed or moved.

    def assert_fails(self, check, mutated):
        self.assertNotEqual(mutated, self.text, "the mutation changed nothing")
        self.assertTrue(check(mutated), f"{check.__name__} did not catch the mutation")

    def test_control_drops_the_venv_check(self):
        mutated = self.text.replace(
            '`data/temp/recap-venv/bin/python -c "import fpdf"`', "`python3`", 1)
        self.assert_fails(availability_problems, mutated)

    def test_control_drops_the_question(self):
        self.assert_fails(gate_problems, self.text.replace(QUESTION, "Offer fpdf2.", 1))

    def test_control_drops_the_gate(self):
        mutated = self.text.replace("⛔ **(INV-485) When neither imports `fpdf2`, ask before the first render.**",
                                    "**If you like, offer it.**", 1)
        self.assert_fails(gate_problems, mutated)

    def test_control_drops_once_per_graduation(self):
        mutated = self.text.replace("Ask it once per\n   graduation (INV-006, INV-056):",
                                    "Ask it:", 1)
        self.assert_fails(gate_problems, mutated)

    def test_control_moves_the_question_after_the_render(self):
        section = step_1b(self.text)
        start = section.find(QUESTION)
        line = section[start:section.find("\n", start)]
        moved = section.replace(line, "", 1).replace(
            "The script reads `docs/bootcamp_recap.md`",
            line + "\n\nThe script reads `docs/bootcamp_recap.md`", 1)
        self.assert_fails(gate_problems, self.text.replace(section, moved, 1))

    def test_control_drops_the_post_render_check(self):
        self.assert_fails(post_render_problems, self.text.replace(READ_RENDERER, "**Note.**", 1))

    def test_control_asks_twice(self):
        mutated = self.text.replace(
            "Never ask the install question a second time (INV-006)",
            "Ask the install question again", 1)
        self.assert_fails(post_render_problems, mutated)

    def test_control_offers_when_the_render_failed(self):
        mutated = self.text.replace("this is not an install problem, so make no install offer",
                                    "offer the install", 1)
        self.assert_fails(post_render_problems, mutated)

    def test_control_restores_the_old_success_line(self):
        mutated = self.text.replace(
            "With `renderer: stdlib`, `embedded 0 of M` means the fallback ran, "
            "not that an image path is wrong", "Any shortfall means an image path is wrong", 1)
        self.assert_fails(success_line_problems, mutated)

    def test_control_drops_graceful_degradation(self):
        self.assert_fails(degrade_problems,
                          self.text.replace("**Degrade gracefully.**", "**Stop.**", 1))


if __name__ == "__main__":
    unittest.main()
