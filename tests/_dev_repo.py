"""A throwaway development repository, so a promotion test never reads this checkout's git state.

Promotion records the tag and commit of the repository it builds from, and ``--apply`` refuses
an untagged commit or a dirty tree. A test that ran against this checkout would pass or fail with
whatever the maintainer happens to have tagged or left uncommitted, so it promotes from here:

    from _dev_repo import dev_repo, git
    repo = dev_repo(directory, tag="1.2.3")
"""

import subprocess
from pathlib import Path


def git(directory, *arguments):
    return subprocess.run(["git", "-C", str(directory), *arguments], capture_output=True, text=True, check=True)


def dev_repo(directory: Path, tag: str | None = None) -> Path:
    """A repository with one commit at ``directory``, tagged ``tag`` when one is given."""
    directory.mkdir(parents=True, exist_ok=True)
    git(directory, "init", "-q")
    for key, value in (("user.name", "fixture"), ("user.email", "fixture@example.invalid"),
                       ("commit.gpgsign", "false"), ("tag.gpgsign", "false")):
        git(directory, "config", key, value)
    (directory / "README.md").write_text("fixture\n", encoding="utf-8")
    git(directory, "add", "-A")
    git(directory, "commit", "-q", "-m", "fixture")
    if tag:
        git(directory, "tag", tag)
    return directory
