"""Upgrading the database: a version 6 file gains everything a fresh one has, in one transaction, and a newer file is refused."""

import sqlite3
from pathlib import Path

import pytest

from companion import cli
from companion.db import SCHEMA_VERSION, Database, NewerDatabaseError

FIXTURES = Path(__file__).parent / "fixtures"
V6 = FIXTURES / "schema_v6.sql"
V8 = FIXTURES / "schema_v8.sql"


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


def make_old(path: Path, schema: Path = V6) -> Path:
    con = sqlite3.connect(path)
    con.executescript(schema.read_text())
    con.execute("INSERT INTO items(kind,title,created_at,updated_at) VALUES('person','Sample Person','2026-01-01','2026-01-01')")
    con.commit()
    con.close()
    return path


def test_a_version_six_database_ends_up_with_the_same_tables_and_columns_as_a_fresh_one(tmp_path):
    Database(tmp_path / "fresh.sqlite3").close()
    old = make_old(tmp_path / "old.sqlite3")
    assert version(old) == 6
    Database(old).close()
    assert shape(old) == shape(tmp_path / "fresh.sqlite3")
    assert version(old) == SCHEMA_VERSION


def test_the_upgrade_keeps_existing_rows(tmp_path):
    db = Database(make_old(tmp_path / "old.sqlite3"))
    assert db.one("SELECT title FROM items")["title"] == "Sample Person"
    db.close()


def test_a_failed_upgrade_leaves_the_database_exactly_as_it_was(tmp_path, monkeypatch):
    old = make_old(tmp_path / "old.sqlite3")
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


@pytest.mark.parametrize("schema, was", [(V6, 6), (V8, 8)], ids=["from-6", "from-8"])
def test_versions_six_and_eight_upgrade_to_nine_like_a_fresh_database(tmp_path, schema, was):
    assert SCHEMA_VERSION == 9
    Database(tmp_path / "fresh.sqlite3").close()
    old = make_old(tmp_path / "old.sqlite3", schema)
    assert version(old) == was
    assert "follow_up_every_days" not in shape(old)["items"]
    db = Database(old)
    person = db.one("SELECT title, follow_up_every_days, cadence_set_at FROM items")
    db.close()
    assert shape(old) == shape(tmp_path / "fresh.sqlite3")
    assert version(old) == 9
    assert person == {"title": "Sample Person", "follow_up_every_days": None, "cadence_set_at": None}


def test_opening_an_upgraded_database_again_changes_nothing(tmp_path):
    old = make_old(tmp_path / "old.sqlite3", V8)
    Database(old).close()
    after_first = shape(old)
    Database(old).close()
    assert shape(old) == after_first and version(old) == 9


def test_the_cadence_only_accepts_14_30_or_60_days(tmp_path):
    db = Database(tmp_path / "fresh.sqlite3")
    db.run("INSERT INTO items(kind,title,created_at,updated_at) VALUES('person','Sample Person','2026-01-01','2026-01-01')")
    pid = db.one("SELECT id FROM items")["id"]
    for days in (14, 30, 60, None):
        db.run("UPDATE items SET follow_up_every_days=? WHERE id=?", (days, pid))
    for days in (0, 7, 90, -14):
        with pytest.raises(sqlite3.IntegrityError):
            db.run("UPDATE items SET follow_up_every_days=? WHERE id=?", (days, pid))
    db.close()
