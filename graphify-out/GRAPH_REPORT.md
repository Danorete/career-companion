# Graph Report - career-companion  (2026-12-05)

## Corpus Check
- 110 files · ~137,314 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 8 file(s) not represented in the graph (top: (none) 2, .woff2 2, .css 2)

## Summary
- 2068 nodes · 5472 edges · 101 communities (81 shown, 20 thin omitted)
- Extraction: 89% EXTRACTED · 11% INFERRED · 0% AMBIGUOUS · INFERRED: 627 edges (avg confidence: 0.89)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `b67e1fa9`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- need
- test_web.py
- create_app
- app.js
- test_ai_gateway.py
- Budget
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
- rows
- ai.py
- test_connection_coaching.py
- Database
- create
- .run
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
- insert
- Coaching playbook
- Link — handoff
- Link Coach
- GoogleMail
- Guidance
- Plain language
- test_mail.py
- budget.py
- Examples
- Link Coach: paste-ready Gem
- test_due_today.py
- db.py
- test_screen_state.py
- test_a_refused_all_folders_list_falls_back_to_the_inbox_and_a_403_says_why
- test_calendar_connect.py
- Testing standard
- WebConfig
- ai.py
- create
- json
- connection_plans
- json
- nudge_agent.py
- WebConfig
- Database
- launcher_key_ok
- pytest
- web.py
- Accounts
- test_calendar_connect.py
- create
- test_journey.py
- Settings
- ConnectorError
- calendar_provider
- check_evidence
- Plan: the Maintain workflow (follow-up cadence, Due Today, screen-aware assistant)
- Settings
- ConnectorTransport
- delete
- local_today
- security.py
- test_security.py
- journey
- Plain-language backlog (from the D53 audit, 2026-11-19)
- test_budget.py
- pytest
- coaching.py
- Web Interface Guidelines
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
9. `insert()` - 37 edges
10. `act()` - 37 edges

## Surprising Connections (you probably didn't know these)
- `Verified platform facts (official docs, checked 2026-11-10)` --references--> `Usage`  [INFERRED]
  DECISIONS.md → src/companion/budget.py
- `Step 2: cadence and Due Today on Today (built, D59)` --references--> `local_today()`  [INFERRED]
  docs/plans/2026-12-05-maintain-workflow.md → src/companion/services.py
- `Test results` --references--> `test_egress_refuses_everything_but_the_provider_api()`  [INFERRED]
  README.md → tests/test_ai_gateway.py
- `Test results` --references--> `test_failed_call_is_charged_conservatively()`  [INFERRED]
  README.md → tests/test_ai_gateway.py
- `Test results` --references--> `test_model_cannot_change_action_state_or_evidence()`  [INFERRED]
  README.md → tests/test_privacy_and_injection.py

## Import Cycles
- None detected.

## Communities (101 total, 20 thin omitted)

### Community 0 - "need"
Cohesion: 0.12
Nodes (17): Workflow improvements, action_add(), action_edit(), action_note(), draft_copied(), draft_generate(), draft_restore(), draft_save() (+9 more)

### Community 1 - "test_web.py"
Cohesion: 0.08
Nodes (36): EncryptedFileSecrets, _b64url(), b64(), browser(), config(), csrf(), FakeGoogle, folders() (+28 more)

### Community 2 - "create_app"
Cohesion: 0.04
Nodes (35): create_app(), action_state(), actions_list(), checkin_answer(), connection_follow_up_dismiss(), email_contact_dismiss(), email_contact_keep(), email_contacts_pending() (+27 more)

### Community 3 - "app.js"
Cohesion: 0.07
Nodes (118): act(), actionForm(), api(), applyMode(), applyTheme(), cadenceControl(), checkinCard(), closeMenus() (+110 more)

### Community 4 - "test_ai_gateway.py"
Cohesion: 0.18
Nodes (20): AIUnavailable, DraftOut, ai_smoke(), compare(), evidence_extract(), log_suggest(), fake_api(), handler() (+12 more)

### Community 5 - "Budget"
Cohesion: 0.32
Nodes (6): Budget, test_crash_leftover_reservation_becomes_unknown(), test_hard_stop_blocks_new_calls_at_16(), test_reconcile_sets_total_to_console_figure(), test_release_only_frees_never_sent_calls(), test_unknown_outcome_stays_charged_at_reservation()

### Community 6 - "Database"
Cohesion: 0.07
Nodes (54): ActionIn, AssignIn, BulkEntry, CadenceIn, ChatIn, CheckinIn, CompareIn, ConfirmAllIn (+46 more)

### Community 7 - "test_workflows.py"
Cohesion: 0.07
Nodes (33): Test results, Rules, done_ids(), evidence(), make_action(), setup(), signed_in(), test_approved_entries_can_be_added_as_confirmed_in_bulk() (+25 more)

### Community 8 - "tests/test_validate_and_ranking.py"
Cohesion: 0.09
Nodes (39): drafts_list(), Option, rank(), _score(), _banned(), _check_number(), _evidence_quantities(), _has_phrase() (+31 more)

### Community 9 - "test_launcher.py"
Cohesion: 0.06
Nodes (29): Security, hooks_in(), make(), settings_in(), test_a_background_start_prints_no_link_and_closes_the_first_one(), test_a_copy_started_before_this_change_says_no_version_and_counts_as_older(), test_a_link_that_is_not_running_is_started_then_opened(), test_a_minted_link_works_once_and_expires() (+21 more)

### Community 10 - "network_imports.py"
Cohesion: 0.18
Nodes (19): CompanionTurn, ProposalOut, Examples, seed(), sent(), test_compare_request_contains_no_private_canary(), test_draft_citing_withheld_evidence_is_blocked(), test_draft_request_contains_no_private_canary() (+11 more)

### Community 11 - "launcher.py"
Cohesion: 0.13
Nodes (21): _launcher(), app_path(), applescript_source(), _applescript_string(), ask_for_link(), _base(), code_version(), ensure_key() (+13 more)

### Community 12 - "AllowlistTransport"
Cohesion: 0.16
Nodes (4): AllowlistTransport, NeverSent, test_egress_allows_the_provider_api(), test_egress_refuses_everything_but_the_provider_api()

### Community 17 - "Web Interface Guidelines"
Cohesion: 0.40
Nodes (4): Guidelines Source, How It Works, Usage, Web Interface Guidelines

### Community 19 - "Progress"
Cohesion: 0.09
Nodes (19): Avatar + walkthrough, Clear first clicks, Connection-first continuation — 2026-11-12 (Codex), Connection Studio design implementation — 2026-11-12, Conversation scope fix, Current state (2026-11-13), Daily home / Import separation, Done (+11 more)

### Community 20 - "rows"
Cohesion: 0.20
Nodes (11): _clip(), compare_context(), draft_context(), _eligible(), _evidence_block(), extract_context(), _one_line(), OutwardContext (+3 more)

### Community 21 - "ai.py"
Cohesion: 0.05
Nodes (29): first_visit(), no_technical(), phone_and_people(), serve(), shot(), visible_words(), chip(), first_run() (+21 more)

### Community 22 - "test_connection_coaching.py"
Cohesion: 0.21
Nodes (13): generate(), test_confirm_does_not_overwrite_existing_commitment(), test_confirm_is_explicit_and_idempotent(), test_every_opportunity_request_type_uses_pending_plan(), test_existing_person_association_avoids_duplicate(), test_model_cannot_invent_name_or_write_records(), test_new_user_can_get_value_before_adding_people(), test_plan_persistence_export_delete_and_invalid_input() (+5 more)

### Community 23 - "Database"
Cohesion: 0.11
Nodes (32): items_list(), person_get(), sample(), today(), Database, person_summary(), add_evidence_bulk(), chat_turn() (+24 more)

### Community 24 - "create"
Cohesion: 0.24
Nodes (10): create(), choose(), history(), messageTools(), practiceTools(), review(), simpleSave(), skip() (+2 more)

### Community 25 - ".run"
Cohesion: 0.08
Nodes (35): calendar_sync(), checkins_due(), email_start(), email_sync(), now(), _addresses(), answer_checkin(), _candidate() (+27 more)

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
Cohesion: 0.15
Nodes (25): at(), db(), Notifier, reminder_for(), signed_in(), test_a_check_in_that_is_due_counts_as_a_follow_up(), test_a_computer_that_was_asleep_still_sends_later_the_same_day(), test_a_dry_run_shows_nothing_and_changes_nothing() (+17 more)

### Community 33 - "create"
Cohesion: 0.15
Nodes (24): Cancel, create(), blockPage(), build(), context(), finishTyping(), goTo(), keepUp() (+16 more)

### Community 34 - "Message patterns"
Cohesion: 0.20
Nodes (9): 1. Follow-up after a conversation (four parts), 2. First message to someone you have not met, 3. Thank-you after help or an introduction, 4. Asking for help (advice, review, or an introduction), 5. Reconnecting after silence, Avoid, Keeping a promise ("I'll send you the article"), Message patterns (+1 more)

### Community 35 - "Secrets"
Cohesion: 0.14
Nodes (12): _folder_id(), FolderSecrets, Secrets, test_a_refused_refresh_removes_the_saved_sign_in_and_shows_a_safe_message(), test_export_includes_candidates_but_never_a_token(), test_without_a_provider_the_page_is_told_it_is_unavailable(), test_a_tester_disconnecting_cancels_only_their_own_sign_in(), test_the_app_gives_each_data_folder_its_own_entries() (+4 more)

### Community 36 - "nudges.py"
Cohesion: 0.12
Nodes (21): nudges_info(), nudges_pause(), nudges_resume(), nudges_save(), build_notifier(), due_keys(), _eligible(), get_settings() (+13 more)

### Community 37 - "Connection Studio design pass"
Cohesion: 0.18
Nodes (10): Avatar and guide update, Connection Studio design pass, Conversation scope update, Desktop workflow validation, First-click usability correction, First live call (2026-12-05), How Link works, progress tracker and walkthrough (D55, 2026-11-19), Networking sources and imagery (+2 more)

### Community 38 - "insert"
Cohesion: 0.13
Nodes (23): idea_decide(), item_add(), restore_next_action(), attach_posting(), decide_proposal(), _evidence_map(), generate_draft(), _note_draft_saved() (+15 more)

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
Cohesion: 0.21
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

### Community 46 - "budget.py"
Cohesion: 0.18
Nodes (6): BudgetBlocked, estimate_tokens(), _rates(), worst_case_usd(), test_reservation_counts_before_settlement(), test_unknown_model_is_refused()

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
Cohesion: 0.10
Nodes (11): D59 — The Maintain workflow, step 2: Due Today, the cadence control and the switch on Today (2026-12-05), D60 — The Maintain workflow, step 3: the assistant knows the screen and the workflow (2026-12-05), connection_follow_ups(), follow_up_candidates(), matches(), pending(), cadence_prompt(), due_on() (+3 more)

### Community 51 - "test_screen_state.py"
Cohesion: 0.16
Nodes (20): pinned(), chat(), db(), due_person(), pinned(), screen_block(), test_a_maintain_turn_still_saves_nothing_by_itself(), test_an_instruction_in_a_name_stays_inside_the_fence() (+12 more)

### Community 52 - "test_a_refused_all_folders_list_falls_back_to_the_inbox_and_a_403_says_why"
Cohesion: 0.33
Nodes (3): _google_reason(), test_a_refused_all_folders_list_falls_back_to_the_inbox_and_a_403_says_why(), _get()

### Community 53 - "test_calendar_connect.py"
Cohesion: 0.13
Nodes (25): attendee(), event(), maya(), Provider, signed_in(), test_a_guessed_name_can_be_corrected_and_blank_is_refused(), test_a_known_address_is_offered_as_the_same_person(), test_a_name_is_guessed_from_the_address_and_marked_as_a_guess() (+17 more)

### Community 54 - "Testing standard"
Cohesion: 0.33
Nodes (5): Do not, Exceptions, How to run them, Purpose, Testing standard

### Community 55 - "WebConfig"
Cohesion: 0.15
Nodes (4): email_mac(), GoogleLogin, LoginError, normalize_email()

### Community 56 - "ai.py"
Cohesion: 0.10
Nodes (15): AIClient, AIRequest, AIResult, Claim, CompareOut, EvidenceCandidate, ExtractOut, LiveAI (+7 more)

### Community 57 - "create"
Cohesion: 0.09
Nodes (43): create(), agent(), checkMark(), chips(), done(), flash(), metStep(), nav() (+35 more)

### Community 58 - "json"
Cohesion: 0.19
Nodes (17): connections(), messages(), post(), test_bad_connections_rejected_without_records(), test_calendar_preview_has_no_attendance_or_external_effects(), test_connection_commit_is_atomic_and_foreign_origin_blocked(), test_connections_preview_does_not_commit_or_keep_emails(), test_import_metadata_exported_and_wiped() (+9 more)

### Community 60 - "json"
Cohesion: 0.12
Nodes (22): import_connections(), person_next(), preview_calendar(), preview_connections(), preview_messages(), _contact(), dismiss(), calendar_preview() (+14 more)

### Community 61 - "nudge_agent.py"
Cohesion: 0.27
Nodes (8): _nudge(), open_in_browser(), spawn_background(), install(), is_installed(), plist_bytes(), plist_path(), uninstall()

### Community 63 - "Database"
Cohesion: 0.12
Nodes (27): person_clear(), _check_source(), _clean(), save_connection(), assign_log(), clear_next_action(), complete_next_action(), create_log() (+19 more)

### Community 64 - "launcher_key_ok"
Cohesion: 0.40
Nodes (5): launcher_key_ok(), launcher_quit(), launcher_token(), quit_link(), stop_soon()

### Community 65 - "pytest"
Cohesion: 0.15
Nodes (9): anon(), app(), client(), test_refuses_to_bind_anything_but_loopback(), _signed_in(), test_bootstrap_tells_the_page_which_version_to_show(), test_the_cli_rejects_an_unknown_mode(), test_ui_mode_must_be_user_or_dev() (+1 more)

### Community 66 - "web.py"
Cohesion: 0.10
Nodes (4): _derive(), Limiter, Pool, WipeIn

### Community 68 - "test_calendar_connect.py"
Cohesion: 0.23
Nodes (12): _client_file(), google(), ok_handler(), test_a_wrong_client_file_gives_a_plain_error_without_its_contents(), test_authorize_url_uses_pkce_state_and_read_only_scope(), test_detection_rules(), test_events_ask_google_only_for_the_fields_link_keeps(), test_full_sign_in_through_the_callback_without_a_session_cookie() (+4 more)

### Community 69 - "create"
Cohesion: 0.27
Nodes (14): create(), celebrate(), check(), compact(), ctas(), enter(), nextLink(), render() (+6 more)

### Community 70 - "test_journey.py"
Cohesion: 0.22
Nodes (8): stages(), test_a_drafted_message_counts_as_reaching_out(), test_a_person_or_a_note_finishes_people_and_notes(), test_any_one_piece_of_groundwork_is_enough(), test_evidence_a_saved_job_or_pasted_text_each_count_as_groundwork(), test_reaching_out_needs_a_kept_plan_not_just_a_suggestion(), test_sample_data_never_counts(), test_skip_and_oriented_are_the_same_flag()

### Community 71 - "Settings"
Cohesion: 0.13
Nodes (18): ai_readiness(), prices_are_fresh(), _delete_key(), _launch(), main(), _quit(), _run(), _set_key() (+10 more)

### Community 73 - "calendar_provider"
Cohesion: 0.19
Nodes (13): calendar_callback(), calendar_disconnect(), calendar_info(), calendar_provider(), calendar_start(), calendar_status(), cancel_sign_ins(), email_disconnect() (+5 more)

### Community 74 - "check_evidence"
Cohesion: 0.50
Nodes (4): evidence_add(), evidence_edit(), starter_import(), check_evidence()

### Community 75 - "Plan: the Maintain workflow (follow-up cadence, Due Today, screen-aware assistant)"
Cohesion: 0.12
Nodes (13): graphify, Testing, graphify, Testing, Constraints, Decisions taken in review, Goal, Out of scope (+5 more)

### Community 78 - "Settings"
Cohesion: 0.19
Nodes (9): build_client(), default_data_dir(), load_google_client_file(), Settings, test_default_mode_is_mock(), test_live_mode_with_stale_prices_stays_off(), test_live_mode_without_key_stays_off(), test_google_client_settings_come_from_the_environment() (+1 more)

### Community 80 - "delete"
Cohesion: 0.20
Nodes (11): action_delete(), connection_plan_delete(), draft_delete(), evidence_delete(), import_delete(), item_delete(), log_delete(), memory_delete() (+3 more)

### Community 83 - "local_today"
Cohesion: 0.26
Nodes (12): chat(), connection_confirm(), guide_save(), import_messages(), log_add(), log_edit(), outcome_add(), person_cadence() (+4 more)

### Community 85 - "security.py"
Cohesion: 0.28
Nodes (3): _deny(), make_guard(), guard()

### Community 86 - "test_security.py"
Cohesion: 0.09
Nodes (3): test_dns_rebinding_host_header_is_rejected(), test_form_posts_are_rejected(), test_the_database_layer_refuses_unknown_tables_and_odd_column_names()

### Community 87 - "journey"
Cohesion: 0.25
Nodes (6): bootstrap(), csrf_of(), index(), journey(), journey_oriented(), journey()

### Community 89 - "Plain-language backlog (from the D53 audit, 2026-11-19)"
Cohesion: 0.40
Nodes (4): Hide in the user version (18), Plain-language backlog (from the D53 audit, 2026-11-19), Rewrite in plain words (39), Show only when relevant (1)

### Community 90 - "test_budget.py"
Cohesion: 0.26
Nodes (8): cost_usd(), Usage, test_cost_matches_published_prices(), test_day_and_session_caps(), test_haiku_long_prompt_is_five_times_dearer(), test_oversized_input_is_refused(), test_reserve_settle_reduces_to_actual(), test_worst_case_is_never_below_actual()

### Community 91 - "pytest"
Cohesion: 0.06
Nodes (34): concurrency, cancel-in-progress, group, COMPANION_AI_MODE, os, python, jobs, pytest (+26 more)

### Community 93 - "coaching.py"
Cohesion: 0.12
Nodes (21): Gateway, connection_plan(), connection_practice(), confirm(), ConfirmInput, ConnectionPlan, _decode(), generate() (+13 more)

### Community 95 - "Web Interface Guidelines"
Cohesion: 0.40
Nodes (4): Guidelines Source, How It Works, Usage, Web Interface Guidelines

### Community 98 - "connectors.py"
Cohesion: 0.21
Nodes (3): GoogleCalendar, normalize_google(), _when()

### Community 101 - "create_web_app"
Cohesion: 0.14
Nodes (17): create_web_app(), client_key(), delete_account(), finish(), finish_signin(), guard(), lifespan(), personal_copy() (+9 more)

### Community 104 - "NewerDatabaseError"
Cohesion: 0.20
Nodes (3): D57 — Database upgrades run as one transaction, and a newer database is refused (2026-12-05), D58 — The Maintain workflow, step 1: a cadence per person and the Workflow setting (2026-12-05), NewerDatabaseError

## Knowledge Gaps
- **2 isolated node(s):** `career-companion`, `npx`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 605 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **20 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Career Companion: decision record` connect `cli.py` to `NewerDatabaseError`, `db.py`, `connection_plans`, `KeyringSecrets`?**
  _High betweenness centrality (0.141) - this node is a cross-community bridge._
- **Are the 3 inferred relationships involving `create_app()` (e.g. with `cancel_sign_ins()` and `.db_path()`) actually correct?**
  _`create_app()` has 3 INFERRED edges - model-reasoned connections that need verification._
- **What connects `career-companion`, `npx` to the rest of the system?**
  _2 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `need` be split into smaller, more focused modules?**
  _Cohesion score 0.11764705882352941 - nodes in this community are weakly interconnected._
- **Why does `create_app()` connect `create_app` to `need`, `test_ai_gateway.py`, `Budget`, `Database`, `test_workflows.py`, `tests/test_validate_and_ranking.py`, `test_launcher.py`, `launcher.py`, `ai.py`, `Database`, `.run`, `test_people.py`, `test_nudges.py`, `Secrets`, `nudges.py`, `insert`, `test_mail.py`, `db.py`, `test_calendar_connect.py`, `ai.py`, `connection_plans`, `json`, `KeyringSecrets`, `Database`, `launcher_key_ok`, `pytest`, `web.py`, `Settings`, `calendar_provider`, `check_evidence`, `Settings`, `delete`, `local_today`, `security.py`, `journey`, `coaching.py`, `OAuthFlows`?**
  _High betweenness centrality (0.128) - this node is a cross-community bridge._
- **Are the 76 inferred relationships involving `Database` (e.g. with `Gateway` and `Budget`) actually correct?**
  _`Database` has 76 INFERRED edges - model-reasoned connections that need verification._
- **Should `test_web.py` be split into smaller, more focused modules?**
  _Cohesion score 0.07792207792207792 - nodes in this community are weakly interconnected._