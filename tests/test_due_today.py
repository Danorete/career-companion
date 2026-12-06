"""The Maintain workflow, step 2: the follow-up cadence, the Due Today list and its empty state (D59).

All people and dates here are invented. "Today" is pinned so the date math is exact.
"""

from __future__ import annotations

from datetime import date, timedelta

import pytest

from companion import followups, people, services, store

TODAY = date(2026, 12, 5)


def ago(days: int) -> str:
    return (TODAY - timedelta(days=days)).isoformat()


@pytest.fixture
def pinned(monkeypatch):
    monkeypatch.setattr(services, "local_today", lambda settings: TODAY)
    return TODAY


def person(db, name="Sample Person", category="", sample=0, every=None, set_days_ago=None, **extra) -> int:
    pid = store.insert(db, "items", kind="relationship", title=name, category=category, is_sample=sample, **extra)["id"]
    if every:
        db.run("UPDATE items SET follow_up_every_days=?, cadence_set_at=? WHERE id=?", (every, ago(set_days_ago or 0), pid))
    return pid


def talked(db, pid, days_ago: int) -> None:
    people.create_log(db, note="Caught up.", item_id=pid, when={"kind": "date", "date": ago(days_ago)},
                      exchange="", keep_exchange=False, today=TODAY)


def reminder(db, pid, due: str, text="Send the article") -> int:
    action = store.insert(db, "actions", item_id=pid, kind="follow_up", title=text, commitment=1, importance=2, effort_min=10,
                          where_left_off=store.STATE_NOTES["suggested"])
    return store.insert(db, "reminders", action_id=action["id"], text=text, due_on=due)["id"]


def ids(rows) -> list[int]:
    return [r["id"] for r in rows]


# ---- the date math ------------------------------------------------------------------------------------

@pytest.mark.parametrize("every, set_at, last, expected", [
    (None, ago(100), ago(100), None),            # no cadence, never due
    (30, ago(40), None, ago(10)),                # never talked: counts from when the cadence was set
    (30, ago(40), ago(20), (TODAY + timedelta(days=10)).isoformat()),  # a later conversation wins
    (14, ago(5), ago(60), (TODAY + timedelta(days=9)).isoformat()),    # a later cadence_set_at wins
    (60, None, ago(60), TODAY.isoformat()),      # due exactly today
    (30, None, None, None),                      # nothing to count from
])
def test_due_on_is_the_later_anchor_plus_the_cadence(every, set_at, last, expected):
    got = followups.due_on(every, set_at, last)
    assert (got.isoformat() if got else None) == expected


def test_due_on_or_before_today_is_due_and_tomorrow_is_not(db):
    due_today = person(db, "Due Today", every=30, set_days_ago=30)
    overdue = person(db, "Overdue", every=14, set_days_ago=20)
    person(db, "Tomorrow", every=30, set_days_ago=29)
    rows = followups.due_today(db, TODAY)
    assert ids(rows) == [overdue, due_today]  # most overdue first
    assert [r["days_overdue"] for r in rows] == [6, 0]


def test_a_conversation_moves_the_clock(db):
    pid = person(db, every=30, set_days_ago=90)
    talked(db, pid, 45)
    assert ids(followups.due_today(db, TODAY)) == [pid]
    talked(db, pid, 3)
    assert followups.due_today(db, TODAY) == []


def test_logging_a_conversation_today_clears_the_person(client, app, pinned):
    pid = person(app.state.db, every=14, set_days_ago=30)
    client.put("/api/settings/workflow", json={"workflow": "maintain"})
    assert ids(client.get("/api/today").json()["due_today"]) == [pid]
    client.post("/api/logs", json={"note": "Coffee.", "item_id": pid, "when": {"kind": "today"}})
    assert client.get("/api/today").json()["due_today"] == []


def test_an_approximate_log_counts_from_its_rough_date(db):
    pid = person(db, every=14, set_days_ago=90)
    people.create_log(db, note="Saw them.", item_id=pid, when={"kind": "approx", "text": "last week"},
                      exchange="", keep_exchange=False, today=TODAY)
    assert followups.due_today(db, TODAY) == []  # "last week" is 7 days ago, so due in 7 days


# ---- who is left out ----------------------------------------------------------------------------------

def test_paused_people_and_practice_data_are_never_due(db):
    real = person(db, "Real", every=14, set_days_ago=60)
    person(db, "Paused", category="paused", every=14, set_days_ago=60)
    person(db, "Practice", sample=1, every=14, set_days_ago=60)
    assert ids(followups.due_today(db, TODAY)) == [real]


def test_paused_and_practice_reminders_stay_out_of_due_today(db):
    paused = person(db, "Paused", category="paused")
    practice = person(db, "Practice", sample=1)
    reminder(db, paused, ago(1))
    reminder(db, practice, ago(1))
    assert followups.due_today(db, TODAY) == []


# ---- one entry per person -----------------------------------------------------------------------------

def test_cadence_and_reminder_merge_into_one_entry(db):
    pid = person(db, every=30, set_days_ago=35)
    rid = reminder(db, pid, ago(2))
    rows = followups.due_today(db, TODAY)
    assert ids(rows) == [pid]
    assert [r["kind"] for r in rows[0]["reasons"]] == ["cadence", "reminder"]
    assert rows[0]["reasons"][1]["reminder_id"] == rid
    assert rows[0]["due_on"] == ago(5)  # the earlier of the two


def test_a_reminder_alone_puts_a_person_in_due_today(db):
    pid = person(db)
    reminder(db, pid, TODAY.isoformat())
    rows = followups.due_today(db, TODAY)
    assert ids(rows) == [pid] and [r["kind"] for r in rows[0]["reasons"]] == ["reminder"]


def test_a_future_reminder_and_a_done_reminder_do_not_count(db):
    pid = person(db)
    reminder(db, pid, (TODAY + timedelta(days=1)).isoformat())
    done = reminder(db, pid, ago(1))
    db.run("UPDATE reminders SET state='done' WHERE id=?", (done,))
    assert followups.due_today(db, TODAY) == []


def test_two_reminders_for_one_person_still_make_one_entry(db):
    pid = person(db)
    reminder(db, pid, ago(1), "First")
    reminder(db, pid, ago(3), "Second")
    rows = followups.due_today(db, TODAY)
    assert ids(rows) == [pid] and len(rows[0]["reasons"]) == 2


def test_today_does_not_list_a_merged_reminder_twice(client, app, pinned):
    db = app.state.db
    pid = person(db)
    merged = reminder(db, pid, ago(1))
    paused = person(db, "Paused", category="paused")
    kept_aside = reminder(db, paused, ago(1), "Paused person's reminder")
    client.put("/api/settings/workflow", json={"workflow": "maintain"})
    view = client.get("/api/today").json()
    assert ids(view["due_today"]) == [pid]
    assert ids(view["reminders"]) == [kept_aside]  # the paused person's reminder still shows in the plain list
    client.put("/api/settings/workflow", json={"workflow": "guided"})
    assert sorted(ids(client.get("/api/today").json()["reminders"])) == sorted([merged, kept_aside])


# ---- Guided vs Maintain on Today ----------------------------------------------------------------------

def test_guided_today_has_no_due_list(client, app, pinned):
    person(app.state.db, every=14, set_days_ago=30)
    view = client.get("/api/today").json()
    assert (view["workflow"], view["due_today"], view["cadence_prompt"]) == ("guided", None, [])


def test_switching_back_to_guided_keeps_every_cadence(client, app, pinned):
    pid = person(app.state.db, every=30, set_days_ago=40)
    client.put("/api/settings/workflow", json={"workflow": "maintain"})
    client.put("/api/settings/workflow", json={"workflow": "guided"})
    assert client.get(f"/api/people/{pid}").json()["follow_up_every_days"] == 30
    client.put("/api/settings/workflow", json={"workflow": "maintain"})
    assert ids(client.get("/api/today").json()["due_today"]) == [pid]


# ---- the cold start -----------------------------------------------------------------------------------

def test_an_empty_due_list_suggests_up_to_five_recent_people_without_a_cadence(client, app, pinned):
    db = app.state.db
    named = {}
    for i in range(7):
        named[i] = person(db, f"Person {i}")
        talked(db, named[i], 10 + i)  # Person 0 is the most recent
    person(db, "Has a cadence", every=60, set_days_ago=1)
    person(db, "Paused", category="paused")
    person(db, "Practice", sample=1)
    client.put("/api/settings/workflow", json={"workflow": "maintain"})
    view = client.get("/api/today").json()
    assert view["due_today"] == []
    assert ids(view["cadence_prompt"]) == [named[i] for i in range(5)]
    assert set(view["cadence_prompt"][0]) == {"id", "name", "org", "category", "last_on"}


def test_people_never_talked_to_come_after_recent_ones_newest_first(db):
    older = person(db, "Added first", created_at="2026-01-01T00:00:00+00:00")
    newer = person(db, "Added later", created_at="2026-06-01T00:00:00+00:00")
    recent = person(db, "Talked")
    talked(db, recent, 2)
    assert ids(followups.cadence_prompt(db)) == [recent, newer, older]


def test_no_prompt_while_someone_is_due(client, app, pinned):
    db = app.state.db
    person(db, "Due", every=14, set_days_ago=20)
    person(db, "No cadence")
    client.put("/api/settings/workflow", json={"workflow": "maintain"})
    view = client.get("/api/today").json()
    assert len(view["due_today"]) == 1 and view["cadence_prompt"] == []


def test_an_empty_prompt_when_everyone_has_a_cadence(client, app, pinned):
    person(app.state.db, every=30, set_days_ago=1)
    client.put("/api/settings/workflow", json={"workflow": "maintain"})
    view = client.get("/api/today").json()
    assert view["due_today"] == [] and view["cadence_prompt"] == []


# ---- the cadence clock --------------------------------------------------------------------------------

def test_turning_a_cadence_on_starts_the_clock_today(client, app, pinned):
    pid = person(app.state.db)
    got = client.put(f"/api/people/{pid}/cadence", json={"every_days": 30}).json()
    assert (got["follow_up_every_days"], got["cadence_set_at"]) == (30, TODAY.isoformat())
    assert got["follow_up_due_on"] == (TODAY + timedelta(days=30)).isoformat()


def test_changing_the_cadence_keeps_the_clock(client, app, pinned):
    db = app.state.db
    pid = person(db, every=30, set_days_ago=20)
    got = client.put(f"/api/people/{pid}/cadence", json={"every_days": 14}).json()
    assert (got["follow_up_every_days"], got["cadence_set_at"]) == (14, ago(20))
    assert ids(followups.due_today(db, TODAY)) == [pid]  # 20 days since it was set, so 14 days is already past


def test_changing_the_cadence_respects_the_last_conversation(client, app, pinned):
    db = app.state.db
    pid = person(db, every=60, set_days_ago=90)
    talked(db, pid, 10)
    got = client.put(f"/api/people/{pid}/cadence", json={"every_days": 14}).json()
    assert got["follow_up_due_on"] == (TODAY + timedelta(days=4)).isoformat()


def test_turning_it_off_clears_the_clock_and_turning_it_on_again_restarts_it(client, app, pinned):
    pid = person(app.state.db, every=30, set_days_ago=50)
    off = client.put(f"/api/people/{pid}/cadence", json={"every_days": None}).json()
    assert (off["follow_up_every_days"], off["cadence_set_at"], off["follow_up_due_on"]) == (None, None, None)
    on = client.put(f"/api/people/{pid}/cadence", json={"every_days": 60}).json()
    assert on["cadence_set_at"] == TODAY.isoformat()


@pytest.mark.parametrize("body", [{"every_days": 7}, {"every_days": 0}, {"every_days": "30"}, {}, {"every_days": 30, "x": 1}])
def test_the_api_refuses_other_cadences(client, app, body):
    pid = person(app.state.db)
    assert client.put(f"/api/people/{pid}/cadence", json=body).status_code == 422
    assert client.get(f"/api/people/{pid}").json()["follow_up_every_days"] is None


def test_set_cadence_refuses_other_values_in_code_too(db):
    pid = person(db)
    with pytest.raises(store.RuleError):
        people.set_cadence(db, pid, 7, TODAY)


def test_a_cadence_needs_a_real_person(client, app):
    role = store.insert(app.state.db, "items", kind="opportunity", title="A role")["id"]
    for pid in (role, 99999):
        r = client.put(f"/api/people/{pid}/cadence", json={"every_days": 30})
        assert (r.status_code, r.json()) == (422, {"error": "No such person."})


def test_editing_the_person_leaves_the_cadence_alone(client, app, pinned):
    pid = person(app.state.db, every=30, set_days_ago=5)
    client.put(f"/api/people/{pid}", json={"name": "Renamed Person", "category": "stay_in_touch"})
    got = client.get(f"/api/people/{pid}").json()
    assert (got["follow_up_every_days"], got["cadence_set_at"]) == (30, ago(5))


def test_a_cadence_change_is_logged_without_names(client, app, pinned):
    pid = person(app.state.db, "Private Name")
    client.put(f"/api/people/{pid}/cadence", json={"every_days": 14})
    row = app.state.db.one("SELECT detail FROM activity WHERE event='cadence'")
    assert row["detail"] == f"id={pid} every=14" and "Private" not in row["detail"]
