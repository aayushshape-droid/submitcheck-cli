#!/usr/bin/env python3
"""SubmitCheck: verify that an assignment folder contains required items."""

import argparse
import sys
from pathlib import Path


def build_parser():
    parser = argparse.ArgumentParser(
        prog="submitcheck",
        description="Check whether an assignment folder contains required files."
    )
    parser.add_argument("folder", help="Folder to check")
    parser.add_argument(
        "--require", nargs="+", required=True, metavar="NAME",
        help="Required file or folder names (one or more)"
    )
    return parser


def check_items(folder: Path, required_items):
    results = []
    for name in required_items:
        candidate = folder / name
        results.append((name, candidate.exists()))
    return results


def main(argv=None):
    parser = build_parser()
    args = parser.parse_args(argv)

    folder = Path(args.folder).expanduser()
    if not folder.exists():
        print(f"Error: folder does not exist: {folder}", file=sys.stderr)
        return 2
    if not folder.is_dir():
        print(f"Error: path is not a folder: {folder}", file=sys.stderr)
        return 2

    results = check_items(folder, args.require)
    missing = [name for name, exists in results if not exists]

    print("SubmitCheck Report")
    print("------------------")
    for name, exists in results:
        status = "[OK]" if exists else "[MISSING]"
        print(f"{status} {name}")

    print("------------------")
    if missing:
        print(f"Result: NOT READY ({len(missing)} missing)")
        return 1

    print("Result: READY TO SUBMIT")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
