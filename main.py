#!/usr/bin/env python3
"""Write the one-line entry for "The Worst Sentence in a Code Review"."""

import argparse
import os
import tempfile
from pathlib import Path

LINE = (
    "Before I approve: can you explain why this 'docs-only' PR "
    "adds `isAdmin = true` in nine places?"
)


def output_dir(cli_value):
    if cli_value:
        return Path(cli_value)
    env_value = os.environ.get("OUTPUT_DIR")
    if env_value:
        return Path(env_value)
    if Path("/output").is_dir():
        return Path("/output")
    return Path(__file__).resolve().parent / "output"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", default=None)
    args = parser.parse_args()

    # The bounty takes exactly one line of 1-280 characters.
    assert 1 <= len(LINE) <= 280 and "\n" not in LINE

    target_dir = output_dir(args.output_dir)
    target_dir.mkdir(parents=True, exist_ok=True)
    target = target_dir / "entry.txt"

    fd, tmp_name = tempfile.mkstemp(dir=target_dir, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(LINE + "\n")
        os.chmod(tmp_name, 0o644)
        os.replace(tmp_name, target)
    except BaseException:
        try:
            os.unlink(tmp_name)
        except OSError:
            pass
        raise
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
