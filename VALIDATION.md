# Desktop workflow validation

Date: 2026-11-12. Platform: Linux, Python 3.12, headless Chromium.

`python -m pytest -q`: **168 passed**.

Coverage added for: value before contact entry; pending proposals with no domain writes;
explicit/idempotent confirmation; association without duplicates; preserving existing commitments;
unknown encounter dates; manual fallback; preventing invented names and planning-generated outward
openings; exclusion of private notes, constraints and chat; approved-context rehearsals; working
preferences used only in planning; dismissible substantive follow-ups; all opportunity request types;
export/deletion; and validation of malformed identifiers and modes.

Two browser scripts passed, using temporary synthetic databases and mock AI:

- `scripts/check_connection_browser.py`: no-contact onboarding, encounter review, person creation,
  preparation, rehearsal, separate message drafting, reload/resume and referral choice.
- `scripts/check_people_browser.py`: the existing People/Quick log, date, review, direct editor,
  search, and layout regression flow.

No JavaScript errors. `node --check` and `git diff --check` passed. Live model behavior,
provider billing, Safari and Keychain were not tested. No paid requests were made.

## Connection Studio design pass

All 170 Python regression tests passed. People and guided desktop browser scripts passed again.
New `scripts/check_studio_browser.py` passed: keyboard directory selection; roving person tabs;
recorded conversations rendering as text; saving/completing/undoing next steps without false contact;
Link panel expansion/resizing; light and dark appearance; desktop overflow check at 1280px;
Guidance attribution; and opening work without starting a timed session. No JavaScript errors.
Screenshots were visually inspected; a DOM-array rendering issue and a dark surface override were
corrected. Syntax and whitespace checks passed. No real-provider calls were made.

### Avatar and guide update
170 Python tests pass. `scripts/check_avatar_browser.py` verifies real click advancement, quick-log typing, pause/resume/replay, note preservation, no automatic interaction saves and no JavaScript errors in Chromium with mock AI. Existing desktop regression script checks remain applicable. macOS/Safari and live API behavior remain unverified.

`graphify update .` could not run because the graphify executable is unavailable in this environment.

### Quality-of-life and motion update
173 Python tests pass, including local-draft retention consent, no automatic timeline/tasks/memory, limits/foreign-Origin protection, and exact task undo preserving other tasks and reminder dates. `check_qol_browser.py` passes draft recovery across navigation/reload, save undo, existing-person suggestions, reminder shortcuts, completion undo, pause/undo and reduced motion. Guide, Studio and guided connection browser suites also passed during this update, using only temporary synthetic data and mock AI. No macOS/Safari/live-provider verification was performed. JavaScript syntax and git whitespace checks pass. Graphify is unavailable, so its update command could not run.

### Conversation scope update
175 Python tests pass. Added checks that selected relationship context and reviewed summaries reach private planning, while private notes and timeline summaries remain excluded from unapproved outward drafting. Prompt checks retain outward claim validation and explicitly scope private advice away from evidence audits. These verify assembly/instructions, not actual live model compliance; a real conversation remains the acceptance test. Graphify could not run (executable unavailable).

### Networking sources and imagery
199 Python tests pass. Coverage includes CSV preambles/BOM, row/field/URL limits, reviewed selection, preservation of existing notes/organizations, no writes or model calls from previews, email exclusion, repeat-import idempotence, transaction rollback, foreign-Origin rejection, selected-message consent, no unselected text persistence, unknown conversation date, source metadata in private fenced planning, delete/export/wipe cleanup, ICS cancellation/recurrence/timezone labels, alarm/attendee exclusion and no attendance inference.

`check_network_browser.py` passes in Chromium with temporary synthetic files and mock AI: original local imagery loading, connection preview and explicit matching, selected recap without retaining originals, ICS-to-preparation without timeline writes, private relationship-context prompt, snapshot labels, keyboard tabs and dark theme. Existing `check_studio_browser.py` also passes. Screenshots visually inspected in light/dark themes. JavaScript syntax checks and git whitespace check pass. No real user exports, live model calls or macOS/Safari tests were used. Graphify update was attempted but its executable is unavailable.

### First-click usability correction
199 Python tests pass. New `check_first_clicks_browser.py` verifies the Home capability map, primary Import navigation, one-click connection/message/calendar controls, logging and no-network coaching alternatives, and fresh-user onboarding import bypass. All five key entry buttons are visible at 1470×956; the three primary task buttons also fit at 1280×800. Screenshots visually inspected. Existing networking, quality-of-life and guided-coaching browser scripts pass with no JavaScript errors, temporary data and mock AI only. JavaScript syntax/whitespace checks pass. No macOS/Safari verification or live calls in this update. Graphify unavailable; update attempted.

### Today / Import differentiation
199 Python tests pass. Updated `check_first_clicks_browser.py` verifies a real recommended action and compact shortcuts on Today at 1470×956 and 1280×800, absence of the import catalogue on Today, all three source tabs on Import, direct import/logging/preparation links, onboarding bypass and a guided no-contacts empty state. Today/Import screenshots visually inspected. Existing quality-of-life and Studio browser scripts pass with temporary synthetic records and mock AI, no JS errors. No macOS/Safari or real-provider calls in this update. Syntax and whitespace checks pass. Graphify update attempted but executable is unavailable.

### How Link works, progress tracker and walkthrough (D55, 2026-11-19)
392 Python tests pass on Linux, Python 3.13, including 11 new `tests/test_journey.py` tests: the tracker starts at
stage 1, getting oriented finishes it, sample data never counts, each stage flips on its own and in any order, a
suggestion alone is not "reaching out", and a deleted person takes the stage back.

New `scripts/check_walkthrough_browser.py` passes in headless Chromium at 1280×860 (reduced motion) and 390×844
(touch, motion on). It covers How Link works as the first screen and every one of the 33 walkthrough steps with the
practice person, and confirms the agent's typing and clicks. It confirms that clicks and Tab stay out of the inert
page. It counts zero non-GET requests and an unchanged database through the whole tour. It tests Back, Replay step,
Pause and Play, and leaving: Back to How Link works writes nothing, and Esc sends only the orientation flag. Adding a
real person then moves Today's tracker to 50% with a spoken "Stage done". It also covers the why-we-ask lines, the
sample-answer wording with no "[MOCK]" tag, the Menu and Settings entries, and no sideways scrolling. The web check
now walks the tour too and finds no Mac-only wording in any step. All 15 browser checks pass with no JavaScript
errors.

## First live call (2026-12-05)

Run by the maintainer on macOS, in a temporary data folder (`COMPANION_DATA_DIR`), with
`COMPANION_AI_MODE=live`, a key saved with `companion set-key`, and a dedicated Console workspace with a $20
spend limit.

- `companion set-key` stored the key in the macOS Keychain and live mode read it back. This is the first run
  of the app on macOS.
- One chat message: "What should I focus on this week?" The reply was a real model reply (not labelled
  mock). With an empty data folder it said it had no goals, recommendations or evidence to go on, suggested
  one low-effort outreach step, and asked what the user is trying to move forward. It did not invent people,
  goals or history. Pass.
- Activity log: `ai_call type=companion_turn model=claude-sonnet-5-5 in=117 out=209 cost_usd=0.00561`.
  Uncached input and output alone price at $0.00232; the remaining $0.00329 matches about 1,300 tokens of
  prompt-cache writes at $2.50/MTok, which the log line does not show. This is an inference from the prices,
  not a reading of the ledger.

Still open: compare $0.00561 with the Console's usage page; run drafting, comparison, Quick log, connection
planning and extraction live; Safari. The account also holds promotional credits; whether the workspace
spend limit counts credit-funded usage is not known.
