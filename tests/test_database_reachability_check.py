"""The recorded PostgreSQL container is checked from the host before engine work (#164).

Enforces **INV-481**, registered by the maintainer 2026-12-10. ⚠️ It mocks every runtime call and
**cannot** establish that a live guide runs the check at each site, restarts without asking or
waits for the yes, nor what a real Colima VM does.

Before #164 SDK setup checked its PostgreSQL container only from inside the container
(`pg_isready` through `<pg-runtime> exec`) and only when it created it. Two failures followed on
Docker under Colima: the host port was not forwarded, which `pg_isready` inside the container
cannot see, and the container that INV-101's session-end stop had stopped made the next engine
call fail with `SENZ1001`, because the resume message only suggested a restart.

What these tests pin:

1. **`docker_lifecycle.py db-check`** prints one verdict line and exits 0. It reports
   `no-container`, `runtime-down`, `missing`, `stopped`, `bad-record`, `state-unknown`,
   `running-port-closed` (with `hint=colima` only when `docker context show` prints `colima`)
   and `running-reachable`. Every command it runs is a read-only query: it never starts, stops,
   removes or runs a container (INV-349). The host-port probe is a `socket` connect only
   (INV-052), so it holds on Linux, macOS and Windows.
2. **One statement, linked from every site, restated nowhere (INV-300).** The verdict table is
   anchored `database-reachability-check` in `module-02-sdk-setup/SKILL.md`. Module start
   (`ground-rules.md` and `module_start_apparatus.py`), resume (`bootcamp-onboarding/SKILL.md`
   and `resume_summary()`), and the `SENZ1001` clause of each engine module's Error Handling
   link it. No other shipped file names a verdict or the Colima forward command.
3. **`resume_summary()` no longer says "Offer to restart"**.

Every test stubs the CLI lookup, the subprocess call and the TCP connect, except one that opens
a real listening socket on loopback. A real container runtime is never called.

**Cannot establish** that a live guide runs the check at each site, restarts without asking, or
asks before running the Colima forward: `dry-run` phase 3 observes that. That the forward command
fixes an unforwarded port is an observation (Colima on macOS, 2026-12-09), not tested here. This
reads `source/`, which every assistant's package is built from, and names no assistant.

Source issue: #164.

Run:  python3 -m unittest discover -s tests
"""
import contextlib
import io
import os
import re
import socket
import sys
import unittest
from pathlib import Path

from test_container_lifecycle_runtimes import Project, SCRIPTS, load_module

REPO_ROOT = Path(__file__).resolve().parent.parent
SKILLS = REPO_ROOT / "source" / "skills"
MODULE_2 = SKILLS / "module-02-sdk-setup" / "SKILL.md"
GROUND_RULES = SKILLS / "bootcamp-onboarding" / "ground-rules.md"
ONBOARDING = SKILLS / "bootcamp-onboarding" / "SKILL.md"

ANCHOR = '<a id="database-reachability-check"></a>'
REGION_END = "2. Record the container for lifecycle tracking (INV-101)"
LINK = "database-reachability-check)"
HEADING = "**The database reachability check.**"
FORWARD = "ssh -F ~/.colima/_lima/colima/ssh.config"

#: The modules whose Error Handling meets an engine call on PostgreSQL.
ENGINE_MODULES = ("module-02-sdk-setup", "module-03-system-verification",
                  "module-03b-truthset-visualization", "module-05-data-quality-mapping",
                  "module-06-data-processing", "module-07-query-visualize-discover")

PG = "bootcamp-postgres-proj-abc123"

#: Container subcommands that only read. Anything else is a state change (INV-349).
READ_ONLY = {"ps", "context", "system"}


def flat(text):
    return re.sub(r"\s+", " ", text)


class Runtime:
    """Stub the CLI lookup, the subprocess call and the TCP connect; record every command.

    ``states`` maps a container name to its ``ps`` state; ``failing`` names subcommands that
    exit non-zero; ``context`` is what ``docker context show`` prints; ``open_ports`` the
    loopback ports that accept a connection.
    """

    def __init__(self, module, present=(), states=None, failing=(), context="default",
                 open_ports=()):
        self.module = module
        self.present = set(present)
        self.states = states or {}
        self.failing = set(failing)
        self.context = context
        self.open_ports = set(open_ports)
        self.commands = []
        self.connects = []

    def __enter__(self):
        self.saved = (self.module.shutil.which, self.module.subprocess.run,
                      self.module.socket.create_connection)
        self.module.shutil.which = lambda name: (
            "/usr/bin/" + name if name in self.present else None)
        self.module.subprocess.run = self._run
        self.module.socket.create_connection = self._connect
        return self

    def __exit__(self, *exc):
        (self.module.shutil.which, self.module.subprocess.run,
         self.module.socket.create_connection) = self.saved
        return False

    def _run(self, args, **kwargs):
        self.commands.append(list(args))

        class Result:
            returncode = 0
            stdout = ""

        result = Result()
        verb = args[1] if len(args) > 1 else ""
        if verb in self.failing:
            result.returncode = 1
            return result
        if verb == "ps":
            name = [a for a in args if a.startswith("name=^")]
            target = name[0][len("name=^"):-1] if name else ""
            state = self.states.get(target)
            result.stdout = "%s\t%s\n" % (target, state) if state else ""
        elif verb == "context":
            result.stdout = self.context + "\n"
        return result

    def _connect(self, address, timeout=None):
        self.connects.append(address)
        if address[1] in self.open_ports:
            return socket.socket()
        raise ConnectionRefusedError("refused")

    def verbs(self):
        return {cmd[1] for cmd in self.commands if len(cmd) > 1}


def entry(runtime="docker", host_port=5433, name=PG):
    record = {"name": name, "runtime": runtime}
    if host_port is not None:
        record["host_port"] = host_port
    return record


class Verdicts(unittest.TestCase):
    """Each verdict, with the runtime calls mocked, and only read-only commands issued."""

    def setUp(self):
        self.mod = load_module()

    def check(self, containers, **runtime):
        with Project(containers), Runtime(self.mod, **runtime) as fake:
            verdict, _, port, hints = self.mod.db_check()
        self.assertLessEqual(fake.verbs(), READ_ONLY, "db-check changed a container's state")
        return verdict, port, hints, fake

    def test_no_recorded_postgres_container(self):
        verdict, _, _, fake = self.check([{"name": "senzing-bootcamp-p-abc123"}],
                                         present=["docker"])
        self.assertEqual(verdict, "no-container")
        self.assertEqual(fake.commands, [])

    def test_runtime_cli_missing(self):
        verdict, _, _, fake = self.check([entry()], present=())
        self.assertEqual(verdict, "runtime-down")
        self.assertEqual(fake.commands, [])

    def test_runtime_not_answering(self):
        verdict, _, _, _ = self.check([entry()], present=["docker"], failing={"ps"})
        self.assertEqual(verdict, "runtime-down")

    def test_container_missing(self):
        verdict, _, _, _ = self.check([entry()], present=["docker"])
        self.assertEqual(verdict, "missing")

    def test_container_stopped(self):
        verdict, _, _, fake = self.check([entry()], present=["docker"],
                                         states={PG: "exited"}, open_ports={5433})
        self.assertEqual(verdict, "stopped")
        self.assertEqual(fake.connects, [], "a stopped container needs no port probe")

    def test_port_open(self):
        verdict, port, hints, fake = self.check([entry()], present=["docker"],
                                                states={PG: "running"}, open_ports={5433})
        self.assertEqual((verdict, port, hints), ("running-reachable", 5433, []))
        self.assertEqual(fake.connects, [("127.0.0.1", 5433)])

    def test_port_closed_on_colima_default(self):
        verdict, _, hints, _ = self.check([entry()], present=["docker"],
                                          states={PG: "running"}, context="colima")
        self.assertEqual((verdict, hints), ("running-port-closed", ["colima"]))

    def test_port_closed_elsewhere_gives_no_hint(self):
        for context in ("colima-work", "desktop-linux", "default"):
            with self.subTest(context=context):
                verdict, _, hints, _ = self.check([entry()], present=["docker"],
                                                  states={PG: "running"}, context=context)
                self.assertEqual((verdict, hints), ("running-port-closed", []))

    def test_podman_port_closed_asks_no_docker_context(self):
        verdict, _, hints, fake = self.check([entry("podman")], present=["podman", "docker"],
                                             states={PG: "running"}, context="colima")
        self.assertEqual((verdict, hints), ("running-port-closed", []))
        self.assertEqual(fake.verbs(), {"ps"})

    def test_no_host_port_means_5432(self):
        verdict, port, _, fake = self.check([entry(host_port=None)], present=["docker"],
                                            states={PG: "running"}, open_ports={5432})
        self.assertEqual((verdict, port), ("running-reachable", 5432))
        self.assertEqual(fake.connects, [("127.0.0.1", 5432)])

    def test_no_runtime_means_docker(self):
        with Project([{"name": PG, "host_port": 5433}]), \
                Runtime(self.mod, present=["docker"], states={PG: "exited"}) as fake:
            verdict = self.mod.db_check()[0]
        self.assertEqual(verdict, "stopped")
        self.assertEqual({os.path.basename(c[0]) for c in fake.commands}, {"docker"})

    def test_bad_host_port(self):
        verdict, _, _, _ = self.check([entry(host_port="abc")], present=["docker"],
                                      states={PG: "running"})
        self.assertEqual(verdict, "bad-record")

    def test_apple_container(self):
        cases = ((set(), {5433}, "running-reachable"),
                 (set(), set(), "state-unknown"),
                 ({"system"}, {5433}, "runtime-down"))
        for failing, ports, expected in cases:
            with self.subTest(expected=expected):
                verdict, _, _, fake = self.check([entry("container")], present=["container"],
                                                 failing=failing, open_ports=ports)
                self.assertEqual(verdict, expected)
                self.assertNotIn("ps", fake.verbs())

    def test_last_recorded_postgres_entry_wins(self):
        older = entry(name="bootcamp-postgres", host_port=5432)
        verdict, port, _, _ = self.check([older, entry()], present=["docker"],
                                         states={PG: "running"}, open_ports={5433})
        self.assertEqual((verdict, port), ("running-reachable", 5433))

    def test_every_verdict_is_listed(self):
        self.assertEqual(set(self.mod.DB_VERDICTS),
                         {"no-container", "runtime-down", "missing", "stopped", "bad-record",
                          "state-unknown", "running-port-closed", "running-reachable"})

    def test_control_a_start_would_be_reported(self):
        """The read-only guard must fire on a real state change, or its silence proves nothing."""
        for verb in ("start", "stop", "run", "rm", "restart"):
            with self.subTest(verb=verb):
                self.assertFalse({verb} <= READ_ONLY)


class CommandLine(unittest.TestCase):
    def setUp(self):
        self.mod = load_module()

    def run_cli(self, containers, **runtime):
        out, err = io.StringIO(), io.StringIO()
        with Project(containers), Runtime(self.mod, **runtime), \
                contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = self.mod.main(["db-check"])
        return code, out.getvalue(), err.getvalue()

    def test_one_line_and_exit_zero(self):
        code, out, err = self.run_cli([entry()], present=["docker"], states={PG: "running"},
                                      context="colima")
        self.assertEqual(code, 0)
        self.assertEqual(err, "")
        self.assertEqual(out.splitlines(), [
            "running-port-closed container=%s runtime=docker host_port=5433 hint=colima" % PG])

    def test_no_container_prints_the_verdict_alone(self):
        code, out, _ = self.run_cli([], present=["docker"])
        self.assertEqual((code, out), (0, "no-container\n"))


class HostPortProbe(unittest.TestCase):
    """The probe is a standard-library TCP connect, so it holds on every platform (INV-052)."""

    def setUp(self):
        self.mod = load_module()

    def test_a_listening_loopback_port_is_open_and_a_closed_one_is_not(self):
        server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        server.bind(("127.0.0.1", 0))
        server.listen(1)
        port = server.getsockname()[1]
        try:
            self.assertTrue(self.mod._port_open(port, timeout=2))
        finally:
            server.close()
        self.assertFalse(self.mod._port_open(port, timeout=2))

    def test_the_probe_runs_no_process(self):
        source = (Path(SCRIPTS) / "docker_lifecycle.py").read_text(encoding="utf-8")
        body = source[source.index("def _port_open("):source.index("def _runtime_answers(")]
        self.assertIn("socket.create_connection", body)
        self.assertNotIn("_run(", body)
        self.assertNotIn("subprocess", body)


class HookMessages(unittest.TestCase):
    """Resume and module start point at the check; neither carries its verdicts."""

    def setUp(self):
        self.mod = load_module()
        sys.path.insert(0, SCRIPTS)
        self.addCleanup(sys.path.remove, SCRIPTS)
        import module_start_apparatus
        self.apparatus = module_start_apparatus

    def resume(self, containers):
        with Project(containers), Runtime(self.mod, present=["docker"]):
            return self.mod.resume_summary()

    def test_resume_no_longer_offers_to_restart(self):
        for containers in ([entry()], [{"name": "senzing-bootcamp-p-abc123"}]):
            with self.subTest(containers=containers):
                self.assertNotIn("Offer to restart", self.resume(containers))

    def test_resume_points_at_the_check_only_when_postgres_is_recorded(self):
        self.assertIn(self.mod.DB_CHECK_POINTER, self.resume([entry()]))
        self.assertNotIn("reachability", self.resume([{"name": "senzing-bootcamp-p-abc123"}]))

    def test_module_start_reminder_points_at_the_check(self):
        with Project([entry()]):
            text = self.apparatus.reminder("data_processing")
            resumed = self.apparatus.reminder("data_processing", on_resume=True)
        for reminder in (text, resumed):
            self.assertIn("database reachability check", reminder)
            reminder.encode("ascii")
        with Project([{"name": "senzing-bootcamp-p-abc123"}]):
            self.assertNotIn("reachability", self.apparatus.reminder("data_processing"))

    def test_the_pointer_names_a_heading_that_exists(self):
        self.assertIn('"The database reachability check"', self.mod.DB_CHECK_POINTER)
        self.assertIn(HEADING, MODULE_2.read_text(encoding="utf-8"))

    def test_hook_text_restates_no_verdict(self):
        # The one-word verdicts (`stopped`, `missing`) are plain English and may appear.
        for verdict in [v for v in self.mod.DB_VERDICTS if "-" in v]:
            with self.subTest(verdict=verdict):
                self.assertNotIn(verdict, self.mod.DB_CHECK_POINTER)


def statement(text):
    begin = text.index(ANCHOR)
    return text[begin:text.index(REGION_END, begin)]


def link_problems(files):
    """Each site that must link the check and does not."""
    problems = []
    ground = files[GROUND_RULES]
    section = ground[ground.index("## Module start banners and transitions"):]
    section = section[:section.index("\n## ", 1)]
    if LINK not in section:
        problems.append("ground-rules.md: module start")
    onboarding = files[ONBOARDING]
    resume = onboarding[onboarding.index("**Present with a `current_module`**"):]
    resume = resume[:resume.index("**The resume offer's form.**")]
    if LINK not in resume:
        problems.append("bootcamp-onboarding/SKILL.md: resume")
    for module in ENGINE_MODULES:
        text = files[SKILLS / module / "SKILL.md"]
        start = text.index("1. **SENZ error code**")
        step_1 = flat(text[start:text.index("\n2. ", start)])
        if not ("`SENZ1001`" in step_1 and LINK in step_1):
            problems.append("%s: SENZ1001" % module)
    module_2 = files[MODULE_2]
    if module_2.count(ANCHOR) != 1:
        problems.append("module-02-sdk-setup/SKILL.md: the anchor is not there exactly once")
    record = module_2[module_2.index(REGION_END):]
    if "(#database-reachability-check)" not in flat(record[:record.index("\n3. ")]):
        problems.append("module-02-sdk-setup/SKILL.md: recording the container")
    return problems


def restatement_problems(files, verdicts):
    """Each shipped file outside the statement that names a verdict or the forward command."""
    problems = []
    for path, text in files.items():
        if path == MODULE_2:
            text = text.replace(statement(text), "")
        for token in ["`%s`" % v for v in verdicts] + [FORWARD]:
            if token in text:
                problems.append("%s: %s" % (path.relative_to(REPO_ROOT), token))
    return problems


def shipped_markdown():
    return {path: path.read_text(encoding="utf-8") for path in sorted(SKILLS.rglob("*.md"))}


class OneStatementLinkedEverywhere(unittest.TestCase):
    """INV-300: the check is stated once and linked from each site; no site restates it."""

    @classmethod
    def setUpClass(cls):
        cls.files = shipped_markdown()
        cls.verdicts = load_module().DB_VERDICTS

    def test_the_statement_names_every_verdict_and_the_rules(self):
        body = flat(statement(self.files[MODULE_2]))
        for verdict in self.verdicts:
            with self.subTest(verdict=verdict):
                self.assertIn("| `%s` |" % verdict, body)
        for clause in ('docker_lifecycle.py" db-check',
                       "Restart it without asking",
                       "<pg-runtime> start <pg-container>",
                       "item 3's ready check",
                       "never say the database is down",
                       "only after the Bootcamper says yes",
                       FORWARD,
                       "run no fix of your own",
                       "(#container-runtime-probe) (INV-463)",
                       "INV-349",
                       "Verify database is running and accessible"):
            with self.subTest(clause=clause):
                self.assertIn(clause, body)

    def test_the_statement_adds_no_restart_policy(self):
        self.assertNotIn("--restart", statement(self.files[MODULE_2]))

    def test_every_site_links_it(self):
        self.assertEqual(link_problems(self.files), [])

    def test_no_other_file_restates_it(self):
        self.assertEqual(restatement_problems(self.files, self.verdicts), [])

    def test_control_a_missing_link_is_reported(self):
        for path in (GROUND_RULES, ONBOARDING, SKILLS / ENGINE_MODULES[3] / "SKILL.md"):
            with self.subTest(path=path.name):
                mutant = dict(self.files)
                mutant[path] = mutant[path].replace(LINK, "elsewhere)")
                self.assertTrue(link_problems(mutant))

    def test_control_a_restated_verdict_is_reported(self):
        mutant = dict(self.files)
        mutant[GROUND_RULES] += "\nOn `running-port-closed`, run %s ...\n" % FORWARD
        self.assertEqual(len(restatement_problems(mutant, self.verdicts)), 2)


if __name__ == "__main__":
    unittest.main()
