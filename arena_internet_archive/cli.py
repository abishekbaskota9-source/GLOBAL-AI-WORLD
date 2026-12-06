"""Command-line entry point for ARENA's Internet Archive connector."""
from __future__ import annotations

import argparse
import json

from .client import InternetArchiveClient


def main() -> None:
    parser = argparse.ArgumentParser(description="ARENA Internet Archive research connector")
    sub = parser.add_subparsers(dest="command", required=True)
    search = sub.add_parser("search", help="Search Archive.org catalog")
    search.add_argument("query")
    search.add_argument("--rows", type=int, default=10)
    metadata = sub.add_parser("metadata", help="Read item metadata")
    metadata.add_argument("identifier")
    wayback = sub.add_parser("wayback", help="Find historical website snapshots")
    wayback.add_argument("url")
    wayback.add_argument("--from-year", type=int)
    wayback.add_argument("--to-year", type=int)
    args = parser.parse_args()

    client = InternetArchiveClient()
    if args.command == "search":
        result = client.search(args.query, rows=args.rows)
    elif args.command == "metadata":
        result = client.metadata(args.identifier)
    else:
        result = client.wayback_lookup(args.url, from_year=args.from_year,
                                       to_year=args.to_year)
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
