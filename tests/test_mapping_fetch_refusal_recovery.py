"""Step 8 states one recovery for a host that refuses the mapping workflow's `fetch` commands (#111).

Enforces **INV-462**, registered by the maintainer 2026-12-04. ⚠️ It reads the shipped prose and
**cannot** establish that a live guide follows the recovery or runs the hash check.

`mapping_workflow(action='start')` returns each workflow resource with a `fetch` command (a
`curl` line), a `dest`, a `hash` and an `on_failure`. Step 8 of
`module-05-data-quality-mapping/phase2-data-mapping.md` assumed those downloads succeed. On one
assistant the host's command guard refused the guide's `curl` twice, a typed approval did not lift
it, and the guide improvised a recovery that cost three extra turns before any mapping began.

Step 8 now states the recovery once:

- **A host refusal counts as a failed fetch**, so `download_resource`'s `inline` route is open
  (its declared `inline` parameter: "NEVER the first call: run the resource's `fetch` command
  first", re-read on server 1.47.2, 2026-12-02). The refused command is not retried, no typed
  approval is asked for, and only the missing files are recovered.
- **Off the assistant whose guard refuses up front**, one pinned 👉 question (INV-051, INV-056)
  offers the `inline` route or the exact commands for the bootcamper's own terminal, with a
  handler for each answer (INV-284).
- **On that assistant**, inside a `host:only` block, the guide does not run the commands: one
  pinned 👉 step hands them over, and `inline` is offered only if that run could not reach the
  server.
- **Every recovered file is checked against its `hash` (SHA-256)** with a command per platform
  (INV-001), and the `inline` reply is assembled by the chunked-reply procedure the ground rules
  state once (INV-234), cited rather than restated (INV-300).
- **The edge cases:** hash mismatch, partial refusal, the write-gate's case, both routes declined
  (step 11's skip-source route, INV-363) and an unreachable network (the server's own
  `on_failure`).

The checks read `source/` and render step 8 for every assistant with the build's own renderer,
so what they establish holds for each package. They are pure functions over text, so each also
runs on a mutated copy as its negative control.

⛔ **What this cannot establish:** that a live host refuses the command, that a live guide follows
the recovery, or that the server still words its `inline` rule this way. The first two are
properties of a conversation, which only `dry-run` phase 3 observes; the third is re-asked by the
MCP re-check on the ledger entry (INV-080).

Run:  python3 -m unittest discover -s tests
"""
import re
import unittest

from _built import SOURCE_DIR, host_ids, load_host
from tools.bootcamp_build.render import render_text

PHASE2 = SOURCE_DIR / "skills" / "module-05-data-quality-mapping" / "phase2-data-mapping.md"

#: Every assistant the bootcamp is built for.
HOSTS = tuple(host_ids())

#: The assistant whose command guard refuses the downloads, so it gets the up-front form.
UP_FRONT_HOST = "kiro"

#: The one heading the host-refusal branch lives under.
HEADING = "#### ⛔ When the host refuses a `fetch` command"

#: The `inline` call, as the issue's acceptance criteria give it.
INLINE_CALL = "download_resource(filenames=[…], inline=true, workspace_dir='data/mapping')"

#: The ground rules' section that states the chunked-reply procedure once.
CHUNKED_SECTION = ('"Three tools answer with a listing instead of content, and exactly one of '
                   'them accepts `inline`"')

#: Words that would restate the chunked-reply procedure instead of citing it.
RESTATED = ("next_offset", "truncated: true", "total_chars", "oversize")

#: A pinned 👉 line, read one line at a time (INV-346).
POINTER = re.compile(r"^👉 \*\*(.+?)\*\*\s*$", re.M)


def flat(text):
    """The text with every run of whitespace as one space, so a phrase may wrap."""
    return re.sub(r"\s+", " ", text)


def step8(text):
    """Step 8 of the file: from its heading to step 9's."""
    start = text.index("### 8. Start")
    end = text.index("### 9. Profile", start)
    return text[start:end]


def render(text, host):
    return render_text(text, load_host(host), "phase2-data-mapping.md", directives=True,
                       known_hosts=set(HOSTS))


def shared_problems(text):
    """What step 8 states for every assistant, read from the source."""
    problems = []
    whole = text
    if whole.count(HEADING) != 1:
        problems.append(f"the file has {whole.count(HEADING)} host-refusal headings, not one")
    step = flat(step8(text))
    required = {
        "the refusal is defined as the assistant declining to run the command":
            "A **host refusal** is the assistant itself declining to run the command",
        "a refusal is read as a failed fetch": "Treat it as a failed fetch",
        "the server's own inline rule is quoted": "NEVER the first call: run the resource's "
                                                  "`fetch` command first",
        "the quote is dated": "(server 1.47.2, 2026-12-02)",
        "the refused command is not retried": "**Do not run the refused command again**",
        "no typed approval is asked for": "do not ask the bootcamper to type an approval",
        "only the missing files are recovered": "**Recover only the files that are missing.**",
        "already-fetched files are left alone": "Files whose `fetch` already ran are left as they are",
        "the inline call": INLINE_CALL,
        "each file is written to its dest": "Write each file's `content` to its `dest`",
        "the chunked-reply procedure is cited by section": CHUNKED_SECTION,
        "the citation names INV-234 and INV-300": "(INV-234, INV-300)",
        "the hash is the SHA-256": "which is the file's SHA-256",
        "the Linux command": "`sha256sum <dest>` on Linux",
        "the macOS command": "`shasum -a 256 <dest>` on macOS",
        "the Windows command": "`Get-FileHash -Algorithm SHA256 <dest>` in Windows PowerShell",
        "nothing runs before the check": "Nothing is run or read for mapping until its file matches",
        "a mismatched file is deleted, not run": "**Hash mismatch:** delete the file and do not run it",
        "the other route is tried once": "Try the other recovery route once, for that file only",
        "a second mismatch stops with what was tried": "stop and tell the bootcamper which file "
                                                       "failed and what was tried",
        "the write-gate's case is told apart": "is the write-gate's case, not a host refusal",
        "the write-gate's case restarts per rule 1": "Restart with the project-local "
                                                     "`workspace_dir`, as rule 1",
        "declining both routes offers the skip-source route": "offer step 11's skip-source route "
                                                              "(item 8, INV-363)",
        "the skip-source route sets skipped": "`mapping_status` to `skipped`",
        "an unreachable network keeps the server's route": "the resource's own `on_failure` route "
                                                           "applies, unchanged",
    }
    for what, phrase in required.items():
        if phrase not in step:
            problems.append(f"step 8 does not state that {what}: {phrase!r}")
    for word in RESTATED:
        if word in step:
            problems.append(f"step 8 restates the chunked-reply procedure ({word!r}) instead of "
                            "citing it (INV-300)")
    return problems


def everywhere_problems(rendered, host):
    """What every package's step 8 says: one heading, the PowerShell note, no host-free hole."""
    problems = []
    step = flat(step8(rendered))
    if step.count(flat(HEADING)) != 1:
        problems.append(f"{host}: step 8 does not carry the host-refusal heading exactly once")
    if "`curl.exe` in place of `curl`" not in step and "`curl.exe` replaces `curl`" not in step:
        problems.append(f"{host}: the bootcamper's commands do not say curl.exe on PowerShell")
    if "<!-- host:" in rendered:
        problems.append(f"{host}: a host marker survived rendering")
    return problems


def tries_first_problems(rendered, host):
    """Off the up-front assistant: fetch first, then one two-option pinned question."""
    problems = []
    step = step8(rendered)
    joined = flat(step)
    if "Run each resource's `fetch` command." not in joined:
        problems.append(f"{host}: step 8 does not tell the guide to run the fetch commands first")
    if "Do not run the `fetch` commands yourself" in joined:
        problems.append(f"{host}: the up-front form leaked into this package")
    pinned = POINTER.findall(step)
    if len(pinned) != 1:
        problems.append(f"{host}: step 8 has {len(pinned)} pinned 👉 lines, not one")
        return problems
    question = pinned[0]
    if "How would you like to get them? Reply with a number:" not in question:
        problems.append(f"{host}: the pinned question is not a neutral numbered question (INV-051)")
    if " or " in question:
        problems.append(f"{host}: the pinned question joins its choices with 'or' (INV-051)")
    after = flat(step[step.index(question):])
    for option in ('1. **I fetch them through the Senzing MCP server**',
                   '2. **You run the download commands in your own terminal**'):
        if option not in after:
            problems.append(f"{host}: the pinned question does not offer {option!r}")
    for handler in ('- **1, "I fetch them through the Senzing MCP server":** take the `inline` route',
                    '- **2, "You run the download commands in your own terminal":** show the '
                    "missing files' `fetch` commands"):
        if handler not in after:
            problems.append(f"{host}: no handler for {handler[:40]!r}… (INV-284)")
    return problems


def up_front_problems(rendered, host):
    """On the up-front assistant: the guide hands over the commands and runs none itself."""
    problems = []
    step = step8(rendered)
    joined = flat(step)
    if "Do not run the `fetch` commands yourself." not in joined:
        problems.append(f"{host}: step 8 does not stop the guide running the fetch commands")
    if "Run each resource's `fetch` command." in joined:
        problems.append(f"{host}: step 8 still tells the guide to run the fetch commands")
    pinned = POINTER.findall(step)
    if len(pinned) != 1:
        problems.append(f"{host}: step 8 has {len(pinned)} pinned 👉 lines, not one")
    elif "run these commands in your own terminal" not in pinned[0]:
        problems.append(f"{host}: the pinned step does not hand the bootcamper the commands")
    if "<every resource's fetch command, exactly as the start response gave it>" not in step:
        problems.append(f"{host}: the pinned step does not show the response's own commands")
    if ("Offer its `inline` route only for a file whose command could not reach the server, and "
            "only after their run" not in joined):
        problems.append(f"{host}: inline is not limited to a run that could not reach the server")
    if "Reply with a number" in step:
        problems.append(f"{host}: the two-option question leaked into the up-front form")
    return problems


def package_problems(text):
    problems = []
    for host in HOSTS:
        rendered = render(text, host)
        problems += everywhere_problems(rendered, host)
        if host == UP_FRONT_HOST:
            problems += up_front_problems(rendered, host)
        else:
            problems += tries_first_problems(rendered, host)
    return problems


class StepEightStatesTheRecovery(unittest.TestCase):

    def setUp(self):
        self.text = PHASE2.read_text(encoding="utf-8")

    def test_the_up_front_host_is_a_known_assistant(self):
        self.assertIn(UP_FRONT_HOST, HOSTS)

    def test_the_shared_rules_are_stated(self):
        self.assertEqual(shared_problems(self.text), [])

    def test_every_package_gets_its_own_form(self):
        self.assertEqual(package_problems(self.text), [])


class TheChecksCatchARegression(unittest.TestCase):
    """Each mutation must make its check report the problem it targets."""

    def setUp(self):
        self.text = PHASE2.read_text(encoding="utf-8")

    def assertReports(self, problems, fragment):
        self.assertTrue(any(fragment in problem for problem in problems),
                        f"no problem mentions {fragment!r}: {problems}")

    def mutate(self, old, new=""):
        self.assertIn(old, self.text, f"the mutation's target is gone: {old!r}")
        return self.text.replace(old, new, 1)

    def test_a_second_heading_is_reported(self):
        text = self.text.replace("### 9. Profile", HEADING + "\n\n### 9. Profile", 1)
        self.assertReports(shared_problems(text), "host-refusal headings, not one")

    def test_a_missing_platform_command_is_reported(self):
        text = self.mutate("`shasum -a 256 <dest>` on macOS", "`shasum <dest>` on macOS")
        self.assertReports(shared_problems(text), "the macOS command")

    def test_a_restated_chunk_procedure_is_reported(self):
        text = self.mutate("and do not restate it here.",
                           "page with `offset` set to `next_offset`.")
        self.assertReports(shared_problems(text), "restates the chunked-reply procedure")

    def test_a_dropped_edge_case_is_reported(self):
        text = self.mutate("offer step 11's skip-source route (item 8, INV-363)",
                           "stop the module")
        self.assertReports(shared_problems(text), "skip-source route")

    def test_a_retry_is_reported(self):
        text = self.mutate("**Do not run the refused command again**", "**Run it again once**")
        self.assertReports(shared_problems(text), "the refused command is not retried")

    def test_dropping_the_host_block_is_reported(self):
        text = self.mutate("<!-- host:only kiro -->\nDo not run the `fetch` commands yourself.",
                           "<!-- host:only claude -->\nDo not run the `fetch` commands yourself.")
        problems = package_problems(text)
        self.assertReports(problems, f"{UP_FRONT_HOST}: step 8 does not stop the guide")
        self.assertReports(problems, "claude: the up-front form leaked")

    def test_an_or_question_is_reported(self):
        text = self.mutate("How would you like to get them? Reply with a number:",
                           "Should I fetch them or will you? Reply with a number:")
        self.assertReports(package_problems(text), "not a neutral numbered question")

    def test_a_missing_handler_is_reported(self):
        text = self.mutate('- **1, "I fetch them through the Senzing MCP server":** take the '
                           '`inline` route below.\n', "")
        self.assertReports(package_problems(text), "(INV-284)")

    def test_inline_before_the_run_is_reported(self):
        text = self.mutate("and only after their run: never instead of it.",
                           "or straight away.")
        self.assertReports(package_problems(text), "inline is not limited")

    def test_a_missing_powershell_note_is_reported(self):
        text = self.text.replace("`curl.exe` in place of `curl`", "`curl`", 1)
        self.assertReports(package_problems(text), f"{UP_FRONT_HOST}: the bootcamper's commands")


if __name__ == "__main__":
    unittest.main()
