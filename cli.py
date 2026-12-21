"""Standalone CLI for toml-frontcheck."""

import argparse
from pathlib import Path
import tomllib


def metadata(path):
    with path.open(encoding="utf-8-sig") as source:
        if next(source, "").strip() != "+++":
            return None
        lines = []
        for line in source:
            if line.strip() == "+++":
                return tomllib.loads("".join(lines))
            lines.append(line)
    raise ValueError(f"{path}: front matter is missing its closing +++")


def run(args) -> int:
    errors = False
    for path in args.files:
        try:
            front = metadata(path)
        except tomllib.TOMLDecodeError as exc:
            raise ValueError(f"{path}: {exc}") from exc
        if front is None:
            print(f"{path}: missing TOML front matter")
            errors = True
            continue
        missing = set(args.require) - front.keys()
        if missing:
            print(f"{path}: missing " + ", ".join(sorted(missing)))
            errors = True
    return int(errors)


def main() -> int:
    parser = argparse.ArgumentParser(description='Validate required TOML front matter fields in Markdown files.')
    parser.add_argument("files", type=Path, nargs="+")
    parser.add_argument("--require", required=True, action="append", metavar="FIELD")
    args = parser.parse_args()
    try:
        return run(args)
    except (OSError, ValueError) as exc:
        parser.exit(2, f"{parser.prog}: {exc}\n")


if __name__ == "__main__":
    raise SystemExit(main())
