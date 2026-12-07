"""The Copilot install page says which options cut down approval prompts (#154, #155).

Enforces **INV-477**, registered by the maintainer 2026-12-07. ⚠️ The checks find the words, the
pointer and the record; they **cannot** establish that the Copilot CLI or the GitHub Copilot app
still has these settings or that they reduce the prompts. Only a run recorded in
`hosts/copilot/checks.json` would show that.

Testing the Copilot plugin from `dist/`, the CLI asked for approval on every read of the bootcamp's
rules files, which live in the plugin directory outside the project, and a non-interactive run
(`copilot -p`) denied them, so the bootcamp could not start. The Copilot tips fragment
(`hosts/copilot/fragments/site-tips.html`) now carries an "Approval prompts" tip, read before the
bootcamp starts. It follows the Kiro tip (`tests/test_kiro_approval_prompts_tip.py`, INV-465).

What must hold:

- ⛔ **(INV-477) The Copilot tips fragment holds exactly one tip with the id `approval-prompts`, headed "Approval prompts".**
  It says it covers the Copilot CLI and, in its last paragraph, the GitHub Copilot app (#155), names `--add-dir`, "Yes, and don't ask again" with
  `~/.copilot/permissions-config.json`, `--allow-all` / `--yolo` with what they equal, and that a
  `copilot -p` run denies what no rule allows. It says the options are optional, set before you
  start, and never asked for by the bootcamp.
- ⛔ **(INV-477) The tip points to `copilot help permissions`, says its options come from the CLI's own help, and says this page has not verified them in an interactive run.**
  The principle INV-444 states for the update-uninstall tip: a page gives steps that were
  followed, or says it has none.
- ⛔ **(INV-477) `options.approval_tip_sources` in `hosts/copilot/host.json` records the documentation check for `linux`, `macos` and `windows`.**
  Each entry has a status, its source and a date. `documented` names `copilot help permissions` and
  the CLI version and claims no run; `observed` would point at a run in `hosts/copilot/checks.json`.
  The `windows` entry says the help states no Windows path. The record never reaches the built package.
- ⛔ **(INV-477) The tip's app paragraph matches the app entry of the record (#155).**
  `documented`: it names the app's three tool permissions (Ask every time, Assisted, Approve all)
  and where they are set, says they come from GitHub's documentation of the app and that this page
  has not verified them in the app, and says that documentation does not say whether reading the
  plugin's files asks for approval. `none-documented`: it carries the one sentence `APP_NONE`.
- ⛔ **(INV-477) `options.approval_tip_sources` also holds an `app` entry next to the CLI entries (#155).**
  It has `status` (`documented` or `none-documented`, never `observed`: no run of the app is
  recorded), `platforms` (the platforms the pages state, or that they state none), `source` (the
  `docs.github.com` pages searched, and that no recorded run observed the settings) and `date`.
- No assistant other than Copilot and Kiro carries an `approval-prompts` tip (INV-465 keeps it from
  every other page; its Kiro-only wording awaits the maintainer's verdict as a `PROPOSED AMENDMENT` in
  `specs/IMPLEMENTED.md`, `github-copilot-page-says-how-to-reduce-approval-prompts`).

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
COPILOT = "copilot"
OWN_TIP_HOSTS = (COPILOT, "kiro")
TIP_ID = "approval-prompts"
TIP_HEADING = "Approval prompts"
HELP_COMMAND = "copilot help permissions"
RECORD = "approval_tip_sources"
PLATFORMS = ("linux", "macos", "windows")
STATUSES = ("observed", "documented", "unchecked")
NO_RUN = "no recorded run in hosts/copilot/checks.json observed these options"
VERSION = re.compile(r"GitHub Copilot CLI \d+\.\d+\.\d+")
APP = "app"
APP_KEYS = ["date", "platforms", "source", "status"]
APP_STATUSES = ("documented", "none-documented")
APP_NO_RUN = "no recorded run in hosts/copilot/checks.json observed these settings in the GitHub Copilot app"
APP_DOCS = "https://docs.github.com/"
APP_NONE = ("The GitHub Copilot app documents no approval settings this page could verify; "
            "the options above are for the Copilot CLI")

#: What the tip's text must say, each as a fragment of its visible text.
REQUIRED = (
    "This tip covers the Copilot CLI, and its last paragraph covers the GitHub Copilot app",
    "reads outside the working directory, runs shell commands, edits files or calls MCP tools",
    "outside your project",
    "--add-dir <plugin directory>",
    "without a prompt",
    "Yes, and don’t ask again",
    "~/.copilot/permissions-config.json",
    "--allow-all",
    "--yolo",
    "--allow-all-tools --allow-all-paths --allow-all-urls",
    "tools, paths and URLs",
    "copilot -p",
    "denied instead of asked",
    "They are optional",
    "before you start",
    "the bootcamp does not ask you to change them",
    "They come from the CLI’s own help",
    "this page has not verified them in an interactive run",
    HELP_COMMAND,
)

#: What the tip's app paragraph must say when the app entry is ``documented`` (#155).
APP_REQUIRED = (
    "GitHub Copilot app.",
    "Ask every time",
    "Assisted",
    "Approve all",
    "Tool permissions",
    "the default for new local sessions",
    "These settings come from GitHub’s documentation of the app",
    "this page has not verified them in the app",
    "does not say whether reading the plugin’s files asks for approval",
)


def fragment(host):
    return read(HOSTS / host / "fragments" / "site-tips.html")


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
    return problems


def app_tip_problems(markup, status):
    """What the tip's app paragraph lacks, given the app entry's ``status``. Empty when nothing."""
    found = [body for tip_id, _, body in tips(markup) if tip_id == TIP_ID]
    if len(found) != 1:
        return ['%d tips with the id "%s"' % (len(found), TIP_ID)]
    if status == "none-documented":
        wanted = (APP_NONE,)
    elif status == "documented":
        wanted = APP_REQUIRED
    else:
        return ["app: unknown status %r" % (status,)]
    return ["app paragraph does not say %r" % text for text in wanted if text not in found[0]]


def record(host_json_text):
    return json.loads(host_json_text)["options"].get(RECORD, {})


def record_problems(entries, runs):
    """What is wrong with ``approval_tip_sources``; ``runs`` is ``hosts/copilot/checks.json``."""
    problems = app_problems(entries.get(APP))
    entries = {key: value for key, value in entries.items() if key != APP}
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
            if HELP_COMMAND not in entry["source"]:
                problems.append("%s: does not name %s" % (platform, HELP_COMMAND))
            if not VERSION.search(entry["source"]):
                problems.append("%s: does not name the CLI version" % platform)
            if NO_RUN not in entry["source"]:
                problems.append("%s: does not say no recorded run observed the options" % platform)
        if entry["status"] == "observed" and not any(
                run["date"] == entry["date"] and run["client"] in entry["source"] for run in runs):
            problems.append("%s: no recorded run has this date and client" % platform)
    windows = entries.get("windows", {}).get("source", "")
    if "no Windows path" not in windows:
        problems.append("windows: does not say the help states no Windows path")
    return problems


def app_problems(entry):
    """What is wrong with the record's ``app`` entry (#155). Empty when nothing is."""
    if entry is None:
        return ["no app entry"]
    if sorted(entry) != APP_KEYS:
        return ["app: keys %s" % sorted(entry)]
    problems = []
    if entry["status"] not in APP_STATUSES:
        problems.append("app: status %r is not one of %s" % (entry["status"], ", ".join(APP_STATUSES)))
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", entry["date"]):
        problems.append("app: date %r" % entry["date"])
    if APP_DOCS not in entry["source"]:
        problems.append("app: names no docs.github.com page searched")
    if APP_NO_RUN not in entry["source"]:
        problems.append("app: does not say no recorded run observed the settings")
    if not entry["platforms"].strip():
        problems.append("app: says nothing about platforms")
    return problems


class TheCopilotPageHasTheTip(unittest.TestCase):
    def test_the_copilot_tips_fragment_has_the_tip(self):
        self.assertEqual([], tip_problems(fragment(COPILOT)))

    def test_the_built_copilot_page_carries_the_id_once(self):
        self.assertEqual(1, built_pages()[COPILOT].count('id="%s"' % TIP_ID))

    def test_the_model_tip_still_says_nothing_is_asked(self):
        self.assertIn("The bootcamp never asks you to switch models or change settings along the way.",
                      fragment(COPILOT))

    def test_a_missing_misheaded_or_thinner_tip_is_reported(self):
        """Negative controls on the real fragment (INV-265)."""
        real = fragment(COPILOT)
        self.assertEqual(['no tip with the id "%s"' % TIP_ID],
                         tip_problems(real.replace('id="%s"' % TIP_ID, 'id="approvals"')))
        self.assertEqual(['2 tips with the id "%s"' % TIP_ID],
                         tip_problems(real + '<div class="tip" id="%s"><h3>x</h3></div>' % TIP_ID))
        self.assertEqual(['headed "Approvals", not "%s"' % TIP_HEADING],
                         tip_problems(real.replace("<h3>%s</h3>" % TIP_HEADING, "<h3>Approvals</h3>")))
        for wanted in REQUIRED:
            with self.subTest(wanted=wanted[:40]):
                self.assertIn(wanted.replace("<", "&lt;").replace(">", "&gt;"), real,
                              "written inside one tag, so taking it out is one edit")
                self.assertIn("does not say %r" % wanted,
                              tip_problems(real.replace(wanted.replace("<", "&lt;").replace(">", "&gt;"), "")))

    def test_text_split_by_a_tag_or_rewrapped_is_still_found(self):
        real = fragment(COPILOT)
        rewrapped = real.replace("before you start", "before\n                 you  start")
        self.assertEqual([], tip_problems(rewrapped))


class TheTipCoversTheApp(unittest.TestCase):
    """#155: the app paragraph says what the app entry of the record found."""

    def test_the_app_paragraph_matches_the_record(self):
        status = record(read(HOSTS / COPILOT / "host.json"))[APP]["status"]
        self.assertEqual([], app_tip_problems(fragment(COPILOT), status))

    def test_a_missing_app_paragraph_is_reported(self):
        """Negative controls on the real fragment (INV-265)."""
        real = fragment(COPILOT)
        paragraph = re.search(r"\s*<p><strong>GitHub Copilot app\.</strong>.*?</p>", real, re.S).group(0)
        self.assertTrue(app_tip_problems(real.replace(paragraph, ""), "documented"))
        for wanted in APP_REQUIRED:
            with self.subTest(wanted=wanted[:40]):
                self.assertIn(wanted, real, "written inside one tag, so taking it out is one edit")
                self.assertIn("app paragraph does not say %r" % wanted,
                              app_tip_problems(real.replace(wanted, ""), "documented"))

    def test_the_none_found_outcome_needs_its_sentence(self):
        real = fragment(COPILOT)
        self.assertEqual(["app paragraph does not say %r" % APP_NONE], app_tip_problems(real, "none-documented"))
        paragraph = re.search(r"<p><strong>GitHub Copilot app\.</strong>.*?</p>", real, re.S).group(0)
        self.assertEqual([], app_tip_problems(real.replace(paragraph, "<p>%s.</p>" % APP_NONE),
                                              "none-documented"))
        self.assertEqual(["app: unknown status 'observed'"], app_tip_problems(real, "observed"))


class NoOtherAssistantHasTheTip(unittest.TestCase):
    def test_no_other_tips_fragment_carries_it(self):
        others = [host for host in host_ids() if host not in OWN_TIP_HOSTS]
        self.assertGreaterEqual(len(others), 3)
        for host in others:
            with self.subTest(host=host):
                self.assertNotIn(TIP_ID, [tip_id for tip_id, _, _ in tips(fragment(host))])
                self.assertNotIn('id="%s"' % TIP_ID, built_pages()[host])

    def test_a_copied_tip_is_found(self):
        """Negative control: the Copilot tip pasted into another assistant's fragment."""
        copied = fragment("claude") + "\n" + re.search(
            r'\s*<div class="tip" id="%s">.*?</div>\n' % TIP_ID, fragment(COPILOT), re.S).group(0)
        self.assertIn(TIP_ID, [tip_id for tip_id, _, _ in tips(copied)])


class TheDocumentationCheckIsRecorded(unittest.TestCase):
    def setUp(self):
        self.host_json = read(HOSTS / COPILOT / "host.json")
        self.runs = json.loads(read(HOSTS / COPILOT / "checks.json"))

    def test_every_platform_has_a_checked_entry(self):
        self.assertEqual([], record_problems(record(self.host_json), self.runs))

    def test_the_app_entry_as_it_stands(self):
        entry = record(self.host_json)[APP]
        self.assertEqual("documented", entry["status"])
        self.assertEqual("2026-12-07", entry["date"])

    def test_a_missing_or_thin_app_entry_is_reported(self):
        """Negative controls (INV-265)."""
        entries = record(self.host_json)
        app = entries[APP]
        without_app = {k: v for k, v in entries.items() if k != APP}
        self.assertEqual(["no app entry"], record_problems(without_app, self.runs))
        self.assertEqual(["app: keys %s" % ["date", "source", "status"]],
                         app_problems({k: v for k, v in app.items() if k != "platforms"}))
        self.assertIn("app: status 'observed' is not one of documented, none-documented",
                      app_problems(dict(app, status="observed")))
        self.assertIn("app: names no docs.github.com page searched",
                      app_problems(dict(app, source=app["source"].replace(APP_DOCS, "https://example.com/"))))
        self.assertIn("app: does not say no recorded run observed the settings",
                      app_problems(dict(app, source=app["source"].replace(APP_NO_RUN, ""))))
        self.assertIn("app: says nothing about platforms", app_problems(dict(app, platforms=" ")))
        self.assertIn("app: date 'today'", app_problems(dict(app, date="today")))

    def test_the_record_as_it_stands(self):
        entries = record(self.host_json)
        for platform in PLATFORMS:
            with self.subTest(platform=platform):
                self.assertEqual("documented", entries[platform]["status"])
                self.assertEqual("2026-12-07", entries[platform]["date"])

    def test_a_missing_or_thin_entry_is_reported(self):
        """Negative controls (INV-265)."""
        entries = record(self.host_json)
        without_macos = {k: v for k, v in entries.items() if k != "macos"}
        self.assertTrue(record_problems(without_macos, self.runs))
        self.assertTrue(record_problems({}, self.runs))
        unsourced = dict(entries, linux=dict(entries["linux"], source="Read the help."))
        self.assertIn("linux: does not name %s" % HELP_COMMAND, record_problems(unsourced, self.runs))
        self.assertIn("linux: does not name the CLI version", record_problems(unsourced, self.runs))
        observed = dict(entries, linux=dict(entries["linux"], status="observed"))
        self.assertIn("linux: no recorded run has this date and client", record_problems(observed, self.runs))
        windows = dict(entries, windows=dict(entries["windows"],
                                             source=entries["linux"]["source"].replace("Linux", "Windows")))
        self.assertIn("windows: does not say the help states no Windows path",
                      record_problems(windows, self.runs))

    def test_the_record_stays_out_of_the_package(self):
        files = [path for path in sorted(built(COPILOT).rglob("*")) if path.is_file()]
        self.assertTrue(files)
        for path in files:
            with self.subTest(file=path.relative_to(built(COPILOT)).as_posix()):
                self.assertNotIn(RECORD.encode(), path.read_bytes())


if __name__ == "__main__":
    unittest.main()
