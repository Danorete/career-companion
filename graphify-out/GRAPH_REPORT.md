# Graph Report - career-companion  (2026-12-05)

## Corpus Check
- 110 files · ~137,272 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 8 file(s) not represented in the graph (top: (none) 2, .woff2 2, .css 2)

## Summary
- 2066 nodes · 5468 edges · 108 communities (84 shown, 24 thin omitted)
- Extraction: 89% EXTRACTED · 11% INFERRED · 0% AMBIGUOUS · INFERRED: 626 edges (avg confidence: 0.89)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `28cf2b44`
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
- rows
- config.py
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
- encounters.py
- Coaching playbook
- Link — handoff
- Link Coach
- GoogleMail
- Guidance
- Plain language
- test_mail.py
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
- check_walkthrough_browser.py
- Database
- check_web_browser.py
- conftest.py
- check_companion_browser.py
- Accounts
- test_calendar_connect.py
- create
- test_journey.py
- Settings
- ConnectorError
- calendar_provider
- Notifier
- Plan: the Maintain workflow (follow-up cadence, Due Today, screen-aware assistant)
- Security
- test_db_upgrade.py
- Settings
- ConnectorTransport
- delete
- local_today
- security.py
- test_security.py
- journey
- build_notifier
- Plain-language backlog (from the D53 audit, 2026-11-19)
- Usage
- pytest
- default_data_dir
- coaching.py
- check_guide_browser.py
- Web Interface Guidelines
- hooks_in
- test_installing_builds_the_app_with_osacompile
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
- `D60 — The Maintain workflow, step 3: the assistant knows the screen and the workflow (2026-12-05)` --references--> `screen_state()`  [INFERRED]
  DECISIONS.md → src/companion/context.py
- `D59 — The Maintain workflow, step 2: Due Today, the cadence control and the switch on Today (2026-12-05)` --references--> `local_today()`  [INFERRED]
  DECISIONS.md → src/companion/services.py
- `Decisions` --references--> `fx()`  [INFERRED]
  DECISIONS.md → src/companion/static/app.js
- `Testing` --references--> `mock_ai()`  [INFERRED]
  AGENTS.md → tests/conftest.py

## Import Cycles
- None detected.

## Communities (108 total, 24 thin omitted)

### Community 0 - "need"
Cohesion: 0.11
Nodes (18): Workflow improvements, action_add(), action_edit(), action_note(), chat(), draft_copied(), draft_generate(), draft_restore() (+10 more)

### Community 1 - "test_web.py"
Cohesion: 0.08
Nodes (35): EncryptedFileSecrets, b64(), browser(), config(), csrf(), FakeGoogle, folders(), sign_in() (+27 more)

### Community 2 - "create_app"
Cohesion: 0.05
Nodes (33): create_app(), action_state(), checkin_answer(), connection_follow_up_dismiss(), connection_follow_ups(), email_contact_dismiss(), email_contact_keep(), email_contacts_pending() (+25 more)

### Community 3 - "app.js"
Cohesion: 0.07
Nodes (118): act(), actionForm(), api(), applyMode(), applyTheme(), cadenceControl(), checkinCard(), closeMenus() (+110 more)

### Community 4 - "test_ai_gateway.py"
Cohesion: 0.18
Nodes (20): AIUnavailable, DraftOut, ai_smoke(), compare(), evidence_extract(), log_suggest(), fake_api(), handler() (+12 more)

### Community 5 - "pytest"
Cohesion: 0.06
Nodes (29): Budget, BudgetBlocked, cost_usd(), estimate_tokens(), _rates(), worst_case_usd(), test_cost_matches_published_prices(), test_crash_leftover_reservation_becomes_unknown() (+21 more)

### Community 6 - "Database"
Cohesion: 0.06
Nodes (54): ActionIn, AssignIn, BulkEntry, CadenceIn, ChatIn, CheckinIn, CompareIn, ConfirmAllIn (+46 more)

### Community 7 - "test_workflows.py"
Cohesion: 0.07
Nodes (33): Test results, Rules, done_ids(), evidence(), make_action(), setup(), signed_in(), test_approved_entries_can_be_added_as_confirmed_in_bulk() (+25 more)

### Community 8 - "tests/test_validate_and_ranking.py"
Cohesion: 0.09
Nodes (38): Option, rank(), _score(), _banned(), _check_number(), _evidence_quantities(), _has_phrase(), _issue() (+30 more)

### Community 9 - "test_launcher.py"
Cohesion: 0.10
Nodes (19): make(), settings_in(), test_a_background_start_prints_no_link_and_closes_the_first_one(), test_a_copy_started_before_this_change_says_no_version_and_counts_as_older(), test_a_link_that_is_not_running_is_started_then_opened(), test_a_real_git_pull_runs_the_hook(), test_a_running_link_is_asked_for_a_fresh_link_and_the_browser_opens_it(), test_a_web_page_cannot_use_the_launcher_even_with_the_key() (+11 more)

### Community 10 - "network_imports.py"
Cohesion: 0.17
Nodes (21): CompanionTurn, ProposalOut, Examples, seed(), sent(), test_compare_drops_evidence_ids_the_model_invented(), test_compare_request_contains_no_private_canary(), test_draft_citing_withheld_evidence_is_blocked() (+13 more)

### Community 11 - "launcher.py"
Cohesion: 0.14
Nodes (18): _launcher(), app_path(), applescript_source(), _applescript_string(), ask_for_link(), code_version(), ensure_key(), hook_path() (+10 more)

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
Cohesion: 0.11
Nodes (22): actions_list(), drafts_list(), evidence_list(), ideas_list(), imports_list(), items_list(), memory_list(), proposals() (+14 more)

### Community 22 - "test_connection_coaching.py"
Cohesion: 0.21
Nodes (13): generate(), test_confirm_does_not_overwrite_existing_commitment(), test_confirm_is_explicit_and_idempotent(), test_every_opportunity_request_type_uses_pending_plan(), test_existing_person_association_avoids_duplicate(), test_model_cannot_invent_name_or_write_records(), test_new_user_can_get_value_before_adding_people(), test_plan_persistence_export_delete_and_invalid_input() (+5 more)

### Community 23 - "Database"
Cohesion: 0.10
Nodes (41): Gateway, follow_up_candidates(), Database, _ignored(), suggest_log(), active_session(), add_evidence_bulk(), chat_turn() (+33 more)

### Community 24 - "create"
Cohesion: 0.24
Nodes (10): create(), choose(), history(), messageTools(), practiceTools(), review(), simpleSave(), skip() (+2 more)

### Community 25 - ".run"
Cohesion: 0.08
Nodes (37): evidence_add(), evidence_edit(), idea_decide(), item_add(), person_next(), starter_import(), confirm(), now() (+29 more)

### Community 26 - "Link"
Cohesion: 0.08
Nodes (24): Adding a person, step by step, Connect Google Calendar (optional), Connection-first workflow (2026-11-12), Connection Studio design, Conversation context, Everyday connection workflow, Guided desktop connection building, How Link works, your progress, and the walkthrough (+16 more)

### Community 27 - "Setting up the Link coach in Gemini"
Cohesion: 0.17
Nodes (11): Important: build a skill, not a Gem, Links to recheck, Setting up the Link coach in Gemini, Sharing with testers, Steps, Test it before sharing (10 minutes), What this prototype can and can't test, What to measure with testers (+3 more)

### Community 28 - "test_people.py"
Cohesion: 0.21
Nodes (12): log(), person(), test_chat_switch_does_not_reuse_other_person_history(), test_demo_never_opens_personal_database(), test_export_and_delete(), test_imported_log_cannot_create_memory(), test_minimal_person_and_unassigned_capture(), test_retention_is_explicit() (+4 more)

### Community 29 - "cli.py"
Cohesion: 0.07
Nodes (29): Career Companion: decision record, D28 — Connection-first workflow (2026-11-12), D30 — Connection Studio desktop design (2026-11-12), D31 — Link avatar and optional interactive guide, D32 — Everyday usability and motion, D33 — Advice is not an evidence audit, D34 — Reviewable networking snapshots, D35 — Imagery that supports connection workflows (+21 more)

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
Cohesion: 0.16
Nodes (18): nudges_info(), nudges_pause(), nudges_resume(), nudges_save(), due_keys(), _eligible(), get_settings(), get_state() (+10 more)

### Community 37 - "Connection Studio design pass"
Cohesion: 0.18
Nodes (10): Avatar and guide update, Connection Studio design pass, Conversation scope update, Desktop workflow validation, First-click usability correction, First live call (2026-12-05), How Link works, progress tracker and walkthrough (D55, 2026-11-19), Networking sources and imagery (+2 more)

### Community 38 - "encounters.py"
Cohesion: 0.20
Nodes (13): calendar_sync(), checkins_due(), detect(), due_checkins(), _ended(), guess_name(), _keyword(), mark_connected() (+5 more)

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
Cohesion: 0.09
Nodes (11): D59 — The Maintain workflow, step 2: Due Today, the cadence control and the switch on Today (2026-12-05), D60 — The Maintain workflow, step 3: the assistant knows the screen and the workflow (2026-12-05), cadence_prompt(), due_on(), due_today(), _check_source(), _clean(), save_connection() (+3 more)

### Community 51 - "test_screen_state.py"
Cohesion: 0.18
Nodes (18): pinned(), chat(), db(), due_person(), pinned(), screen_block(), test_an_instruction_in_a_name_stays_inside_the_fence(), test_at_most_ten_people_and_the_rest_are_counted() (+10 more)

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
Cohesion: 0.12
Nodes (5): load_google_client_file(), GoogleLogin, LoginError, WebConfig, test_settings_come_from_the_environment_and_a_web_client_file()

### Community 56 - "ai.py"
Cohesion: 0.14
Nodes (13): AIRequest, Claim, CompareOut, EvidenceCandidate, ExtractOut, MetricOut, MockAI, QuickLogOut (+5 more)

### Community 57 - "create"
Cohesion: 0.09
Nodes (43): create(), agent(), checkMark(), chips(), done(), flash(), metStep(), nav() (+35 more)

### Community 58 - "json"
Cohesion: 0.09
Nodes (35): import_connections(), imported_person_source(), preview_calendar(), preview_connections(), preview_messages(), calendar_preview(), confirm_connections(), confirm_messages() (+27 more)

### Community 60 - "json"
Cohesion: 0.14
Nodes (17): email_sync(), person_get(), list_plans(), _addresses(), matches(), pending(), _remember_address(), aggregate() (+9 more)

### Community 61 - "nudge_agent.py"
Cohesion: 0.30
Nodes (7): _nudge(), spawn_background(), install(), is_installed(), plist_bytes(), plist_path(), uninstall()

### Community 62 - "check_walkthrough_browser.py"
Cohesion: 0.41
Nodes (9): counts(), laptop(), next_step(), phone(), ready(), serve(), shot(), step_no() (+1 more)

### Community 63 - "Database"
Cohesion: 0.17
Nodes (18): person_clear(), assign_log(), clear_next_action(), complete_next_action(), create_log(), _entry(), get_log(), _iso() (+10 more)

### Community 64 - "check_web_browser.py"
Cohesion: 0.20
Nodes (5): google(), no_mac_words(), sign_in(), through_google(), _b64url()

### Community 65 - "conftest.py"
Cohesion: 0.15
Nodes (8): graphify, Testing, graphify, Testing, anon(), app(), client(), mock_ai()

### Community 66 - "check_companion_browser.py"
Cohesion: 0.23
Nodes (8): first_visit(), no_technical(), phone_and_people(), serve(), shot(), visible_words(), run(), Pool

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
Nodes (17): ai_readiness(), prices_are_fresh(), _delete_key(), main(), _run(), _set_key(), _status(), _tip_if_client_file_is_open() (+9 more)

### Community 73 - "calendar_provider"
Cohesion: 0.27
Nodes (10): calendar_callback(), calendar_disconnect(), calendar_provider(), calendar_start(), cancel_sign_ins(), email_disconnect(), email_start(), mail_provider() (+2 more)

### Community 75 - "Plan: the Maintain workflow (follow-up cadence, Due Today, screen-aware assistant)"
Cohesion: 0.25
Nodes (7): Constraints, Decisions taken in review, Goal, Out of scope, Plan: the Maintain workflow (follow-up cadence, Due Today, screen-aware assistant), Step 2: cadence and Due Today on Today (built, D59), Step 3: a screen-aware assistant (built, D60)

### Community 76 - "Security"
Cohesion: 0.24
Nodes (5): Security, test_a_minted_link_works_once_and_expires(), test_guessing_a_minted_link_counts_toward_the_lockout(), test_reusing_the_first_link_is_still_refused_without_counting_as_a_guess(), test_the_first_link_and_minted_links_are_separate_and_the_first_can_be_closed()

### Community 77 - "test_db_upgrade.py"
Cohesion: 0.29
Nodes (8): make_old(), shape(), test_a_database_from_a_newer_link_is_refused_and_left_untouched(), test_a_failed_upgrade_leaves_the_database_exactly_as_it_was(), test_a_version_six_database_ends_up_with_the_same_tables_and_columns_as_a_fresh_one(), test_opening_an_upgraded_database_again_changes_nothing(), test_versions_six_and_eight_upgrade_to_nine_like_a_fresh_database(), version()

### Community 78 - "Settings"
Cohesion: 0.21
Nodes (12): build_client(), _launch(), _quit(), Settings, _base(), launch(), quit_running(), test_default_mode_is_mock() (+4 more)

### Community 80 - "delete"
Cohesion: 0.20
Nodes (11): action_delete(), connection_plan_delete(), draft_delete(), evidence_delete(), import_delete(), item_delete(), log_delete(), memory_delete() (+3 more)

### Community 83 - "local_today"
Cohesion: 0.24
Nodes (13): connection_confirm(), guide_save(), import_messages(), log_add(), log_edit(), outcome_add(), person_cadence(), person_complete() (+5 more)

### Community 85 - "security.py"
Cohesion: 0.24
Nodes (3): _deny(), make_guard(), guard()

### Community 86 - "test_security.py"
Cohesion: 0.08
Nodes (4): test_dns_rebinding_host_header_is_rejected(), test_form_posts_are_rejected(), test_refuses_to_bind_anything_but_loopback(), test_the_database_layer_refuses_unknown_tables_and_odd_column_names()

### Community 87 - "journey"
Cohesion: 0.14
Nodes (11): bootstrap(), calendar_info(), calendar_status(), csrf_of(), email_info(), index(), journey(), journey_oriented() (+3 more)

### Community 88 - "build_notifier"
Cohesion: 0.33
Nodes (3): build_notifier(), MacNotifier, UnsupportedNotifier

### Community 89 - "Plain-language backlog (from the D53 audit, 2026-11-19)"
Cohesion: 0.40
Nodes (4): Hide in the user version (18), Plain-language backlog (from the D53 audit, 2026-11-19), Rewrite in plain words (39), Show only when relevant (1)

### Community 90 - "Usage"
Cohesion: 0.16
Nodes (6): Verified platform facts (official docs, checked 2026-11-10), AIClient, AIResult, LiveAI, Profile, Usage

### Community 91 - "pytest"
Cohesion: 0.06
Nodes (34): concurrency, cancel-in-progress, group, COMPANION_AI_MODE, os, python, jobs, pytest (+26 more)

### Community 93 - "coaching.py"
Cohesion: 0.24
Nodes (10): connection_plan(), connection_practice(), ConfirmInput, _decode(), generate(), get_plan(), Input, PlanInput (+2 more)

### Community 94 - "check_guide_browser.py"
Cohesion: 0.30
Nodes (7): chip(), first_run(), from_the_calendar(), primary(), question(), serve(), shot()

### Community 95 - "Web Interface Guidelines"
Cohesion: 0.40
Nodes (4): Guidelines Source, How It Works, Usage, Web Interface Guidelines

### Community 96 - "hooks_in"
Cohesion: 0.40
Nodes (4): hooks_in(), test_a_shared_hooks_folder_outside_the_checkout_is_never_used(), test_installing_adds_a_pull_hook_that_opens_link_with_the_same_settings(), test_someone_elses_pull_hook_is_never_replaced_or_removed()

### Community 98 - "connectors.py"
Cohesion: 0.21
Nodes (3): GoogleCalendar, normalize_google(), _when()

### Community 101 - "create_web_app"
Cohesion: 0.07
Nodes (22): create_web_app(), client_key(), delete_account(), email_mac(), finish(), finish_signin(), guard(), lifespan() (+14 more)

### Community 104 - "NewerDatabaseError"
Cohesion: 0.18
Nodes (4): D57 — Database upgrades run as one transaction, and a newer database is refused (2026-12-05), D58 — The Maintain workflow, step 1: a cadence per person and the Workflow setting (2026-12-05), Step 1: data and setting (built, D58), NewerDatabaseError

## Knowledge Gaps
- **2 isolated node(s):** `career-companion`, `npx`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 604 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **24 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `create_app()` connect `create_app` to `need`, `test_ai_gateway.py`, `pytest`, `Database`, `test_workflows.py`, `tests/test_validate_and_ranking.py`, `test_launcher.py`, `launcher.py`, `rows`, `config.py`, `Database`, `.run`, `test_nudges.py`, `Secrets`, `nudges.py`, `encounters.py`, `test_mail.py`, `db.py`, `test_calendar_connect.py`, `json`, `connection_plans`, `json`, `KeyringSecrets`, `check_walkthrough_browser.py`, `Database`, `conftest.py`, `check_companion_browser.py`, `Settings`, `calendar_provider`, `Security`, `Settings`, `delete`, `local_today`, `security.py`, `journey`, `build_notifier`, `Usage`, `default_data_dir`, `coaching.py`, `check_guide_browser.py`, `create_web_app`, `OAuthFlows`?**
  _High betweenness centrality (0.154) - this node is a cross-community bridge._
- **Are the 3 inferred relationships involving `create_app()` (e.g. with `cancel_sign_ins()` and `.db_path()`) actually correct?**
  _`create_app()` has 3 INFERRED edges - model-reasoned connections that need verification._
- **What connects `career-companion`, `npx` to the rest of the system?**
  _2 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `need` be split into smaller, more focused modules?**
  _Cohesion score 0.1111111111111111 - nodes in this community are weakly interconnected._
- **Why does `Career Companion: decision record` connect `cli.py` to `NewerDatabaseError`, `db.py`, `Usage`, `connection_plans`, `KeyringSecrets`?**
  _High betweenness centrality (0.139) - this node is a cross-community bridge._
- **Are the 76 inferred relationships involving `Database` (e.g. with `Gateway` and `Budget`) actually correct?**
  _`Database` has 76 INFERRED edges - model-reasoned connections that need verification._
- **Should `test_web.py` be split into smaller, more focused modules?**
  _Cohesion score 0.08176100628930817 - nodes in this community are weakly interconnected._