"""The Kiro install page says which Kiro settings cut down approval prompts (#108).

Enforces **INV-465**, registered by the maintainer 2026-12-04. ⚠️ It finds the words, the link and
the record; it **cannot** establish that Kiro still has these settings or that they reduce the
prompts.

During onboarding and Bootcamp preparation, Kiro asked for approval on shell commands, file
writes and Senzing MCP calls again and again, and calls canceled at the prompt interrupted the
hook install and Senzing lookups. Nothing the bootcamper read said how to reduce the prompts,
and in the conversation the bootcamp deliberately names no interface control (INV-247). The
Kiro tips fragment (`hosts/kiro/fragments/site-tips.html`) now carries an "Approval prompts"
tip, read before the bootcamp starts.

What must hold:

- ⛔ **The Kiro tips fragment holds exactly one tip with the id `approval-prompts`, headed "Approval prompts".**
  It names the per-chat permission modes, Agent Autonomy (`kiroAgent.agentAutonomy`),
  **Always allow**, `autoApprove: ["*"]` for the `senzing` server in `mcp.json` with the
  `KIRO_HOME` and Windows forms of the path, the untrusted-workspace prompts, and that the
  bootcamp still asks before its feedback flow calls `submit_feedback`. It says the settings
  are optional, set before you start, and never asked for by the bootcamp.
- ⛔ **The tip links Kiro's permissions page, says its settings come from Kiro's documentation, and says this page has not verified them.**
  The principle INV-444 states for the update-uninstall tip: a page gives steps that were
  followed, or says it has none.
- ⛔ **`options.approval_tip_sources` in `hosts/kiro/host.json` records the documentation check for `linux`, `macos` and `windows`.**
  Each entry has a status, its sources and a date. `documented` names the kiro.dev pages
  checked and claims no run; `observed` would point at a run in `hosts/kiro/checks.json`. The
  `windows` entry says Kiro documents no Windows settings path. The record never reaches the
  built package.
- ⛔ **No other assistant's tips fragment carries an `approval-prompts` tip.**
  The settings are Kiro's; each package documents its own host. ⚠️ **INV-465 amended 2026-12-07 (issues #154 and #155):**
  the Copilot fragment carries its own tip of that id, about the Copilot CLI's options and the
  GitHub Copilot app's settings, held by INV-477, so this check skips Copilot (see
  `tests/test_copilot_approval_prompts_tip.py`). The note was applied by the maintainer.

⚠️ **What these checks cannot establish.** That Kiro still has these settings, under these
names, or that they reduce the prompts: the record says what Kiro's documentation said on its
date, and only a run on Kiro, recorded in `hosts/kiro/checks.json`, would show the settings
working. The checks find the words; they do not judge the advice.

The assistants come from the build's own list (INV-246), and every check has a negative control
that runs on every pass (INV-265). Text is matched with whitespace collapsed (INV-346).
Standard library only (INV-108); paths use `pathlib` and files are read as UTF-8 (INV-001).

Run:  python3 -m unittest discover -s tests
"""
import json
import re
import unittest

from _built import REPO_ROOT, built
from test_install_pages_cover_what_the_package_names import built_pages, read, tips
from tools.bootcamp_build.model import host_ids

HOSTS = REPO_ROOT / "hosts"
KIRO = "kiro"
TIP_ID = "approval-prompts"
TIP_HEADING = "Approval prompts"
PERMISSIONS_PAGE = "https://kiro.dev/docs/permissions/"
MCP_CONFIGURATION_PAGE = "https://kiro.dev/docs/mcp/configuration/"
RECORD = "approval_tip_sources"
PLATFORMS = ("linux", "macos", "windows")
STATUSES = ("observed", "documented", "unchecked")
NO_RUN = "no recorded run in hosts/kiro/checks.json observed these settings"

#: What the tip's text must say, each as a fragment of its visible text.
REQUIRED = (
    "Supervised",
    "Accept file changes",
    "Approve for me",
    "Settings → Agent → Agent Autonomy",
    "kiroAgent.agentAutonomy",
    "Always allow",
    "lasting allow rule",
    '"autoApprove": ["*"]',
    "senzing",
    "~/.kiro/settings/mcp.json",
    "KIRO_HOME",
    "%USERPROFILE%",
    "Kiro documents no Windows path for its settings",
    "submit_feedback",
    "the bootcamp still asks for your yes before its feedback flow sends anything to Senzing",
    "In a workspace you have not trusted, Kiro asks before every shell command and MCP tool call",
    "They are optional",
    "before you start",
    "the bootcamp does not ask you to change them",
    "They come from Kiro’s documentation",
    "this page has not verified them",
)


def fragment(host):
    return read(HOSTS / host / "fragments" / "site-tips.html")


def tip_markup(markup):
    """The inner markup of the `approval-prompts` tip, or None. The tip holds no nested `<div>`."""
    found = re.search(r'<div class="tip" id="%s">(.*?)</div>' % TIP_ID, markup, re.S)
    return found.group(1) if found else None


def tip_problems(markup):
    """What is wrong with a tips fragment's approval-prompts tip. Empty when nothing is."""
    found = [(heading, body) for tip_id, heading, body in tips(markup) if tip_id == TIP_ID]
    if not found:
        return ['no tip with the id "%s"' % TIP_ID]
    if len(found) > 1:
        return ['%d tips with the id "%s"' % (len(found), TIP_ID)]
    heading, body = found[0]
    problems = []
    if heading != TIP_HEADING:
        problems.append('headed "%s", not "%s"' % (heading, TIP_HEADING))
    problems.extend("does not say %r" % wanted for wanted in REQUIRED if wanted not in body)
    if 'href="%s"' % PERMISSIONS_PAGE not in (tip_markup(markup) or ""):
        problems.append("does not link %s" % PERMISSIONS_PAGE)
    return problems


def record(host_json_text):
    return json.loads(host_json_text)["options"].get(RECORD, {})


def record_problems(entries, runs):
    """What is wrong with ``approval_tip_sources``; ``runs`` is ``hosts/kiro/checks.json``."""
    problems = []
    if sorted(entries) != sorted(PLATFORMS):
        problems.append("platforms %s, not %s" % (sorted(entries), sorted(PLATFORMS)))
    for platform in sorted(entries):
        entry = entries[platform]
        if sorted(entry) != ["date", "source", "status"]:
            problems.append("%s: keys %s" % (platform, sorted(entry)))
            continue
        if entry["status"] not in STATUSES:
            problems.append("%s: unknown status %r" % (platform, entry["status"]))
        if entry["status"] == "unchecked":
            continue
        if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", entry["date"]):
            problems.append("%s: date %r" % (platform, entry["date"]))
        if entry["status"] == "documented":
            for page in (PERMISSIONS_PAGE, MCP_CONFIGURATION_PAGE):
                if page not in entry["source"]:
                    problems.append("%s: does not name %s" % (platform, page))
            if NO_RUN not in entry["source"]:
                problems.append("%s: does not say no recorded run observed the settings" % platform)
        if entry["status"] == "observed" and not any(
                run["date"] == entry["date"] and run["client"] in entry["source"] for run in runs):
            problems.append("%s: no recorded run has this date and client" % platform)
    windows = entries.get("windows", {}).get("source", "")
    if "Windows path" not in windows:
        problems.append("windows: does not say Kiro documents no Windows settings path")
    return problems


class TheKiroPageHasTheTip(unittest.TestCase):
    def test_the_kiro_tips_fragment_has_the_tip(self):
        self.assertEqual([], tip_problems(fragment(KIRO)))

    def test_the_built_kiro_page_carries_the_id_once(self):
        self.assertEqual(1, built_pages()[KIRO].count('id="%s"' % TIP_ID))

    def test_the_model_tip_still_says_nothing_is_asked(self):
        self.assertIn("The bootcamp never asks you to switch models or change settings along the way.",
                      fragment(KIRO))

    def test_a_missing_misheaded_unlinked_or_thinner_tip_is_reported(self):
        """Negative controls on the real fragment (INV-265)."""
        real = fragment(KIRO)
        self.assertEqual(['no tip with the id "%s"' % TIP_ID],
                         tip_problems(real.replace('id="%s"' % TIP_ID, 'id="approvals"')))
        self.assertEqual(['2 tips with the id "%s"' % TIP_ID],
                         tip_problems(real + '<div class="tip" id="%s"><h3>x</h3></div>' % TIP_ID))
        self.assertEqual(['headed "Approvals", not "%s"' % TIP_HEADING],
                         tip_problems(real.replace("<h3>%s</h3>" % TIP_HEADING, "<h3>Approvals</h3>")))
        self.assertEqual(["does not link %s" % PERMISSIONS_PAGE],
                         tip_problems(real.replace('href="%s"' % PERMISSIONS_PAGE, 'href="https://kiro.dev/"')))
        self.assertEqual(["does not say %r" % "this page has not verified them"],
                         tip_problems(real.replace("this page has not verified them", "this page verified them")))
        for wanted in REQUIRED:
            with self.subTest(wanted=wanted[:40]):
                self.assertIn(wanted, real, "written inside one tag, so taking it out is one edit")
                self.assertIn("does not say %r" % wanted, tip_problems(real.replace(wanted, "")))

    def test_text_split_by_a_tag_or_rewrapped_is_still_found(self):
        real = fragment(KIRO)
        rewrapped = real.replace("before you start", "before\n                 you  start")
        self.assertEqual([], tip_problems(rewrapped))


class NoOtherAssistantHasTheTip(unittest.TestCase):
    def test_no_other_tips_fragment_carries_it(self):
        others = [host for host in host_ids() if host not in (KIRO, "copilot")]
        self.assertGreaterEqual(len(others), 3)
        for host in others:
            with self.subTest(host=host):
                self.assertNotIn(TIP_ID, [tip_id for tip_id, _, _ in tips(fragment(host))])
                self.assertNotIn('id="%s"' % TIP_ID, built_pages()[host])

    def test_a_copied_tip_is_found(self):
        """Negative control: the Kiro tip pasted into another assistant's fragment."""
        copied = fragment("claude") + "\n" + re.search(
            r'\s*<div class="tip" id="%s">.*?</div>\n' % TIP_ID, fragment(KIRO), re.S).group(0)
        self.assertIn(TIP_ID, [tip_id for tip_id, _, _ in tips(copied)])


class TheDocumentationCheckIsRecorded(unittest.TestCase):
    def setUp(self):
        self.host_json = read(HOSTS / KIRO / "host.json")
        self.runs = json.loads(read(HOSTS / KIRO / "checks.json"))

    def test_every_platform_has_a_checked_entry(self):
        self.assertEqual([], record_problems(record(self.host_json), self.runs))

    def test_the_record_as_it_stands(self):
        entries = record(self.host_json)
        for platform in PLATFORMS:
            with self.subTest(platform=platform):
                self.assertEqual("documented", entries[platform]["status"])
                self.assertEqual("2026-12-02", entries[platform]["date"])

    def test_a_missing_or_thin_entry_is_reported(self):
        """Negative controls (INV-265)."""
        entries = record(self.host_json)
        without_macos = {k: v for k, v in entries.items() if k != "macos"}
        self.assertTrue(record_problems(without_macos, self.runs))
        self.assertTrue(record_problems({}, self.runs))
        unlinked = dict(entries, linux=dict(entries["linux"], source="Read the docs."))
        self.assertIn("linux: does not name %s" % PERMISSIONS_PAGE, record_problems(unlinked, self.runs))
        observed = dict(entries, linux=dict(entries["linux"], status="observed"))
        self.assertIn("linux: no recorded run has this date and client", record_problems(observed, self.runs))
        windows = dict(entries, windows=dict(entries["windows"],
                                             source=entries["linux"]["source"].replace("Linux", "Windows")))
        self.assertIn("windows: does not say Kiro documents no Windows settings path",
                      record_problems(windows, self.runs))

    def test_the_record_stays_out_of_the_package(self):
        files = [path for path in sorted(built(KIRO).rglob("*")) if path.is_file()]
        self.assertTrue(files)
        for path in files:
            with self.subTest(file=path.relative_to(built(KIRO)).as_posix()):
                self.assertNotIn(RECORD.encode(), path.read_bytes())


if __name__ == "__main__":
    unittest.main()
