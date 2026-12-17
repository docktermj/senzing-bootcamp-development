"""Supersession is written one way, and prose never decides an invariant's status.

`invariant_manifest.py` used to read the WORD. It matched anywhere in an entry and emitted
`status: unclear` for **33** of 311 invariants -- and reading them, most were not supersessions
at all (#112):

* a **file** in a tree diagram -- INV-050's *"bootcamp_journal.md # (legacy; superseded by …)"*;
* a **figure** -- INV-278's *"say plainly when a recorded figure is withdrawn"*, INV-295's
  *"a superseded figure MUST be named aloud"*;
* an explicit **negative** -- INV-300's *"and supersedes nothing"*, INV-263's *"INV-089 is
  **not** superseded"*, and six *"Forward pointer — nothing here is superseded"* notes.

⛔ **That mattered downstream.** `docs/development.md` tells four child ports what `unclear`
means: *a child cannot tell whether an invariant it inherited is still in force.* Thirty-three
entries said that, and most of them were simply active. #122 was the same defect at one entry --
one word, *"superseded"*, used about a file path.

⛔ **Status now comes from a BULLET, and prose is not evidence.** An entry carrying
`- **Superseded by:** INV-nnn` is superseded; every other entry is active. There is no third
state in the manifest.

⚠️ **`Partly superseded by:` leaves an entry ACTIVE, deliberately.** Six entries say only a
*clause* of themselves was replaced -- INV-040's parenthetical, INV-079's recap heading,
INV-086's framing, INV-101's Docker-only scope, INV-104's tab enumeration, INV-137's trigger --
and the rest still binds. The two-state model has no room for that, and reporting them
`superseded` would tell a child the whole rule is obsolete. That is the **dangerous direction**:
`unclear` at least said *I do not know*, while a wrong `active`/`superseded` is confident.

⛔ **So nothing may be reclassified by omission.** Every entry whose prose still mentions
supersession, and which carries none of the three bullets, must be named in
`REVIEWED_NOT_A_SUPERSESSION` with a reason. A new entry that acquires the vocabulary fails this
guard until a human looks at it. **The permit may only shrink.**

⚠️ **What this does NOT establish:** that the 19 supersessions are correct, or that a clause
marked partial really is partial. It establishes that no entry's status was decided by prose,
and that none was reclassified without being read.

⛔ **Enforces INV-313** — supersession status is derived from an explicit marker and never
from prose; two states only; a partial supersession stays `active` and carries its successor
in a field of its own; and every marker form the register uses is named where downstream
ports read the syntax.

⚠️ **What an `Enforced by` clause here does NOT claim.** This module establishes that the
syntax, the back-links, the marker-form set and the disposition list hold **in the register
and the published manifest as they stand**. It cannot establish that a supersession recorded
is *correct*, that a clause marked partial really is partial, or that any downstream consumer
reads `partly_superseded_by` the way this rule intends — the first two are human judgments
and the third lives in another repository.

⚠️ **Adapted for the one-repository migration, 2026-11-14.** `invariant-manifest.json`, its
generator `invariant_manifest.py` and `docs/FAMILY_WORKFLOW.md` were not carried into this
repository. The register and its marker syntax were, so the five patterns the generator held are
kept in `tool()` below, verbatim, and every check of the register stands. Retired with the files
they read: the four `StatusComesFromBulletsOnly` cases (`status_of`, the generator's function),
`test_r12_names_every_form_in_use` (the family page) and the two `ThePartialPointerIsPublished`
cases (the manifest).

Source issue: #112.

Stdlib only.

Run:  python3 -m unittest discover -s tests
"""
import re
import types
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
INVARIANTS = REPO_ROOT / "specs" / "INVARIANTS.md"

#: Every entry whose prose mentions supersession while asserting none of itself. ⛔ Each was
#: READ, not pattern-matched -- the issue warned that a mechanical rewrite would invert some,
#: and it was right: INV-104 was missed on the first pass because its id sits inside `**` and
#: the pattern required `superseded by INV-nnn` contiguously.
REVIEWED_NOT_A_SUPERSESSION = {
    # -- the entry supersedes something ELSE, in part; the prose names which clause --
    "INV-082": "supersedes the Truth-Set coupling of INV-038/INV-068, not those invariants whole",
    "INV-087": "supersedes INV-086's recording-location framing only",
    "INV-103": "supersedes the 'Journal' subsection-naming clause of INV-048/085/092",
    "INV-155": "supersedes INV-104's tab enumeration only",
    "INV-198": "partly supersedes INV-040's parenthetical",
    "INV-352": "its 2026-12-01 note (#99) supersedes clauses of INV-352 itself, not another invariant",
    "INV-065": "its 2026-12-01 note (#99) withdraws one of INV-065's own recap elements, not another invariant",
    "INV-195": "its 2026-12-02 note (#110), applied 2026-12-04, withdraws a sentence of INV-195's own #613 note, not another invariant",
    "INV-054": "its 2026-12-09 note (#161), applied 2026-12-10, narrows its own 2026-11-06 note, not another invariant",
    "INV-349": "its 2026-12-09 note (#164), applied 2026-12-10, widens its own read-only clause, not another invariant",
    "INV-463": "its 2026-12-09 note (#162), applied 2026-12-10, replaces clauses of INV-463 itself for Step 7, not another invariant",
    "INV-452": "its 2026-12-14 note (#181), applied 2026-12-14, gives the retired host name its new name, Antigravity, in its own Observed note; the rule is unchanged",
    "INV-453": "its 2026-12-14 note (#181), applied 2026-12-14, gives the retired host name its new name, Antigravity, in its own Observed note; the rule is unchanged",
    # -- explicit NEGATIVES: the entry says it supersedes nothing, or is not superseded --
    "INV-107": "states 'Nothing here is superseded'",
    "INV-161": "forward pointer: 'nothing here is superseded'",
    "INV-164": "states the attribute rule is 'not superseded' and binds unchanged",
    "INV-228": "forward pointer: 'nothing here is superseded'",
    "INV-234": "forward pointer: 'nothing here is superseded'",
    "INV-235": "forward pointer: 'nothing here is superseded'",
    "INV-243": "forward pointer: 'nothing here is superseded'",
    "INV-244": "scope note: 'nothing above is superseded'",
    "INV-263": "states 'INV-089 is not superseded; both bind'",
    "INV-300": "states it 'supersedes nothing'",
    # -- the word is about something that is NOT an invariant --
    "INV-050": "a FILE in a tree diagram is marked legacy, not this invariant",
    "INV-114": "requires naming only 'non-superseded' MODELS",
    "INV-181": "requires correcting the 'superseded behavior' of the MCP SERVER",
    "INV-202": "'reserved/superseded/legacy/future' is an annotation vocabulary for tree entries",
    "INV-278": "a recorded FIGURE is withdrawn",
    "INV-295": "a superseded FIGURE must be named aloud when replaced",
    # -- the entry GOVERNS how supersession is recorded; it is not itself one --
    "INV-313": "states the marker-and-status rule for the published register; it is the "
               "rule ABOUT supersession, supersedes nothing and is superseded by nothing",
    # -- prose about another pair's supersession, already recorded on that pair --
    "INV-250": "notes that INV-077 superseded INV-038; INV-038 carries the bullet",
    "INV-251": "its 2026-09-30 clarification names the INV-063 and INV-064 supersession chains, "
               "already recorded on those entries; INV-251 supersedes nothing",
    "INV-270": "carries a dated Correction, which is not a supersession",
    "INV-141": "its 2026-11-16 dated amendment (issue #4) drops the model from each row; the "
               "invariant stays in force, supersedes nothing and is superseded by nothing",
    "INV-252": "its 2026-11-16 dated amendment (audit, PR #3) extends it to every assistant; it "
               "supersedes nothing and is superseded by nothing",
    "INV-247": "its 2026-11-16 dated amendment (issue #4) withdraws the model and effort "
               "exception; the invariant stays in force and is superseded by nothing",
    "INV-302": "carries a dated amendment (#239) that admits (user level) names to one clause; "
               "it supersedes nothing and is superseded by nothing",
    "INV-281": "its 2026-09-29 dated correction (#223) says one RATIONALE SENTENCE is superseded; "
               "the invariant supersedes nothing and is superseded by nothing",
    "INV-409": "names `superseded` as one of the header words that mark a ledger block "
               "decided; it supersedes nothing and is superseded by nothing",
    "INV-357": "its 2026-11-10 note (#889) says its own #856 and #857 notes are superseded for "
               "the removed step 4a-pairs; the invariant supersedes nothing and is superseded "
               "by nothing",
    "INV-465": "its 2026-12-07 dated amendment (issues #154 and #155) lets the Copilot page carry "
               "its own approval-prompts tip; it supersedes nothing and is superseded by nothing",
    "INV-429": "its 2026-12-17 dated amendment (issue #204) lets an install page name one effort "
               "level in one step; it supersedes nothing and is superseded by nothing",
}


def tool():
    """The register's entry and marker patterns, as the retired generator defined them."""
    return types.SimpleNamespace(
        ENTRY=re.compile(
            r"(?m)^- \*\*(INV-\d{3})\*\*\s*—\s*(.+?)(?=\n- \*\*INV-\d{3}\*\*|\n## |\Z)", re.S),
        SUPERSEDED_BULLET=re.compile(r"^\s*- \*\*Superseded by:\*\* (INV-\d{3})", re.M),
        PARTLY_SUPERSEDED_BULLET=re.compile(
            r"^\s*- \*\*Partly superseded by:\*\* (INV-\d{3})", re.M),
        SUPERSEDES_BULLET=re.compile(r"^\s*- \*\*Supersedes:\*\* (INV-\d{3})", re.M),
        SUPERSESSION_WORDS=re.compile(
            r"supersede|Supersede|withdrawn|Corrected \d{4}|Amended \d{4}"))


def entries():
    mod = tool()
    return mod, dict(mod.ENTRY.findall(INVARIANTS.read_text(encoding="utf-8")))


def has_any_bullet(mod, body):
    return bool(mod.SUPERSEDED_BULLET.search(body)
                or mod.PARTLY_SUPERSEDED_BULLET.search(body)
                or mod.SUPERSEDES_BULLET.search(body))


class TheRegisterWasRead(unittest.TestCase):
    """INV-265 -- every comparison below is vacuous over an empty register."""

    def test_entries_parsed(self):
        _mod, bodies = entries()
        self.assertGreaterEqual(len(bodies), 300,
                                "fewer than 300 invariants parsed; the pattern has drifted")

    def test_some_entry_is_superseded(self):
        mod, bodies = entries()
        self.assertTrue([i for i, b in bodies.items() if mod.SUPERSEDED_BULLET.search(b)],
                        "no entry carries a Superseded-by bullet, so the syntax is unexercised")


class SupersessionIsBidirectional(unittest.TestCase):
    def test_every_superseded_by_has_a_back_link(self):
        mod, bodies = entries()
        missing = []
        for inv, body in sorted(bodies.items()):
            m = mod.SUPERSEDED_BULLET.search(body)
            if not m:
                continue
            successor = bodies.get(m.group(1), "")
            if inv not in mod.SUPERSEDES_BULLET.findall(successor):
                missing.append("%s -> %s" % (inv, m.group(1)))
        self.assertEqual(
            [], missing,
            "supersession(s) recorded in one direction only: %s. A successor that does not name "
            "what it replaced reads as a new rule, which is how six variants of this syntax came "
            "to exist" % ", ".join(missing))

    def test_every_named_successor_exists(self):
        mod, bodies = entries()
        dangling = []
        for inv, body in sorted(bodies.items()):
            for pat in (mod.SUPERSEDED_BULLET, mod.PARTLY_SUPERSEDED_BULLET, mod.SUPERSEDES_BULLET):
                for target in pat.findall(body):
                    if target not in bodies:
                        dangling.append("%s -> %s" % (inv, target))
        self.assertEqual([], dangling,
                         "supersession bullet(s) name an invariant that does not exist: %s"
                         % ", ".join(dangling))


class NothingIsReclassifiedByOmission(unittest.TestCase):
    """⛔ The safety net: prose no longer decides, so every mention must be dispositioned."""

    def test_every_vocabulary_entry_is_bulleted_or_reviewed(self):
        mod, bodies = entries()
        undisposed = [i for i, b in sorted(bodies.items())
                      if mod.SUPERSESSION_WORDS.search(b)
                      and not has_any_bullet(mod, b)
                      and i not in REVIEWED_NOT_A_SUPERSESSION]
        self.assertEqual(
            [], undisposed,
            "invariant(s) mention supersession, carry no bullet, and are not in "
            "REVIEWED_NOT_A_SUPERSESSION: %s. Since prose no longer decides status, each is "
            "now reported `active` — read it and either add a bullet or record why it is not a "
            "supersession. A wrong `active` is confident where `unclear` was honest"
            % ", ".join(undisposed))

    def test_the_permit_only_shrinks(self):
        """A reviewed entry that gained a bullet, or lost the vocabulary, must leave the list."""
        mod, bodies = entries()
        stale = []
        for inv in sorted(REVIEWED_NOT_A_SUPERSESSION):
            body = bodies.get(inv)
            if body is None or not mod.SUPERSESSION_WORDS.search(body) or has_any_bullet(mod, body):
                stale.append(inv)
        self.assertEqual(
            [], stale,
            "entr(ies) are excused that no longer need it: %s. A stale permit hides whatever "
            "else it matches" % ", ".join(stale))

    def test_every_reason_is_written(self):
        blank = sorted(k for k, v in REVIEWED_NOT_A_SUPERSESSION.items() if not v.strip())
        self.assertEqual([], blank, "reviewed without a reason: %s" % ", ".join(blank))


class EveryMarkerFormIsAccountedFor(unittest.TestCase):
    """⛔ (#143) A marker the register USES and the family page does not NAME.

    `Partly superseded by:` was in use **six** times while `docs/FAMILY_WORKFLOW.md` R12 named
    two markers and said *"Nothing else establishes supersession"*. A child implementing R12 as
    written had no form for the case, and the parent's manifest had no field for it -- all six
    published `superseded_by: null` with the successor buried in `statement`.

    ⚠️ **The set is derived from the register, never listed here.** A hardcoded list of forms is
    the same defect one level up: it would agree with the page on the day it was written and
    say nothing thereafter. INV-282 -- match the claim, not the phrasings already seen.
    """

    #: Every `- **<something> superseded...:**` bullet form the register may carry, each mapped
    #: to the R12 text that must name it. ⛔ A form appearing in `INVARIANTS.md` and absent here
    #: fails `test_no_unknown_marker_form_ships`, which is the point: adding a fourth form is a
    #: family-wide act and R12 is where a child reads it.
    KNOWN_FORMS = {
        "Superseded by": "Superseded by:",
        "Supersedes": "Supersedes:",
        "Partly superseded by": "Partly superseded by:",
    }

    #: A marker bullet, matched INSIDE an invariant's body. ⛔ Two things this had wrong on the
    #: first attempt, both worth keeping written down. (1) It required a word before
    #: `superseded`, so it matched `Fully`/`Partly` and **missed `Superseded by` and
    #: `Supersedes` entirely** -- a matcher blind to the two commonest forms, which would have
    #: read as passing. (2) Scanned whole-file, it caught `- **Fully superseded:**` from the
    #: index's *explanatory prose* about the two conceptual forms, which is not a marker at all.
    #: ⚠️ Adding that to the known set would have "fixed" the failure while leaving (1) in
    #: place -- INV-282's exact trap: a matcher repaired from the instance in front of you.
    FORM = r"^\s*- \*\*((?:[A-Za-z]+ )*[Ss]upersed[a-z]*(?: by)?):\*\*"

    def forms_in_register(self):
        _mod, bodies = entries()
        found = set()
        for body in bodies.values():
            found.update(re.findall(self.FORM, body, re.M))
        return found

    def test_the_scan_found_forms(self):
        """INV-265 -- an empty form set satisfies both comparisons below."""
        self.assertGreaterEqual(
            len(self.forms_in_register()), 2,
            "fewer than two marker forms parsed from %s; the pattern has drifted and the "
            "checks below prove nothing" % INVARIANTS)

    def test_no_unknown_marker_form_ships(self):
        unknown = sorted(self.forms_in_register() - set(self.KNOWN_FORMS))
        self.assertEqual(
            [], unknown,
            "supersession marker form(s) used in %s that this guard does not know: %s. Adding a "
            "form changes the register's syntax: decide whether it affects an entry's status, "
            "and add it here"
            % (INVARIANTS, ", ".join(unknown)))


if __name__ == "__main__":
    unittest.main()
