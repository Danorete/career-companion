# Plan: the Maintain workflow (follow-up cadence, Due Today, screen-aware assistant)

Date: 2026-12-05. Branch: `feat/maintain-workflow`, from `main` at `045127b` (PR #8 merged).
Related decisions: D42 (user and developer versions), D55 (practice data), D57 (upgrades are one transaction).

## Goal

Some people already have their network and only need to keep it warm. For them, Link offers a second way in:
the **Maintain** workflow. It shows who is due for a check-in today and helps write the message. The current
experience becomes the **Guided** workflow and stays the default.

## Constraints

- Do not rebuild what exists: Quick Log, the "Stay in touch" category and the last-conversation date stay as they are.
- No new external integrations or OAuth flows. The Google sign-in, calendar and email code merged in PR #8 stays as-is.
- The setting is called **Workflow** (`guided` | `maintain`). It is separate from the user/developer version
  (`Settings.ui_mode`, D42) and must never share wording with it.
- Every upgrade to the database keeps D57: it runs inside the single `_open()` transaction, and the upgrade test
  covers it.
- `TESTING.md`: tests use invented data and the `mock_ai` fixture. Each new test is checked by breaking the code on
  purpose.

## Decisions taken in review

- **The due date is worked out each time, never stored.** due = the later of (the date of the person's last
  conversation, `cadence_set_at`) + `follow_up_every_days`. A Quick Log resets it without any extra code. Nothing is
  written per cycle, so nothing can go stale.
- **Someone with no conversation yet** is due one full cadence after the cadence was set (`cadence_set_at`).
- **Cadences allowed:** 14, 30 or 60 days, or none. Any category may have one. "Paused" people keep their cadence but
  are never due.
- **Workflow lives in the database** (`kv` key `workflow`), not in config or environment variables. The web
  version keeps one database per person, a switch needs no restart, and the server reads it on every request.
- **Practice data never counts** (`is_sample = 1` people are never due).
- **One entry per person.** If someone is due by cadence and also has a pending reminder, Today shows them once,
  with both reasons.

## Step 1: data and setting (built, D58)

- Database version 9 adds `items.follow_up_every_days` (`INTEGER`, null, or 14/30/60 enforced by a `CHECK`) and
  `items.cadence_set_at` (`TEXT`, the local date the cadence was turned on; see D59). It is added in `Database._migrate()`, inside the D57
  transaction.
- `services.get_workflow(db)` and `services.set_workflow(db, value)` read and write the `kv` key `workflow`.
  A missing or unknown value reads as `guided`.
- The API: `GET /api/bootstrap` includes `workflow`. `PUT /api/settings/workflow` takes `{"workflow": "guided" |
  "maintain"}` and refuses anything else.
- Tests: a version 6 and a version 8 database each upgrade to version 9 with every table and column a fresh
  database has, and keep their rows. The workflow defaults to Guided, saves, survives a restart, refuses unknown
  values, and an unexpected stored value reads as Guided.

## Step 2: cadence and Due Today on Today (built, D59)

- On a person's page, the user can set the cadence to none, every 14, every 30 or every 60 days. Setting it records
  `cadence_set_at`; clearing it clears both columns.
- `services.due_today(db, today)` returns the people due on or before `local_today()`: not paused, not practice
  data, ordered by most overdue. Each person appears once; one with a pending reminder carries both reasons.
- When the Workflow is Maintain, Today shows a **Due Today** queue: name, how long since you last talked, the
  cadence, and quick actions (Quick Log, open the person).
- **Today has a small Guided / Maintain switch or link**, so changing the way in does not mean going to Settings.
  Settings has the same control.
- Switching back to Guided keeps every cadence and only hides the queue.
- Known limit, recorded and not fixed here: `local_today()` uses a single `settings.timezone` per running copy.

## Step 3: a screen-aware assistant (built, D60)

- The browser sends only a view name from a fixed list (the hash router's pages, for example `today`, `people`). The server builds
  everything else from the database: the Workflow, and in Maintain the Due Today list from the same query Today
  uses.
- The screen context has at most 10 people. For each, it has only id, name, category, the date of the last
  conversation and the cadence. It leaves out `private_notes` and `shareable_context`. It is wrapped as
  `wrap_untrusted("screen_state", ..., limit≈1500)`.
- **In Maintain, the assistant offers a short check-in message draft** for someone on the Due Today list only when
  the user asks to reach out, asks what to say, or starts a check-in. It adds no draft when the user is only logging
  a finished conversation, and skips beginner walkthroughs unless asked. It never sends or saves anything.
- Tests: the context is capped and leaves out private fields; a view name outside the list is refused; Guided adds
  no Due Today list; text in a contact's name that looks like an instruction stays inside the fence.

## Out of scope

New integrations, automatic sending, storing due dates, and timezones per person in the web version.
