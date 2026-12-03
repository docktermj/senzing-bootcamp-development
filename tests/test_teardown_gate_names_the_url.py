"""The visualization teardown gate names the URL the bootcamper was given at start (#87).

At the end of Query, Visualize, and Discover the guide asked "👉 Ready for me to stop the
visualization server?" without repeating the server's URL. The guide had last given it at step 3c,
before the whole Discover walkthrough, and the bootcamper stopped to report it: they cannot decide
whether to keep a server running that they cannot find. Neither the shared teardown contract nor
either module's gate asked for the URL; the contract said only that "the live URL goes dead".

**One rule, stated once (INV-300).** The contract, `visualization-api-reference.md` → "Server
lifetime" → "The teardown gate", carries an anchored passage (`#teardown-url`) that requires the
disclosure before the question, and the "no" / "not yet" reply, to name the URL given at start:
`http://localhost:<host_port>` when the module's server record holds a `host_port` (the container
route, where `port` is the container-side `8080`, INV-387), otherwise `http://localhost:<port>`,
and never a hard-coded default such as `8080`. The URL sits before the 👉 (INV-211). Module 7's
teardown and Truth Set visualization's Step 4 point at that passage, before the gate and in the
"no" reply, and restate none of it.

So the checks are:

- `contract_problems`: the passage exists inside "The teardown gate", before the first gate
  question, and carries every clause; the contract's own "no" / "not yet" paragraph links it;
- `module_problems`: each module's teardown links the passage before its gate, with its own server
  record named beside the link, and again in its "no" reply; its pinned question is unchanged and
  is the last thing on its line (INV-056, INV-211); and the teardown restates no clause the
  contract owns.

Each check is a pure function over the shipped text, so each runs on a mutated copy as its negative
control and must report the clause it targets. Phrases are matched with `_wrapped_text`
(INV-346), so a re-flow cannot turn the guard red and a wrapped regression cannot turn it green.

⚠️ It reads the shipped prose; it **cannot** establish that a live guide reads the right port from
the checkpoint, or that the server still answers there. Repeating the recorded URL as is, without a
probe, is the issue's stated scope.

Establishes no invariant: the issue scopes one out, and the rule applies INV-211, INV-387 and
INV-300.

Stdlib only; shipped files are read as text, never imported (INV-108).

Source issue: #87.

Run:  python3 -m unittest discover -s tests
"""

import re
import unittest
from pathlib import Path

from _wrapped_text import collapsed_blocks, collapsed_items

REPO = Path(__file__).resolve().parent.parent
SKILLS = REPO / "source" / "skills"
CONTRACT = SKILLS / "module-03b-truthset-visualization" / "visualization-api-reference.md"
TRUTHSET_CLOSE = SKILLS / "module-03b-truthset-visualization" / "phase2-close.md"
MODULE7 = SKILLS / "module-07-query-visualize-discover" / "phase1-query-visualize.md"

ANCHOR = '<a id="teardown-url"></a>'
LINK = "visualization-api-reference.md#teardown-url"
GATE_START = "**The teardown gate.**"
POINTER = "\U0001f449"

#: Each clause the contract's passage must carry, by name.
CLAUSES = (
    ("the host_port URL on the container route, the port URL otherwise",
     r"`http://localhost:<host_port>` when [^.]*?`host_port`[^.]*?otherwise "
     r"`http://localhost:<port>`"),
    ("no hard-coded default", r"\bNever\b[^.]*\bhard-coded default such as `8080`"),
    ("the Module 7 record", r"`m7_visualizations`"),
    ("the Truth Set record", r"`truthset_visualization\.checks\.web_service`"),
    ("the no / not yet reply", r'"no" / "not yet" reply'),
    ("before the pointer", r"before the " + POINTER + r"[^.]*never after it"),
    ("the URL given at start", r"URL the bootcamper was given when the server started"),
    ("INV-211", r"\bINV-211\b"),
    ("INV-387", r"\bINV-387\b"),
)

#: Clauses only the contract states; a module that carries one has made a second copy.
CONTRACT_ONLY = (
    r"`http://localhost:<host_port>`",
    r"hard-coded default",
    r"`http://localhost:<port>`",
)

#: Per module: its teardown section, its pinned gate, its server record, and its "no" reply.
MODULES = {
    "module7": {
        "path": MODULE7,
        "heading": "## Visualization server teardown",
        "gate": "> " + POINTER + " **Ready for me to stop the visualization server?**",
        "record": "`m7_visualizations`",
        "no_reply": "**No or not yet:**",
    },
    "truthset": {
        "path": TRUTHSET_CLOSE,
        "heading": "## Step 4: Cleanup",
        "gate": "> " + POINTER
                + " **Ready for me to stop the visualization server and clean up the Truth Set"
                  " data?**",
        "record": "`web_service`",
        "no_reply": '**On "no" or "not yet":**',
    },
}


def read(path):
    return path.read_text(encoding="utf-8")


def _block_with(text, needle):
    """The collapsed block holding ``needle``, or None."""
    for flat, _origin in collapsed_blocks(text):
        if needle in flat:
            return flat
    return None


def contract_problems(text):
    """Each clause of the teardown-URL rule the contract lost, by name."""
    lines = text.splitlines()
    if ANCHOR not in text:
        return ["the contract has no %s passage" % ANCHOR]
    anchor_at = next(i for i, line in enumerate(lines) if ANCHOR in line)
    gate_at = next((i for i, line in enumerate(lines) if GATE_START in line), None)
    first_question = next((i for i, line in enumerate(lines)
                           if POINTER in line and "Ready for me to stop" in line), None)
    problems = []
    if gate_at is None or first_question is None or not gate_at < anchor_at < first_question:
        problems.append("the passage is not inside the teardown gate, before its questions")
    passage = _block_with(text, ANCHOR)
    for name, pattern in CLAUSES:
        if not re.search(pattern, passage):
            problems.append("the passage lost a clause (%s)" % name)
    no_reply = _block_with(text, '**On "no" or "not yet":**')
    if no_reply is None or "(#teardown-url)" not in no_reply:
        problems.append('the contract\'s "no" / "not yet" paragraph does not link the passage')
    return problems


def _section(text, heading):
    """The lines of ``text`` from ``heading`` to the next level-2 heading."""
    lines = text.splitlines()
    start = next((i for i, line in enumerate(lines) if line.startswith(heading)), None)
    if start is None:
        return None
    end = next((i for i in range(start + 1, len(lines)) if lines[i].startswith("## ")),
               len(lines))
    return lines[start:end]


def module_problems(name, text):
    """Each way a module's teardown stopped pointing at the rule, or restated it."""
    spec = MODULES[name]
    section = _section(text, spec["heading"])
    if section is None:
        return ["%s: the teardown section %r moved" % (name, spec["heading"])]
    gates = [i for i, line in enumerate(section) if line.strip() == spec["gate"]]
    if len(gates) != 1:
        return ["%s: the pinned teardown question is not there word for word, once, and "
                "alone on its line" % name]
    before = "\n".join(section[:gates[0]])
    after = "\n".join(section[gates[0] + 1:])
    problems = []
    if not any(LINK in flat and spec["record"] in flat for flat, _ in collapsed_blocks(before)):
        problems.append("%s: the disclosure before the gate does not link the rule beside %s"
                        % (name, spec["record"]))
    reply = next((flat for flat, _ in collapsed_items(after) if spec["no_reply"] in flat), None)
    if reply is None:
        problems.append("%s: the \"no\" reply moved" % name)
    elif LINK not in reply:
        problems.append("%s: the \"no\" reply does not name the URL by the rule" % name)
    whole = "\n".join(section)
    for pattern in CONTRACT_ONLY:
        if re.search(pattern, whole):
            problems.append("%s restates the rule (%s)" % (name, pattern))
    return problems


class TheContractStatesTheRule(unittest.TestCase):
    def setUp(self):
        self.text = read(CONTRACT)

    def test_the_contract_states_every_clause(self):
        self.assertEqual([], contract_problems(self.text))

    def test_losing_the_anchor_is_caught(self):
        broken = self.text.replace(ANCHOR, "")
        self.assertEqual(["the contract has no %s passage" % ANCHOR], contract_problems(broken))

    def test_losing_the_host_port_choice_is_caught(self):
        passage = _block_with(self.text, ANCHOR)
        self.assertIsNotNone(passage)
        broken = self.text.replace("`http://localhost:<host_port>` when that record",
                                   "`http://localhost:<port>` when that record")
        self.assertNotEqual(self.text, broken, "the host_port clause moved: retarget this test")
        self.assertIn("the passage lost a clause (the host_port URL on the container route, "
                      "the port URL otherwise)", contract_problems(broken))

    def test_allowing_a_default_port_is_caught(self):
        broken = self.text.replace("Never\nput a hard-coded default", "You may\nput a default")
        self.assertNotEqual(self.text, broken, "the default clause moved: retarget this test")
        self.assertIn("the passage lost a clause (no hard-coded default)",
                      contract_problems(broken))

    def test_dropping_the_no_reply_is_caught(self):
        broken = self.text.replace('and again in the "no" / "not yet" reply', "")
        self.assertNotEqual(self.text, broken, "the reply clause moved: retarget this test")
        self.assertIn("the passage lost a clause (the no / not yet reply)",
                      contract_problems(broken))

    def test_the_contract_no_paragraph_losing_its_link_is_caught(self):
        broken = self.text.replace("([named as above](#teardown-url))", "")
        self.assertNotEqual(self.text, broken, "the no-paragraph link moved: retarget this test")
        self.assertIn('the contract\'s "no" / "not yet" paragraph does not link the passage',
                      contract_problems(broken))

    def test_moving_the_passage_after_the_questions_is_caught(self):
        lines = self.text.splitlines()
        anchor_at = next(i for i, line in enumerate(lines) if ANCHOR in line)
        moved = lines[:anchor_at] + lines[anchor_at + 1:]
        moved.append(ANCHOR)
        self.assertIn("the passage is not inside the teardown gate, before its questions",
                      contract_problems("\n".join(moved)))


class EachModulePointsAtTheRule(unittest.TestCase):
    def setUp(self):
        self.texts = {name: read(spec["path"]) for name, spec in MODULES.items()}

    def test_each_module_points_at_the_rule(self):
        for name, text in self.texts.items():
            with self.subTest(module=name):
                self.assertEqual([], module_problems(name, text))

    def _broken(self, name, old, new, count=1):
        text = self.texts[name]
        self.assertGreaterEqual(text.count(old), count, "%r moved: retarget this test" % old)
        return text.replace(old, new, count)

    def test_dropping_the_link_before_the_gate_is_caught(self):
        for name in MODULES:
            with self.subTest(module=name):
                text = self.texts[name]
                gate = text.index(MODULES[name]["gate"])
                head = text[:gate].replace(LINK, "visualization-api-reference.md")
                self.assertNotEqual(text[:gate], head, "the link moved: retarget this test")
                broken = head + text[gate:]
                self.assertIn("%s: the disclosure before the gate does not link the rule beside "
                              "%s" % (name, MODULES[name]["record"]),
                              module_problems(name, broken))

    def test_dropping_the_link_in_the_no_reply_is_caught(self):
        for name in MODULES:
            with self.subTest(module=name):
                text = self.texts[name]
                gate = text.index(MODULES[name]["gate"])
                tail = text[gate:].replace(LINK, "visualization-api-reference.md", 1)
                self.assertIn("%s: the \"no\" reply does not name the URL by the rule" % name,
                              module_problems(name, text[:gate] + tail))

    def test_rewording_the_pinned_question_is_caught(self):
        for name in MODULES:
            with self.subTest(module=name):
                gate = MODULES[name]["gate"]
                broken = self._broken(name, gate, gate.replace("Ready for me", "Shall I"))
                self.assertEqual(["%s: the pinned teardown question is not there word for "
                                  "word, once, and alone on its line" % name],
                                 module_problems(name, broken))

    def test_putting_the_url_after_the_pointer_is_caught(self):
        for name in MODULES:
            with self.subTest(module=name):
                gate = MODULES[name]["gate"]
                broken = self._broken(name, gate, gate + " It is at http://localhost:8080.")
                self.assertEqual(["%s: the pinned teardown question is not there word for "
                                  "word, once, and alone on its line" % name],
                                 module_problems(name, broken))

    def test_restating_the_rule_is_caught(self):
        for name in MODULES:
            with self.subTest(module=name):
                gate = MODULES[name]["gate"]
                broken = self._broken(
                    name, gate,
                    "Use `http://localhost:<host_port>`, never a hard-coded default.\n\n" + gate)
                problems = module_problems(name, broken)
                self.assertIn("%s restates the rule (%s)" % (name, CONTRACT_ONLY[0]), problems)
                self.assertIn("%s restates the rule (%s)" % (name, CONTRACT_ONLY[1]), problems)


if __name__ == "__main__":
    unittest.main()
