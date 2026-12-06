"""Follow-up cadence and the Due Today list (the Maintain workflow, D58/D59).

Rules this module keeps:
  * A due date is never stored. It is the later of the last conversation's date and `cadence_set_at`, plus the
    cadence in days. Logging a conversation moves it forward without any extra code.
  * Paused people and practice data (`is_sample = 1`) are never due.
  * Each person appears once. A person due by cadence who also has a reminder due carries both reasons.
"""

from __future__ import annotations

from datetime import date, timedelta

from .db import Database

CADENCES = (14, 30, 60)
PROMPT_LIMIT = 5

# The date of the most recent timeline entry: logs (interactions) and outcomes recorded before D28.
# sort_date is what the timeline itself orders by: the exact date, a rough date for "last week", or the day it was
# logged when the user didn't know.
_LAST_ON = ("(SELECT MAX(d) FROM (SELECT sort_date AS d FROM interactions WHERE item_id=i.id"
            " UNION ALL SELECT occurred_on FROM outcomes WHERE item_id=i.id))")


def due_on(every_days: int | None, cadence_set_at: str | None, last_on: str | None) -> date | None:
    """When this person is next due, or None if they have no cadence (or nothing to count from)."""
    if not every_days:
        return None
    anchors = [date.fromisoformat(d[:10]) for d in (last_on, cadence_set_at) if d]
    if not anchors:
        return None
    return max(anchors) + timedelta(days=every_days)


def due_today(db: Database, today: date) -> list[dict]:
    """People to check in with today, most overdue first. Each person once, with every reason that applies."""
    people: dict[int, dict] = {}

    def entry(row: dict) -> dict:
        return people.setdefault(row["id"], {
            "id": row["id"], "name": row["title"], "org": row["org"], "category": row["category"],
            "follow_up_every_days": row["follow_up_every_days"], "last_on": row["last_on"], "reasons": []})

    cadenced = db.q(f"SELECT i.id, i.title, i.org, i.category, i.follow_up_every_days, i.cadence_set_at,"
                    f" {_LAST_ON} AS last_on FROM items i WHERE i.kind='relationship' AND i.is_sample=0"
                    f" AND i.category!='paused' AND i.follow_up_every_days IS NOT NULL")
    for row in cadenced:
        when = due_on(row["follow_up_every_days"], row["cadence_set_at"], row["last_on"])
        if when and when <= today:
            entry(row)["reasons"].append({"kind": "cadence", "every_days": row["follow_up_every_days"],
                                          "due_on": when.isoformat()})

    reminded = db.q(f"SELECT i.id, i.title, i.org, i.category, i.follow_up_every_days, {_LAST_ON} AS last_on,"
                    f" r.id AS reminder_id, r.text, r.due_on FROM reminders r JOIN actions a ON a.id=r.action_id"
                    f" JOIN items i ON i.id=a.item_id WHERE r.state='pending' AND r.due_on<=?"
                    f" AND i.kind='relationship' AND i.is_sample=0 AND i.category!='paused'"
                    f" ORDER BY r.due_on ASC, r.id ASC", (today.isoformat(),))
    for row in reminded:
        entry(row)["reasons"].append({"kind": "reminder", "reminder_id": row["reminder_id"], "text": row["text"],
                                      "due_on": row["due_on"]})

    out = []
    for person in people.values():
        earliest = min(date.fromisoformat(r["due_on"]) for r in person["reasons"])
        out.append({**person, "due_on": earliest.isoformat(), "days_overdue": (today - earliest).days})
    return sorted(out, key=lambda p: (p["due_on"], p["name"].lower(), p["id"]))


def cadence_prompt(db: Database, limit: int = PROMPT_LIMIT) -> list[dict]:
    """For an empty Due Today: recent real people with no cadence yet, so the screen isn't a dead end."""
    return db.q(f"SELECT i.id, i.title AS name, i.org, i.category, {_LAST_ON} AS last_on FROM items i"
                f" WHERE i.kind='relationship' AND i.is_sample=0 AND i.category!='paused'"
                f" AND i.follow_up_every_days IS NULL"
                f" ORDER BY last_on IS NULL, last_on DESC, i.created_at DESC, i.id DESC LIMIT ?", (limit,))
