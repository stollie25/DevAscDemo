from __future__ import annotations
import argparse
import logging
import sys
from pathlib import Path
from typing import Optional

#!/usr/bin/env python3
"""
myscript.py - Basic Python script scaffold.

Features:
- CLI with argparse
- logging
- simple read/process/print flow
- safe exit codes
"""


__version__ = "0.1.0"

logger = logging.getLogger(__name__)


def parse_args(argv=None) -> argparse.Namespace:
    p = argparse.ArgumentParser(description="Basic Python script scaffold.")
    p.add_argument("-i", "--input", type=Path, help="Path to input file (reads stdin if omitted).")
    p.add_argument("-v", "--verbose", action="store_true", help="Enable verbose (debug) logging.")
    p.add_argument("--version", action="version", version=__version__)
    return p.parse_args(argv)


def setup_logging(verbose: bool) -> None:
    level = logging.DEBUG if verbose else logging.INFO
    logging.basicConfig(level=level, format="%(levelname)s: %(message)s")
    print("Welcome to DevAsc!")


def read_input(path: Optional[Path]) -> str:
    if path is None:
        logger.debug("Reading from stdin...")
        return sys.stdin.read()
    logger.debug("Reading from file: %s", path)
    return path.read_text(encoding="utf-8")


def process(text: str) -> str:
    """
    Placeholder processing function.
    Replace with real logic.
    """
    logger.debug("Processing text of length %d", len(text))
    return text.strip().upper()


def main(argv=None) -> int:
    args = parse_args(argv)
    setup_logging(args.verbose)
    try:
        data = read_input(args.input)
        output = process(data)
        print(output)
        return 0
    except Exception as exc:
        logger.exception("Unhandled error: %s", exc)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())