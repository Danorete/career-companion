"""Upgrading the database: a version 6 file gains everything a fresh one has, in one transaction, and a newer file is refused."""

import sqlite3
from pathlib import Path

import pytest

from companion import cli
from companion.db import SCHEMA_VERSION, Database, NewerDatabaseError

V6 = Path(__file__).parent / "fixtures" / "schema_v6.sql"


def shape(path: Path) -> dict[str, set[str]]:
    con = sqlite3.connect(path)
    tables = [r[0] for r in con.execute("SELECT name FROM sqlite_master WHERE type='table' AND name NOT LIKE 'sqlite_%'")]
    out = {t: {r[1] for r in con.execute(f"PRAGMA table_info({t})")} for t in tables}
    con.close()
    return out


def version(path: Path) -> int:
    con = sqlite3.connect(path)
    try:
        return con.execute("PRAGMA user_version").fetchone()[0]
    finally:
        con.close()


def make_v6(path: Path) -> Path:
    con = sqlite3.connect(path)
    con.executescript(V6.read_text())
    con.execute("INSERT INTO items(kind,title,created_at,updated_at) VALUES('person','Sample Person','2026-01-01','2026-01-01')")
    con.commit()
    con.close()
    return path


def test_a_version_six_database_ends_up_with_the_same_tables_and_columns_as_a_fresh_one(tmp_path):
    Database(tmp_path / "fresh.sqlite3").close()
    old = make_v6(tmp_path / "old.sqlite3")
    assert version(old) == 6
    Database(old).close()
    assert shape(old) == shape(tmp_path / "fresh.sqlite3")
    assert version(old) == SCHEMA_VERSION


def test_the_upgrade_keeps_existing_rows(tmp_path):
    db = Database(make_v6(tmp_path / "old.sqlite3"))
    assert db.one("SELECT title FROM items")["title"] == "Sample Person"
    db.close()


def test_a_failed_upgrade_leaves_the_database_exactly_as_it_was(tmp_path, monkeypatch):
    old = make_v6(tmp_path / "old.sqlite3")
    before = shape(old)

    def half_then_fail(self):
        self.conn.execute("ALTER TABLE encounter_candidates ADD COLUMN checkin_state TEXT NOT NULL DEFAULT 'open'")
        raise RuntimeError("disk trouble halfway through")

    monkeypatch.setattr(Database, "_migrate", half_then_fail)
    with pytest.raises(RuntimeError, match="halfway"):
        Database(old)
    assert shape(old) == before  # neither the new table nor the half-added column survived
    assert version(old) == 6
    monkeypatch.undo()
    Database(old).close()  # and a later, working start still upgrades it
    assert version(old) == SCHEMA_VERSION


def test_a_database_from_a_newer_link_is_refused_and_left_untouched(tmp_path):
    path = tmp_path / "newer.sqlite3"
    con = sqlite3.connect(path)
    con.execute("CREATE TABLE future_thing (id INTEGER PRIMARY KEY)")
    con.execute(f"PRAGMA user_version={SCHEMA_VERSION + 1}")
    con.commit()
    con.close()
    before = shape(path)
    with pytest.raises(NewerDatabaseError) as err:
        Database(path)
    message = str(err.value)
    assert "newer version of Link" in message and "Nothing was changed" in message and "Update Link" in message
    assert str(tmp_path) not in message  # no file paths: the web version shows this message to the person
    assert version(path) == SCHEMA_VERSION + 1
    assert shape(path) == before


def test_the_command_line_says_why_it_cant_start_instead_of_a_traceback(tmp_path, monkeypatch, capsys):
    monkeypatch.setenv("COMPANION_DATA_DIR", str(tmp_path))
    con = sqlite3.connect(tmp_path / "companion.sqlite3")
    con.execute(f"PRAGMA user_version={SCHEMA_VERSION + 1}")
    con.close()
    assert cli.main(["nudge", "--dry-run"]) == 2
    out = capsys.readouterr().out
    assert out.startswith("Can't start: Your Link data was saved by a newer version of Link")
