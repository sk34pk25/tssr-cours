"""No network: execute the secret-bearing workflow client against canned replies."""
import contextlib
import io
import json
import os
from pathlib import Path
import re
import textwrap
import unittest
from unittest import mock
import urllib.error

ROOT = Path(__file__).resolve().parents[1]
WORKFLOW = (ROOT / ".github/workflows/reconcile-publications.yml").read_text()
SCRIPT = textwrap.dedent(re.search(r"python - <<'PY'\n([\s\S]*?)          PY", WORKFLOW)[1])
ID = "11111111-1111-4111-8111-111111111111"


class ReconciliationWorkflowTests(unittest.TestCase):
    def test_abandoned_campaign_membership_matches_read_only_ui(self):
        pattern = r'"([0-9a-f-]{36})"'
        ui = (ROOT / 'docs/assets/javascripts/collaboration-campaign.js').read_text()
        server = (ROOT / 'supabase/functions/_shared/legacy-campaign.ts').read_text()
        self.assertEqual(set(re.findall(pattern, server)), set(re.findall(pattern, ui)))

    def run_client(self, results, dry_run="true", error=None):
        calls = []
        def urlopen(request, timeout):
            calls.append(json.loads(request.data))
            self.assertEqual(request.method, "POST")
            self.assertEqual(timeout, 60)
            if error:
                raise error
            return io.BytesIO(json.dumps(results[len(calls) - 1]).encode())
        output = io.StringIO()
        with mock.patch.dict(os.environ, {"WEBHOOK_URL": "https://example.invalid/status", "WEBHOOK_SECRET": "synthetic-only",
                                          "DRY_RUN": dry_run, "AFTER_ID": ""}, clear=True), \
                mock.patch("urllib.request.urlopen", side_effect=urlopen), contextlib.redirect_stdout(output):
            exec(compile(SCRIPT, "reconciliation-workflow", "exec"), {})
        self.assertNotIn("synthetic-only", output.getvalue())
        return calls, output.getvalue()

    def test_disabled_until_reviewed_cutover_and_no_untrusted_code(self):
        self.assertIn("vars.PUBLICATION_RECONCILIATION_ENABLED == 'true'", WORKFLOW)
        self.assertIn("github.ref == 'refs/heads/main'", WORKFLOW)
        self.assertIn("workflow_dispatch:", WORKFLOW)
        self.assertNotIn("schedule:", WORKFLOW)
        self.assertNotIn("workflow_run:", WORKFLOW)
        self.assertIn("cancel-in-progress: false", WORKFLOW)
        for forbidden in ["uses:", "contents: write", "actions: write", "pull_request_target:", "git push", "workflow run"]:
            self.assertNotIn(forbidden, WORKFLOW)

    def test_paginated_sweep_and_safe_default_manual_dry_run(self):
        calls, _ = self.run_client([
            {"ok": True, "results": [{"id": ID, "result": "SKIPPED", "reason": "INCOMPLETE"}], "next_cursor": ID},
            {"ok": True, "results": [], "next_cursor": None},
        ])
        self.assertEqual(calls, [
            {"action": "reconcile", "dry_run": True, "after_id": None},
            {"action": "reconcile", "dry_run": True, "after_id": ID},
        ])

    def test_only_manual_dry_run_can_run_before_cutover(self):
        self.assertIn("(vars.PUBLICATION_RECONCILIATION_ENABLED == 'true' ||", WORKFLOW)
        self.assertIn("(github.event_name == 'workflow_dispatch' && inputs.dry_run == true))", WORKFLOW)
        calls, _ = self.run_client([{"ok": True, "results": [], "next_cursor": None}])
        self.assertTrue(calls[0]["dry_run"])

    def test_automatic_sweep_can_finalize_only_via_authenticated_handler(self):
        calls, _ = self.run_client([{"ok": True, "results": [], "next_cursor": None}], dry_run="false")
        self.assertFalse(calls[0]["dry_run"])

    def test_http_failure_never_prints_body_or_retries(self):
        with self.assertRaisesRegex(SystemExit, "RECONCILIATION_CHECK_FAILED_NO_RETRY"):
            self.run_client([], error=RuntimeError("sensitive body must not be echoed"))

    def failure_message(self, error=None, results=()):
        with self.assertRaises(SystemExit) as raised:
            self.run_client(list(results), error=error)
        return str(raised.exception)

    def http_error(self, status, body):
        return urllib.error.HTTPError("https://example.invalid/status", status, "synthetic-only", {},
                                      io.BytesIO(body.encode()))

    def test_http_failure_prints_status_and_allowlisted_code_only(self):
        for status, body, code in [
            (401, {"error": "Signature de publication invalide."}, "PUBLICATION_SIGNATURE_INVALID"),
            (400, {"error": "CANDIDATES_UNAVAILABLE"}, "CANDIDATES_UNAVAILABLE"),
            (400, {"error": "Bad credentials"}, "GITHUB_BAD_CREDENTIALS"),
            (503, {"error": "texte", "code": "COLLABORATION_MAINTENANCE"}, "COLLABORATION_MAINTENANCE"),
            (404, {"code": "NOT_FOUND", "message": "synthetic-only"}, "NOT_FOUND"),
            (400, {"error": "synthetic-only https://example.invalid/status"}, "UNKNOWN"),
            (400, {"error": "SYNTHETIC_UNLISTED_CODE"}, "UNKNOWN"),
            (500, {"code": ["synthetic-only"]}, "UNKNOWN"),
        ]:
            with self.subTest(status=status, code=code):
                self.assertEqual(self.failure_message(self.http_error(status, json.dumps(body))),
                                 f"RECONCILIATION_CHECK_FAILED_NO_RETRY http={status} code={code}")
        for body in ["<html>synthetic-only</html>", "", "[1]"]:
            with self.subTest(body=body):
                self.assertEqual(self.failure_message(self.http_error(502, body)),
                                 "RECONCILIATION_CHECK_FAILED_NO_RETRY http=502 code=UNKNOWN")

    def test_transport_failure_never_prints_exception_text(self):
        for error in [urllib.error.URLError("https://example.invalid/status"), TimeoutError("synthetic-only")]:
            with self.subTest(error=type(error).__name__):
                self.assertEqual(self.failure_message(error),
                                 "RECONCILIATION_CHECK_FAILED_NO_RETRY http=none code=NO_RESPONSE")

    def test_rejected_success_response_is_not_echoed(self):
        self.assertRegex(self.failure_message(results=[{"ok": False, "error": "synthetic-only"}]),
                         r"^RECONCILIATION_CHECK_FAILED_NO_RETRY http=\S+ code=(INVALID_RESPONSE|NO_RESPONSE)$")

    def test_every_server_proof_code_is_reportable(self):
        server = (ROOT / "supabase/functions/_shared/reconciliation.ts").read_text()
        proof_part = server.split("const results:")[0]  # later codes stay in per-row results
        codes = set(re.findall(r'requireProof\([\s\S]*?"([A-Z][A-Z_]+)"\);', proof_part))
        self.assertIn("CANDIDATES_UNAVAILABLE", codes)
        for code in codes:
            self.assertIn(code, SCRIPT)

    def test_duplicate_cursor_stops(self):
        with self.assertRaisesRegex(SystemExit, "INVALID_CONTINUATION"):
            self.run_client([{"ok": True, "next_cursor": ID}, {"ok": True, "next_cursor": ID}])

    def test_new_entrypoint_keeps_webhook_auth_before_dispatch(self):
        code = (ROOT / "supabase/functions/publication-status/index.ts").read_text()
        self.assertLess(code.index("constantTimeEqual(expected, provided)"), code.index('body.action === "reconcile"'))
        self.assertIn("Signature de publication invalide.", code)


if __name__ == "__main__":
    unittest.main()
