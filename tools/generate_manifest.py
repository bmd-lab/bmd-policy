#!/usr/bin/env python3
"""Generate manifest.json for the BMD Lab policy repository.

Run by a maintainer when preparing a release candidate or a release:

    python3 tools/generate_manifest.py --version 0.1.0-rc.2 --status candidate
    python3 tools/generate_manifest.py --version 0.1.0 --status released

The manifest lists every policy file with the SHA-256 digest of its text,
computed after normalising line endings to LF so that Windows and Linux
checkouts produce the same digests. Output is deterministic: running the
generator twice on the same files produces byte-identical manifests.

Standard library only.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from pathlib import Path

SCHEMA = "bmd_policy.manifest"
SCHEMA_VERSION = 1
DIGEST_ALGORITHM = "sha256-lf"

# Every file that forms part of the policy. Adding or removing a policy file
# requires changing this list (and REQUIRED_FILES in verify_policy.py); the
# tests check that the two lists agree.
POLICY_FILES = (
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

# Locations scanned for policy-like files that are missing from POLICY_FILES.
SCANNED = (("", "*.md"), ("templates", "*"), ("docs", "*"))

VERSION_PATTERN = re.compile(r"^(0|[1-9]\d*)\.(0|[1-9]\d*)\.(0|[1-9]\d*)(-[0-9A-Za-z][0-9A-Za-z.-]*)?$")


def file_digest(path: Path) -> str:
    """SHA-256 of the file's UTF-8 text with CRLF and CR normalised to LF."""
    data = path.read_bytes()
    data.decode("utf-8")  # raises UnicodeDecodeError for non-text files
    data = data.replace(b"\r\n", b"\n").replace(b"\r", b"\n")
    return "sha256:" + hashlib.sha256(data).hexdigest()


def unlisted_files(root: Path) -> list[str]:
    listed = set(POLICY_FILES)
    found = []
    for subdir, pattern in SCANNED:
        base = root / subdir if subdir else root
        if not base.is_dir():
            continue
        for item in sorted(base.glob(pattern)):
            if item.is_file():
                rel = item.relative_to(root).as_posix()
                if rel not in listed:
                    found.append(rel)
    return found


def build_manifest(root: Path, version: str, status: str) -> dict:
    if not VERSION_PATTERN.match(version):
        raise ValueError(f"version {version!r} is not a semantic version")
    prerelease = "-" in version
    if status == "released" and prerelease:
        raise ValueError("a released manifest must not have a pre-release version")
    if status == "candidate" and not prerelease:
        raise ValueError("a candidate manifest must have a pre-release version, e.g. 0.1.0-rc.2")
    missing = [name for name in POLICY_FILES if not (root / name).is_file()]
    if missing:
        raise ValueError("missing policy files: " + ", ".join(missing))
    extra = unlisted_files(root)
    if extra:
        raise ValueError("files not listed in POLICY_FILES: " + ", ".join(extra))
    return {
        "schema": SCHEMA,
        "schema_version": SCHEMA_VERSION,
        "policy_version": version,
        "status": status,
        "digest_algorithm": DIGEST_ALGORITHM,
        "files": {name: file_digest(root / name) for name in POLICY_FILES},
    }


def render(manifest: dict) -> str:
    return json.dumps(manifest, indent=2, sort_keys=True, ensure_ascii=True) + "\n"


def manifest_digest(text: str) -> str:
    data = text.replace("\r\n", "\n").replace("\r", "\n").encode("utf-8")
    return "sha256:" + hashlib.sha256(data).hexdigest()


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1],
                        help="policy repository root (default: this repository)")
    parser.add_argument("--version", required=True, help="policy version, e.g. 0.1.0 or 0.1.0-rc.2")
    parser.add_argument("--status", required=True, choices=("candidate", "released"))
    parser.add_argument("--stdout", action="store_true", help="print instead of writing manifest.json")
    args = parser.parse_args(argv)

    try:
        manifest = build_manifest(args.root, args.version, args.status)
    except (ValueError, UnicodeDecodeError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
    text = render(manifest)
    if args.stdout:
        sys.stdout.write(text)
    else:
        (args.root / "manifest.json").write_text(text, encoding="utf-8", newline="\n")
        print(f"wrote manifest.json for version {args.version} ({args.status})")
    print(f"manifest digest: {manifest_digest(text)}", file=sys.stderr if args.stdout else sys.stdout)
    return 0


if __name__ == "__main__":
    sys.exit(main())
