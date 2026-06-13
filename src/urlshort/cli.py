"""Command-line interface for :mod:`urlshort`.

The store is in-memory, so a single CLI invocation can both shorten and
resolve within one process. This keeps the sample dependency-free; persisting
the map across runs is exactly the kind of feature you might ask the pipeline
to add.
"""

from __future__ import annotations

import argparse
import sys
from typing import List, Optional

from .shortener import Shortener, UnknownCodeError


def build_parser() -> argparse.ArgumentParser:
    """Build the argument parser for the ``urlshort`` command."""
    parser = argparse.ArgumentParser(
        prog="urlshort",
        description="Shorten a URL or resolve a short code.",
    )
    sub = parser.add_subparsers(dest="command", required=True)

    shorten = sub.add_parser("shorten", help="shorten one or more URLs")
    shorten.add_argument("urls", nargs="+", help="URLs to shorten")

    resolve = sub.add_parser("resolve", help="resolve a short code back to its URL")
    resolve.add_argument("code", help="short code to resolve")

    return parser


def main(argv: Optional[List[str]] = None) -> int:
    """Entry point. Returns a process exit code."""
    parser = build_parser()
    args = parser.parse_args(argv)
    shortener = Shortener()

    if args.command == "shorten":
        for url in args.urls:
            link = shortener.shorten(url)
            print(f"{link.code}\t{link.url}")
        return 0

    if args.command == "resolve":
        try:
            print(shortener.resolve(args.code))
        except UnknownCodeError:
            print(f"unknown code: {args.code}", file=sys.stderr)
            return 1
        return 0

    parser.error(f"unknown command: {args.command}")  # pragma: no cover
    return 2


if __name__ == "__main__":  # pragma: no cover
    raise SystemExit(main())
