"""Hook payloads captured from real assistants, run through the adapter.

Each file under ``tests/fixtures/host-payloads/`` holds payloads an assistant actually sent,
recorded with a probe plugin and stripped of paths and identifiers. They are the evidence the
adapter's translation rests on: documentation described some of these shapes differently.

Enforces INV-484: each payload shape a real assistant has been recorded sending is pinned
here, and the adapter must find the tool call in it. It does **not** establish what shape a
later version of an assistant sends; only a new capture can.
"""

import importlib.util
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from _built import built

REPO_ROOT = Path(__file__).resolve().parents[1]
FIXTURES = REPO_ROOT / "tests" / "fixtures" / "host-payloads"

_spec = importlib.util.spec_from_file_location("hook_adapter", REPO_ROOT / "hosts" / "_shared" / "hook_adapter.py")
adapter = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(adapter)

#: The canonical event each of the assistant's own event names stands for.
COPILOT_EVENTS = {
    "sessionStart": "session_start", "userPromptSubmitted": "prompt_submit", "preToolUse": "pre_tool_use",
    "postToolUse": "post_tool_use", "agentStop": "stop", "sessionEnd": "session_end",
}


def load(name):
    return [json.loads(line) for line in (FIXTURES / name).read_text(encoding="utf-8").splitlines()]


class CopilotCli(unittest.TestCase):
    """Copilot CLI 1.0.111, captured 2026-11-14 with a plugin loaded by ``--plugin-dir``."""

    @classmethod
    def setUpClass(cls):
        cls.records = load("copilot-cli-1.0.111.jsonl")
        profile = json.loads((REPO_ROOT / "hosts" / "copilot" / "host.json").read_text(encoding="utf-8"))
        cls.profile = profile
        cls.config = profile["options"]["adapter"]

    def canonical(self, host_event, hook=None, index=0):
        payloads = [r["payload"] for r in self.records if r["event"] == host_event]
        return adapter.canonical_payloads(
            COPILOT_EVENTS[host_event], hook or {"script": "x.py", "tools": ["write", "edit", "shell"]},
            payloads[index], self.config, {}, Path("/work/project"))

    def test_the_profile_names_every_event_the_capture_saw(self):
        """Every event the capture saw is mapped, unless the profile turns its canonical event off.

        #161, INV-054 (its 2026-12-09 note, applied 2026-12-10): Copilot shows a stop hook's block
        as a user turn, so the profile maps `stop` to null on purpose. This reads the profile; it
        cannot establish what a live Copilot shows. Only an explicit null excuses an event; a key that is missing is not.
        """
        events = self.profile["hooks"]["events"]
        named = set(events.values())
        for record in self.records:
            canonical = COPILOT_EVENTS[record["event"]]
            with self.subTest(event=record["event"]):
                if canonical in events and events[canonical] is None:
                    continue
                self.assertIn(record["event"], named)

    def test_only_the_stop_event_is_turned_off(self):
        """Negative control for the exception above: it excuses exactly `agentStop`, no other event."""
        events = self.profile["hooks"]["events"]
        excused = sorted({r["event"] for r in self.records if events.get(COPILOT_EVENTS[r["event"]], "") is None})
        self.assertEqual(["agentStop"], excused)

    def test_the_prompt_is_found(self):
        (payload,) = self.canonical("userPromptSubmitted")
        self.assertTrue(payload["prompt"].startswith("This is a short tooling check."))

    def test_a_file_creation_becomes_a_canonical_write_with_its_content(self):
        calls = [call for index in (0, 1) for call in self.canonical("preToolUse", index=index)]
        writes = [call for call in calls if call["tool_name"] == "Write"]
        self.assertEqual(len(writes), 1)
        self.assertEqual(writes[0]["tool_input"]["file_path"], "/work/project/probe.txt")
        self.assertEqual(writes[0]["tool_input"]["content"], "hello\n")

    def test_a_shell_command_becomes_the_canonical_shell_tool(self):
        calls = [call for index in (0, 1) for call in self.canonical("preToolUse", index=index)]
        shells = [call for call in calls if call["tool_name"] == "Bash"]
        self.assertEqual([call["tool_input"]["command"] for call in shells], ["false"])

    def test_a_failed_command_is_reported_as_an_error(self):
        """Copilot fires no failure event: ``false`` arrives as a "success" whose text says exit code 1."""
        results = {}
        for index in (0, 1):
            for call in self.canonical("postToolUse", {"script": "x.py", "tools": ["shell"]}, index):
                results[call["tool_input"]["command"]] = call["tool_response"]["is_error"]
        self.assertEqual(results, {"false": True})

    def test_the_stop_payload_carries_the_loop_guard_and_a_transcript(self):
        (payload,) = self.canonical("agentStop")
        self.assertIs(payload["stop_hook_active"], False)
        self.assertTrue(payload["transcript_path"].endswith("events.jsonl"))
        self.assertNotIn("last_assistant_message", payload)

    def test_the_transcript_is_one_the_adapter_can_convert(self):
        self.assertEqual(self.config["transcript_dialect"], "event-data")


#: The canonical event each of the Antigravity App's own event names stands for.
ANTIGRAVITY_EVENTS = {
    "SessionStart": "session_start", "PreInvocation": "prompt_submit", "PreToolUse": "pre_tool_use",
    "PostToolUse": "post_tool_use", "Stop": "stop",
}


class AntigravityApp(unittest.TestCase):
    """Antigravity App 2.41.1 on Linux, captured 2026-12-15 with a probe hook group (#188).

    (INV-484) The App sends one tool call as a single ``toolCall`` object, not the ``toolCalls`` list the
    adapter knew, so before #189 every App tool call reached no gate. The fixture holds the five
    payloads the probe saw for one ``read_file`` turn, with identifiers and paths replaced. The
    probe recorded no ``write_file`` call, so the write cases below put ``write_file`` arguments in
    the captured ``toolCall`` envelope; a real App run is what confirms a real write.
    """

    @classmethod
    def setUpClass(cls):
        cls.records = load("antigravity-app-2.41.1.jsonl")
        profile = json.loads((REPO_ROOT / "hosts" / "antigravity" / "host.json").read_text(encoding="utf-8"))
        cls.profile = profile
        cls.config = profile["options"]["adapter"]
        cls.package = built("antigravity")

    def payload(self, host_event):
        (payload,) = [r["payload"] for r in self.records if r["event"] == host_event]
        return payload

    def write_call(self, target):
        payload = dict(self.payload("PreToolUse"), cwd=str(self.project), workspacePaths=[str(self.project)])
        payload["toolCall"] = {"args": {"TargetFile": str(target), "CodeContent": "x = 1\n"},
                               "id": "call_1", "name": "write_file"}
        return payload

    def run_adapter(self, event, payload):
        """The built hook as the App runs it: from the package folder, the payload on stdin."""
        return subprocess.run(
            [sys.executable, "./scripts/hook_adapter.py", event], input=json.dumps(payload), text=True,
            capture_output=True, cwd=self.package, check=False)

    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.project = Path(temp.name) / "project"
        (self.project / "config").mkdir(parents=True)
        (self.project / "config" / "bootcamp_progress.json").write_text("{}", encoding="utf-8")

    def test_the_profile_names_every_event_the_capture_saw(self):
        named = set(self.profile["hooks"]["events"].values())
        for record in self.records:
            with self.subTest(event=record["event"]):
                self.assertIn(record["event"], named)

    def test_the_single_tool_call_object_is_read(self):
        self.assertEqual(adapter.raw_tool_calls(self.payload("PreToolUse")),
                         [("read_file", {"Path": "/home/user/plugins/senzing-bootcamp/plugin.json"})])

    def test_a_read_is_not_gated(self):
        hook = {"script": "x.py", "tools": ["write", "edit", "shell"]}
        self.assertEqual(adapter.canonical_payloads(
            "pre_tool_use", hook, self.payload("PreToolUse"), self.config, {}, Path("/work/project")), [])

    def test_a_write_outside_the_project_is_denied(self):
        done = self.run_adapter("pre_tool_use", self.write_call("/etc/probe.txt"))
        self.assertEqual(done.returncode, 0, done.stderr)
        result = json.loads(done.stdout)
        self.assertEqual(result["decision"], "deny")
        self.assertIn("outside the Bootcamp project", result["reason"])

    def test_a_write_inside_the_project_is_allowed(self):
        done = self.run_adapter("pre_tool_use", self.write_call(self.project / "src" / "load.py"))
        self.assertEqual((done.returncode, json.loads(done.stdout)), (0, {}))

    def test_every_captured_payload_is_allowed(self):
        for record in self.records:
            payload = dict(record["payload"], cwd=str(self.project), workspacePaths=[str(self.project)])
            with self.subTest(event=record["event"]):
                done = self.run_adapter(ANTIGRAVITY_EVENTS[record["event"]], payload)
                self.assertEqual((done.returncode, json.loads(done.stdout)), (0, {}), done.stderr)


if __name__ == "__main__":
    unittest.main()
