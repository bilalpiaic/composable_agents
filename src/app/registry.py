from __future__ import annotations

import os
import sqlite3
from dataclasses import dataclass
from pathlib import Path
from typing import List, Optional
import time


DEFAULT_DB_PATH = os.getenv("DB_PATH", "./data/registry.db")


def _connect(path: str = DEFAULT_DB_PATH) -> sqlite3.Connection:
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(path, check_same_thread=False)
    conn.row_factory = sqlite3.Row
    try:
        conn.execute("PRAGMA journal_mode=WAL;")
    except sqlite3.DatabaseError:
        pass
    return conn


def _migrate(conn: sqlite3.Connection) -> None:
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS capability (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL UNIQUE,
            description TEXT NOT NULL,
            input_schema TEXT,
            output_schema TEXT,
            p95_latency_ms INTEGER
        );
        """
    )
    conn.commit()


@dataclass
class Capability:
    name: str
    description: str
    input_schema: Optional[str] = None
    output_schema: Optional[str] = None
    p95_latency_ms: Optional[int] = None


class Registry:
    def __init__(self, db_path: str = DEFAULT_DB_PATH) -> None:
        self._conn = _connect(db_path)
        _migrate(self._conn)

    def list_capabilities(self) -> List[Capability]:
        cur = self._conn.execute(
            "SELECT name, description, input_schema, output_schema, p95_latency_ms FROM capability ORDER BY name"
        )
        rows = cur.fetchall()
        result: List[Capability] = []
        for r in rows:
            result.append(
                Capability(
                    name=r["name"],
                    description=r["description"],
                    input_schema=r["input_schema"],
                    output_schema=r["output_schema"],
                    p95_latency_ms=r["p95_latency_ms"],
                )
            )
        return result

    def upsert_capability(self, cap: Capability, retries: int = 3, backoff_s: float = 0.05) -> None:
        for attempt in range(retries):
            try:
                self._conn.execute(
            """
            INSERT INTO capability(name, description, input_schema, output_schema, p95_latency_ms)
            VALUES(?,?,?,?,?)
            ON CONFLICT(name) DO UPDATE SET
                description=excluded.description,
                input_schema=excluded.input_schema,
                output_schema=excluded.output_schema,
                p95_latency_ms=excluded.p95_latency_ms
            ;
            """,
            (
                cap.name,
                cap.description,
                cap.input_schema,
                cap.output_schema,
                cap.p95_latency_ms,
            ),
                )
                self._conn.commit()
                return
            except sqlite3.OperationalError as e:
                if "database is locked" in str(e).lower() and attempt < retries - 1:
                    time.sleep(backoff_s * (2 ** attempt))
                    continue
                raise

    def capability_exists(self, name: str) -> bool:
        cur = self._conn.execute("SELECT 1 FROM capability WHERE name=?", (name,))
        return cur.fetchone() is not None
