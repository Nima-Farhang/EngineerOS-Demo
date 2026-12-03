# Database explorer

Purpose: inspect the schema of an explicitly selected local synthetic SQLite
database in Question Mode. Read the workstation operating rules first.

Ask the human to create the sample database using the documented pipeline and
provide its path. Confirm the database is synthetic and approve the path before
running the helper. Never use a real dataset.

```sh
python EngineerOS/scripts/database_explorer.py demo.db list
python EngineerOS/scripts/database_explorer.py demo.db describe orders
```

List objects before describing them. Report metadata with the command as evidence;
do not infer row values or business behavior from schema alone. The helper opens
SQLite read-only and exposes fixed metadata commands, not arbitrary SQL.
Never inspect rows, export results, change schemas, attach databases or request
credentials. Stop if the requested operation exceeds the supported commands.
