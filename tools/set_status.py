#!/usr/bin/env python3
"""Set the status line in every BMD Lab policy file.

Each policy file carries exactly one status line of the form

    Status: <version> (<description>)

This tool rewrites all of them at once, so a release changes them
consistently:

    python3 tools/set_status.py --version 0.1.0-rc.2 --candidate
    python3 tools/set_status.py --version 0.1.0 --released --date 2026-11-20

Run tools/generate_manifest.py afterwards with the same version.
Standard library only.
"""

from __future__ import annotations

import argparse
import datetime as dt
import re
import sys
from pathlib import Path

STATUS_FILES = (
    "README.md",
    "POLICY.md",
    "AI_AGENTS.md",
    "PRACTICES.md",
    "DECISIONS.md",
    "templates/AGENTS.md",
    "templates/CLAUDE.md",
)
STATUS_PATTERN = re.compile(
    r"Status: (?P<version>\d+\.\d+\.\d+(?:-[0-9A-Za-z][0-9A-Za-z.-]*)?) \((?P<text>[^)]*)\)")
VERSION_PATTERN = re.compile(r"^(0|[1-9]\d*)\.(0|[1-9]\d*)\.(0|[1-9]\d*)(-[0-9A-Za-z][0-9A-Za-z.-]*)?$")
CANDIDATE_TEXT = "release candidate for PI review; not in force"
RELEASED_TEXT = "approved by the PI; in force from {date}"


def status_text(released: bool, date: str | None) -> str:
    return RELEASED_TEXT.format(date=date) if released else CANDIDATE_TEXT


def read_statuses(root: Path) -> dict[str, list[tuple[str, str]]]:
    """Return {file: [(version, text), ...]} for every status line found."""
    out = {}
    for name in STATUS_FILES:
        text = (root / name).read_text(encoding="utf-8")
        out[name] = [(m.group("version"), m.group("text")) for m in STATUS_PATTERN.finditer(text)]
    return out


def set_status(root: Path, version: str, released: bool, date: str | None) -> None:
    if not VERSION_PATTERN.match(version):
        raise ValueError(f"version {version!r} is not a semantic version")
    if released and "-" in version:
        raise ValueError("a released version must not have a pre-release suffix")
    if not released and "-" not in version:
        raise ValueError("a candidate version must have a pre-release suffix, e.g. 0.1.0-rc.2")
    if released:
        if not date:
            raise ValueError("--date is required with --released")
        dt.date.fromisoformat(date)
    new = f"Status: {version} ({status_text(released, date)})"
    for name in STATUS_FILES:
        path = root / name
        text = path.read_text(encoding="utf-8")
        count = len(STATUS_PATTERN.findall(text))
        if count != 1:
            raise ValueError(f"{name}: expected exactly one status line, found {count}")
        path.write_text(STATUS_PATTERN.sub(new, text), encoding="utf-8", newline="\n")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Set the status line in every policy file.")
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument("--version", required=True)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--candidate", action="store_true")
    group.add_argument("--released", action="store_true")
    parser.add_argument("--date", help="ISO date the release comes into force (required with --released)")
    args = parser.parse_args(argv)
    try:
        set_status(args.root, args.version, args.released, args.date)
    except (ValueError, OSError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
    print(f"status set to {args.version} ({status_text(args.released, args.date)}) in {len(STATUS_FILES)} files")
    return 0


if __name__ == "__main__":
    sys.exit(main())
