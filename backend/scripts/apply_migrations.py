"""Apply Supabase SQL migrations from supabase/migrations in order.

Usage (from repo root):
    python3 backend/scripts/apply_migrations.py

Requires SUPABASE_DB_URL (no password) and SUPABASE_DB_PASSWORD in .env.
"""
import os
from pathlib import Path
from urllib.parse import urlparse

import psycopg2
from dotenv import load_dotenv

ROOT = Path(__file__).resolve().parents[2]
load_dotenv(ROOT / ".env")


def _connect():
    url = os.environ.get("SUPABASE_DB_URL", "").strip()
    password = os.environ.get("SUPABASE_DB_PASSWORD", "").strip()
    if not url or not password:
        raise SystemExit(
            "Missing SUPABASE_DB_URL / SUPABASE_DB_PASSWORD in .env "
            "(DB password aap .env me daalo, chat me mat bhejna)."
        )
    parsed = urlparse(url)
    dsn = {
        "dbname": parsed.path.lstrip("/"),
        "user": parsed.username or "postgres",
        "host": parsed.hostname,
        "port": parsed.port or 5432,
        "password": password,
    }
    return psycopg2.connect(**dsn)


def main():
    conn = _connect()
    migrations_dir = ROOT / "supabase" / "migrations"
    files = sorted(migrations_dir.glob("*.sql"))
    if not files:
        raise SystemExit(f"No migration files found in {migrations_dir}")
    cur = conn.cursor()
    for f in files:
        sql = f.read_text()
        print(f"Applying {f.name} ...")
        cur.execute(sql)  # multiple statements allowed (no params)
        conn.commit()
        print(f"  OK")
    cur.close()
    conn.close()
    print(f"All {len(files)} migrations applied.")


if __name__ == "__main__":
    main()
