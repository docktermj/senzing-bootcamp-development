"""SDK setup finds its container runtime with one shared probe, and Step 7 offers what it finds (#110).

Enforces **INV-463**, registered by the maintainer 2026-12-04. ⚠️ It reads the shipped text and
**cannot** establish that a live guide probes, reads a state correctly or waits for agreement, nor
what a real runtime does.

Before #110, SDK setup Step 7's PostgreSQL branch probed Docker only ("Detect Docker availability
(`docker version`)"), worded Option 1 "In a Docker container" and created PostgreSQL with
`docker run` and `--runtime docker`. On a Mac whose Docker CLI had no daemon, with Colima installed
but stopped, the container option was silently dropped. The Windows route rule claimed to make
"the same probe Step 7 makes" while naming a different one (`docker version` or `podman version`),
and rule 1 sent macOS Python to the container route with no runtime named at all.

What these tests pin, in `source/skills/module-02-sdk-setup/SKILL.md`:

1. **One probe statement**, anchored `container-runtime-probe`: three states for each runtime
   `docker_lifecycle.py` records (`docker`, `podman`, Apple `container`), the closed list of
   backends the guide may start with their exact start commands, a failed or timed-out start
   probed again, the choice among several (the SDK container's recorded runtime, else
   `docker` → `podman` → `container`, stated not asked), and the guide never running `sudo` or
   installing a runtime.
2. **Every site links it and none restates it**: Step 7's PostgreSQL branch, the Windows route
   rule, rule 1's macOS container route, and Step 2's "The SDK container's runtime" paragraph. No
   probe or start command appears anywhere in the file outside the probe statement.
3. **The pinned PostgreSQL question** stays a neutral lead plus a numbered list (INV-051/INV-056),
   Option 1 reads "In a container (<runtime>)" with no "Docker", a stopped backend is offered
   inside it, and a failed start asks the question again without Option 1.
4. **Option 1's commands** use `<pg-runtime>` throughout (no literal `docker run` or
   `--runtime docker`), set `PGDATA` to a subdirectory of the mount, and poll
   `pg_isready -U senzing`.
5. **The naming rule's item 3** quotes Apple `container`'s name-in-use error.

Every check is a function returning problems, run on the shipped text and on an in-memory mutant
that must fail it (INV-265). Text is read whitespace-collapsed, so a re-flow cannot hide a clause
(INV-346). This reads `source/`, which every assistant's package is built from, and names no
assistant.

**What this cannot establish.** That a live guide runs the probe, reads a runtime's state
correctly, or starts a backend only after the Bootcamper agrees: `dry-run` phase 3 observes that.
That the commands behave as stated on a real host: no container runtime runs in this suite. The
Apple `container` facts and the Docker Desktop start command were checked by the maintainer on a
Mac (`container` 1.7.1); `--enable-kernel-install` was read from `--help` and not run. Nothing
about the Senzing MCP server is asserted (INV-108).

Stdlib only; the shipped file is read as text.

Source issue: #110.

Run:  python3 -m unittest discover -s tests
"""
import re
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
MODULE2 = REPO_ROOT / "source" / "skills" / "module-02-sdk-setup" / "SKILL.md"

ANCHOR = '<a id="container-runtime-probe"></a>'
LINK = "(#container-runtime-probe)"
NEXT_ANCHOR = '<a id="container-naming"></a>'
PG_QUESTION = "\U0001f449 **How would you like to run PostgreSQL? Reply with a number:**"
OPTION_1 = "**Option 1 — PostgreSQL in a container:**"

#: Commands the probe statement owns. None may appear outside it (INV-300).
PROBE_COMMANDS = ("docker version", "podman version", "container system status",
                  "container --version", "colima start", "podman machine start",
                  "container system start", "docker desktop start")

#: The closed list of startable backends, each with its exact start command.
START_COMMANDS = ("`colima start`", "`podman machine start`",
                  "`container system start --enable-kernel-install`",
                  "`docker desktop start --timeout 120`")


def flat(text):
    """Whitespace-collapsed text, so a clause is found however the Markdown is wrapped."""
    return re.sub(r"\s+", " ", text)


def region(text, start, end, what):
    begin = text.find(start)
    if begin < 0:
        raise AssertionError("%s: the opening marker %r is gone" % (what, start))
    stop = text.find(end, begin + len(start))
    if stop < 0:
        raise AssertionError("%s: the closing marker %r is gone" % (what, end))
    return text[begin:stop]


def probe(text):
    return region(text, ANCHOR, NEXT_ANCHOR, "the probe statement")


def postgresql_branch(text):
    return region(text, "**For PostgreSQL** (production)", "**MCP-first (INV-080):**",
                  "Step 7's PostgreSQL branch")


def windows_rule(text):
    return region(text, "**Which route, on Windows.**", "2. macOS Intel", "the Windows route rule")


def sdk_container_paragraph(text):
    return region(text, "**The SDK container's runtime.**", "**The route question",
                  "Step 2's SDK container paragraph")


def option_1(text):
    return region(text, OPTION_1, "**Option 2", "Option 1")


def handling(text):
    """Answer 1's handling entry, up to answer 2's."""
    return region(text, '- **1, "In a container":**', '- **2, "Install PostgreSQL locally":**',
                  "answer 1's handling entry")


# --- The checks: each returns a list of problems -------------------------------------------------

def probe_problems(text):
    """The probe statement exists once and states every part."""
    if text.count(ANCHOR) != 1:
        return ["the anchor %r is not in the file exactly once" % ANCHOR]
    body = flat(probe(text))
    problems = []
    for what, needle in (
        ("that it is the canonical statement", "This is the canonical statement"),
        ("docker answering", "answering when `docker version` succeeds"),
        ("docker stopped", "`docker` CLI is on PATH and `docker version` fails to reach a daemon"),
        ("podman answering", "answering when `podman version` succeeds"),
        ("podman stopped", "`podman version` cannot connect (a stopped `podman machine`)"),
        ("Apple container as macOS only", "Apple's CLI, macOS only"),
        ("Apple container answering", "answering when `container system status` exits 0"),
        ("Apple container stopped", "`container system status` exits non-zero"),
        ("the absent state", "Absent otherwise"),
        ("a closed list", "Only a backend on this closed list is ever started by the guide, and "
                          "only once the Bootcamper has agreed"),
        ("why the kernel flag", "Plain `container system start` stops on first use to ask whether "
                                "to install a default kernel"),
        ("the kernel download disclosed", "The kernel is a download, so the offer says so"),
        ("the flag's provenance", "taken from `container system start --help` and has not been run"),
        ("Docker Desktop's timeout", "exits non-zero when it times out"),
        ("a backend off the list", "Any other stopped backend"),
        ("never sudo, never install", "The guide never runs `sudo` and never installs a container "
                                      "runtime"),
        ("a start probed again", "After a start, probe that runtime again"),
        ("a failed start", "When the start command fails, times out, or the runtime still does "
                           "not answer afterwards, say so in one line"),
        ("the recorded runtime wins", "its recorded `runtime` is the one (INV-195)"),
        ("the order", "the first answering runtime in the order `docker` → `podman` → "
                      "`container`"),
        ("the choice named", "say in one line which was chosen and what else was found"),
        ("the choice not asked", "The choice is stated, never asked (INV-006)"),
    ):
        if needle not in body:
            problems.append("the probe no longer states %s (%r)" % (what, needle))
    for command in START_COMMANDS:
        if command not in body:
            problems.append("the closed list lost the start command %s" % command)
    if body.count("\U0001f449") != 1:
        problems.append("the probe should carry exactly one 👉 question, the SDK container's "
                        "start offer")
    elif "(respond yes or no)" not in body:
        problems.append("the SDK container's start offer is not a yes-or-no question")
    return problems


def link_problems(text):
    """Every site that needs a container runtime links the one probe statement."""
    problems = []
    sites = (("Step 7's PostgreSQL branch", postgresql_branch(text)),
             ("the Windows route rule", windows_rule(text)),
             ("Step 2's SDK container paragraph", sdk_container_paragraph(text)),
             ("Option 1", option_1(text)))
    for name, body in sites:
        if LINK not in body:
            problems.append("%s does not link %s" % (name, LINK))
    mac = flat(windows_rule(text))
    if ("On macOS nothing is chosen: the container route, with the runtime from "
            "[the shared probe]" + LINK) not in mac:
        problems.append("rule 1's macOS container route does not take its runtime from the probe")
    if "the same probe Step 7 makes" not in mac:
        problems.append("the Windows route rule no longer says Step 7 makes the same probe")
    return problems


def restate_problems(text):
    """No probe or start command appears anywhere in the file outside the probe statement."""
    start = text.index(ANCHOR)
    outside = flat(text[:start] + text[text.index(NEXT_ANCHOR, start):])
    return ["%r is restated outside the probe statement" % command
            for command in PROBE_COMMANDS if command in outside]


def question_problems(text):
    """Step 7's pinned question: neutral lead, numbered list, Option 1 runtime-neutral."""
    if text.count(PG_QUESTION) != 1:
        return ["the PostgreSQL question is not pinned verbatim exactly once (INV-056)"]
    branch = postgresql_branch(text)
    problems = []
    after = branch[branch.index(PG_QUESTION) + len(PG_QUESTION):]
    options = re.findall(r"^(\d)\. (.*)$", after.split("*(Internal:")[0], re.M)
    if [n for n, _ in options] != ["1", "2", "3", "4"]:
        problems.append("the question's options are not a numbered list 1 to 4 (INV-051)")
    else:
        first = options[0][1]
        if not first.startswith("**In a container (<runtime>)**"):
            problems.append("Option 1 does not read \"In a container (<runtime>)\"")
        if re.search(r"(?i)docker", first):
            problems.append("Option 1 still names Docker")
    body = flat(branch)
    for what, needle in (
        ("the stopped backend offered inside Option 1", "\"`<backend>`, which I'll start first\""),
        ("the kernel download named", "for Apple `container` it adds that its first start "
                                      "downloads a Linux kernel"),
        ("why Option 1 is left out", "When no runtime is found, or only a stopped one the probe "
                                     "cannot start, omit option 1 and say why in one line"),
    ):
        if needle not in body:
            problems.append("Step 7 no longer states %s" % what)
    if '- **1, "In a container":**' not in text:
        return problems + ["answer 1 has no handling entry"]
    rest = flat(handling(text))
    for what, needle in (("the backend started first", "start its backend first"),
                         ("the re-ask without Option 1", "ask this question again without Option 1"),
                         ("a timeout handled", "times out")):
        if needle not in rest:
            problems.append("answer 1's handling no longer states %s" % what)
    return problems


def option_1_problems(text):
    """Option 1 creates PostgreSQL with the chosen runtime, PGDATA below the mount, and -U."""
    body = flat(option_1(text))
    problems = []
    for what, pattern in (("a literal `docker run`", r"\bdocker run\b"),
                          ("a literal `--runtime docker`", r"--runtime docker\b")):
        if re.search(pattern, body):
            problems.append("Option 1 still carries %s" % what)
    for what, needle in (
        ("the name for the chosen runtime", "container-name bootcamp-postgres --runtime "
                                            "<pg-runtime>"),
        ("the creation with the chosen runtime", "<pg-runtime> run -d --name <pg-container>"),
        ("PGDATA on a subdirectory", "-e PGDATA=/var/lib/postgresql/data/pgdata"),
        ("the mount unchanged", "-v \"$(pwd)/database/postgres:/var/lib/postgresql/data\""),
        ("why PGDATA", "under Apple `container` a bind mount at the data directory itself fails"),
        ("the poll as senzing", "`<pg-runtime> exec <pg-container> pg_isready -U senzing`"),
    ):
        if needle not in body:
            problems.append("Option 1 lost %s" % what)
    return problems


def naming_problems(text):
    """Item 3 of the naming rule quotes Apple `container`'s name-in-use error."""
    rule = flat(region(text, NEXT_ANCHOR, '<a id="visualization-port"></a>', "the naming rule"))
    if "Apple `container` says \"Error: container with id <name> already exists\"" not in rule:
        return ["the naming rule's item 3 no longer quotes Apple container's name-in-use error"]
    return []


CHECKS = (probe_problems, link_problems, restate_problems, question_problems, option_1_problems,
          naming_problems)


class TheShippedTextHoldsEveryPart(unittest.TestCase):
    def setUp(self):
        self.text = MODULE2.read_text(encoding="utf-8")

    def test_every_check_passes(self):
        for check in CHECKS:
            with self.subTest(check=check.__name__):
                problems = check(self.text)
                self.assertEqual([], problems, "\n".join(problems))


class EachCheckBites(unittest.TestCase):
    """Negative controls: an in-memory mutant of the shipped file must fail each check."""

    def setUp(self):
        self.text = MODULE2.read_text(encoding="utf-8")

    def mutate(self, old, new):
        self.assertIn(old, self.text, "the mutation's target %r is gone" % old[:60])
        return self.text.replace(old, new, 1)

    def test_a_second_anchor_fails(self):
        mutant = self.text + "\n" + ANCHOR + "\n"
        self.assertNotEqual([], probe_problems(mutant))

    def test_a_startable_backend_dropped_fails(self):
        mutant = self.mutate("`colima start`", "`colima`")
        self.assertNotEqual([], probe_problems(mutant))

    def test_the_plain_apple_start_fails(self):
        mutant = self.mutate("`container system start --enable-kernel-install`",
                             "`container system start`")
        self.assertNotEqual([], probe_problems(mutant))

    def test_a_guide_that_runs_sudo_fails(self):
        mutant = self.mutate("The guide never runs `sudo` and never installs",
                             "The guide may run `sudo` and never installs")
        self.assertNotEqual([], probe_problems(mutant))

    def test_a_changed_order_fails(self):
        mutant = self.mutate("`docker` → `podman` → `container`", "`podman` → `docker` → `container`")
        self.assertNotEqual([], probe_problems(mutant))

    def test_step_7_without_the_link_fails(self):
        branch = postgresql_branch(self.text)
        mutant = self.text.replace(branch, branch.replace(LINK, ""), 1)
        self.assertNotEqual([], link_problems(mutant))

    def test_the_windows_rule_without_the_link_fails(self):
        rule = windows_rule(self.text)
        mutant = self.text.replace(rule, rule.replace(LINK, ""), 1)
        self.assertNotEqual([], link_problems(mutant))

    def test_the_old_macos_sentence_fails(self):
        mutant = self.mutate("the container route, with the runtime\n   from "
                             "[the shared probe](#container-runtime-probe), and no route question.",
                             "the container route, with no probe\n   and no question.")
        self.assertNotEqual([], link_problems(mutant))

    def test_the_old_step_7_probe_restated_fails(self):
        mutant = self.mutate("**For PostgreSQL** (production): first choose HOW to run it.",
                             "**For PostgreSQL** (production): first choose HOW to run it. Detect "
                             "Docker availability\n(`docker version`).")
        self.assertEqual(["'docker version' is restated outside the probe statement"],
                         restate_problems(mutant))

    def test_the_old_windows_probe_restated_fails(self):
        mutant = self.mutate("installed but stopped, the same probe Step 7 makes",
                             "installed but stopped (`docker version` or\n`podman version` "
                             "answers), the same probe Step 7 makes")
        self.assertEqual(2, len(restate_problems(mutant)))

    def test_the_old_option_1_wording_fails(self):
        mutant = self.mutate("1. **In a container (<runtime>)** — recommended when a container "
                             "runtime is available;",
                             "1. **In a Docker container** — recommended when Docker is available;")
        self.assertNotEqual([], question_problems(mutant))

    def test_an_option_that_is_not_numbered_fails(self):
        mutant = self.mutate("1. **In a container (<runtime>)**", "- **In a container (<runtime>)**")
        self.assertNotEqual([], question_problems(mutant))

    def test_a_failed_start_without_the_re_ask_fails(self):
        mutant = self.mutate("ask this question again without Option 1", "carry on")
        self.assertNotEqual([], question_problems(mutant))

    def test_the_old_docker_creation_fails(self):
        mutant = self.mutate("<pg-runtime> run -d --name <pg-container>",
                             "docker run -d --name <pg-container>")
        self.assertNotEqual([], option_1_problems(mutant))

    def test_a_wrapped_docker_runtime_fails(self):
        mutant = self.mutate("container-name bootcamp-postgres --runtime <pg-runtime>",
                             "container-name bootcamp-postgres --runtime\n   docker")
        self.assertNotEqual([], option_1_problems(mutant))

    def test_pgdata_dropped_fails(self):
        mutant = self.mutate("     -e PGDATA=/var/lib/postgresql/data/pgdata \\\n", "")
        self.assertNotEqual([], option_1_problems(mutant))

    def test_a_poll_without_the_user_fails(self):
        mutant = self.mutate("pg_isready -U senzing`", "pg_isready`")
        self.assertNotEqual([], option_1_problems(mutant))

    def test_the_unquoted_name_in_use_error_fails(self):
        mutant = self.mutate(" (Apple `container` says \"Error: container with id <name> already "
                             "exists\")", "")
        self.assertNotEqual([], naming_problems(mutant))


if __name__ == "__main__":
    unittest.main()
