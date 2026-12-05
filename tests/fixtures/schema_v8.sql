-- A Link database exactly as version 8 (main at 045127b, after PR #8) created it. Used to test upgrades.
CREATE TABLE kv (key TEXT PRIMARY KEY, value TEXT NOT NULL);
CREATE TABLE memory (
    id INTEGER PRIMARY KEY, kind TEXT NOT NULL, audience TEXT NOT NULL DEFAULT '',
    text TEXT NOT NULL, provenance TEXT NOT NULL, is_sample INTEGER NOT NULL DEFAULT 0,
    created_at TEXT NOT NULL, updated_at TEXT NOT NULL);
CREATE TABLE evidence (
    id INTEGER PRIMARY KEY, title TEXT NOT NULL, claim TEXT NOT NULL,
    metrics TEXT NOT NULL DEFAULT '[]', source_ref TEXT NOT NULL DEFAULT '',
    status TEXT NOT NULL DEFAULT 'unverified_user_claim',
    permitted_uses TEXT NOT NULL DEFAULT '[]', do_not_claim TEXT NOT NULL DEFAULT '',
    confidential INTEGER NOT NULL DEFAULT 0, provenance TEXT NOT NULL,
    is_sample INTEGER NOT NULL DEFAULT 0, created_at TEXT NOT NULL, updated_at TEXT NOT NULL);
CREATE TABLE items (
    id INTEGER PRIMARY KEY, kind TEXT NOT NULL, title TEXT NOT NULL, org TEXT NOT NULL DEFAULT '',
    private_notes TEXT NOT NULL DEFAULT '', shareable_context TEXT NOT NULL DEFAULT '',
    status TEXT NOT NULL DEFAULT 'active', is_sample INTEGER NOT NULL DEFAULT 0,
    created_at TEXT NOT NULL, updated_at TEXT NOT NULL, category TEXT NOT NULL DEFAULT '', profile_link TEXT NOT NULL DEFAULT '');
CREATE TABLE interactions (
    id INTEGER PRIMARY KEY, item_id INTEGER REFERENCES items(id) ON DELETE SET NULL,
    source TEXT NOT NULL, note TEXT NOT NULL DEFAULT '', summary TEXT NOT NULL DEFAULT '',
    uncertain TEXT NOT NULL DEFAULT '', commitments TEXT NOT NULL DEFAULT '', next_steps TEXT NOT NULL DEFAULT '',
    exchange TEXT NOT NULL DEFAULT '', when_kind TEXT NOT NULL DEFAULT 'unknown', occurred_on TEXT,
    when_text TEXT NOT NULL DEFAULT '', sort_date TEXT NOT NULL, is_sample INTEGER NOT NULL DEFAULT 0,
    created_at TEXT NOT NULL, updated_at TEXT NOT NULL DEFAULT '');
CREATE INDEX interactions_person ON interactions(item_id);
CREATE TABLE actions (
    id INTEGER PRIMARY KEY, item_id INTEGER REFERENCES items(id) ON DELETE SET NULL,
    kind TEXT NOT NULL, title TEXT NOT NULL, state TEXT NOT NULL DEFAULT 'suggested',
    commitment INTEGER NOT NULL DEFAULT 0, importance INTEGER NOT NULL DEFAULT 2,
    effort_min INTEGER NOT NULL DEFAULT 15, deadline TEXT, where_left_off TEXT NOT NULL DEFAULT '',
    is_sample INTEGER NOT NULL DEFAULT 0, created_at TEXT NOT NULL, updated_at TEXT NOT NULL,
    completed_at TEXT);
CREATE TABLE drafts (
    id INTEGER PRIMARY KEY, action_id INTEGER REFERENCES actions(id) ON DELETE CASCADE,
    purpose TEXT NOT NULL, audience TEXT NOT NULL DEFAULT '', body TEXT NOT NULL,
    claims TEXT NOT NULL DEFAULT '[]', gaps TEXT NOT NULL DEFAULT '[]',
    report TEXT NOT NULL DEFAULT '{}', source TEXT NOT NULL,
    created_at TEXT NOT NULL, updated_at TEXT NOT NULL);
CREATE TABLE draft_versions (
    id INTEGER PRIMARY KEY, draft_id INTEGER NOT NULL REFERENCES drafts(id) ON DELETE CASCADE,
    body TEXT NOT NULL, purpose TEXT NOT NULL, audience TEXT NOT NULL,
    claims TEXT NOT NULL DEFAULT '[]', gaps TEXT NOT NULL DEFAULT '[]', source TEXT NOT NULL,
    created_at TEXT NOT NULL);
CREATE TABLE outcomes (
    id INTEGER PRIMARY KEY, item_id INTEGER REFERENCES items(id) ON DELETE CASCADE,
    action_id INTEGER REFERENCES actions(id) ON DELETE SET NULL,
    type TEXT NOT NULL, note TEXT NOT NULL DEFAULT '', occurred_on TEXT NOT NULL,
    created_at TEXT NOT NULL);
CREATE TABLE reminders (
    id INTEGER PRIMARY KEY, action_id INTEGER REFERENCES actions(id) ON DELETE CASCADE,
    text TEXT NOT NULL, due_on TEXT NOT NULL, state TEXT NOT NULL DEFAULT 'pending',
    created_at TEXT NOT NULL);
CREATE TABLE ideas (
    id INTEGER PRIMARY KEY, text TEXT NOT NULL, state TEXT NOT NULL DEFAULT 'parked',
    created_at TEXT NOT NULL);
CREATE TABLE imports (
    id INTEGER PRIMARY KEY, kind TEXT NOT NULL, label TEXT NOT NULL, content TEXT NOT NULL,
    created_at TEXT NOT NULL, item_id INTEGER REFERENCES items(id) ON DELETE SET NULL);
CREATE TABLE proposals (
    id INTEGER PRIMARY KEY, kind TEXT NOT NULL, payload TEXT NOT NULL,
    rationale TEXT NOT NULL DEFAULT '', state TEXT NOT NULL DEFAULT 'pending',
    session_id INTEGER, created_at TEXT NOT NULL, decided_at TEXT);
CREATE TABLE sessions (
    id INTEGER PRIMARY KEY, started_at TEXT NOT NULL, ended_at TEXT,
    minutes INTEGER NOT NULL DEFAULT 20, focus_action_id INTEGER);
CREATE TABLE messages (
    id INTEGER PRIMARY KEY, session_id INTEGER REFERENCES sessions(id) ON DELETE CASCADE,
    role TEXT NOT NULL, content TEXT NOT NULL, has_import INTEGER NOT NULL DEFAULT 0,
    created_at TEXT NOT NULL);
CREATE TABLE ledger (
    id INTEGER PRIMARY KEY, ts TEXT NOT NULL, month TEXT NOT NULL, day TEXT NOT NULL,
    session_id INTEGER, call_type TEXT NOT NULL, model TEXT NOT NULL, status TEXT NOT NULL,
    reserved_usd REAL NOT NULL DEFAULT 0, cost_usd REAL NOT NULL DEFAULT 0,
    in_tok INTEGER NOT NULL DEFAULT 0, out_tok INTEGER NOT NULL DEFAULT 0,
    cw_tok INTEGER NOT NULL DEFAULT 0, cr_tok INTEGER NOT NULL DEFAULT 0,
    note TEXT NOT NULL DEFAULT '');
CREATE TABLE connection_plans (
    id INTEGER PRIMARY KEY, item_id INTEGER REFERENCES items(id) ON DELETE SET NULL,
    mode TEXT NOT NULL, status TEXT NOT NULL DEFAULT 'pending', source TEXT NOT NULL,
    inputs TEXT NOT NULL, payload TEXT NOT NULL, result TEXT NOT NULL DEFAULT '{}',
    created_at TEXT NOT NULL, updated_at TEXT NOT NULL);
CREATE TABLE encounter_candidates (
    id INTEGER PRIMARY KEY, source TEXT NOT NULL, event_id TEXT NOT NULL, address TEXT NOT NULL,
    name TEXT NOT NULL, name_guessed INTEGER NOT NULL DEFAULT 0, title TEXT NOT NULL DEFAULT '',
    starts_at TEXT NOT NULL, ends_at TEXT NOT NULL DEFAULT '', reason TEXT NOT NULL,
    state TEXT NOT NULL DEFAULT 'pending', item_id INTEGER REFERENCES items(id) ON DELETE SET NULL,
    created_at TEXT NOT NULL, decided_at TEXT,
    checkin_state TEXT NOT NULL DEFAULT 'open', checkin_at TEXT,
    interaction_id INTEGER REFERENCES interactions(id) ON DELETE SET NULL,
    UNIQUE(source, event_id, address));
CREATE TABLE email_contacts (
    id INTEGER PRIMARY KEY, address TEXT NOT NULL UNIQUE, name TEXT NOT NULL DEFAULT '',
    sent INTEGER NOT NULL DEFAULT 0, received INTEGER NOT NULL DEFAULT 0, last_at TEXT NOT NULL,
    last_direction TEXT NOT NULL, state TEXT NOT NULL DEFAULT 'pending',
    item_id INTEGER REFERENCES items(id) ON DELETE SET NULL, decided_at TEXT, updated_at TEXT NOT NULL);
CREATE TABLE activity (
    id INTEGER PRIMARY KEY, ts TEXT NOT NULL, event TEXT NOT NULL, detail TEXT NOT NULL DEFAULT '');
PRAGMA user_version=8;
