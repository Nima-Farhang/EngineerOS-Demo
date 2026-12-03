"""Read-only exploration of bundled synthetic Markdown documentation."""
import argparse
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2] / "Sample-Projects" / "commerce-risk"


def documents():
    return sorted(p for p in ROOT.rglob("*.md")
                  if p.is_file() and p.resolve().is_relative_to(ROOT.resolve())
                  and not p.is_symlink())


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("list")
    sub.add_parser("search").add_argument("term")
    sub.add_parser("read").add_argument("path")
    args = parser.parse_args()
    paths = {p.relative_to(ROOT).as_posix(): p for p in documents()}
    if args.command == "list":
        print("\n".join(paths))
    elif args.command == "read":
        if args.path not in paths:
            parser.error("Select a Markdown path from list")
        for number, line in enumerate(paths[args.path].read_text(encoding="utf-8").splitlines(), 1):
            print(f"{args.path}:{number}: {line}")
    else:
        if not args.term.strip():
            parser.error("Search term must not be empty")
        for name, path in paths.items():
            for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
                if args.term.casefold() in line.casefold():
                    print(f"{name}:{number}: {line}")


if __name__ == "__main__":
    main()
