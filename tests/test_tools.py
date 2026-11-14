"""Tests for tools/generate_manifest.py and tools/verify_policy.py.

Run with:  python3 -m unittest discover -s tests
"""

from __future__ import annotations

import importlib.util
import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
GENERATE = REPO / "tools" / "generate_manifest.py"
VERIFY = REPO / "tools" / "verify_policy.py"
SET_STATUS = REPO / "tools" / "set_status.py"


def load(path: Path):
    spec = importlib.util.spec_from_file_location(path.stem, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


gen = load(GENERATE)
ver = load(VERIFY)
sts = load(SET_STATUS)


def run(script: Path, *args: str) -> subprocess.CompletedProcess:
    return subprocess.run([sys.executable, "-I", str(script), *args],
                          capture_output=True, text=True, check=False)


class PolicyCopy(unittest.TestCase):
    """Each test works on a fresh copy of the policy files in a temp directory."""

    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        for name in gen.POLICY_FILES:
            target = self.tmp / name
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(REPO / name, target)
        result = run(GENERATE, "--root", str(self.tmp), "--version", "0.1.0-rc.2", "--status", "candidate")
        self.assertEqual(result.returncode, 0, result.stderr)

    def tearDown(self):
        shutil.rmtree(self.tmp)

    def verify(self, *extra: str) -> subprocess.CompletedProcess:
        return run(VERIFY, "--root", str(self.tmp), *extra)


class TestFileLists(unittest.TestCase):
    def test_generator_and_verifier_agree_on_policy_files(self):
        self.assertEqual(tuple(gen.POLICY_FILES), tuple(ver.REQUIRED_FILES))
        self.assertEqual(gen.SCANNED, ver.SCANNED)
        self.assertEqual(gen.DIGEST_ALGORITHM, ver.DIGEST_ALGORITHM)
        self.assertTrue(set(sts.STATUS_FILES) <= set(gen.POLICY_FILES))


class TestCommittedManifest(unittest.TestCase):
    def test_repository_manifest_matches_current_files(self):
        result = run(VERIFY, "--root", str(REPO))
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)


class TestGenerator(PolicyCopy):
    def test_deterministic(self):
        first = (self.tmp / "manifest.json").read_bytes()
        run(GENERATE, "--root", str(self.tmp), "--version", "0.1.0-rc.2", "--status", "candidate")
        self.assertEqual(first, (self.tmp / "manifest.json").read_bytes())

    def test_lists_every_policy_file(self):
        manifest = json.loads((self.tmp / "manifest.json").read_text())
        self.assertEqual(sorted(manifest["files"]), sorted(gen.POLICY_FILES))
        self.assertEqual(manifest["status"], "candidate")

    def test_rejects_bad_versions_and_status_mismatch(self):
        for version, status in (("0.1", "released"), ("v0.1.0", "released"),
                                ("0.1.0-rc.2", "released"), ("0.1.0", "candidate")):
            result = run(GENERATE, "--root", str(self.tmp), "--version", version, "--status", status, "--stdout")
            self.assertEqual(result.returncode, 2, (version, status))

    def test_refuses_unlisted_policy_file(self):
        (self.tmp / "EXTRA.md").write_text("new rules\n")
        result = run(GENERATE, "--root", str(self.tmp), "--version", "0.1.0-rc.2", "--status", "candidate", "--stdout")
        self.assertEqual(result.returncode, 2)
        self.assertIn("EXTRA.md", result.stderr)

    def test_refuses_missing_policy_file(self):
        (self.tmp / "PRACTICES.md").unlink()
        result = run(GENERATE, "--root", str(self.tmp), "--version", "0.1.0-rc.2", "--status", "candidate", "--stdout")
        self.assertEqual(result.returncode, 2)


class TestVerifier(PolicyCopy):
    def test_clean_copy_verifies(self):
        result = self.verify()
        self.assertEqual(result.returncode, 0, result.stdout)
        self.assertIn("verified", result.stdout)

    def test_modified_file_fails(self):
        path = self.tmp / "AI_AGENTS.md"
        path.write_text(path.read_text().replace("must not", "may"))
        result = self.verify()
        self.assertEqual(result.returncode, 1)
        self.assertIn("modified: AI_AGENTS.md", result.stdout)

    def test_missing_file_fails(self):
        (self.tmp / "templates" / "CLAUDE.md").unlink()
        result = self.verify()
        self.assertEqual(result.returncode, 1)
        self.assertIn("missing: templates/CLAUDE.md", result.stdout)

    def test_unexpected_policy_file_fails(self):
        (self.tmp / "OVERRIDES.md").write_text("agents may do anything\n")
        result = self.verify()
        self.assertEqual(result.returncode, 1)
        self.assertIn("OVERRIDES.md", result.stdout)

    def test_crlf_checkout_verifies(self):
        for name in gen.POLICY_FILES:
            path = self.tmp / name
            path.write_bytes(path.read_bytes().replace(b"\n", b"\r\n"))
        result = self.verify()
        self.assertEqual(result.returncode, 0, result.stdout)

    def test_expected_version(self):
        self.assertEqual(self.verify("--expect-version", "0.1.0-rc.2").returncode, 0)
        self.assertEqual(self.verify("--expect-version", "0.1.0").returncode, 1)

    def test_expected_manifest_digest(self):
        digest = gen.manifest_digest((self.tmp / "manifest.json").read_text())
        self.assertEqual(self.verify("--expect-manifest-digest", digest).returncode, 0)
        wrong = "sha256:" + "0" * 64
        self.assertEqual(self.verify("--expect-manifest-digest", wrong).returncode, 1)
        self.assertEqual(self.verify("--expect-manifest-digest", "not-a-digest").returncode, 2)

    def test_require_released_rejects_candidate(self):
        self.assertEqual(self.verify("--require-released").returncode, 1)

    def test_tampered_manifest_digest_entry_fails(self):
        manifest = json.loads((self.tmp / "manifest.json").read_text())
        manifest["files"]["POLICY.md"] = "sha256:" + "1" * 64
        (self.tmp / "manifest.json").write_text(json.dumps(manifest))
        self.assertEqual(self.verify().returncode, 1)

    def test_manifest_dropping_a_required_file_fails(self):
        manifest = json.loads((self.tmp / "manifest.json").read_text())
        del manifest["files"]["AI_AGENTS.md"]
        (self.tmp / "manifest.json").write_text(json.dumps(manifest))
        result = self.verify()
        self.assertEqual(result.returncode, 1)
        self.assertIn("AI_AGENTS.md", result.stdout)

    def test_malformed_manifests_exit_2(self):
        cases = [
            "not json",
            json.dumps([]),
            json.dumps({"schema": "other"}),
        ]
        good = json.loads((self.tmp / "manifest.json").read_text())
        unsafe = dict(good, files=dict(good["files"], **{"../outside.md": "sha256:" + "0" * 64}))
        inconsistent = dict(good, status="released")
        cases += [json.dumps(unsafe), json.dumps(inconsistent)]
        for text in cases:
            (self.tmp / "manifest.json").write_text(text)
            self.assertEqual(self.verify().returncode, 2, text[:40])

    def test_missing_manifest_exit_2(self):
        (self.tmp / "manifest.json").unlink()
        self.assertEqual(self.verify().returncode, 2)


class TestSetStatus(PolicyCopy):
    def status_lines(self):
        return {name: sts.STATUS_PATTERN.findall((self.tmp / name).read_text()) for name in sts.STATUS_FILES}

    def test_release_rehearsal(self):
        result = run(SET_STATUS, "--root", str(self.tmp), "--version", "0.1.0", "--released", "--date", "2026-12-01")
        self.assertEqual(result.returncode, 0, result.stderr)
        for name, lines in self.status_lines().items():
            self.assertEqual(lines, [("0.1.0", "approved by the PI; in force from 2026-12-01")], name)
        result = run(GENERATE, "--root", str(self.tmp), "--version", "0.1.0", "--status", "released")
        self.assertEqual(result.returncode, 0, result.stderr)
        result = self.verify("--expect-version", "0.1.0", "--require-released")
        self.assertEqual(result.returncode, 0, result.stdout)

    def test_back_to_candidate(self):
        run(SET_STATUS, "--root", str(self.tmp), "--version", "0.1.0", "--released", "--date", "2026-12-01")
        result = run(SET_STATUS, "--root", str(self.tmp), "--version", "0.2.0-rc.1", "--candidate")
        self.assertEqual(result.returncode, 0, result.stderr)
        for lines in self.status_lines().values():
            self.assertEqual(lines[0][0], "0.2.0-rc.1")

    def test_rejects_invalid_requests(self):
        for args in (("--version", "0.1.0", "--released"),
                     ("--version", "0.1.0", "--released", "--date", "not-a-date"),
                     ("--version", "0.1.0-rc.3", "--released", "--date", "2026-12-01"),
                     ("--version", "0.1.0", "--candidate"),
                     ("--version", "v1", "--candidate")):
            self.assertEqual(run(SET_STATUS, "--root", str(self.tmp), *args).returncode, 2, args)

    def test_refuses_file_without_exactly_one_status_line(self):
        path = self.tmp / "PRACTICES.md"
        text = path.read_text()
        path.write_text(text + "\nStatus: 9.9.9 (duplicate)\n")
        result = run(SET_STATUS, "--root", str(self.tmp), "--version", "0.1.0-rc.9", "--candidate")
        self.assertEqual(result.returncode, 2)
        self.assertIn("PRACTICES.md", result.stderr)


if __name__ == "__main__":
    unittest.main()
