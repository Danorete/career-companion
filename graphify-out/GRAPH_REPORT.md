# Graph Report - career-companion  (2026-12-05)

## Corpus Check
- 106 files · ~134,756 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 7 file(s) not represented in the graph (top: (none) 2, .woff2 2, .css 2)

## Summary
- 2026 nodes · 5366 edges · 104 communities (79 shown, 25 thin omitted)
- Extraction: 88% EXTRACTED · 12% INFERRED · 0% AMBIGUOUS · INFERRED: 624 edges (avg confidence: 0.89)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `e13210fe`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- need
- test_web.py
- create_app
- app.js
- test_ai_gateway.py
- pytest
- Database
- test_workflows.py
- tests/test_validate_and_ranking.py
- test_launcher.py
- network_imports.py
- launcher.py
- AllowlistTransport
- CLAUDE.md
- career-companion
- Web Interface Guidelines
- chrome-devtools
- Progress
- coaching.py
- config.py
- test_connection_coaching.py
- Database
- create
- insert
- Link
- Setting up the Link coach in Gemini
- test_people.py
- cli.py
- test_checkins.py
- link-guide.js
- test_nudges.py
- create
- Message patterns
- Secrets
- nudges.py
- Connection Studio design pass
- encounters.py
- Coaching playbook
- Link — handoff
- Link Coach
- GoogleMail
- Guidance
- Plain language
- test_mail.py
- companion/__init__.py
- Examples
- Link Coach: paste-ready Gem
- test_due_today.py
- db.py
- Test results
- test_a_refused_all_folders_list_falls_back_to_the_inbox_and_a_403_says_why
- test_calendar_connect.py
- Testing standard
- WebConfig
- ai.py
- create
- json
- connection_plans
- httpx
- nudge_agent.py
- check_walkthrough_browser.py
- Database
- google
- conftest.py
- check_companion_browser.py
- Accounts
- test_calendar_connect.py
- create
- test_journey.py
- Settings
- ConnectorError
- calendar_provider
- check_nudges_browser.py
- Plan: the Maintain workflow (follow-up cadence, Due Today, screen-aware assistant)
- Security
- web.py
- Settings
- ConnectorTransport
- delete
- local_today
- security.py
- EncryptedFileSecrets
- journey
- build_notifier
- Plain-language backlog (from the D53 audit, 2026-11-19)
- launcher_key_ok
- pytest
- default_data_dir
- through_google
- connectors.py
- create_web_app
- NewerDatabaseError
- SampleCalendar
- KeyringSecrets
- SampleMail
- OAuthFlows

## God Nodes (most connected - your core abstractions)
1. `create_app()` - 186 edges
2. `Database` - 161 edges
3. `h()` - 62 edges
4. `Settings` - 55 edges
5. `In` - 49 edges
6. `api()` - 43 edges
7. `RuleError` - 42 edges
8. `render()` - 41 edges
9. `act()` - 37 edges
10. `insert()` - 37 edges

## Surprising Connections (you probably didn't know these)
- `Step 2: cadence and Due Today on Today (built, D59)` --references--> `local_today()`  [INFERRED]
  docs/plans/2026-12-05-maintain-workflow.md → src/companion/services.py
- `Verified platform facts (official docs, checked 2026-11-10)` --references--> `Usage`  [INFERRED]
  DECISIONS.md → src/companion/budget.py
- `D59 — The Maintain workflow, step 2: Due Today, the cadence control and the switch on Today (2026-12-05)` --references--> `local_today()`  [INFERRED]
  DECISIONS.md → src/companion/services.py
- `Decisions` --references--> `fx()`  [INFERRED]
  DECISIONS.md → src/companion/static/app.js
- `D43 — Calendar connect, first slice (2026-11-17)` --references--> `KeyringSecrets`  [INFERRED]
  DECISIONS.md → src/companion/keys.py

## Import Cycles
- None detected.

## Communities (104 total, 25 thin omitted)

### Community 0 - "need"
Cohesion: 0.12
Nodes (17): Workflow improvements, action_add(), action_edit(), action_note(), draft_copied(), draft_generate(), draft_restore(), draft_save() (+9 more)

### Community 1 - "test_web.py"
Cohesion: 0.15
Nodes (26): browser(), csrf(), folders(), sign_in(), signed_in(), test_a_session_ends_after_a_week_unused_and_on_sign_out(), test_a_sign_in_google_did_not_vouch_for_is_refused(), test_a_sign_in_link_works_once_expires_and_cannot_be_invented() (+18 more)

### Community 2 - "create_app"
Cohesion: 0.04
Nodes (35): create_app(), action_state(), actions_list(), checkin_answer(), connection_follow_up_dismiss(), connection_follow_ups(), email_contact_dismiss(), email_contact_keep() (+27 more)

### Community 3 - "app.js"
Cohesion: 0.07
Nodes (118): act(), actionForm(), api(), applyMode(), applyTheme(), cadenceControl(), checkinCard(), closeMenus() (+110 more)

### Community 4 - "test_ai_gateway.py"
Cohesion: 0.14
Nodes (25): AIUnavailable, CompanionTurn, DraftOut, NeverSent, ai_smoke(), compare(), connection_plan(), connection_practice() (+17 more)

### Community 5 - "pytest"
Cohesion: 0.05
Nodes (29): Budget, BudgetBlocked, cost_usd(), estimate_tokens(), _rates(), Usage, worst_case_usd(), test_cost_matches_published_prices() (+21 more)

### Community 6 - "Database"
Cohesion: 0.06
Nodes (54): ActionIn, AssignIn, BulkEntry, CadenceIn, ChatIn, CheckinIn, CompareIn, ConfirmAllIn (+46 more)

### Community 7 - "test_workflows.py"
Cohesion: 0.09
Nodes (16): done_ids(), evidence(), setup(), test_approved_entries_can_be_added_as_confirmed_in_bulk(), test_copying_or_saving_a_draft_never_marks_it_sent(), test_each_setup_step_flips_on_its_own(), test_export_contains_everything_and_wipe_removes_it(), test_manual_edit_is_rechecked() (+8 more)

### Community 8 - "tests/test_validate_and_ranking.py"
Cohesion: 0.08
Nodes (42): drafts_list(), preview_calendar(), calendar_preview(), _unescape(), Option, rank(), _score(), _banned() (+34 more)

### Community 9 - "test_launcher.py"
Cohesion: 0.08
Nodes (24): hooks_in(), make(), settings_in(), test_a_background_start_prints_no_link_and_closes_the_first_one(), test_a_copy_started_before_this_change_says_no_version_and_counts_as_older(), test_a_link_that_is_not_running_is_started_then_opened(), test_a_real_git_pull_runs_the_hook(), test_a_running_link_is_asked_for_a_fresh_link_and_the_browser_opens_it() (+16 more)

### Community 10 - "network_imports.py"
Cohesion: 0.20
Nodes (17): Examples, seed(), sent(), test_compare_drops_evidence_ids_the_model_invented(), test_compare_request_contains_no_private_canary(), test_draft_citing_withheld_evidence_is_blocked(), test_draft_request_contains_no_private_canary(), test_invalid_and_excess_proposals_are_dropped() (+9 more)

### Community 11 - "launcher.py"
Cohesion: 0.13
Nodes (21): _launcher(), app_path(), applescript_source(), _applescript_string(), ask_for_link(), _base(), code_version(), ensure_key() (+13 more)

### Community 17 - "Web Interface Guidelines"
Cohesion: 0.40
Nodes (4): Guidelines Source, How It Works, Usage, Web Interface Guidelines

### Community 19 - "Progress"
Cohesion: 0.09
Nodes (19): Avatar + walkthrough, Clear first clicks, Connection-first continuation — 2026-11-12 (Codex), Connection Studio design implementation — 2026-11-12, Conversation scope fix, Current state (2026-11-13), Daily home / Import separation, Done (+11 more)

### Community 20 - "coaching.py"
Cohesion: 0.12
Nodes (23): Gateway, ConfirmInput, _decode(), generate(), get_plan(), Input, list_plans(), PlanInput (+15 more)

### Community 21 - "config.py"
Cohesion: 0.16
Nodes (3): first_time_screen(), no_mac_words(), sign_in()

### Community 22 - "test_connection_coaching.py"
Cohesion: 0.15
Nodes (15): ConnectionPlan, manual_plan(), generate(), test_confirm_does_not_overwrite_existing_commitment(), test_confirm_is_explicit_and_idempotent(), test_every_opportunity_request_type_uses_pending_plan(), test_existing_person_association_avoids_duplicate(), test_model_cannot_invent_name_or_write_records() (+7 more)

### Community 23 - "Database"
Cohesion: 0.10
Nodes (35): item_add(), starter_import(), follow_up_candidates(), Database, _candidate(), dismiss(), _ignored(), active_session() (+27 more)

### Community 24 - "create"
Cohesion: 0.24
Nodes (10): create(), choose(), history(), messageTools(), practiceTools(), review(), simpleSave(), skip() (+2 more)

### Community 25 - "insert"
Cohesion: 0.10
Nodes (29): evidence_add(), evidence_edit(), idea_decide(), items_list(), sample(), today(), load_demo(), log() (+21 more)

### Community 26 - "Link"
Cohesion: 0.08
Nodes (24): Adding a person, step by step, Connect Google Calendar (optional), Connection-first workflow (2026-11-12), Connection Studio design, Conversation context, Everyday connection workflow, Guided desktop connection building, How Link works, your progress, and the walkthrough (+16 more)

### Community 27 - "Setting up the Link coach in Gemini"
Cohesion: 0.17
Nodes (11): Important: build a skill, not a Gem, Links to recheck, Setting up the Link coach in Gemini, Sharing with testers, Steps, Test it before sharing (10 minutes), What this prototype can and can't test, What to measure with testers (+3 more)

### Community 28 - "test_people.py"
Cohesion: 0.07
Nodes (25): make_old(), shape(), test_a_database_from_a_newer_link_is_refused_and_left_untouched(), test_a_failed_upgrade_leaves_the_database_exactly_as_it_was(), test_a_version_six_database_ends_up_with_the_same_tables_and_columns_as_a_fresh_one(), test_opening_an_upgraded_database_again_changes_nothing(), test_versions_six_and_eight_upgrade_to_nine_like_a_fresh_database(), version() (+17 more)

### Community 29 - "cli.py"
Cohesion: 0.06
Nodes (30): Career Companion: decision record, D28 — Connection-first workflow (2026-11-12), D30 — Connection Studio desktop design (2026-11-12), D31 — Link avatar and optional interactive guide, D32 — Everyday usability and motion, D33 — Advice is not an evidence audit, D34 — Reviewable networking snapshots, D35 — Imagery that supports connection workflows (+22 more)

### Community 30 - "test_checkins.py"
Cohesion: 0.34
Nodes (11): due(), kept(), logs(), test_a_promise_becomes_the_next_step_with_a_reminder(), test_a_promise_never_replaces_a_next_step_you_already_have(), test_asked_an_hour_after_the_meeting_and_expired_after_a_week(), test_disconnecting_and_removing_calendar_data_keeps_the_notes_you_saved(), test_each_check_in_is_answered_once_and_bad_input_is_refused() (+3 more)

### Community 31 - "link-guide.js"
Cohesion: 0.38
Nodes (9): advance(), clear(), draw(), finish(), node(), pause(), position(), save() (+1 more)

### Community 32 - "test_nudges.py"
Cohesion: 0.14
Nodes (24): at(), db(), Notifier, reminder_for(), signed_in(), test_a_check_in_that_is_due_counts_as_a_follow_up(), test_a_computer_that_was_asleep_still_sends_later_the_same_day(), test_a_dry_run_shows_nothing_and_changes_nothing() (+16 more)

### Community 33 - "create"
Cohesion: 0.15
Nodes (24): Cancel, create(), blockPage(), build(), context(), finishTyping(), goTo(), keepUp() (+16 more)

### Community 34 - "Message patterns"
Cohesion: 0.20
Nodes (9): 1. Follow-up after a conversation (four parts), 2. First message to someone you have not met, 3. Thank-you after help or an introduction, 4. Asking for help (advice, review, or an introduction), 5. Reconnecting after silence, Avoid, Keeping a promise ("I'll send you the article"), Message patterns (+1 more)

### Community 35 - "Secrets"
Cohesion: 0.14
Nodes (16): FolderSecrets, google(), ok_handler(), Secrets, test_a_refused_refresh_removes_the_saved_sign_in_and_shows_a_safe_message(), test_authorize_url_uses_pkce_state_and_read_only_scope(), test_events_ask_google_only_for_the_fields_link_keeps(), test_export_includes_candidates_but_never_a_token() (+8 more)

### Community 36 - "nudges.py"
Cohesion: 0.16
Nodes (18): nudges_info(), nudges_pause(), nudges_resume(), nudges_save(), due_keys(), _eligible(), get_settings(), get_state() (+10 more)

### Community 37 - "Connection Studio design pass"
Cohesion: 0.18
Nodes (10): Avatar and guide update, Connection Studio design pass, Conversation scope update, Desktop workflow validation, First-click usability correction, First live call (2026-12-05), How Link works, progress tracker and walkthrough (D55, 2026-11-19), Networking sources and imagery (+2 more)

### Community 38 - "encounters.py"
Cohesion: 0.09
Nodes (32): calendar_sync(), checkins_due(), email_sync(), person_get(), now(), _addresses(), answer_checkin(), detect() (+24 more)

### Community 39 - "Coaching playbook"
Cohesion: 0.29
Nodes (6): After (the first 48 hours matter), Before a conversation (coffee chat, career fair, meetup), Coaching playbook, During, I don't know where to start (no contacts yet), When students say...

### Community 40 - "Link — handoff"
Cohesion: 0.33
Nodes (5): Checks and what is still unverified, Link — handoff, Open threads, Run it on your Mac, What the current build contains

### Community 41 - "Link Coach"
Cohesion: 0.29
Nodes (6): Drafting messages, How to help, Link Coach, References (read when needed), Rules you never break, Start of every chat

### Community 42 - "GoogleMail"
Cohesion: 0.20
Nodes (4): GoogleMail, normalize_message(), test_a_sent_message_with_only_a_to_address_keeps_its_recipient(), test_mail_traffic_may_reach_only_google_sign_in_and_gmail()

### Community 43 - "Guidance"
Cohesion: 0.40
Nodes (4): About Streamline, Guidance, Guidance icons / Streamline, Open-source license

### Community 44 - "Plain language"
Cohesion: 0.33
Nodes (5): Honest privacy wording (say this if asked, or at the start if the student seems worried), Plain language, What Link is (use if someone asks), What not to promise, Words to use

### Community 45 - "test_mail.py"
Cohesion: 0.14
Nodes (16): test_starting_from_someone_you_email_keeps_that_suggestion(), Mail, make(), msg(), synced(), test_a_bad_decision_is_refused_and_decisions_are_final(), test_a_version_seven_database_gains_the_email_table(), test_delete_everything_also_cancels_the_email_sign_in() (+8 more)

### Community 46 - "companion/__init__.py"
Cohesion: 0.09
Nodes (7): chip(), first_run(), from_the_calendar(), primary(), question(), serve(), shot()

### Community 47 - "Examples"
Cohesion: 0.40
Nodes (4): Example 1: starting from zero, Example 2: following up and keeping a promise, Example 3: a student who froze, Examples

### Community 48 - "Link Coach: paste-ready Gem"
Cohesion: 0.50
Nodes (3): Instructions (paste everything below this line into the Instructions box), Knowledge files to upload (Gem editor → Knowledge → Add files), Link Coach: paste-ready Gem

### Community 49 - "test_due_today.py"
Cohesion: 0.15
Nodes (31): ago(), ids(), person(), reminder(), talked(), test_a_cadence_change_is_logged_without_names(), test_a_conversation_moves_the_clock(), test_a_future_reminder_and_a_done_reminder_do_not_count() (+23 more)

### Community 50 - "db.py"
Cohesion: 0.11
Nodes (9): D59 — The Maintain workflow, step 2: Due Today, the cadence control and the switch on Today (2026-12-05), matches(), pending(), cadence_prompt(), due_on(), due_today(), matches(), pending() (+1 more)

### Community 51 - "Test results"
Cohesion: 0.14
Nodes (18): Test results, ProposalOut, test_turn_with_pasted_material_cannot_create_proposals(), make_action(), signed_in(), test_data_and_session_progress_survive_restart(), test_draft_report_separates_supported_claims_from_gaps(), test_everything_manual_works_with_ai_off() (+10 more)

### Community 52 - "test_a_refused_all_folders_list_falls_back_to_the_inbox_and_a_403_says_why"
Cohesion: 0.33
Nodes (3): _google_reason(), test_a_refused_all_folders_list_falls_back_to_the_inbox_and_a_403_says_why(), _get()

### Community 53 - "test_calendar_connect.py"
Cohesion: 0.18
Nodes (9): Provider, test_delete_everything_cancels_the_sign_in(), interactions(), test_a_name_alone_is_enough_and_saves_nothing_else(), test_a_next_step_without_a_reminder_day_has_no_reminder(), test_bad_answers_are_refused_before_anything_is_written(), test_every_answer_is_saved_together(), test_how_you_met_becomes_a_dated_line_when_nothing_else_was_remembered() (+1 more)

### Community 54 - "Testing standard"
Cohesion: 0.33
Nodes (5): Do not, Exceptions, How to run them, Purpose, Testing standard

### Community 55 - "WebConfig"
Cohesion: 0.10
Nodes (7): load_google_client_file(), email_mac(), GoogleLogin, LoginError, normalize_email(), WebConfig, test_settings_come_from_the_environment_and_a_web_client_file()

### Community 56 - "ai.py"
Cohesion: 0.11
Nodes (15): AIClient, AIRequest, AIResult, Claim, CompareOut, EvidenceCandidate, ExtractOut, LiveAI (+7 more)

### Community 57 - "create"
Cohesion: 0.09
Nodes (43): create(), agent(), checkMark(), chips(), done(), flash(), metStep(), nav() (+35 more)

### Community 58 - "json"
Cohesion: 0.10
Nodes (32): import_connections(), imported_person_source(), preview_connections(), preview_messages(), confirm_connections(), confirm_messages(), connections_preview(), _csv() (+24 more)

### Community 60 - "httpx"
Cohesion: 0.14
Nodes (8): test_only_google_hosts_over_https_can_be_reached(), b64(), config(), FakeGoogle, site(), test_local_testing_on_localhost_uses_a_plain_cookie_without_secure(), test_the_web_command_refuses_unsafe_settings_and_binds_safely(), test_unsafe_settings_refuse_to_start()

### Community 61 - "nudge_agent.py"
Cohesion: 0.30
Nodes (7): _nudge(), spawn_background(), install(), is_installed(), plist_bytes(), plist_path(), uninstall()

### Community 62 - "check_walkthrough_browser.py"
Cohesion: 0.41
Nodes (9): counts(), laptop(), next_step(), phone(), ready(), serve(), shot(), step_no() (+1 more)

### Community 63 - "Database"
Cohesion: 0.10
Nodes (30): person_clear(), person_next(), confirm(), keep(), _check_source(), _clean(), save_connection(), assign_log() (+22 more)

### Community 65 - "conftest.py"
Cohesion: 0.20
Nodes (8): graphify, Testing, Rules, anon(), app(), client(), db(), mock_ai()

### Community 66 - "check_companion_browser.py"
Cohesion: 0.47
Nodes (6): first_visit(), no_technical(), phone_and_people(), serve(), shot(), visible_words()

### Community 68 - "test_calendar_connect.py"
Cohesion: 0.17
Nodes (22): attendee(), _client_file(), event(), maya(), signed_in(), test_a_guessed_name_can_be_corrected_and_blank_is_refused(), test_a_known_address_is_offered_as_the_same_person(), test_a_name_is_guessed_from_the_address_and_marked_as_a_guess() (+14 more)

### Community 69 - "create"
Cohesion: 0.27
Nodes (14): create(), celebrate(), check(), compact(), ctas(), enter(), nextLink(), render() (+6 more)

### Community 70 - "test_journey.py"
Cohesion: 0.22
Nodes (8): stages(), test_a_drafted_message_counts_as_reaching_out(), test_a_person_or_a_note_finishes_people_and_notes(), test_any_one_piece_of_groundwork_is_enough(), test_evidence_a_saved_job_or_pasted_text_each_count_as_groundwork(), test_reaching_out_needs_a_kept_plan_not_just_a_suggestion(), test_sample_data_never_counts(), test_skip_and_oriented_are_the_same_flag()

### Community 71 - "Settings"
Cohesion: 0.11
Nodes (20): ai_readiness(), prices_are_fresh(), _delete_key(), _launch(), main(), _run(), _set_key(), _status() (+12 more)

### Community 73 - "calendar_provider"
Cohesion: 0.19
Nodes (14): calendar_callback(), calendar_disconnect(), calendar_info(), calendar_provider(), calendar_start(), calendar_status(), cancel_sign_ins(), email_disconnect() (+6 more)

### Community 75 - "Plan: the Maintain workflow (follow-up cadence, Due Today, screen-aware assistant)"
Cohesion: 0.25
Nodes (7): Constraints, Decisions taken in review, Goal, Out of scope, Plan: the Maintain workflow (follow-up cadence, Due Today, screen-aware assistant), Step 2: cadence and Due Today on Today (built, D59), Step 3: a screen-aware assistant

### Community 76 - "Security"
Cohesion: 0.24
Nodes (5): Security, test_a_minted_link_works_once_and_expires(), test_guessing_a_minted_link_counts_toward_the_lockout(), test_reusing_the_first_link_is_still_refused_without_counting_as_a_guess(), test_the_first_link_and_minted_links_are_separate_and_the_first_can_be_closed()

### Community 77 - "web.py"
Cohesion: 0.12
Nodes (3): _derive(), Pool, WipeIn

### Community 78 - "Settings"
Cohesion: 0.29
Nodes (8): build_client(), _quit(), Settings, test_default_mode_is_mock(), test_live_mode_with_stale_prices_stays_off(), test_live_mode_without_key_stays_off(), test_google_client_settings_come_from_the_environment(), test_ui_mode_can_be_set_from_the_environment()

### Community 80 - "delete"
Cohesion: 0.20
Nodes (11): action_delete(), connection_plan_delete(), draft_delete(), evidence_delete(), import_delete(), item_delete(), log_delete(), memory_delete() (+3 more)

### Community 83 - "local_today"
Cohesion: 0.26
Nodes (12): chat(), connection_confirm(), guide_save(), import_messages(), log_add(), log_edit(), outcome_add(), person_cadence() (+4 more)

### Community 85 - "security.py"
Cohesion: 0.24
Nodes (3): _deny(), make_guard(), guard()

### Community 87 - "journey"
Cohesion: 0.25
Nodes (6): bootstrap(), csrf_of(), index(), journey(), journey_oriented(), journey()

### Community 88 - "build_notifier"
Cohesion: 0.33
Nodes (3): build_notifier(), MacNotifier, UnsupportedNotifier

### Community 89 - "Plain-language backlog (from the D53 audit, 2026-11-19)"
Cohesion: 0.40
Nodes (4): Hide in the user version (18), Plain-language backlog (from the D53 audit, 2026-11-19), Rewrite in plain words (39), Show only when relevant (1)

### Community 90 - "launcher_key_ok"
Cohesion: 0.40
Nodes (5): launcher_key_ok(), launcher_quit(), launcher_token(), quit_link(), stop_soon()

### Community 91 - "pytest"
Cohesion: 0.06
Nodes (34): concurrency, cancel-in-progress, group, COMPANION_AI_MODE, os, python, jobs, pytest (+26 more)

### Community 98 - "connectors.py"
Cohesion: 0.19
Nodes (4): _b64(), GoogleCalendar, normalize_google(), _when()

### Community 101 - "create_web_app"
Cohesion: 0.10
Nodes (20): _b64url(), create_web_app(), client_key(), delete_account(), finish(), finish_signin(), guard(), lifespan() (+12 more)

### Community 104 - "NewerDatabaseError"
Cohesion: 0.18
Nodes (4): D57 — Database upgrades run as one transaction, and a newer database is refused (2026-12-05), D58 — The Maintain workflow, step 1: a cadence per person and the Workflow setting (2026-12-05), Step 1: data and setting (built, D58), NewerDatabaseError

## Knowledge Gaps
- **2 isolated node(s):** `career-companion`, `npx`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 589 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **25 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `create_app()` connect `create_app` to `need`, `test_ai_gateway.py`, `pytest`, `Database`, `test_workflows.py`, `tests/test_validate_and_ranking.py`, `test_launcher.py`, `launcher.py`, `coaching.py`, `config.py`, `Database`, `insert`, `test_people.py`, `test_nudges.py`, `Secrets`, `nudges.py`, `encounters.py`, `test_mail.py`, `companion/__init__.py`, `Test results`, `ai.py`, `json`, `connection_plans`, `KeyringSecrets`, `check_walkthrough_browser.py`, `Database`, `conftest.py`, `check_companion_browser.py`, `test_calendar_connect.py`, `Settings`, `calendar_provider`, `check_nudges_browser.py`, `Security`, `web.py`, `Settings`, `delete`, `local_today`, `security.py`, `journey`, `build_notifier`, `launcher_key_ok`, `default_data_dir`, `OAuthFlows`?**
  _High betweenness centrality (0.156) - this node is a cross-community bridge._
- **Are the 3 inferred relationships involving `create_app()` (e.g. with `cancel_sign_ins()` and `.db_path()`) actually correct?**
  _`create_app()` has 3 INFERRED edges - model-reasoned connections that need verification._
- **What connects `career-companion`, `npx` to the rest of the system?**
  _2 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `need` be split into smaller, more focused modules?**
  _Cohesion score 0.11764705882352941 - nodes in this community are weakly interconnected._
- **Why does `Career Companion: decision record` connect `cli.py` to `NewerDatabaseError`, `db.py`, `connection_plans`, `KeyringSecrets`?**
  _High betweenness centrality (0.127) - this node is a cross-community bridge._
- **Are the 79 inferred relationships involving `Database` (e.g. with `Gateway` and `Budget`) actually correct?**
  _`Database` has 79 INFERRED edges - model-reasoned connections that need verification._
- **Should `create_app` be split into smaller, more focused modules?**
  _Cohesion score 0.044444444444444446 - nodes in this community are weakly interconnected._