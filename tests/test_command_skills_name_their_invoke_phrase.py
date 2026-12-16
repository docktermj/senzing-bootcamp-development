"""Every command shipped as a skill names, in its description, the phrase that runs it.

A host whose package carries no commands gets each ``source/commands/*.md`` as a skill
(``_commands_as_skills`` in ``tools/bootcamp_build/emit.py``), and the host's profile tells the
bootcamper to type a plain phrase for it: its ``invoke_*`` value, such as ``"Start the
bootcamp"``. Such a host picks a skill by matching what was typed against skill descriptions. A
command's own description says what it does, not what the bootcamper types, so in the
Antigravity App the documented ``start the bootcamp`` ran nothing (#191, 2026-12-15).

⛔ **Each command-skill's description ends with the host's own `invoke_*` phrase for that command.**

The build adds it, so ``source/`` stays host-neutral and a host whose phrase changes needs no
source edit. The Claude package ships real commands, and its command descriptions stay exactly as
written in ``source/``.

Rule awaiting the maintainer's verdict: the DEFERRED INVARIANT block in the ``specs/IMPLEMENTED.md``
entry for #191 (cite INV-NNN once registered).

This module reads the built packages. It cannot establish that any assistant picks the skill
when the phrase is typed; only a real run can, and ``hosts/<assistant>/checks.json`` records the
ones that happened.
"""

import json
import sys
import unittest
from pathlib import Path

from _built import built

REPO_ROOT = Path(__file__).resolve().parents[1]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from tools.bootcamp_build.emit import _with_trigger_phrase  # noqa: E402
from tools.bootcamp_build.model import BuildError, host_ids  # noqa: E402
from tools.bootcamp_build.validate import frontmatter  # noqa: E402

COMMANDS = sorted((REPO_ROOT / "source" / "commands").glob("*.md"))
HOSTS_DIR = REPO_ROOT / "hosts"


def profile(host_id):
    return json.loads((HOSTS_DIR / host_id / "host.json").read_text(encoding="utf-8"))


def ships_commands(host_id):
    return bool(profile(host_id).get("layout", {}).get("commands"))


def phrase(host_id, command):
    return profile(host_id)["vars"]["invoke_" + command.stem.replace("-", "_")]


def description(path):
    values = frontmatter(path.read_text(encoding="utf-8"))
    return values.get("description", "") if values else ""


def missing_phrases(package, host_id):
    """Each command-skill in ``package`` whose description does not end with the host's phrase."""
    problems = []
    for command in COMMANDS:
        skill = package / "skills" / command.stem / "SKILL.md"
        expected = f"{description(command)} Use when the user says {phrase(host_id, command)}."
        if not skill.is_file():
            problems.append(f"{host_id}: skills/{command.stem}/SKILL.md is missing")
        elif description(skill) != expected:
            problems.append(f"{host_id}: skills/{command.stem}: {description(skill)!r} != {expected!r}")
    return problems


class CommandSkillsNameTheirPhrase(unittest.TestCase):
    def test_there_are_hosts_of_both_kinds(self):
        self.assertTrue(COMMANDS, "no source/commands/*.md found")
        kinds = {ships_commands(host_id) for host_id in host_ids()}
        self.assertEqual(kinds, {True, False}, "expected hosts with and without commands")

    def test_every_command_skill_ends_with_its_hosts_phrase(self):
        for host_id in host_ids():
            if ships_commands(host_id):
                continue
            with self.subTest(host=host_id):
                self.assertEqual(missing_phrases(built(host_id), host_id), [])

    def test_hosts_with_commands_keep_the_source_descriptions(self):
        for host_id in host_ids():
            if not ships_commands(host_id):
                continue
            package = built(host_id)
            commands_dir = package / profile(host_id)["layout"]["commands"]
            for command in COMMANDS:
                with self.subTest(host=host_id, command=command.stem):
                    self.assertEqual(description(commands_dir / command.name), description(command))
                    self.assertNotIn("Use when the user says", (commands_dir / command.name).read_text("utf-8"))

    def test_the_phrase_is_a_plain_phrase_not_a_slash_command(self):
        for host_id in host_ids():
            if ships_commands(host_id):
                continue
            for command in COMMANDS:
                with self.subTest(host=host_id, command=command.stem):
                    self.assertFalse(phrase(host_id, command).lstrip('"\'').startswith("/"))


class TheCheckCatchesWhatItShould(unittest.TestCase):
    """Negative controls: the check and the rewrite fail where they must."""

    def setUp(self):
        self.host_id = next(h for h in host_ids() if not ships_commands(h))
        self.package = built(self.host_id)

    def test_a_skill_without_the_phrase_is_reported(self):
        import shutil
        import tempfile

        scratch = Path(tempfile.mkdtemp(prefix="command-skill-phrase-"))
        self.addCleanup(shutil.rmtree, scratch, ignore_errors=True)
        copy = scratch / "package"
        shutil.copytree(self.package / "skills", copy / "skills")
        skill = copy / "skills" / "start-bootcamp" / "SKILL.md"
        skill.write_text(
            skill.read_text("utf-8").replace(" Use when the user says", " Used when the user says"), "utf-8"
        )
        problems = missing_phrases(copy, self.host_id)
        self.assertEqual(len(problems), 1)
        self.assertIn("start-bootcamp", problems[0])

    def test_a_missing_skill_is_reported(self):
        import shutil
        import tempfile

        scratch = Path(tempfile.mkdtemp(prefix="command-skill-phrase-"))
        self.addCleanup(shutil.rmtree, scratch, ignore_errors=True)
        (scratch / "skills").mkdir()
        self.assertEqual(len(missing_phrases(scratch, self.host_id)), len(COMMANDS))

    def test_the_rewrite_keeps_quotes_and_colons_one_value(self):
        text = "---\ndescription: 'Do it: now, it''s time.'\n---\n\nBody.\n"
        out = _with_trigger_phrase(text, "\"Say 'go': now\"", "test")
        self.assertEqual(
            frontmatter(out)["description"], "Do it: now, it's time. Use when the user says \"Say 'go': now\"."
        )
        self.assertTrue(out.endswith("\n---\n\nBody.\n"))

    def test_a_command_without_a_description_stops_the_build(self):
        with self.assertRaises(BuildError):
            _with_trigger_phrase("---\ntitle: x\n---\n\nBody.\n", '"Go"', "test")


if __name__ == "__main__":
    unittest.main()
