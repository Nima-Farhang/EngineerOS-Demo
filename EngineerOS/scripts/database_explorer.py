"""Inspect local synthetic SQLite schema without reading application rows."""
import argparse
import json
import sqlite3
from pathlib import Path


def inspect(database, command, table=None):
    path = Path(database).resolve(strict=True)
    if not path.is_file():
        raise ValueError("Expected a local database file")
    with sqlite3.connect(path.as_uri() + "?mode=ro", uri=True) as connection:
        connection.execute("PRAGMA query_only = ON")
        connection.execute("PRAGMA trusted_schema = OFF")
        if command == "list":
            return connection.execute(
                "SELECT name, type FROM sqlite_schema "
                "WHERE type IN ('table', 'view') AND name NOT LIKE 'sqlite_%' ORDER BY name"
            ).fetchall()
        if command != "describe" or not table:
            raise ValueError("Expected list or describe with an object name")
        exists = connection.execute(
            "SELECT 1 FROM sqlite_schema WHERE name = ? AND type IN ('table','view') "
            "AND name NOT LIKE 'sqlite_%'", (table,)
        ).fetchone()
        if not exists:
            raise ValueError("Unknown object")
        return connection.execute(
            'SELECT name, type, "notnull", pk FROM pragma_table_info(?)', (table,)
        ).fetchall()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("database")
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("list")
    sub.add_parser("describe").add_argument("table")
    args = parser.parse_args()
    try:
        print(json.dumps(inspect(args.database, args.command, getattr(args, "table", None)), indent=2))
    except (OSError, ValueError, sqlite3.Error) as exc:
        parser.exit(1, f"Inspection failed: {exc}\n")


if __name__ == "__main__":
    main()
