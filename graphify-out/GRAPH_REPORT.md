# Graph Report - career-companion  (2026-12-05)

## Corpus Check
- 256 files · ~312,300 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 21 file(s) not represented in the graph (top: (none) 6, .woff2 6, .css 6)

## Summary
- 4857 nodes · 11916 edges · 238 communities (152 shown, 86 thin omitted)
- Extraction: 91% EXTRACTED · 9% INFERRED · 0% AMBIGUOUS · INFERRED: 1024 edges (avg confidence: 0.83)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `ab7e912a`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- career-companion/career-companion/src/companion/services.py
- test_web.py
- create_app
- app.js
- network_imports.py
- test_security.py
- Database
- test_workflows.py
- tests/test_validate_and_ranking.py
- test_launcher.py
- network_imports.py
- career-companion/career-companion/src/companion/app.py
- CLAUDE.md
- CLAUDE.md
- career-companion
- Web Interface Guidelines
- chrome-devtools
- Progress
- coaching.py
- time
- test_connection_coaching.py
- Database
- create
- test_network_imports.py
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
- Security
- Connection Studio design pass
- encounters.py
- Coaching playbook
- Link — handoff
- Link Coach
- career-companion/src/companion/static/app.js
- Guidance
- Plain language
- test_mail.py
- Examples
- Link Coach: paste-ready Gem
- src/companion/ai.py
- test_calendar_connect.py
- time
- create_web_app
- career-companion/career-companion/tests/test_ai_gateway.py
- create
- nudges.py
- cli.py
- career-companion/src/companion/nudge_agent.py
- create_app
- insert
- Database
- config.py
- create_app
- Accounts
- tests/test_calendar_connect.py
- create
- test_journey.py
- launcher.py
- ConnectorError
- career-companion/career-companion/src/companion/static/app.js
- career-companion/src/companion/ai.py
- src/companion/web.py
- career-companion/src/companion/services.py
- ConnectorTransport
- create
- Database
- career-companion/src/companion/app.py
- test_db_upgrade.py
- career-companion/src/companion/connectors.py
- json
- career-companion/tests/test_workflows.py
- Plain-language backlog (from the D53 audit, 2026-11-19)
- career-companion/career-companion/tests/test_workflows.py
- pytest
- career-companion/career-companion/src/companion/ai.py
- get
- career-companion/career-companion/tests/test_network_imports.py
- career-companion/src/companion/coaching.py
- Database
- career-companion/tests/test_nudges.py
- create_web_app
- pytest
- career-companion/tests/test_mail.py
- NewerDatabaseError
- career-companion/tests/test_launcher.py
- career-companion/tests/test_web.py
- Provider
- career-companion/career-companion/src/companion/coaching.py
- career-companion/tests/test_budget.py
- Career Companion: decision record
- career-companion/src/companion/nudges.py
- career-companion/career-companion/tests/test_validate_and_ranking.py
- career-companion/tests/test_validate_and_ranking.py
- career-companion/career-companion/src/companion/budget.py
- career-companion/career-companion/src/companion/cli.py
- create
- validate_draft
- career-companion/career-companion/src/companion/network_imports.py
- Link
- career-companion/tests/test_calendar_connect.py
- career-companion/tests/test_security.py
- tempfile
- career-companion/career-companion/tests/test_security.py
- os
- re
- career-companion/scripts/check_walkthrough_browser.py
- career-companion/career-companion/tests/test_people.py
- career-companion/career-companion/tests/test_privacy_and_injection.py
- career-companion/tests/test_privacy_and_injection.py
- career-companion/tests/test_people.py
- career-companion/scripts/check_companion_browser.py
- career-companion/tests/test_connection_coaching.py
- career-companion/career-companion/tests/test_connection_coaching.py
- career-companion/src/companion/launcher.py
- Secrets
- career-companion/tests/test_checkins.py
- Progress
- Link
- Progress
- career-companion/scripts/check_guide_browser.py
- SampleCalendar
- Accounts
- career-companion/tests/conftest.py
- career-companion/career-companion/tests/conftest.py
- Career Companion: decision record
- create
- create
- FakeGoogle
- career-companion/tests/test_journey.py
- career-companion/tests/test_ui_mode.py
- create
- b64
- career-companion/scripts/check_nudges_browser.py
- Setting up the Link coach in Gemini
- career-companion/src/companion/static/link-guide.js
- scripts/check_walkthrough_browser.py
- ConnectorTransport
- career-companion/career-companion/src/companion/static/link-guide.js
- Message patterns
- ConnectorError
- Security
- Connection Studio design pass
- Connection Studio design pass
- EncryptedFileSecrets
- OAuthFlows
- EncryptedFileSecrets
- FolderSecrets
- career-companion/src/companion/security.py
- Coaching playbook
- Link Coach
- Link — handoff
- Plain language
- Link — handoff
- KeyringSecrets
- Web Interface Guidelines
- Guidance
- Web Interface Guidelines
- Plain-language backlog (from the D53 audit, 2026-11-19)
- Examples
- KeyringSecrets
- Guidance
- Link Coach: paste-ready Gem
- NetworkFileIn
- chrome-devtools
- chrome-devtools
- Notifier
- career-companion/career-companion/CLAUDE.md
- career-companion/career-companion/.claude/CLAUDE.md
- career-companion/CLAUDE.md
- career-companion/.claude/CLAUDE.md
- NetworkFileIn
- test_a_refused_all_folders_list_falls_back_to_the_inbox_and_a_403_says_why
- career-companion
- career-companion
- AllowlistTransport
- GuideIn
- GoogleMail
- SampleMail
- SampleMail
- OAuthFlows
- SampleCalendar
- build_notifier
- BaseModel
- ItemIn

## God Nodes (most connected - your core abstractions)
1. `create_app()` - 183 edges
2. `Database` - 175 edges
3. `create_app()` - 159 edges
4. `Database` - 135 edges
5. `create_app()` - 115 edges
6. `Database` - 89 edges
7. `Settings` - 70 edges
8. `h()` - 58 edges
9. `h()` - 58 edges
10. `h()` - 51 edges

## Surprising Connections (you probably didn't know these)
- `Done` --references--> `setup_progress()`  [INFERRED]
  PROGRESS.md → src/companion/services.py
- `D57 — Database upgrades run as one transaction, and a newer database is refused (2026-12-05)` --references--> `NewerDatabaseError`  [INFERRED]
  DECISIONS.md → src/companion/db.py
- `settings()` --calls--> `Settings`  [INFERRED]
  tests/conftest.py → src/companion/config.py
- `test_user_version_is_the_default()` --uses--> `Settings`  [INFERRED]
  tests/test_ui_mode.py → src/companion/config.py
- `db()` --calls--> `Database`  [INFERRED]
  tests/conftest.py → src/companion/db.py

## Import Cycles
- None detected.

## Communities (238 total, 86 thin omitted)

### Community 0 - "career-companion/career-companion/src/companion/services.py"
Cohesion: 0.08
Nodes (22): bootstrap(), evidence_confirm_all(), onboarding_answer(), onboarding_skip(), default_data_dir(), Settings, Option, rank() (+14 more)

### Community 1 - "test_web.py"
Cohesion: 0.12
Nodes (31): browser(), config(), csrf(), FakeGoogle, folders(), sign_in(), signed_in(), site() (+23 more)

### Community 2 - "create_app"
Cohesion: 0.03
Nodes (104): create_app(), action_add(), action_delete(), action_edit(), action_note(), action_state(), actions_list(), bootstrap() (+96 more)

### Community 3 - "app.js"
Cohesion: 0.08
Nodes (112): act(), actionForm(), api(), applyMode(), applyTheme(), checkinCard(), closeMenus(), closeMore() (+104 more)

### Community 4 - "network_imports.py"
Cohesion: 0.17
Nodes (18): import_connections(), imported_person_source(), preview_calendar(), preview_connections(), preview_messages(), calendar_preview(), confirm_connections(), confirm_messages() (+10 more)

### Community 5 - "test_security.py"
Cohesion: 0.08
Nodes (4): test_dns_rebinding_host_header_is_rejected(), test_form_posts_are_rejected(), test_refuses_to_bind_anything_but_loopback(), test_the_database_layer_refuses_unknown_tables_and_odd_column_names()

### Community 6 - "Database"
Cohesion: 0.08
Nodes (48): ActionIn, AssignIn, BulkEntry, ChatIn, CheckinIn, CompareIn, ConfirmAllIn, ConnectionDecision (+40 more)

### Community 7 - "test_workflows.py"
Cohesion: 0.05
Nodes (37): Do not, Examples, Exceptions, How to run them, Purpose, Rules, Testing standard, test_reservation_counts_before_settlement() (+29 more)

### Community 8 - "tests/test_validate_and_ranking.py"
Cohesion: 0.09
Nodes (38): Option, rank(), _score(), _banned(), _check_number(), _evidence_quantities(), _has_phrase(), _issue() (+30 more)

### Community 9 - "test_launcher.py"
Cohesion: 0.08
Nodes (25): hooks_in(), make(), settings_in(), test_a_background_start_prints_no_link_and_closes_the_first_one(), test_a_copy_started_before_this_change_says_no_version_and_counts_as_older(), test_a_link_that_is_not_running_is_started_then_opened(), test_a_real_git_pull_runs_the_hook(), test_a_running_link_is_asked_for_a_fresh_link_and_the_browser_opens_it() (+17 more)

### Community 10 - "network_imports.py"
Cohesion: 0.20
Nodes (17): seed(), sent(), test_compare_drops_evidence_ids_the_model_invented(), test_compare_request_contains_no_private_canary(), test_draft_citing_withheld_evidence_is_blocked(), test_draft_request_contains_no_private_canary(), test_invalid_and_excess_proposals_are_dropped(), test_item_context_is_opt_in() (+9 more)

### Community 11 - "career-companion/career-companion/src/companion/app.py"
Cohesion: 0.08
Nodes (44): ActionIn, AssignIn, BulkEntry, ChatIn, CompareIn, ConfirmAllIn, ConnectionDecision, ConnectionsConfirmIn (+36 more)

### Community 17 - "Web Interface Guidelines"
Cohesion: 0.40
Nodes (4): Guidelines Source, How It Works, Usage, Web Interface Guidelines

### Community 19 - "Progress"
Cohesion: 0.09
Nodes (19): Avatar + walkthrough, Clear first clicks, Connection-first continuation — 2026-11-12 (Codex), Connection Studio design implementation — 2026-11-12, Conversation scope fix, Current state (2026-11-13), Daily home / Import separation, Done (+11 more)

### Community 20 - "coaching.py"
Cohesion: 0.08
Nodes (27): connection_confirm(), connection_follow_ups(), connection_plan(), connection_plans(), connection_practice(), confirm(), ConfirmInput, ConnectionPlan (+19 more)

### Community 22 - "test_connection_coaching.py"
Cohesion: 0.21
Nodes (13): generate(), test_confirm_does_not_overwrite_existing_commitment(), test_confirm_is_explicit_and_idempotent(), test_every_opportunity_request_type_uses_pending_plan(), test_existing_person_association_avoids_duplicate(), test_model_cannot_invent_name_or_write_records(), test_new_user_can_get_value_before_adding_people(), test_plan_persistence_export_delete_and_invalid_input() (+5 more)

### Community 23 - "Database"
Cohesion: 0.08
Nodes (43): Gateway, evidence_confirm_all(), journey(), journey_oriented(), Database, matches(), pending(), _check_source() (+35 more)

### Community 24 - "create"
Cohesion: 0.24
Nodes (10): create(), choose(), history(), messageTools(), practiceTools(), review(), simpleSave(), skip() (+2 more)

### Community 25 - "test_network_imports.py"
Cohesion: 0.24
Nodes (18): connections(), messages(), post(), test_bad_connections_rejected_without_records(), test_calendar_preview_has_no_attendance_or_external_effects(), test_connection_commit_is_atomic_and_foreign_origin_blocked(), test_connections_preview_does_not_commit_or_keep_emails(), test_import_metadata_exported_and_wiped() (+10 more)

### Community 26 - "Link"
Cohesion: 0.07
Nodes (26): Adding a person, step by step, Connect Google Calendar (optional), Connection-first workflow (2026-11-12), Connection Studio design, Conversation context, Everyday connection workflow, Guided desktop connection building, How Link works, your progress, and the walkthrough (+18 more)

### Community 27 - "Setting up the Link coach in Gemini"
Cohesion: 0.17
Nodes (11): Important: build a skill, not a Gem, Links to recheck, Setting up the Link coach in Gemini, Sharing with testers, Steps, Test it before sharing (10 minutes), What this prototype can and can't test, What to measure with testers (+3 more)

### Community 28 - "test_people.py"
Cohesion: 0.21
Nodes (12): log(), person(), test_chat_switch_does_not_reuse_other_person_history(), test_demo_never_opens_personal_database(), test_export_and_delete(), test_imported_log_cannot_create_memory(), test_minimal_person_and_unassigned_capture(), test_retention_is_explicit() (+4 more)

### Community 29 - "cli.py"
Cohesion: 0.06
Nodes (32): Career Companion: decision record, D28 — Connection-first workflow (2026-11-12), D29 — Guided desktop connection building (2026-11-12), D30 — Connection Studio desktop design (2026-11-12), D31 — Link avatar and optional interactive guide, D32 — Everyday usability and motion, D33 — Advice is not an evidence audit, D34 — Reviewable networking snapshots (+24 more)

### Community 30 - "test_checkins.py"
Cohesion: 0.28
Nodes (12): clock(), due(), kept(), logs(), test_a_promise_becomes_the_next_step_with_a_reminder(), test_a_promise_never_replaces_a_next_step_you_already_have(), test_asked_an_hour_after_the_meeting_and_expired_after_a_week(), test_disconnecting_and_removing_calendar_data_keeps_the_notes_you_saved() (+4 more)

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
Cohesion: 0.16
Nodes (10): _folder_id(), FolderSecrets, Secrets, test_a_refused_refresh_removes_the_saved_sign_in_and_shows_a_safe_message(), test_a_tester_disconnecting_cancels_only_their_own_sign_in(), test_the_app_gives_each_data_folder_its_own_entries(), test_the_same_folder_written_two_ways_is_the_same_folder(), test_two_folders_never_see_or_replace_each_others_sign_in() (+2 more)

### Community 36 - "Security"
Cohesion: 0.11
Nodes (8): _deny(), make_guard(), guard(), Security, test_a_minted_link_works_once_and_expires(), test_guessing_a_minted_link_counts_toward_the_lockout(), test_reusing_the_first_link_is_still_refused_without_counting_as_a_guess(), test_the_first_link_and_minted_links_are_separate_and_the_first_can_be_closed()

### Community 37 - "Connection Studio design pass"
Cohesion: 0.18
Nodes (10): Avatar and guide update, Connection Studio design pass, Conversation scope update, Desktop workflow validation, First-click usability correction, First live call (2026-12-05), How Link works, progress tracker and walkthrough (D55, 2026-11-19), Networking sources and imagery (+2 more)

### Community 38 - "encounters.py"
Cohesion: 0.07
Nodes (49): calendar_callback(), calendar_disconnect(), calendar_provider(), calendar_start(), calendar_status(), calendar_sync(), cancel_sign_ins(), email_disconnect() (+41 more)

### Community 39 - "Coaching playbook"
Cohesion: 0.29
Nodes (6): After (the first 48 hours matter), Before a conversation (coffee chat, career fair, meetup), Coaching playbook, During, I don't know where to start (no contacts yet), When students say...

### Community 40 - "Link — handoff"
Cohesion: 0.33
Nodes (5): Checks and what is still unverified, Link — handoff, Open threads, Run it on your Mac, What the current build contains

### Community 41 - "Link Coach"
Cohesion: 0.29
Nodes (6): Drafting messages, How to help, Link Coach, References (read when needed), Rules you never break, Start of every chat

### Community 42 - "career-companion/src/companion/static/app.js"
Cohesion: 0.08
Nodes (112): act(), actionForm(), api(), applyMode(), applyTheme(), checkinCard(), closeMenus(), closeMore() (+104 more)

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

### Community 51 - "src/companion/ai.py"
Cohesion: 0.06
Nodes (55): run(), AIClient, AIRequest, AIResult, AIUnavailable, AllowlistTransport, build_client(), Claim (+47 more)

### Community 53 - "test_calendar_connect.py"
Cohesion: 0.15
Nodes (23): attendee(), event(), maya(), Provider, signed_in(), test_a_known_address_is_offered_as_the_same_person(), test_a_name_is_guessed_from_the_address_and_marked_as_a_guess(), test_cross_site_is_refused_everywhere_except_the_callback() (+15 more)

### Community 54 - "time"
Cohesion: 0.09
Nodes (8): google(), no_mac_words(), sign_in(), through_google(), google(), no_mac_words(), sign_in(), through_google()

### Community 55 - "create_web_app"
Cohesion: 0.07
Nodes (22): create_web_app(), client_key(), delete_account(), email_mac(), finish(), finish_signin(), guard(), lifespan() (+14 more)

### Community 56 - "career-companion/career-companion/tests/test_ai_gateway.py"
Cohesion: 0.07
Nodes (30): fake_api(), handler(), gateway(), priced_mock(), test_activity_log_holds_metadata_only(), test_budget_block_never_reaches_the_client(), test_egress_refuses_everything_but_the_provider_api(), test_failed_call_is_charged_conservatively() (+22 more)

### Community 57 - "create"
Cohesion: 0.09
Nodes (43): create(), agent(), checkMark(), chips(), done(), flash(), metStep(), nav() (+35 more)

### Community 58 - "nudges.py"
Cohesion: 0.16
Nodes (18): nudges_info(), nudges_pause(), nudges_resume(), nudges_save(), due_keys(), _eligible(), get_settings(), get_state() (+10 more)

### Community 59 - "cli.py"
Cohesion: 0.18
Nodes (15): _delete_key(), _launch(), main(), _quit(), _run(), _set_key(), _status(), _tip_if_client_file_is_open() (+7 more)

### Community 60 - "career-companion/src/companion/nudge_agent.py"
Cohesion: 0.38
Nodes (6): _nudge(), install(), is_installed(), plist_bytes(), plist_path(), uninstall()

### Community 61 - "create_app"
Cohesion: 0.03
Nodes (93): create_app(), action_add(), action_delete(), action_edit(), action_note(), action_state(), actions_list(), ai_readiness() (+85 more)

### Community 62 - "insert"
Cohesion: 0.07
Nodes (27): evidence_add(), evidence_bulk(), evidence_edit(), idea_add(), import_add(), item_add(), item_posting(), memory_add() (+19 more)

### Community 63 - "Database"
Cohesion: 0.10
Nodes (28): log_suggest(), people_list(), person_clear(), person_edit(), _clean(), save_connection(), assign_log(), clear_next_action() (+20 more)

### Community 65 - "config.py"
Cohesion: 0.13
Nodes (9): anon(), app(), client(), db(), mock_ai(), settings(), test_the_cli_rejects_an_unknown_mode(), test_ui_mode_must_be_user_or_dev() (+1 more)

### Community 66 - "create_app"
Cohesion: 0.03
Nodes (87): create_app(), action_add(), action_delete(), action_edit(), action_note(), action_state(), actions_list(), ai_smoke() (+79 more)

### Community 68 - "tests/test_calendar_connect.py"
Cohesion: 0.14
Nodes (18): load_google_client_file(), _client_file(), google(), ok_handler(), test_a_guessed_name_can_be_corrected_and_blank_is_refused(), test_a_wrong_client_file_gives_a_plain_error_without_its_contents(), test_authorize_url_uses_pkce_state_and_read_only_scope(), test_detection_rules() (+10 more)

### Community 69 - "create"
Cohesion: 0.27
Nodes (14): create(), celebrate(), check(), compact(), ctas(), enter(), nextLink(), render() (+6 more)

### Community 70 - "test_journey.py"
Cohesion: 0.22
Nodes (8): stages(), test_a_drafted_message_counts_as_reaching_out(), test_a_person_or_a_note_finishes_people_and_notes(), test_any_one_piece_of_groundwork_is_enough(), test_evidence_a_saved_job_or_pasted_text_each_count_as_groundwork(), test_reaching_out_needs_a_kept_plan_not_just_a_suggestion(), test_sample_data_never_counts(), test_skip_and_oriented_are_the_same_flag()

### Community 71 - "launcher.py"
Cohesion: 0.15
Nodes (20): _launcher(), app_path(), applescript_source(), _applescript_string(), _base(), code_version(), ensure_key(), hook_path() (+12 more)

### Community 72 - "ConnectorError"
Cohesion: 0.08
Nodes (12): ConnectorError, _google_reason(), GoogleCalendar, GoogleMail, _GoogleOAuth, normalize_google(), normalize_message(), _when() (+4 more)

### Community 75 - "career-companion/career-companion/src/companion/static/app.js"
Cohesion: 0.10
Nodes (91): act(), actionForm(), api(), applyTheme(), closeMore(), compareTable(), composeStudio(), connectionMotif() (+83 more)

### Community 76 - "career-companion/src/companion/ai.py"
Cohesion: 0.04
Nodes (39): AIClient, AIRequest, AIResult, build_client(), Claim, EvidenceCandidate, ExtractOut, LiveAI (+31 more)

### Community 77 - "src/companion/web.py"
Cohesion: 0.09
Nodes (10): _b64url(), signin(), _derive(), _page(), valid_timezone(), WipeIn, _b64url(), _derive() (+2 more)

### Community 78 - "career-companion/src/companion/services.py"
Cohesion: 0.05
Nodes (49): CompanionTurn, CompareOut, DraftOut, Gateway, journey(), journey_oriented(), log_suggest(), proposal_decide() (+41 more)

### Community 80 - "create"
Cohesion: 0.07
Nodes (53): create(), calendarPanel(), connectionPanel(), draw(), messagePanel(), namedSelect(), paint(), readableWhen() (+45 more)

### Community 81 - "Database"
Cohesion: 0.08
Nodes (41): import_connections(), imported_person_source(), person_clear(), person_next(), preview_connections(), preview_messages(), answer_checkin(), _check_source() (+33 more)

### Community 82 - "career-companion/src/companion/app.py"
Cohesion: 0.08
Nodes (45): ActionIn, AssignIn, BulkEntry, ChatIn, CheckinIn, CompareIn, ConfirmAllIn, ConnectionDecision (+37 more)

### Community 83 - "test_db_upgrade.py"
Cohesion: 0.24
Nodes (7): make_v6(), shape(), test_a_database_from_a_newer_link_is_refused_and_left_untouched(), test_a_failed_upgrade_leaves_the_database_exactly_as_it_was(), test_a_version_six_database_ends_up_with_the_same_tables_and_columns_as_a_fresh_one(), test_the_upgrade_keeps_existing_rows(), version()

### Community 86 - "career-companion/src/companion/connectors.py"
Cohesion: 0.21
Nodes (4): _google_reason(), GoogleCalendar, normalize_google(), _when()

### Community 87 - "json"
Cohesion: 0.07
Nodes (42): checkins_due(), email_contact_dismiss(), email_contact_keep(), email_contacts_pending(), email_sync(), encounter_dismiss(), encounter_keep(), encounters_pending() (+34 more)

### Community 88 - "career-companion/tests/test_workflows.py"
Cohesion: 0.06
Nodes (27): done_ids(), evidence(), make_action(), setup(), signed_in(), test_approved_entries_can_be_added_as_confirmed_in_bulk(), test_copying_or_saving_a_draft_never_marks_it_sent(), test_data_and_session_progress_survive_restart() (+19 more)

### Community 89 - "Plain-language backlog (from the D53 audit, 2026-11-19)"
Cohesion: 0.40
Nodes (4): Hide in the user version (18), Plain-language backlog (from the D53 audit, 2026-11-19), Rewrite in plain words (39), Show only when relevant (1)

### Community 90 - "career-companion/career-companion/tests/test_workflows.py"
Cohesion: 0.06
Nodes (28): done_ids(), evidence(), make_action(), setup(), signed_in(), test_approved_entries_can_be_added_as_confirmed_in_bulk(), test_copying_or_saving_a_draft_never_marks_it_sent(), test_data_and_session_progress_survive_restart() (+20 more)

### Community 91 - "pytest"
Cohesion: 0.06
Nodes (34): concurrency, cancel-in-progress, group, COMPANION_AI_MODE, os, python, jobs, pytest (+26 more)

### Community 93 - "career-companion/career-companion/src/companion/ai.py"
Cohesion: 0.07
Nodes (22): AIClient, AIRequest, AIResult, AllowlistTransport, build_client(), Claim, CompanionTurn, CompareOut (+14 more)

### Community 94 - "get"
Cohesion: 0.12
Nodes (21): Gateway, compare(), evidence_extract(), log_suggest(), _clip(), compare_context(), draft_context(), _eligible() (+13 more)

### Community 95 - "career-companion/career-companion/tests/test_network_imports.py"
Cohesion: 0.10
Nodes (34): connections(), messages(), post(), test_bad_connections_rejected_without_records(), test_calendar_preview_has_no_attendance_or_external_effects(), test_connection_commit_is_atomic_and_foreign_origin_blocked(), test_connections_preview_does_not_commit_or_keep_emails(), test_import_metadata_exported_and_wiped() (+26 more)

### Community 96 - "career-companion/src/companion/coaching.py"
Cohesion: 0.11
Nodes (19): AIUnavailable, ai_smoke(), connection_follow_ups(), connection_plan(), connection_plans(), connection_practice(), confirm(), ConfirmInput (+11 more)

### Community 97 - "Database"
Cohesion: 0.10
Nodes (25): person_clear(), Database, assign_log(), clear_next_action(), complete_next_action(), create_log(), _entry(), get_log() (+17 more)

### Community 100 - "career-companion/tests/test_nudges.py"
Cohesion: 0.12
Nodes (25): at(), db(), Notifier, reminder_for(), signed_in(), test_a_check_in_that_is_due_counts_as_a_follow_up(), test_a_computer_that_was_asleep_still_sends_later_the_same_day(), test_a_dry_run_shows_nothing_and_changes_nothing() (+17 more)

### Community 101 - "create_web_app"
Cohesion: 0.07
Nodes (19): create_web_app(), client_key(), delete_account(), email_mac(), finish(), finish_signin(), guard(), lifespan() (+11 more)

### Community 102 - "pytest"
Cohesion: 0.08
Nodes (20): test_cost_matches_published_prices(), test_day_and_session_caps(), test_haiku_long_prompt_is_five_times_dearer(), test_hard_stop_blocks_new_calls_at_16(), test_oversized_input_is_refused(), test_reconcile_sets_total_to_console_figure(), test_reservation_counts_before_settlement(), test_reserve_settle_reduces_to_actual() (+12 more)

### Community 103 - "career-companion/tests/test_mail.py"
Cohesion: 0.10
Nodes (15): test_starting_from_someone_you_email_keeps_that_suggestion(), Mail, make(), msg(), synced(), test_a_bad_decision_is_refused_and_decisions_are_final(), test_delete_everything_also_cancels_the_email_sign_in(), test_google_mail_reads_archived_mail_and_pages_through_the_newest_messages() (+7 more)

### Community 105 - "career-companion/tests/test_launcher.py"
Cohesion: 0.07
Nodes (15): make(), settings_in(), test_a_background_start_prints_no_link_and_closes_the_first_one(), test_a_link_that_is_not_running_is_started_then_opened(), test_a_running_link_is_asked_for_a_fresh_link_and_the_browser_opens_it(), test_a_web_page_cannot_use_the_launcher_even_with_the_key(), test_another_program_on_the_port_is_never_started_over_or_opened(), test_background_start_is_detached_and_writes_to_a_log_not_the_screen() (+7 more)

### Community 106 - "career-companion/tests/test_web.py"
Cohesion: 0.13
Nodes (27): browser(), csrf(), folders(), sign_in(), signed_in(), test_a_session_ends_after_a_week_unused_and_on_sign_out(), test_a_sign_in_google_did_not_vouch_for_is_refused(), test_a_sign_in_link_works_once_expires_and_cannot_be_invented() (+19 more)

### Community 107 - "Provider"
Cohesion: 0.14
Nodes (23): attendee(), event(), maya(), Provider, signed_in(), test_a_known_address_is_offered_as_the_same_person(), test_a_name_is_guessed_from_the_address_and_marked_as_a_guess(), test_cross_site_is_refused_everywhere_except_the_callback() (+15 more)

### Community 108 - "career-companion/career-companion/src/companion/coaching.py"
Cohesion: 0.09
Nodes (24): AIUnavailable, connection_confirm(), connection_follow_ups(), connection_plan(), sample(), confirm(), ConfirmInput, ConnectionPlan (+16 more)

### Community 109 - "career-companion/tests/test_budget.py"
Cohesion: 0.11
Nodes (10): test_cost_matches_published_prices(), test_day_and_session_caps(), test_haiku_long_prompt_is_five_times_dearer(), test_hard_stop_blocks_new_calls_at_16(), test_oversized_input_is_refused(), test_reconcile_sets_total_to_console_figure(), test_reservation_counts_before_settlement(), test_reserve_settle_reduces_to_actual() (+2 more)

### Community 110 - "Career Companion: decision record"
Cohesion: 0.06
Nodes (31): Career Companion: decision record, D28 — Connection-first workflow (2026-11-12), D29 — Guided desktop connection building (2026-11-12), D30 — Connection Studio desktop design (2026-11-12), D31 — Link avatar and optional interactive guide, D32 — Everyday usability and motion, D33 — Advice is not an evidence audit, D34 — Reviewable networking snapshots (+23 more)

### Community 111 - "career-companion/src/companion/nudges.py"
Cohesion: 0.12
Nodes (21): nudges_info(), nudges_pause(), nudges_resume(), nudges_save(), build_notifier(), due_keys(), _eligible(), get_settings() (+13 more)

### Community 112 - "career-companion/career-companion/tests/test_validate_and_ranking.py"
Cohesion: 0.16
Nodes (25): action(), check(), codes(), ev(), ids(), test_at_most_three_options_and_closed_actions_excluded(), test_banned_phrase_blocks_in_claim_and_in_body(), test_banned_phrase_matches_whole_words_only() (+17 more)

### Community 113 - "career-companion/tests/test_validate_and_ranking.py"
Cohesion: 0.16
Nodes (25): action(), check(), codes(), ev(), ids(), test_at_most_three_options_and_closed_actions_excluded(), test_banned_phrase_blocks_in_claim_and_in_body(), test_banned_phrase_matches_whole_words_only() (+17 more)

### Community 114 - "career-companion/career-companion/src/companion/budget.py"
Cohesion: 0.11
Nodes (7): Budget, BudgetBlocked, cost_usd(), estimate_tokens(), _rates(), Usage, worst_case_usd()

### Community 115 - "career-companion/career-companion/src/companion/cli.py"
Cohesion: 0.22
Nodes (10): ai_readiness(), prices_are_fresh(), _delete_key(), main(), _run(), _set_key(), _status(), delete_api_key() (+2 more)

### Community 116 - "create"
Cohesion: 0.15
Nodes (24): Cancel, create(), blockPage(), build(), context(), finishTyping(), goTo(), keepUp() (+16 more)

### Community 117 - "validate_draft"
Cohesion: 0.24
Nodes (9): _banned(), _check_number(), _evidence_quantities(), _has_phrase(), _issue(), quantities(), _strong_words(), _unit() (+1 more)

### Community 118 - "career-companion/career-companion/src/companion/network_imports.py"
Cohesion: 0.12
Nodes (21): import_connections(), import_messages(), imported_person_source(), person_next(), preview_calendar(), preview_connections(), preview_messages(), calendar_preview() (+13 more)

### Community 119 - "Link"
Cohesion: 0.07
Nodes (26): Adding a person, step by step, Connect Google Calendar (optional), Connection-first workflow (2026-11-12), Connection Studio design, Conversation context, Everyday connection workflow, Guided desktop connection building, How Link works, your progress, and the walkthrough (+18 more)

### Community 120 - "career-companion/tests/test_calendar_connect.py"
Cohesion: 0.09
Nodes (19): ask_for_link(), _client_file(), google(), ok_handler(), test_a_guessed_name_can_be_corrected_and_blank_is_refused(), test_a_refused_refresh_removes_the_saved_sign_in_and_shows_a_safe_message(), test_a_wrong_client_file_gives_a_plain_error_without_its_contents(), test_authorize_url_uses_pkce_state_and_read_only_scope() (+11 more)

### Community 121 - "career-companion/tests/test_security.py"
Cohesion: 0.08
Nodes (3): test_dns_rebinding_host_header_is_rejected(), test_form_posts_are_rejected(), test_refuses_to_bind_anything_but_loopback()

### Community 122 - "tempfile"
Cohesion: 0.19
Nodes (13): first_visit(), no_technical(), phone_and_people(), serve(), shot(), visible_words(), chip(), first_run() (+5 more)

### Community 123 - "career-companion/career-companion/tests/test_security.py"
Cohesion: 0.08
Nodes (3): test_dns_rebinding_host_header_is_rejected(), test_form_posts_are_rejected(), test_refuses_to_bind_anything_but_loopback()

### Community 124 - "os"
Cohesion: 0.22
Nodes (10): open_in_browser(), spawn_background(), _nudge(), open_in_browser(), spawn_background(), install(), is_installed(), plist_bytes() (+2 more)

### Community 125 - "re"
Cohesion: 0.18
Nodes (12): preview_calendar(), calendar_preview(), _unescape(), _banned(), _check_number(), _evidence_quantities(), _has_phrase(), _issue() (+4 more)

### Community 126 - "career-companion/scripts/check_walkthrough_browser.py"
Cohesion: 0.26
Nodes (9): counts(), laptop(), next_step(), phone(), ready(), serve(), shot(), step_no() (+1 more)

### Community 127 - "career-companion/career-companion/tests/test_people.py"
Cohesion: 0.16
Nodes (12): log(), person(), test_chat_switch_does_not_reuse_other_person_history(), test_demo_never_opens_personal_database(), test_export_and_delete(), test_minimal_person_and_unassigned_capture(), test_retention_is_explicit(), test_scope_and_no_raw_note_fallback() (+4 more)

### Community 128 - "career-companion/career-companion/tests/test_privacy_and_injection.py"
Cohesion: 0.19
Nodes (17): seed(), sent(), test_compare_drops_evidence_ids_the_model_invented(), test_compare_request_contains_no_private_canary(), test_draft_citing_withheld_evidence_is_blocked(), test_draft_request_contains_no_private_canary(), test_invalid_and_excess_proposals_are_dropped(), test_item_context_is_opt_in() (+9 more)

### Community 129 - "career-companion/tests/test_privacy_and_injection.py"
Cohesion: 0.19
Nodes (17): seed(), sent(), test_compare_drops_evidence_ids_the_model_invented(), test_compare_request_contains_no_private_canary(), test_draft_citing_withheld_evidence_is_blocked(), test_draft_request_contains_no_private_canary(), test_invalid_and_excess_proposals_are_dropped(), test_item_context_is_opt_in() (+9 more)

### Community 130 - "career-companion/tests/test_people.py"
Cohesion: 0.16
Nodes (13): log(), person(), test_chat_switch_does_not_reuse_other_person_history(), test_demo_never_opens_personal_database(), test_export_and_delete(), test_imported_log_cannot_create_memory(), test_minimal_person_and_unassigned_capture(), test_retention_is_explicit() (+5 more)

### Community 131 - "career-companion/scripts/check_companion_browser.py"
Cohesion: 0.26
Nodes (6): first_visit(), no_technical(), phone_and_people(), serve(), shot(), visible_words()

### Community 132 - "career-companion/tests/test_connection_coaching.py"
Cohesion: 0.16
Nodes (13): generate(), test_confirm_does_not_overwrite_existing_commitment(), test_confirm_is_explicit_and_idempotent(), test_every_opportunity_request_type_uses_pending_plan(), test_existing_person_association_avoids_duplicate(), test_model_cannot_invent_name_or_write_records(), test_new_user_can_get_value_before_adding_people(), test_plan_persistence_export_delete_and_invalid_input() (+5 more)

### Community 133 - "career-companion/career-companion/tests/test_connection_coaching.py"
Cohesion: 0.16
Nodes (13): generate(), test_confirm_does_not_overwrite_existing_commitment(), test_confirm_is_explicit_and_idempotent(), test_every_opportunity_request_type_uses_pending_plan(), test_existing_person_association_avoids_duplicate(), test_model_cannot_invent_name_or_write_records(), test_new_user_can_get_value_before_adding_people(), test_plan_persistence_export_delete_and_invalid_input() (+5 more)

### Community 134 - "career-companion/src/companion/launcher.py"
Cohesion: 0.22
Nodes (13): _launcher(), app_path(), applescript_source(), _applescript_string(), _base(), ensure_key(), install(), is_installed() (+5 more)

### Community 135 - "Secrets"
Cohesion: 0.12
Nodes (9): Secrets, test_without_a_provider_the_page_is_told_it_is_unavailable(), test_a_tester_disconnecting_cancels_only_their_own_sign_in(), test_the_app_gives_each_data_folder_its_own_entries(), test_the_same_folder_written_two_ways_is_the_same_folder(), test_two_folders_never_see_or_replace_each_others_sign_in(), test_your_usual_folder_adopts_an_older_sign_in_and_other_folders_do_not(), test_mail_traffic_may_reach_only_google_sign_in_and_gmail() (+1 more)

### Community 136 - "career-companion/tests/test_checkins.py"
Cohesion: 0.21
Nodes (12): clock(), due(), kept(), logs(), test_a_promise_becomes_the_next_step_with_a_reminder(), test_a_promise_never_replaces_a_next_step_you_already_have(), test_asked_an_hour_after_the_meeting_and_expired_after_a_week(), test_disconnecting_and_removing_calendar_data_keeps_the_notes_you_saved() (+4 more)

### Community 137 - "Progress"
Cohesion: 0.11
Nodes (18): Avatar + walkthrough, Clear first clicks, Connection-first continuation — 2026-11-12 (Codex), Connection Studio design implementation — 2026-11-12, Conversation scope fix, Current state (2026-11-13), Daily home / Import separation, Done (+10 more)

### Community 138 - "Link"
Cohesion: 0.11
Nodes (18): Connection-first workflow (2026-11-12), Connection Studio design, Conversation context, Everyday connection workflow, Guided desktop connection building, Interface reference, Known limitations, Link (+10 more)

### Community 139 - "Progress"
Cohesion: 0.11
Nodes (18): Avatar + walkthrough, Clear first clicks, Connection-first continuation — 2026-11-12 (Codex), Connection Studio design implementation — 2026-11-12, Conversation scope fix, Current state (2026-11-13), Daily home / Import separation, Done (+10 more)

### Community 140 - "career-companion/scripts/check_guide_browser.py"
Cohesion: 0.09
Nodes (9): chip(), first_run(), from_the_calendar(), primary(), question(), serve(), shot(), run() (+1 more)

### Community 145 - "career-companion/tests/conftest.py"
Cohesion: 0.18
Nodes (6): anon(), app(), client(), db(), mock_ai(), settings()

### Community 146 - "career-companion/career-companion/tests/conftest.py"
Cohesion: 0.18
Nodes (6): anon(), app(), client(), db(), mock_ai(), settings()

### Community 147 - "Career Companion: decision record"
Cohesion: 0.13
Nodes (14): Career Companion: decision record, D28 — Connection-first workflow (2026-11-12), D29 — Guided desktop connection building (2026-11-12), D30 — Connection Studio desktop design (2026-11-12), D31 — Link avatar and optional interactive guide, D32 — Everyday usability and motion, D33 — Advice is not an evidence audit, D34 — Reviewable networking snapshots (+6 more)

### Community 148 - "create"
Cohesion: 0.24
Nodes (10): create(), choose(), history(), messageTools(), practiceTools(), review(), simpleSave(), skip() (+2 more)

### Community 149 - "create"
Cohesion: 0.27
Nodes (14): create(), celebrate(), check(), compact(), ctas(), enter(), nextLink(), render() (+6 more)

### Community 150 - "FakeGoogle"
Cohesion: 0.14
Nodes (7): b64(), config(), FakeGoogle, site(), test_local_testing_on_localhost_uses_a_plain_cookie_without_secure(), test_the_web_command_refuses_unsafe_settings_and_binds_safely(), test_unsafe_settings_refuse_to_start()

### Community 151 - "career-companion/tests/test_journey.py"
Cohesion: 0.22
Nodes (8): stages(), test_a_drafted_message_counts_as_reaching_out(), test_a_person_or_a_note_finishes_people_and_notes(), test_any_one_piece_of_groundwork_is_enough(), test_evidence_a_saved_job_or_pasted_text_each_count_as_groundwork(), test_reaching_out_needs_a_kept_plan_not_just_a_suggestion(), test_sample_data_never_counts(), test_skip_and_oriented_are_the_same_flag()

### Community 152 - "career-companion/tests/test_ui_mode.py"
Cohesion: 0.17
Nodes (4): _signed_in(), test_bootstrap_tells_the_page_which_version_to_show(), test_the_cli_rejects_an_unknown_mode(), test_ui_mode_must_be_user_or_dev()

### Community 153 - "create"
Cohesion: 0.24
Nodes (8): create(), choose(), history(), messageTools(), practiceTools(), review(), skip(), start()

### Community 157 - "Setting up the Link coach in Gemini"
Cohesion: 0.17
Nodes (11): Important: build a skill, not a Gem, Links to recheck, Setting up the Link coach in Gemini, Sharing with testers, Steps, Test it before sharing (10 minutes), What this prototype can and can't test, What to measure with testers (+3 more)

### Community 158 - "career-companion/src/companion/static/link-guide.js"
Cohesion: 0.38
Nodes (9): advance(), clear(), draw(), finish(), node(), pause(), position(), save() (+1 more)

### Community 159 - "scripts/check_walkthrough_browser.py"
Cohesion: 0.41
Nodes (9): counts(), laptop(), next_step(), phone(), ready(), serve(), shot(), step_no() (+1 more)

### Community 161 - "career-companion/career-companion/src/companion/static/link-guide.js"
Cohesion: 0.51
Nodes (9): advance(), clear(), draw(), finish(), node(), pause(), position(), save() (+1 more)

### Community 162 - "Message patterns"
Cohesion: 0.20
Nodes (9): 1. Follow-up after a conversation (four parts), 2. First message to someone you have not met, 3. Thank-you after help or an introduction, 4. Asking for help (advice, review, or an introduction), 5. Reconnecting after silence, Avoid, Keeping a promise ("I'll send you the article"), Message patterns (+1 more)

### Community 165 - "Security"
Cohesion: 0.13
Nodes (4): _deny(), make_guard(), guard(), Security

### Community 166 - "Connection Studio design pass"
Cohesion: 0.20
Nodes (9): Avatar and guide update, Connection Studio design pass, Conversation scope update, Desktop workflow validation, First-click usability correction, How Link works, progress tracker and walkthrough (D55, 2026-11-19), Networking sources and imagery, Quality-of-life and motion update (+1 more)

### Community 167 - "Connection Studio design pass"
Cohesion: 0.22
Nodes (8): Avatar and guide update, Connection Studio design pass, Conversation scope update, Desktop workflow validation, First-click usability correction, Networking sources and imagery, Quality-of-life and motion update, Today / Import differentiation

### Community 174 - "career-companion/src/companion/security.py"
Cohesion: 0.18
Nodes (4): _deny(), make_guard(), guard(), Security

### Community 179 - "Coaching playbook"
Cohesion: 0.29
Nodes (6): After (the first 48 hours matter), Before a conversation (coffee chat, career fair, meetup), Coaching playbook, During, I don't know where to start (no contacts yet), When students say...

### Community 180 - "Link Coach"
Cohesion: 0.29
Nodes (6): Drafting messages, How to help, Link Coach, References (read when needed), Rules you never break, Start of every chat

### Community 185 - "Link — handoff"
Cohesion: 0.33
Nodes (5): Checks and what is still unverified, Link — handoff, Open threads, Run it on your Mac, What the current build contains

### Community 186 - "Plain language"
Cohesion: 0.33
Nodes (5): Honest privacy wording (say this if asked, or at the start if the student seems worried), Plain language, What Link is (use if someone asks), What not to promise, Words to use

### Community 187 - "Link — handoff"
Cohesion: 0.33
Nodes (5): Checks and what is still unverified, Link — handoff, Open threads, Run it on your Mac, What the current build contains

### Community 192 - "Web Interface Guidelines"
Cohesion: 0.40
Nodes (4): Guidelines Source, How It Works, Usage, Web Interface Guidelines

### Community 193 - "Guidance"
Cohesion: 0.40
Nodes (4): About Streamline, Guidance, Guidance icons / Streamline, Open-source license

### Community 194 - "Web Interface Guidelines"
Cohesion: 0.40
Nodes (4): Guidelines Source, How It Works, Usage, Web Interface Guidelines

### Community 195 - "Plain-language backlog (from the D53 audit, 2026-11-19)"
Cohesion: 0.40
Nodes (4): Hide in the user version (18), Plain-language backlog (from the D53 audit, 2026-11-19), Rewrite in plain words (39), Show only when relevant (1)

### Community 196 - "Examples"
Cohesion: 0.40
Nodes (4): Example 1: starting from zero, Example 2: following up and keeping a promise, Example 3: a student who froze, Examples

### Community 198 - "Guidance"
Cohesion: 0.40
Nodes (4): About Streamline, Guidance, Guidance icons / Streamline, Open-source license

### Community 203 - "Link Coach: paste-ready Gem"
Cohesion: 0.50
Nodes (3): Instructions (paste everything below this line into the Instructions box), Knowledge files to upload (Gem editor → Knowledge → Add files), Link Coach: paste-ready Gem

### Community 204 - "NetworkFileIn"
Cohesion: 0.50
Nodes (4): ConnectionsConfirmIn, MessagesConfirmIn, MessagesPreviewIn, NetworkFileIn

### Community 214 - "NetworkFileIn"
Cohesion: 0.50
Nodes (4): ConnectionsConfirmIn, MessagesConfirmIn, MessagesPreviewIn, NetworkFileIn

### Community 235 - "build_notifier"
Cohesion: 0.33
Nodes (3): build_notifier(), MacNotifier, UnsupportedNotifier

## Knowledge Gaps
- **6 isolated node(s):** `career-companion`, `npx`, `npx`, `npx`, `career-companion` (+1 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 1597 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **86 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `create_app()` connect `create_app` to `career-companion/src/companion/coaching.py`, `KeyringSecrets`, `career-companion/src/companion/launcher.py`, `Security`, `OAuthFlows`, `career-companion/src/companion/ai.py`, `FolderSecrets`, `career-companion/src/companion/services.py`, `career-companion/src/companion/nudges.py`, `src/companion/web.py`, `Database`, `career-companion/src/companion/app.py`, `EncryptedFileSecrets`, `json`, `re`, `insert`?**
  _High betweenness centrality (0.030) - this node is a cross-community bridge._
- **Are the 14 inferred relationships involving `create_app()` (e.g. with `first_visit()` and `phone_and_people()`) actually correct?**
  _`create_app()` has 14 INFERRED edges - model-reasoned connections that need verification._
- **What connects `career-companion`, `npx`, `npx` to the rest of the system?**
  _6 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `career-companion/career-companion/src/companion/services.py` be split into smaller, more focused modules?**
  _Cohesion score 0.08205128205128205 - nodes in this community are weakly interconnected._
- **Why does `create_app()` connect `create_app` to `network_imports.py`, `Database`, `test_workflows.py`, `tests/test_validate_and_ranking.py`, `test_launcher.py`, `coaching.py`, `time`, `Database`, `scripts/check_walkthrough_browser.py`, `test_nudges.py`, `Secrets`, `Security`, `encounters.py`, `test_mail.py`, `src/companion/ai.py`, `test_calendar_connect.py`, `nudges.py`, `cli.py`, `KeyringSecrets`, `Database`, `config.py`, `launcher.py`, `src/companion/web.py`, `OAuthFlows`, `build_notifier`, `tempfile`?**
  _High betweenness centrality (0.024) - this node is a cross-community bridge._
- **Are the 110 inferred relationships involving `Database` (e.g. with `AIClient` and `AIRequest`) actually correct?**
  _`Database` has 110 INFERRED edges - model-reasoned connections that need verification._
- **Should `test_web.py` be split into smaller, more focused modules?**
  _Cohesion score 0.11740890688259109 - nodes in this community are weakly interconnected._