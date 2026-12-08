#!/usr/bin/env python3
"""Verify a local copy of the BMD Lab policy against its manifest, offline.

    python3 tools/verify_policy.py [--root PATH] [--expect-version X.Y.Z]
                                   [--expect-manifest-digest sha256:...]
                                   [--require-released]

Exit status:
  0  every policy file matches the manifest (and any stated expectations)
  1  verification failed: a file is modified, missing or unexpected, or the
     version / manifest digest differs from what was expected
  2  the manifest is missing or malformed, or the arguments are invalid

The check needs no network and no BMD service. It is meant to be run by people
and by AI agents at the start of a session (see templates/AGENTS.md).

Standard library only. This script deliberately does not import
generate_manifest.py, so that it can be copied and run on its own.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from pathlib import Path, PurePosixPath

SCHEMA = "bmd_policy.manifest"
SCHEMA_VERSION = 1
DIGEST_ALGORITHM = "sha256-lf"

REQUIRED_FILES = (
    "README.md",
    "POLICY.md",
    "AI_AGENTS.md",
    "PRACTICES.md",
    "DECISIONS.md",
    "CHANGELOG.md",
    "templates/AGENTS.md",
    "templates/CLAUDE.md",
    "LICENSE",
    "docs/RELEASING.md",
    "ONBOARDING.md",
    "docs/GUEST-CONNECTION.md",
)
SCANNED = (("", "*.md"), ("templates", "*"), ("docs", "*"))

DIGEST_PATTERN = re.compile(r"^sha256:[0-9a-f]{64}$")
VERSION_PATTERN = re.compile(r"^(0|[1-9]\d*)\.(0|[1-9]\d*)\.(0|[1-9]\d*)(-[0-9A-Za-z][0-9A-Za-z.-]*)?$")


class ManifestError(Exception):
    """The manifest is missing or malformed (exit status 2)."""


def lf_sha256(data: bytes) -> str:
    data = data.replace(b"\r\n", b"\n").replace(b"\r", b"\n")
    return "sha256:" + hashlib.sha256(data).hexdigest()


def load_manifest(root: Path) -> tuple[dict, str]:
    path = root / "manifest.json"
    if not path.is_file():
        raise ManifestError(f"manifest not found: {path}")
    raw = path.read_bytes()
    try:
        manifest = json.loads(raw.decode("utf-8"))
    except (UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise ManifestError(f"manifest is not valid JSON: {exc}") from None
    if not isinstance(manifest, dict):
        raise ManifestError("manifest must be a JSON object")
    expected_keys = {"schema", "schema_version", "policy_version", "status", "digest_algorithm", "files"}
    if set(manifest) != expected_keys:
        raise ManifestError(f"manifest keys must be exactly {sorted(expected_keys)}")
    if manifest["schema"] != SCHEMA or manifest["schema_version"] != SCHEMA_VERSION:
        raise ManifestError("unsupported manifest schema or schema version")
    if manifest["digest_algorithm"] != DIGEST_ALGORITHM:
        raise ManifestError("unsupported digest algorithm")
    if manifest["status"] not in ("candidate", "released"):
        raise ManifestError("status must be 'candidate' or 'released'")
    version = manifest["policy_version"]
    if not isinstance(version, str) or not VERSION_PATTERN.match(version):
        raise ManifestError("policy_version is not a semantic version")
    if (manifest["status"] == "released") == ("-" in version):
        raise ManifestError("status and pre-release version are inconsistent")
    files = manifest["files"]
    if not isinstance(files, dict) or not files:
        raise ManifestError("files must be a non-empty object")
    for name, digest in files.items():
        posix = PurePosixPath(name)
        if posix.is_absolute() or ".." in posix.parts or "\\" in name:
            raise ManifestError(f"unsafe path in manifest: {name!r}")
        if not isinstance(digest, str) or not DIGEST_PATTERN.match(digest):
            raise ManifestError(f"malformed digest for {name!r}")
    return manifest, lf_sha256(raw)


def verify(root: Path, expect_version: str | None = None, expect_manifest_digest: str | None = None,
           require_released: bool = False) -> tuple[list[str], dict, str]:
    """Return (problems, manifest, manifest_digest). Raises ManifestError."""
    manifest, digest = load_manifest(root)
    problems: list[str] = []
    files = manifest["files"]

    for name in REQUIRED_FILES:
        if name not in files:
            problems.append(f"required policy file not listed in manifest: {name}")
    for name in sorted(set(files) - set(REQUIRED_FILES)):
        problems.append(f"manifest lists a file that is not a policy file: {name}")

    for name, expected in sorted(files.items()):
        path = root / name
        if not path.is_file():
            problems.append(f"missing: {name}")
            continue
        actual = lf_sha256(path.read_bytes())
        if actual != expected:
            problems.append(f"modified: {name}")

    listed = set(files)
    for subdir, pattern in SCANNED:
        base = root / subdir if subdir else root
        if base.is_dir():
            for item in sorted(base.glob(pattern)):
                rel = item.relative_to(root).as_posix()
                if item.is_file() and rel not in listed:
                    problems.append(f"unexpected policy-like file not in manifest: {rel}")

    if expect_version is not None and manifest["policy_version"] != expect_version:
        problems.append(f"version is {manifest['policy_version']}, expected {expect_version}")
    if expect_manifest_digest is not None and digest != expect_manifest_digest:
        problems.append(f"manifest digest is {digest}, expected {expect_manifest_digest}")
    if require_released and manifest["status"] != "released":
        problems.append(f"policy status is {manifest['status']!r}, not 'released'")
    return problems, manifest, digest


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Verify a local copy of the BMD Lab policy.")
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument("--expect-version")
    parser.add_argument("--expect-manifest-digest")
    parser.add_argument("--require-released", action="store_true",
                        help="fail if the manifest is a release candidate")
    args = parser.parse_args(argv)

    if args.expect_manifest_digest and not DIGEST_PATTERN.match(args.expect_manifest_digest):
        print("error: --expect-manifest-digest must look like sha256:<64 hex>", file=sys.stderr)
        return 2
    try:
        problems, manifest, digest = verify(args.root, args.expect_version,
                                            args.expect_manifest_digest, args.require_released)
    except ManifestError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    print(f"BMD Lab policy {manifest['policy_version']} ({manifest['status']})")
    print(f"manifest digest: {digest}")
    if problems:
        print("VERIFICATION FAILED:")
        for problem in problems:
            print(f"  - {problem}")
        return 1
    print(f"verified: {len(manifest['files'])} files match the manifest")
    return 0


if __name__ == "__main__":
    sys.exit(main())
