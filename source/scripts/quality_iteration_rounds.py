#!/usr/bin/env python3
"""Report whether a gate's latest quality-iteration round changed anything.

Two gates offer the quality-iteration route: Module 6 Phase D's iterate-vs-proceed gate and
Module 7 step 3b. Each appends an iteration record to its own list in
`config/bootcamp_progress.json` with the indicators it presented as `before`, and the route's
resume adds `after`, the same indicators measured again. Before the gate is asked again, this
helper reads that gate's list back and applies the unchanged test the route states once
(Module 7 step 3b → "The quality-iteration route"): a round is unchanged when its `after`
equals its `before` on every field `before` holds, by exact equality. It counts the
consecutive unchanged rounds at the end of the list.

It only reads the progress file. It never writes, and the gate's wording stays in the skill.

INV-480: never recommend repeating a quality-iteration round that changed nothing.

Usage::

    python3 quality_iteration_rounds.py module_6_phase_d|module_7_step_3b [--progress PATH]

Output: one line on stdout.

- `unchanged <N>`: the latest round is unchanged, and so are the N-1 before it.
- `changed`: the latest round changed at least one compared field.
- `none`: there is nothing to compare: no progress file, an unreadable one, no list, an empty
  list, or a latest entry with no `before` or no `after`.

`changed` and `none` mean the gate reads as it does without this check.

Exit codes: 0 = one of the three lines was printed; 2 = an unknown gate (argparse).

Stdlib only; the file is read as UTF-8, so it runs the same on Linux, macOS and Windows.
"""

from __future__ import annotations

import argparse
import json
import os
import sys

PROGRESS = os.path.join("config", "bootcamp_progress.json")

#: Each gate reads only its own list: (module key, list key) in the progress file.
GATES = {
    "module_6_phase_d": ("module_6_processing", "quality_iterations"),
    "module_7_step_3b": ("module_7_query", "quality_iterations"),
}


def load_rounds(gate, progress_path=PROGRESS):
    """The gate's iteration records, oldest first; ``[]`` when there is nothing to read."""
    try:
        with open(progress_path, encoding="utf-8") as fh:
            progress = json.load(fh)
    except (OSError, ValueError):
        return []
    module_key, list_key = GATES[gate]
    section = progress.get(module_key) if isinstance(progress, dict) else None
    rounds = section.get(list_key) if isinstance(section, dict) else None
    return rounds if isinstance(rounds, list) else []


def round_unchanged(entry):
    """True or False for a round that can be compared; None for one that cannot.

    A round is unchanged when `after` equals `before` on every field `before` holds, by exact
    equality. A round with no `before`, an empty `before`, or no `after` is not compared.
    """
    if not isinstance(entry, dict) or "after" not in entry or "before" not in entry:
        return None
    before, after = entry["before"], entry["after"]
    if isinstance(before, dict):
        if not before:
            return None
        if not isinstance(after, dict):
            return False
        return all(field in after and after[field] == value for field, value in before.items())
    return before == after


def unchanged_rounds(rounds):
    """How many consecutive rounds at the end of the list are unchanged, or None.

    None means the latest round cannot be compared (or there is none); 0 means it changed.
    """
    if not rounds:
        return None
    latest = round_unchanged(rounds[-1])
    if latest is None:
        return None
    count = 0
    for entry in reversed(rounds):
        if round_unchanged(entry) is not True:
            break
        count += 1
    return count


def verdict(gate, progress_path=PROGRESS):
    """The one line this helper prints for ``gate``."""
    count = unchanged_rounds(load_rounds(gate, progress_path))
    if count is None:
        return "none"
    if count == 0:
        return "changed"
    return "unchanged %d" % count


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("gate", choices=sorted(GATES), help="the gate about to be asked")
    parser.add_argument("--progress", default=PROGRESS,
                        help="the progress file (default: %(default)s, from the project root)")
    args = parser.parse_args(argv)
    sys.stdout.write(verdict(args.gate, args.progress) + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
