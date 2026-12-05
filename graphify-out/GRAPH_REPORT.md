# Graph Report - career-companion  (2026-12-05)

## Corpus Check
- 104 files · ~131,483 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 7 file(s) not represented in the graph (top: (none) 2, .woff2 2, .css 2)

## Summary
- 1968 nodes · 5195 edges · 96 communities (73 shown, 23 thin omitted)
- Extraction: 87% EXTRACTED · 13% INFERRED · 0% AMBIGUOUS · INFERRED: 668 edges (avg confidence: 0.9)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `045127bf`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- insert
- test_web.py
- create_app
- app.js
- test_ai_gateway.py
- test_security.py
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
- services.py
- create
- store.py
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
- budget.py
- test_budget.py
- Budget
- test_a_refused_all_folders_list_falls_back_to_the_inbox_and_a_403_says_why
- test_calendar_connect.py
- Testing standard
- WebConfig
- ai.py
- create
- json
- connection_plans
- check_guide_browser.py
- nudge_agent.py
- check_walkthrough_browser.py
- Database
- check_web_browser.py
- pytest
- check_companion_browser.py
- Accounts
- test_calendar_connect.py
- create
- test_journey.py
- Settings
- ConnectorError
- WebConfig
- check_nudges_browser.py
- Plan: the Maintain workflow (follow-up cadence, Due Today, screen-aware assistant)
- _page
- web.py
- mock_ai
- ConnectorTransport
- Limiter
- Plain-language backlog (from the D53 audit, 2026-11-19)
- pytest
- connectors.py
- create_web_app
- NewerDatabaseError
- SampleCalendar
- KeyringSecrets
- SampleMail
- OAuthFlows

## God Nodes (most connected - your core abstractions)
1. `create_app()` - 185 edges
2. `Database` - 157 edges
3. `h()` - 58 edges
4. `Settings` - 55 edges
5. `In` - 48 edges
6. `RuleError` - 41 edges
7. `api()` - 40 edges
8. `render()` - 38 edges
9. `insert()` - 37 edges
10. `MockAI` - 36 edges

## Surprising Connections (you probably didn't know these)
- `Step 2: cadence and Due Today on Today` --references--> `local_today()`  [INFERRED]
  docs/plans/2026-12-05-maintain-workflow.md → src/companion/services.py
- `Verified platform facts (official docs, checked 2026-11-10)` --references--> `Usage`  [INFERRED]
  DECISIONS.md → src/companion/budget.py
- `Decisions` --references--> `fx()`  [INFERRED]
  DECISIONS.md → src/companion/static/app.js
- `D43 — Calendar connect, first slice (2026-11-17)` --references--> `KeyringSecrets`  [INFERRED]
  DECISIONS.md → src/companion/keys.py
- `Test results` --references--> `test_egress_refuses_everything_but_the_provider_api()`  [INFERRED]
  README.md → tests/test_ai_gateway.py

## Import Cycles
- None detected.

## Communities (96 total, 23 thin omitted)

### Community 0 - "insert"
Cohesion: 0.07
Nodes (36): Workflow improvements, action_add(), action_edit(), action_note(), draft_copied(), draft_generate(), draft_restore(), draft_save() (+28 more)

### Community 1 - "test_web.py"
Cohesion: 0.08
Nodes (35): EncryptedFileSecrets, b64(), browser(), config(), csrf(), FakeGoogle, folders(), sign_in() (+27 more)

### Community 2 - "create_app"
Cohesion: 0.04
Nodes (69): create_app(), action_delete(), action_state(), bootstrap(), calendar_callback(), calendar_disconnect(), calendar_info(), calendar_provider() (+61 more)

### Community 3 - "app.js"
Cohesion: 0.08
Nodes (112): act(), actionForm(), api(), applyMode(), applyTheme(), checkinCard(), closeMenus(), closeMore() (+104 more)

### Community 4 - "test_ai_gateway.py"
Cohesion: 0.18
Nodes (20): AIUnavailable, DraftOut, ai_smoke(), compare(), evidence_extract(), log_suggest(), fake_api(), handler() (+12 more)

### Community 5 - "test_security.py"
Cohesion: 0.09
Nodes (3): test_dns_rebinding_host_header_is_rejected(), test_form_posts_are_rejected(), test_the_database_layer_refuses_unknown_tables_and_odd_column_names()

### Community 6 - "Database"
Cohesion: 0.05
Nodes (56): ActionIn, AssignIn, BulkEntry, ChatIn, CheckinIn, CompareIn, ConfirmAllIn, ConnectionDecision (+48 more)

### Community 7 - "test_workflows.py"
Cohesion: 0.07
Nodes (33): Test results, Rules, done_ids(), evidence(), make_action(), setup(), signed_in(), test_approved_entries_can_be_added_as_confirmed_in_bulk() (+25 more)

### Community 8 - "tests/test_validate_and_ranking.py"
Cohesion: 0.08
Nodes (42): drafts_list(), preview_calendar(), calendar_preview(), _unescape(), Option, rank(), _score(), _banned() (+34 more)

### Community 9 - "test_launcher.py"
Cohesion: 0.06
Nodes (31): Security, hooks_in(), make(), settings_in(), test_a_background_start_prints_no_link_and_closes_the_first_one(), test_a_copy_started_before_this_change_says_no_version_and_counts_as_older(), test_a_link_that_is_not_running_is_started_then_opened(), test_a_minted_link_works_once_and_expires() (+23 more)

### Community 10 - "network_imports.py"
Cohesion: 0.17
Nodes (20): CompanionTurn, ProposalOut, Examples, seed(), sent(), test_compare_drops_evidence_ids_the_model_invented(), test_compare_request_contains_no_private_canary(), test_draft_citing_withheld_evidence_is_blocked() (+12 more)

### Community 11 - "launcher.py"
Cohesion: 0.13
Nodes (21): _launcher(), app_path(), applescript_source(), _applescript_string(), ask_for_link(), _base(), code_version(), ensure_key() (+13 more)

### Community 12 - "AllowlistTransport"
Cohesion: 0.15
Nodes (5): AllowlistTransport, LiveAI, NeverSent, test_egress_allows_the_provider_api(), test_egress_refuses_everything_but_the_provider_api()

### Community 17 - "Web Interface Guidelines"
Cohesion: 0.40
Nodes (4): Guidelines Source, How It Works, Usage, Web Interface Guidelines

### Community 19 - "Progress"
Cohesion: 0.09
Nodes (19): Avatar + walkthrough, Clear first clicks, Connection-first continuation — 2026-11-12 (Codex), Connection Studio design implementation — 2026-11-12, Conversation scope fix, Current state (2026-11-13), Daily home / Import separation, Done (+11 more)

### Community 20 - "coaching.py"
Cohesion: 0.09
Nodes (26): Gateway, connection_follow_ups(), connection_plan(), connection_practice(), confirm(), ConfirmInput, _decode(), follow_up_candidates() (+18 more)

### Community 22 - "test_connection_coaching.py"
Cohesion: 0.21
Nodes (13): generate(), test_confirm_does_not_overwrite_existing_commitment(), test_confirm_is_explicit_and_idempotent(), test_every_opportunity_request_type_uses_pending_plan(), test_existing_person_association_avoids_duplicate(), test_model_cannot_invent_name_or_write_records(), test_new_user_can_get_value_before_adding_people(), test_plan_persistence_export_delete_and_invalid_input() (+5 more)

### Community 23 - "services.py"
Cohesion: 0.09
Nodes (30): journey(), journey_oriented(), onboarding_answer(), onboarding_skip(), proposal_decide(), active_session(), chat_turn(), decide_proposal() (+22 more)

### Community 24 - "create"
Cohesion: 0.24
Nodes (10): create(), choose(), history(), messageTools(), practiceTools(), review(), simpleSave(), skip() (+2 more)

### Community 25 - "store.py"
Cohesion: 0.11
Nodes (18): actions_list(), evidence_list(), export(), ideas_list(), imports_list(), items_list(), memory_list(), proposals() (+10 more)

### Community 26 - "Link"
Cohesion: 0.08
Nodes (24): Adding a person, step by step, Connect Google Calendar (optional), Connection-first workflow (2026-11-12), Connection Studio design, Conversation context, Everyday connection workflow, Guided desktop connection building, How Link works, your progress, and the walkthrough (+16 more)

### Community 27 - "Setting up the Link coach in Gemini"
Cohesion: 0.17
Nodes (11): Important: build a skill, not a Gem, Links to recheck, Setting up the Link coach in Gemini, Sharing with testers, Steps, Test it before sharing (10 minutes), What this prototype can and can't test, What to measure with testers (+3 more)

### Community 28 - "test_people.py"
Cohesion: 0.07
Nodes (27): make_old(), shape(), test_a_database_from_a_newer_link_is_refused_and_left_untouched(), test_a_failed_upgrade_leaves_the_database_exactly_as_it_was(), test_a_version_six_database_ends_up_with_the_same_tables_and_columns_as_a_fresh_one(), test_opening_an_upgraded_database_again_changes_nothing(), test_the_upgrade_keeps_existing_rows(), test_versions_six_and_eight_upgrade_to_nine_like_a_fresh_database() (+19 more)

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
Cohesion: 0.15
Nodes (10): _folder_id(), FolderSecrets, Secrets, test_a_refused_refresh_removes_the_saved_sign_in_and_shows_a_safe_message(), test_a_tester_disconnecting_cancels_only_their_own_sign_in(), test_the_app_gives_each_data_folder_its_own_entries(), test_the_same_folder_written_two_ways_is_the_same_folder(), test_two_folders_never_see_or_replace_each_others_sign_in() (+2 more)

### Community 36 - "nudges.py"
Cohesion: 0.12
Nodes (21): nudges_info(), nudges_pause(), nudges_resume(), nudges_save(), build_notifier(), due_keys(), _eligible(), get_settings() (+13 more)

### Community 37 - "Connection Studio design pass"
Cohesion: 0.18
Nodes (10): Avatar and guide update, Connection Studio design pass, Conversation scope update, Desktop workflow validation, First-click usability correction, First live call (2026-12-05), How Link works, progress tracker and walkthrough (D55, 2026-11-19), Networking sources and imagery (+2 more)

### Community 38 - "encounters.py"
Cohesion: 0.08
Nodes (49): checkins_due(), evidence_confirm_all(), planning_context(), Database, now(), _addresses(), answer_checkin(), _candidate() (+41 more)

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

### Community 47 - "Examples"
Cohesion: 0.40
Nodes (4): Example 1: starting from zero, Example 2: following up and keeping a promise, Example 3: a student who froze, Examples

### Community 48 - "Link Coach: paste-ready Gem"
Cohesion: 0.50
Nodes (3): Instructions (paste everything below this line into the Instructions box), Knowledge files to upload (Gem editor → Knowledge → Add files), Link Coach: paste-ready Gem

### Community 49 - "budget.py"
Cohesion: 0.18
Nodes (6): BudgetBlocked, estimate_tokens(), _rates(), worst_case_usd(), test_reservation_counts_before_settlement(), test_unknown_model_is_refused()

### Community 50 - "test_budget.py"
Cohesion: 0.21
Nodes (8): cost_usd(), Usage, test_cost_matches_published_prices(), test_day_and_session_caps(), test_haiku_long_prompt_is_five_times_dearer(), test_oversized_input_is_refused(), test_reserve_settle_reduces_to_actual(), test_worst_case_is_never_below_actual()

### Community 51 - "Budget"
Cohesion: 0.32
Nodes (6): Budget, test_crash_leftover_reservation_becomes_unknown(), test_hard_stop_blocks_new_calls_at_16(), test_reconcile_sets_total_to_console_figure(), test_release_only_frees_never_sent_calls(), test_unknown_outcome_stays_charged_at_reservation()

### Community 52 - "test_a_refused_all_folders_list_falls_back_to_the_inbox_and_a_403_says_why"
Cohesion: 0.33
Nodes (3): _google_reason(), test_a_refused_all_folders_list_falls_back_to_the_inbox_and_a_403_says_why(), _get()

### Community 53 - "test_calendar_connect.py"
Cohesion: 0.15
Nodes (23): attendee(), event(), maya(), Provider, signed_in(), test_a_known_address_is_offered_as_the_same_person(), test_a_name_is_guessed_from_the_address_and_marked_as_a_guess(), test_cross_site_is_refused_everywhere_except_the_callback() (+15 more)

### Community 54 - "Testing standard"
Cohesion: 0.33
Nodes (5): Do not, Exceptions, How to run them, Purpose, Testing standard

### Community 55 - "WebConfig"
Cohesion: 0.17
Nodes (3): GoogleLogin, LoginError, normalize_email()

### Community 56 - "ai.py"
Cohesion: 0.10
Nodes (16): AIClient, AIRequest, AIResult, Claim, CompareOut, EvidenceCandidate, ExtractOut, MetricOut (+8 more)

### Community 57 - "create"
Cohesion: 0.09
Nodes (43): create(), agent(), checkMark(), chips(), done(), flash(), metStep(), nav() (+35 more)

### Community 58 - "json"
Cohesion: 0.11
Nodes (30): import_connections(), preview_connections(), preview_messages(), confirm_connections(), confirm_messages(), connections_preview(), _csv(), fingerprint() (+22 more)

### Community 60 - "check_guide_browser.py"
Cohesion: 0.27
Nodes (7): chip(), first_run(), from_the_calendar(), primary(), question(), serve(), shot()

### Community 61 - "nudge_agent.py"
Cohesion: 0.31
Nodes (7): open_in_browser(), spawn_background(), install(), is_installed(), plist_bytes(), plist_path(), uninstall()

### Community 62 - "check_walkthrough_browser.py"
Cohesion: 0.41
Nodes (9): counts(), laptop(), next_step(), phone(), ready(), serve(), shot(), step_no() (+1 more)

### Community 63 - "Database"
Cohesion: 0.10
Nodes (27): log_edit(), person_clear(), person_next(), _check_source(), _clean(), save_connection(), assign_log(), clear_next_action() (+19 more)

### Community 64 - "check_web_browser.py"
Cohesion: 0.22
Nodes (4): google(), no_mac_words(), sign_in(), through_google()

### Community 65 - "pytest"
Cohesion: 0.15
Nodes (9): anon(), app(), client(), test_refuses_to_bind_anything_but_loopback(), _signed_in(), test_bootstrap_tells_the_page_which_version_to_show(), test_the_cli_rejects_an_unknown_mode(), test_ui_mode_must_be_user_or_dev() (+1 more)

### Community 66 - "check_companion_browser.py"
Cohesion: 0.47
Nodes (6): first_visit(), no_technical(), phone_and_people(), serve(), shot(), visible_words()

### Community 68 - "test_calendar_connect.py"
Cohesion: 0.18
Nodes (14): google(), ok_handler(), test_a_guessed_name_can_be_corrected_and_blank_is_refused(), test_a_missing_client_file_is_reported_and_the_cli_stops_cleanly(), test_a_wrong_client_file_gives_a_plain_error_without_its_contents(), test_authorize_url_uses_pkce_state_and_read_only_scope(), test_detection_rules(), test_events_ask_google_only_for_the_fields_link_keeps() (+6 more)

### Community 69 - "create"
Cohesion: 0.27
Nodes (14): create(), celebrate(), check(), compact(), ctas(), enter(), nextLink(), render() (+6 more)

### Community 70 - "test_journey.py"
Cohesion: 0.22
Nodes (8): stages(), test_a_drafted_message_counts_as_reaching_out(), test_a_person_or_a_note_finishes_people_and_notes(), test_any_one_piece_of_groundwork_is_enough(), test_evidence_a_saved_job_or_pasted_text_each_count_as_groundwork(), test_reaching_out_needs_a_kept_plan_not_just_a_suggestion(), test_sample_data_never_counts(), test_skip_and_oriented_are_the_same_flag()

### Community 71 - "Settings"
Cohesion: 0.11
Nodes (26): build_client(), ai_readiness(), prices_are_fresh(), _delete_key(), _launch(), main(), _nudge(), _quit() (+18 more)

### Community 73 - "WebConfig"
Cohesion: 0.28
Nodes (3): load_google_client_file(), WebConfig, test_settings_come_from_the_environment_and_a_web_client_file()

### Community 75 - "Plan: the Maintain workflow (follow-up cadence, Due Today, screen-aware assistant)"
Cohesion: 0.29
Nodes (6): Decisions taken in review, Goal, Out of scope, Plan: the Maintain workflow (follow-up cadence, Due Today, screen-aware assistant), Step 2: cadence and Due Today on Today, Step 3: a screen-aware assistant

### Community 76 - "_page"
Cohesion: 0.29
Nodes (3): personal_copy(), _deny(), _page()

### Community 77 - "web.py"
Cohesion: 0.12
Nodes (3): _derive(), Pool, WipeIn

### Community 78 - "mock_ai"
Cohesion: 0.40
Nodes (4): graphify, Testing, Constraints, mock_ai()

### Community 89 - "Plain-language backlog (from the D53 audit, 2026-11-19)"
Cohesion: 0.40
Nodes (4): Hide in the user version (18), Plain-language backlog (from the D53 audit, 2026-11-19), Rewrite in plain words (39), Show only when relevant (1)

### Community 91 - "pytest"
Cohesion: 0.06
Nodes (34): concurrency, cancel-in-progress, group, COMPANION_AI_MODE, os, python, jobs, pytest (+26 more)

### Community 98 - "connectors.py"
Cohesion: 0.19
Nodes (4): _b64(), GoogleCalendar, normalize_google(), _when()

### Community 101 - "create_web_app"
Cohesion: 0.16
Nodes (16): _b64url(), create_web_app(), client_key(), delete_account(), email_mac(), finish(), finish_signin(), guard() (+8 more)

### Community 104 - "NewerDatabaseError"
Cohesion: 0.18
Nodes (4): D57 — Database upgrades run as one transaction, and a newer database is refused (2026-12-05), D58 — The Maintain workflow, step 1: a cadence per person and the Workflow setting (2026-12-05), Step 1: data and setting (this change), NewerDatabaseError

## Knowledge Gaps
- **2 isolated node(s):** `career-companion`, `npx`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 582 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **23 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `create_app()` connect `create_app` to `insert`, `test_ai_gateway.py`, `Database`, `test_workflows.py`, `tests/test_validate_and_ranking.py`, `test_launcher.py`, `launcher.py`, `coaching.py`, `config.py`, `services.py`, `store.py`, `test_people.py`, `test_nudges.py`, `Secrets`, `nudges.py`, `encounters.py`, `test_mail.py`, `Budget`, `test_calendar_connect.py`, `ai.py`, `json`, `connection_plans`, `check_guide_browser.py`, `KeyringSecrets`, `check_walkthrough_browser.py`, `Database`, `pytest`, `check_companion_browser.py`, `test_calendar_connect.py`, `Settings`, `check_nudges_browser.py`, `web.py`, `OAuthFlows`?**
  _High betweenness centrality (0.162) - this node is a cross-community bridge._
- **Are the 3 inferred relationships involving `create_app()` (e.g. with `cancel_sign_ins()` and `.db_path()`) actually correct?**
  _`create_app()` has 3 INFERRED edges - model-reasoned connections that need verification._
- **What connects `career-companion`, `npx` to the rest of the system?**
  _2 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `insert` be split into smaller, more focused modules?**
  _Cohesion score 0.07307692307692308 - nodes in this community are weakly interconnected._
- **Why does `Database` connect `encounters.py` to `insert`, `create_app`, `test_security.py`, `Database`, `test_workflows.py`, `Progress`, `coaching.py`, `services.py`, `store.py`, `test_people.py`, `test_nudges.py`, `nudges.py`, `test_mail.py`, `budget.py`, `Budget`, `ai.py`, `Database`, `Settings`, `NewerDatabaseError`?**
  _High betweenness centrality (0.133) - this node is a cross-community bridge._
- **Are the 129 inferred relationships involving `Database` (e.g. with `Gateway` and `Budget`) actually correct?**
  _`Database` has 129 INFERRED edges - model-reasoned connections that need verification._
- **Should `test_web.py` be split into smaller, more focused modules?**
  _Cohesion score 0.08176100628930817 - nodes in this community are weakly interconnected._