"""Promotion writes a build into the public repository's working tree, and only there."""

import contextlib
import io
import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

REPO_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO_ROOT))

from _dev_repo import dev_repo, git  # noqa: E402
from tools.bootcamp_build import __main__ as cli  # noqa: E402
from tools.bootcamp_build.model import SOURCE_DIR, BuildError, load_declaration  # noqa: E402
from tools.bootcamp_build.promote import promote, provenance, provenance_problems  # noqa: E402

CATALOG = ".claude-plugin/marketplace.json"
VERSION = load_declaration(SOURCE_DIR)["version"]


class Promotion(unittest.TestCase):
    def setUp(self):
        scratch = tempfile.TemporaryDirectory()
        self.addCleanup(scratch.cleanup)
        self.root = Path(scratch.name)
        self.dist, self.site, self.public = self.root / "dist", self.root / "site", self.root / "public"
        self.write(self.dist / "plugins/claude/senzing-bootcamp/skills/start/SKILL.md", "v2\n")
        self.write(self.dist / CATALOG, "{}\n")
        self.write(self.site / "index.html", "<h1>new</h1>\n")
        self.write(self.site / "promote.json", '{"preserve": ["video/"]}\n')
        self.public.mkdir()
        git(self.public, "init", "-q")
        git(self.public, "remote", "add", "origin", "git@github.com:Senzing/bootcamp.git")
        self.write(self.public / "plugins/claude/senzing-bootcamp/skills/start/SKILL.md", "v1\n")
        self.write(self.public / "plugins/claude/senzing-bootcamp/skills/retired/SKILL.md", "old\n")
        self.write(self.public / "docs/index.html", "<h1>old</h1>\n")
        self.write(self.public / "docs/stale.html", "gone\n")
        self.write(self.public / "docs/video/promo.mp4", "binary\n")
        self.write(self.public / "README.md", "public readme\n")

    def write(self, path, text):
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")

    def run_promotion(self, apply):
        return promote(self.dist, [CATALOG], self.site, self.public, apply=apply)

    def test_the_plan_names_every_change_and_writes_nothing(self):
        plan = self.run_promotion(apply=False)
        self.assertEqual(plan.added, [CATALOG])
        self.assertEqual(plan.changed, ["docs/index.html", "plugins/claude/senzing-bootcamp/skills/start/SKILL.md"])
        self.assertEqual(plan.removed, ["docs/stale.html", "plugins/claude/senzing-bootcamp/skills/retired/SKILL.md"])
        self.assertEqual((self.public / "docs/index.html").read_text(), "<h1>old</h1>\n")
        self.assertFalse((self.public / CATALOG).exists())

    def test_applying_makes_the_managed_paths_match_the_build(self):
        self.run_promotion(apply=True)
        self.assertEqual((self.public / "plugins/claude/senzing-bootcamp/skills/start/SKILL.md").read_text(), "v2\n")
        self.assertFalse((self.public / "plugins/claude/senzing-bootcamp/skills/retired").exists())
        self.assertEqual((self.public / "docs/index.html").read_text(), "<h1>new</h1>\n")
        self.assertFalse((self.public / "docs/stale.html").exists())
        self.assertTrue(self.run_promotion(apply=False).empty)

    def test_preserved_site_paths_and_unmanaged_files_are_left_alone(self):
        self.run_promotion(apply=True)
        self.assertEqual((self.public / "docs/video/promo.mp4").read_text(), "binary\n")
        self.assertEqual((self.public / "README.md").read_text(), "public readme\n")
        self.assertFalse((self.public / "docs/promote.json").exists())

    def test_nothing_is_committed_or_staged(self):
        self.run_promotion(apply=True)
        self.assertEqual(git(self.public, "diff", "--cached", "--name-only").stdout, "")
        self.assertNotEqual(git(self.public, "status", "--porcelain").stdout, "")

    def test_a_directory_that_is_not_the_public_repository_is_refused(self):
        git(self.public, "remote", "set-url", "origin", "git@github.com:someone/elsewhere.git")
        with self.assertRaisesRegex(BuildError, "not Senzing/bootcamp"):
            self.run_promotion(apply=True)
        self.assertEqual((self.public / "docs/index.html").read_text(), "<h1>old</h1>\n")

    def test_a_directory_that_is_not_a_repository_is_refused(self):
        with tempfile.TemporaryDirectory() as plain, self.assertRaisesRegex(BuildError, "not a git working tree"):
            promote(self.dist, [CATALOG], self.site, Path(plain), apply=True)


class Provenance(unittest.TestCase):
    """``PROVENANCE.json`` names the version, tag and commit the promoted build came from."""

    def setUp(self):
        scratch = tempfile.TemporaryDirectory()
        self.addCleanup(scratch.cleanup)
        self.root = Path(scratch.name)
        self.repo = dev_repo(self.root / "dev", tag="1.2.3")
        self.commit = git(self.repo, "rev-parse", "HEAD").stdout.strip()
        self.dist, self.site, self.public = self.root / "dist", self.root / "site", self.root / "public"
        (self.dist / "plugins").mkdir(parents=True)
        self.public.mkdir()
        git(self.public, "init", "-q")
        git(self.public, "remote", "add", "origin", "git@github.com:Senzing/bootcamp.git")

    def run_promotion(self, apply, record):
        return promote(self.dist, [], self.site, self.public, apply=apply, record=record)

    def written(self):
        return json.loads((self.public / "PROVENANCE.json").read_text(encoding="utf-8"))

    def test_the_record_is_the_version_the_tag_at_head_and_the_full_commit(self):
        record = provenance(self.repo, "1.2.3")
        self.assertEqual(record, {"version": "1.2.3", "tag": "1.2.3", "commit": self.commit})
        self.assertEqual(len(record["commit"]), 40)
        self.assertEqual(list(record), ["version", "tag", "commit"])

    def test_the_tag_naming_the_version_wins_when_several_point_at_head(self):
        git(self.repo, "tag", "-a", "a-first-by-name", "-m", "another tag")
        self.assertEqual(provenance(self.repo, "1.2.3")["tag"], "1.2.3")

    def test_an_untagged_commit_records_no_tag(self):
        git(self.repo, "tag", "-d", "1.2.3")
        self.assertIsNone(provenance(self.repo, "1.2.3")["tag"])

    def test_the_plan_adds_it_and_a_dry_run_writes_nothing(self):
        plan = self.run_promotion(False, provenance(self.repo, "1.2.3"))
        self.assertEqual(plan.added, ["PROVENANCE.json"])
        self.assertFalse((self.public / "PROVENANCE.json").exists())

    def test_applying_writes_it_at_the_root_and_a_rerun_finds_nothing_to_change(self):
        record = provenance(self.repo, "1.2.3")
        self.run_promotion(True, record)
        self.assertEqual(self.written(), {"version": "1.2.3", "tag": "1.2.3", "commit": self.commit})
        text = (self.public / "PROVENANCE.json").read_text(encoding="utf-8")
        self.assertTrue(text.endswith("}\n"), "one trailing newline, so the diff stays quiet")
        self.assertTrue(self.run_promotion(False, record).empty, "an identical record is not a change")

    def test_a_new_release_changes_it(self):
        self.run_promotion(True, provenance(self.repo, "1.2.3"))
        (self.repo / "README.md").write_text("next\n", encoding="utf-8")
        git(self.repo, "commit", "-qam", "next")
        git(self.repo, "tag", "1.2.4")
        plan = self.run_promotion(True, provenance(self.repo, "1.2.4"))
        self.assertEqual(plan.changed, ["PROVENANCE.json"])
        self.assertEqual(self.written()["tag"], "1.2.4")
        self.assertNotEqual(self.written()["commit"], self.commit)

    def test_without_a_record_no_file_is_managed(self):
        self.assertTrue(self.run_promotion(True, None).empty)
        self.assertFalse((self.public / "PROVENANCE.json").exists())


class ProvenanceProblems(unittest.TestCase):
    """Each cause is reported on its own, and a tagged clean commit has none (the control)."""

    def setUp(self):
        scratch = tempfile.TemporaryDirectory()
        self.addCleanup(scratch.cleanup)
        self.repo = dev_repo(Path(scratch.name) / "dev", tag="1.2.3")

    def test_a_tagged_clean_commit_has_no_problem(self):
        self.assertEqual(provenance_problems(self.repo), [])

    def test_an_untagged_commit_is_a_problem(self):
        git(self.repo, "tag", "-d", "1.2.3")
        problems = provenance_problems(self.repo)
        self.assertEqual(len(problems), 1)
        self.assertIn("has no tag", problems[0])
        self.assertNotIn("uncommitted", " ".join(problems), "a clean tree is not reported dirty")

    def test_a_modified_file_is_a_problem(self):
        (self.repo / "README.md").write_text("edited\n", encoding="utf-8")
        problems = provenance_problems(self.repo)
        self.assertEqual(len(problems), 1)
        self.assertIn("uncommitted changes", problems[0])
        self.assertNotIn("has no tag", " ".join(problems), "a tagged commit is not reported untagged")

    def test_an_untracked_file_is_a_problem(self):
        (self.repo / "new.md").write_text("new\n", encoding="utf-8")
        problems = provenance_problems(self.repo)
        self.assertEqual(len(problems), 1)
        self.assertIn("uncommitted changes", problems[0])
        self.assertNotIn("has no tag", " ".join(problems), "a tagged commit is not reported untagged")

    def test_a_directory_that_is_not_a_repository_is_a_problem(self):
        with tempfile.TemporaryDirectory() as plain:
            self.assertIn("not a git repository", provenance_problems(Path(plain))[0])


class PromoteCommand(unittest.TestCase):
    """``promote --apply`` refuses an untagged or dirty build; a dry run warns and still plans.

    Enforces INV-479, registered by the maintainer 2026-12-07, with ``Provenance`` and
    ``ProvenanceProblems``. ⚠️ It runs the real CLI against throwaway tagged repositories; it
    **cannot** see whether the tag at ``HEAD`` names the version being built, or a promotion
    done by hand outside the tool.
    """

    def setUp(self):
        scratch = tempfile.TemporaryDirectory()
        self.addCleanup(scratch.cleanup)
        self.repo = dev_repo(Path(scratch.name) / "dev", tag=VERSION)
        self.public = Path(scratch.name) / "public"
        self.public.mkdir()
        git(self.public, "init", "-q")
        git(self.public, "remote", "add", "origin", "git@github.com:Senzing/bootcamp.git")
        patch = mock.patch.object(cli, "REPO_ROOT", self.repo)
        patch.start()
        self.addCleanup(patch.stop)

    def promote(self, *arguments):
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = cli.main(["promote", "--to", str(self.public), "--allow-preview", "all", *arguments])
        return code, out.getvalue(), err.getvalue()

    def written(self):
        return [path for path in self.public.rglob("*") if path.is_file() and ".git" not in path.parts]

    def test_applying_a_tagged_clean_build_records_its_version_tag_and_commit(self):
        code, _, err = self.promote("--apply")
        self.assertEqual(code, 0, err)
        self.assertNotIn("warning", err)
        record = json.loads((self.public / "PROVENANCE.json").read_text(encoding="utf-8"))
        self.assertEqual(record, {"version": VERSION, "tag": VERSION,
                                  "commit": git(self.repo, "rev-parse", "HEAD").stdout.strip()})

    def test_applying_an_untagged_commit_is_refused_and_writes_nothing(self):
        git(self.repo, "tag", "-d", VERSION)
        code, _, err = self.promote("--apply")
        self.assertEqual(code, 2)
        self.assertIn("refusing to promote", err)
        self.assertIn("has no tag", err)
        self.assertNotIn("uncommitted", err)
        self.assertEqual(self.written(), [])

    def test_applying_a_dirty_tree_is_refused_and_writes_nothing(self):
        (self.repo / "README.md").write_text("edited\n", encoding="utf-8")
        code, _, err = self.promote("--apply")
        self.assertEqual(code, 2)
        self.assertIn("refusing to promote", err)
        self.assertIn("uncommitted changes", err)
        self.assertNotIn("has no tag", err)
        self.assertEqual(self.written(), [])

    def test_a_dry_run_of_an_untagged_dirty_tree_warns_and_still_plans(self):
        git(self.repo, "tag", "-d", VERSION)
        (self.repo / "README.md").write_text("edited\n", encoding="utf-8")
        code, out, err = self.promote()
        self.assertEqual(code, 0)
        self.assertIn("warning: commit", err)
        self.assertIn("has no tag", err)
        self.assertIn("uncommitted changes", err)
        self.assertIn("--apply will refuse", err)
        self.assertRegex(out, r"(?m)^  add\s+PROVENANCE\.json$")
        self.assertIn("Nothing was written", out)
        self.assertEqual(self.written(), [])


if __name__ == "__main__":
    unittest.main()
