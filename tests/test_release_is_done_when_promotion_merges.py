"""`/release` says a release is not done until its promotion pull request merges (#135).

Enforces **INV-474**, registered by the maintainer 2026-12-04.

#135 found `Senzing/bootcamp` carrying none of the built output, so
`copilot plugin marketplace add Senzing/bootcamp` found no marketplace. The release skill
listed running the suite, `/propagate-to-public` and pushing the tag as next steps, but
nothing said the release was unfinished while the promotion pull request in the public
repository stayed open. This keeps that statement in the skill's "After it runs" list.

⚠️ It reads the skill as text. It **cannot** establish that a maintainer waits for the
merge, nor that the public repository actually carries the release; those are checked
after the merge, as #135 describes.

The skill is read whole and whitespace-flattened, so a re-wrap of its lines does not
break the check.

Run:  python3 -m unittest discover -s tests
"""

import re
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
SKILL = REPO_ROOT / ".claude" / "skills" / "release" / "SKILL.md"


def after_it_runs():
    """The "After it runs" section, whitespace-flattened."""
    text = SKILL.read_text(encoding="utf-8")
    start = text.index("## After it runs")
    end = text.index("\n## ", start + 1)
    return " ".join(text[start:end].split())


class TheReleaseIsNotDoneUntilThePromotionMerges(unittest.TestCase):
    def test_the_after_it_runs_list_says_so(self):
        self.assertIn(
            "A release is not done until its promotion pull request merges", after_it_runs(),
            "the release skill must say a release is unfinished while its promotion pull "
            "request to Senzing/bootcamp is open (#135)",
        )

    def test_it_names_the_public_repository(self):
        self.assertIn("`Senzing/bootcamp`", after_it_runs())

    def test_it_is_a_numbered_step_the_maintainer_runs(self):
        section = after_it_runs()
        self.assertRegex(
            section, r"\b4\. ⛔ \*\*\(INV-474\) A release is not done",
            "the statement is a step in the numbered list, not a note beside it",
        )
        self.assertIn(
            "Steps 2 to 4 are the maintainer's to run", section,
            "the merge is the maintainer's, like the promotion and the push; /release "
            "itself still never publishes (INV-301)",
        )

    def test_release_still_never_pushes(self):
        """The new step must not turn into an instruction for /release to publish."""
        self.assertIsNone(
            re.search(r"/release (pushes|opens|merges)", after_it_runs()),
            "INV-301: /release does not publish",
        )


if __name__ == "__main__":
    unittest.main()
