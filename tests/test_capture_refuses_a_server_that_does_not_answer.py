"""A `--url` capture of a server that does not answer writes no PNG and exits 2 (#127).

Enforces **INV-471**, registered by the maintainer 2026-12-04. ⚠️ It runs the helper against local
fake servers and reads the capture step as text; it **cannot** establish that a live guide falls
back to the snapshot.

On a real Mac (#114) the capture ran against `http://localhost:8080` while nothing was
listening there: the server had exited at start. The helper still exited 0 and printed six tab
PNG paths, because headless Chrome writes a PNG of its own error page and the Chrome CLI
backend counts any written PNG as a capture. The recap and the graduation video could then
carry pictures of a browser error under the results app's tab names.

The helper now sends one HTTP request to the (already local-checked, INV-091) URL before any
backend runs. No answer (connection refused, reset, a timeout, or no HTTP response at all)
means no PNG, a message naming the URL and the failure, and exit 2, which callers already
handle. Any HTTP response, 4xx and 5xx included, counts as answering. `--html` never checks.
`module-completion.md` gives this exit-2 reason its own response: re-run against the `--html`
snapshot, and skip screenshots only if that also exits non-zero. Since #147 no shipped `.md` may
say this case loses every image: the snapshot still shows every tab, and only the live Search /
Probe results are lost.

Every server here binds 127.0.0.1 on a port the OS picks, and nothing leaves the machine.

Run:  python3 -m unittest discover -s tests
"""
import contextlib
import http.server
import importlib.util
import io
import json
import re
import shutil
import socket
import tempfile
import threading
import time
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
SCRIPT = REPO_ROOT / "source" / "scripts" / "capture_screenshots.py"
COMPLETION = (REPO_ROOT / "source" / "skills" / "bootcamp-onboarding"
              / "module-completion.md")


def load_module():
    spec = importlib.util.spec_from_file_location("capture_answer_mod", SCRIPT)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def free_port():
    """A port on 127.0.0.1 that nothing is listening on once this returns."""
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        sock.bind(("127.0.0.1", 0))
        return sock.getsockname()[1]


class _Server:
    """A 127.0.0.1 stub answering every GET with `status`, counting the requests."""

    def __init__(self, status, headers=()):
        self.requests = []
        outer = self

        class Handler(http.server.BaseHTTPRequestHandler):
            def do_GET(self):
                outer.requests.append(self.path)
                body = b"<html><body>error</body></html>"
                self.send_response(status)
                for name, value in headers:
                    self.send_header(name, value)
                self.send_header("Content-Type", "text/html")
                self.send_header("Content-Length", str(len(body)))
                self.end_headers()
                self.wfile.write(body)

            def log_message(self, *args):
                pass

        self.httpd = http.server.HTTPServer(("127.0.0.1", 0), Handler)
        self.url = "http://127.0.0.1:%d/" % self.httpd.server_address[1]

    def __enter__(self):
        self.thread = threading.Thread(target=self.httpd.serve_forever, daemon=True)
        self.thread.start()
        return self

    def __exit__(self, *exc):
        self.httpd.shutdown()
        self.httpd.server_close()
        self.thread.join(timeout=5)


class _Silent:
    """A 127.0.0.1 socket that accepts connections and never says anything."""

    def __enter__(self):
        self.sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self.sock.bind(("127.0.0.1", 0))
        self.sock.listen(4)
        self.url = "http://127.0.0.1:%d/" % self.sock.getsockname()[1]
        return self

    def __exit__(self, *exc):
        self.sock.close()


class _Hangup:
    """A 127.0.0.1 socket that accepts a connection, reads the request, and closes."""

    def __enter__(self):
        self.sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self.sock.bind(("127.0.0.1", 0))
        self.sock.listen(4)
        self.url = "http://127.0.0.1:%d/" % self.sock.getsockname()[1]
        self.thread = threading.Thread(target=self._serve_one, daemon=True)
        self.thread.start()
        return self

    def _serve_one(self):
        with contextlib.suppress(OSError):
            conn, _ = self.sock.accept()
            with conn:
                conn.recv(4096)

    def __exit__(self, *exc):
        self.sock.close()
        self.thread.join(timeout=5)


def run_main(module, argv, backend):
    """Drive main() with one fake backend in place of the real ones; return (rc, stderr)."""
    original = module._BACKENDS
    module._BACKENDS = (backend,)
    err = io.StringIO()
    try:
        with contextlib.redirect_stderr(err), contextlib.redirect_stdout(io.StringIO()):
            rc = module.main(argv)
    finally:
        module._BACKENDS = original
    return rc, err.getvalue()


class _Backend:
    """Records each call and writes a distinct PNG, the way a working backend would."""

    def __init__(self):
        self.calls = []

    def __call__(self, url, out):
        self.calls.append(url)
        Path(out).write_bytes(b"PNG-%d" % len(self.calls))
        return True


def pngs(out_dir):
    return sorted(p.name for p in Path(out_dir).glob("*.png"))


class AServerThatDoesNotAnswerIsNotCaptured(unittest.TestCase):
    """The #114 case: nothing listening on the port."""

    def setUp(self):
        self.module = load_module()
        self.backend = _Backend()
        self.out = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, self.out, ignore_errors=True)
        self.url = "http://127.0.0.1:%d/" % free_port()
        self.rc, self.err = run_main(
            self.module,
            ["--url", self.url, "--out-dir", self.out, "--name", "results",
             "--tabs", "graph,stats"],
            self.backend,
        )

    def test_it_exits_2(self):
        self.assertEqual(2, self.rc, self.err)

    def test_it_writes_no_png_and_runs_no_backend(self):
        self.assertEqual([], pngs(self.out))
        self.assertEqual([], self.backend.calls,
                         "a backend ran against a server that did not answer; headless "
                         "Chrome would have saved its error page under the tab's name")

    def test_the_message_names_the_url_and_the_failure(self):
        self.assertIn(self.url, self.err)
        self.assertIn("did not answer", self.err)
        self.assertIn("connection refused", self.err)
        self.assertNotIn("No headless screenshot capability", self.err)

    def test_the_manifest_records_the_actual_reason(self):
        manifest = json.loads(
            self.module.manifest_path(Path(self.out), "results").read_text(encoding="utf-8")
        )
        self.assertEqual([], manifest["captured"])
        self.assertEqual(["graph", "stats"], [e["tab"] for e in manifest["failed"]])
        for entry in manifest["failed"]:
            self.assertIn("did not answer", entry["reason"])
            self.assertIn("connection refused", entry["reason"])


class AnyHttpResponseCountsAsAnswering(unittest.TestCase):
    """The other half: a guard that refuses a running server certifies nothing."""

    def test_a_server_answering_500_is_still_captured(self):
        module = load_module()
        backend = _Backend()
        with _Server(500) as server, tempfile.TemporaryDirectory() as out:
            rc, err = run_main(
                module,
                ["--url", server.url, "--out-dir", out, "--name", "results",
                 "--tabs", "graph,stats"],
                backend,
            )
            self.assertEqual(0, rc, err)
            self.assertNotIn("did not answer", err)
            self.assertTrue(backend.calls, "a server answering 500 never reached a backend")
            self.assertTrue(pngs(out))

    def test_4xx_5xx_and_a_redirect_are_all_answers(self):
        module = load_module()
        for status, headers in ((404, ()), (500, ()), (503, ()),
                                (302, (("Location", "http://example.invalid/"),))):
            with self.subTest(status=status), _Server(status, headers) as server:
                self.assertEqual("", module._server_not_answering(server.url))
                self.assertEqual(1, len(server.requests))

    def test_the_check_runs_once_not_per_tab(self):
        module = load_module()
        calls = []
        real = module._server_not_answering

        def counting(url, *args, **kwargs):
            calls.append(url)
            return real(url, *args, **kwargs)

        module._server_not_answering = counting
        with _Server(500) as server, tempfile.TemporaryDirectory() as out:
            rc, err = run_main(
                module,
                ["--url", server.url, "--out-dir", out, "--name", "results",
                 "--tabs", "graph,stats,probe"],
                _Backend(),
            )
            self.assertEqual(0, rc, err)
        self.assertEqual(1, len(calls), calls)


class EachKindOfSilenceIsNotAnswering(unittest.TestCase):
    def setUp(self):
        self.module = load_module()

    def test_connection_refused(self):
        url = "http://127.0.0.1:%d/" % free_port()
        self.assertEqual("connection refused", self.module._server_not_answering(url))

    def test_a_server_that_never_responds_times_out(self):
        with _Silent() as silent:
            started = time.monotonic()
            reason = self.module._server_not_answering(silent.url, timeout=0.5)
            self.assertLess(time.monotonic() - started, 5)
        self.assertEqual("no answer within 0.5 seconds", reason)

    def test_a_connection_closed_without_a_response(self):
        with _Hangup() as hangup:
            reason = self.module._server_not_answering(hangup.url, timeout=5)
        self.assertTrue(reason, "a hang-up with no status line was read as an answer")

    def test_the_default_timeout_is_5_seconds(self):
        self.assertEqual(5, self.module._ANSWER_TIMEOUT_S)

    def test_a_remote_url_is_refused_before_anything_is_sent(self):
        """INV-091: the check itself never reaches a non-local host."""
        with self.assertRaises(ValueError):
            self.module._server_not_answering("http://example.invalid/")


class HtmlCapturesMakeNoCheck(unittest.TestCase):
    def test_an_html_capture_never_calls_the_check(self):
        module = load_module()
        calls = []
        module._server_not_answering = lambda *a, **k: calls.append(a) or "refused"
        with tempfile.TemporaryDirectory() as out:
            page = Path(out) / "page.html"
            page.write_text("<html><body><h1>A report</h1></body></html>", encoding="utf-8")
            rc, err = run_main(
                module,
                ["--html", str(page), "--out-dir", out, "--name", "report", "--single"],
                _Backend(),
            )
            self.assertEqual(0, rc, err)
        self.assertEqual([], calls)


class TheCaptureStepFallsBackToTheSnapshot(unittest.TestCase):
    """`module-completion.md` names the fourth exit-2 reason and gives it its own response."""

    def setUp(self):
        self.text = COMPLETION.read_text(encoding="utf-8")
        start = self.text.index("Two non-zero exits")
        self.block = self.text[start:start + 4000]

    def test_the_server_did_not_answer_is_a_fourth_exit_two_reason(self):
        self.assertIn("A fourth exit-2 reason: the server did not answer", self.block)
        # The three reasons before it, and the do-not-install rule, are kept as they were.
        self.assertIn("Read which of the three reasons it gave",
                      re.sub(r"\s+", " ", self.block.replace("**", "")))

    def test_its_response_is_the_html_snapshot_then_skip(self):
        self.assertRegex(
            self.block,
            r"(?s)the server did not answer\*\*.{0,200}re-run the same capture against "
            r"the standalone snapshot.{0,80}`--html`.{0,200}Skip screenshots only if that "
            r"run also exits non-zero",
        )

    def test_the_text_names_no_assistant(self):
        self.assertIsNone(
            re.search(r"(?i)\b(claude|copilot|kiro|chatgpt|antigravity)\b", self.block),
            "source text names no assistant; use a host value where assistants differ",
        )

    def test_the_exit_two_heading_does_not_skip_for_every_reason(self):
        """#147: the heading opened with "skip screenshots", which the fourth reason contradicts."""
        flat = re.sub(r"\s+", " ", self.block.replace("**", ""))
        heading = flat[flat.index("exit 2 — nothing was captured"):]
        heading = heading[:heading.index("Read which of the three reasons")]
        self.assertNotRegex(heading, r"^exit 2 — nothing was captured\s*:\s*skip screenshots")
        self.assertIn("fourth", heading,
                      "the exit-2 heading must say the fourth reason has its own response")


#: A sentence saying the server did not answer (INV-471's exit-2 reason).
NOT_ANSWERING = re.compile(
    r"(?i)nothing (?:is|was) listening|(?:did|does) not answer|not answering"
    r"|(?:wrong|dead)[ -]port"
)
#: A sentence saying every image is lost, which INV-471's `--html` re-run makes untrue.
TOTAL_LOSS = re.compile(
    r"(?i)\blos(?:e|es|t|ing) every (?:image|screenshot)|\ball (?:the )?(?:images|screenshots)\b"
    r"|\bevery screenshot\b"
)


def sentences(text):
    """Split markdown prose into sentences; emphasis and line breaks are not boundaries."""
    flat = re.sub(r"\s+", " ", text.replace("**", ""))
    return re.split(r"(?<=[.!?])\s+(?=[A-Z⛔⚠`(\[])", flat)


class NoCaptureSiteLosesEveryImageToADeadServer(unittest.TestCase):
    """#147: a server that did not answer still leaves the `--html` snapshot (INV-471, INV-300).

    ⚠️ Scanned across every shipped `.md`, not pinned to the module 3b line that had the defect:
    the same overstatement can be written again at any capture site.
    """

    def test_no_sentence_pairs_a_dead_server_with_a_total_loss(self):
        bad = []
        for path in sorted((REPO_ROOT / "source").rglob("*.md")):
            for sentence in sentences(path.read_text(encoding="utf-8")):
                if NOT_ANSWERING.search(sentence) and TOTAL_LOSS.search(sentence):
                    bad.append("%s: %s" % (path.relative_to(REPO_ROOT), sentence[:240]))
        self.assertEqual(
            [], bad,
            "a server that did not answer exits 2 and the capture re-runs against the `--html` "
            "snapshot (INV-471); only the live-only Search / Probe results are lost",
        )

    def test_the_scan_catches_the_wording_it_exists_for(self):
        """Guard the guard: the #147 sentence, and its variants, are flagged."""
        for text in (
            "Capturing from a port nothing is listening on exits 2 and loses every image for "
            "this module, and those images cannot be re-taken after teardown.",
            "If the server did not answer, all images are gone.",
            "A dead port loses every screenshot for the module.",
        ):
            with self.subTest(text=text):
                (sentence,) = sentences(text)
                self.assertTrue(NOT_ANSWERING.search(sentence) and TOTAL_LOSS.search(sentence))

    def test_module_3b_sends_a_dead_server_to_the_snapshot(self):
        text = (REPO_ROOT / "source" / "skills" / "module-03b-truthset-visualization"
                / "phase1-visualization.md").read_text(encoding="utf-8")
        hits = [s for s in sentences(text) if NOT_ANSWERING.search(s)]
        self.assertTrue(hits, "module 3b no longer says what a port nothing answers on does")
        joined = " ".join(hits)
        self.assertIn("INV-471", joined)
        self.assertIn("--html", joined)
        self.assertIn("Search / Probe", joined)


if __name__ == "__main__":
    unittest.main()
