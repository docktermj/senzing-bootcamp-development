#!/usr/bin/env python3
"""The one definition of "a failed program run" and of its evidence line (#910, #99,
INV-352 trigger 1).

A failed program run is a Bash command that builds or runs a project program under one of
`ground-rules.md` -> "Building and running a program"'s ``src/<dir>/`` program directories,
not the env script's ``src/scripts/``, and whose result is an error or a non-zero
``Exit code``. Its evidence line is the first line of the output that says what failed: the
line the guide classifies the failure's cause from (`ground-rules.md` -> "Worked steers").
Two readers use both, so they are stated here once (INV-300):

- ``failed-run-net.py``, the ``PostToolUse``/``PostToolUseFailure`` hook that notices the
  failure while the module is still running and records its evidence line;
- ``check_worked_steers`` in the development repository's ``transcript_lint.py``, which grades
  a finished walk and reports a turn that quotes that line where an internal failure owed
  silence.

This is NOT a hook. Python puts each hook script's own directory on ``sys.path``, so
``import failed_run`` resolves here on Linux, macOS and Windows alike. Standard library
only (INV-052). Nothing here raises.
"""
import re

#: A command that builds or runs a program: the tools of `ground-rules.md` ->
#: "Building and running a program".
BUILDS_OR_RUNS = re.compile(r"\b(?:python3?|javac|java|dotnet|cargo|tsc|node)\b")
#: A project file under one of that section's ``src/<dir>`` program directories. The env
#: script under ``src/scripts/`` is not one: every native-Windows call dot-sources it.
PROGRAM_PATH = re.compile(r"(?:^|[\s'\"=:;(,/\\])src[/\\](?!scripts[/\\])\w")
#: A canonical shell result for a non-zero exit begins "Exit code N".
EXIT_CODE = re.compile(r"^\s*(?:Error:\s*)?Exit code (-?\d+)")
#: The longest evidence line kept.
EVIDENCE_LIMIT = 200


def is_program_run(command):
    """Whether ``command`` builds or runs a project program."""
    if not isinstance(command, str):
        return False
    return bool(BUILDS_OR_RUNS.search(command) and PROGRAM_PATH.search(command))


def failed_program_run(command, text, is_error=False):
    """Whether a Bash call running ``command``, whose result text is ``text``, is a failed
    build or run of a project program. ``is_error`` is the tool result's error flag."""
    if not is_program_run(command):
        return False
    exit_code = EXIT_CODE.match(text if isinstance(text, str) else "")
    return is_error is True or bool(exit_code and exit_code.group(1) != "0")


def evidence_line(text):
    """The first line of the output that says what failed: the first non-empty line after an
    ``Exit code N`` line, or that line itself when nothing follows. ``""`` for no output."""
    lines = [line.strip() for line in (text if isinstance(text, str) else "").splitlines()
             if line.strip()]
    if not lines:
        return ""
    first = lines[1] if EXIT_CODE.match(lines[0]) and len(lines) > 1 else lines[0]
    return first[:EVIDENCE_LIMIT]
