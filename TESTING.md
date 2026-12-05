# Testing standard

Owner: project maintainer (@Danorete). Last reviewed: 2026-12-05.

## Purpose

Link holds personal records about real people and can spend real money on AI calls. The tests are how we
know a change did not leak private notes into a draft, let the model change something without a click, or
let spending pass the caps in `DECISIONS.md`. This page says how tests are written here, so a person or an
AI assistant writes them the same way.

## How to run them

```bash
.venv/bin/python -m pytest -q
```

GitHub Actions runs the same command on every pull request and every push to `main` (`.github/workflows/tests.yml`), on
Python 3.11, 3.12 and 3.13 on Linux, and on macOS. A red run means the change does not merge.

## Rules

1. **Every change keeps the suite green, and CI checks it.** Why: nothing else catches a regression before
   it reaches your own data, and "it passed on my machine" is not a record anyone can check.
2. **Every bug fix includes a test that fails without the fix.** Why: the same bug cannot quietly come back.
3. **Every privacy, money or confirmation rule in `DECISIONS.md` has a test that proves it. When you add or
   change a test module that protects one, name the decision in its docstring** (for example
   `"""Planning/drafting separation (D5) ..."""`). Why: those rules are the promises Link makes; if a rule
   has no test, nobody knows whether it still holds, and the name lets you find its tests by searching.
4. **A test that checks something is absent first proves it could have been present.** Seed a canary value,
   show it reaches the place it is allowed to go, then assert it is missing where it is not allowed. Why: an
   absence check passes on its own when the data was never seeded, so it can be green and prove nothing.
5. **Tests never call the real AI provider.** Use the `mock_ai` fixture and assert on `mock_ai.requests`.
   Why: real calls cost money, give different answers each run, and need a key that CI does not have.
6. **All test data is invented.** Use obvious fakes ("Synthetic Person", "Example Org"), never a real
   contact, résumé or message. Why: the repository is public, and anything in it is readable by every tool
   we use.
7. **Tests use a temporary data folder** (the `settings` fixture uses `tmp_path`). Never point a test at
   `~/Library/Application Support/CareerCompanion/`. Why: a test must never be able to change or delete
   your real records.
8. **Test user-facing behaviour through the HTTP API; test pure logic directly.** Use the signed-in
   `client` fixture for anything a person does in the app, and call the module directly for calculations
   such as budget math. Why: API tests also exercise the security checks (session, CSRF, origin) that every
   real request passes through.
9. **A test name is a sentence that states the behaviour**, such as
   `test_copying_or_saving_a_draft_never_marks_it_sent`. Add a one-line docstring when the reason is not
   obvious from the name. Why: when it fails, the name alone says which promise broke.
10. **When an AI assistant writes a test, break the code on purpose and watch the test fail before keeping
    it.** Why: a model that writes both the code and the test can write a test that checks the wrong thing
    and passes anyway.

## Examples

- Good: `tests/test_privacy_and_injection.py`, because `test_planning_sees_private_context` proves the
  canaries are live before `test_draft_request_contains_no_private_canary` asserts they never reach
  drafting (rules 3 and 4).
- Good: `tests/test_budget.py::test_reservation_counts_before_settlement`, because it tests pure logic with
  a tiny cap, states its reason in a docstring, and protects the spending promise in D7 (rules 3, 8 and 9).
- Good: `tests/test_workflows.py::test_exhausted_budget_blocks_ai_but_not_saved_work`, because it checks
  the app stays usable when AI is unavailable, through the same API a person uses.

## Do not

- Do not assert only that a request returned 200. Check what was saved or sent, because a 200 can hide a
  wrong result.
- Do not skip, delete or loosen a failing test to get a green run. Fix the code, or change the test in the
  same commit as the decision that changed the behaviour, and say why in the commit message.
- Do not print or log real-looking personal data in test output.

## Exceptions

- The browser scripts in `scripts/check_*_browser.py` need Playwright and Chromium, so CI does not run
  them. Run the relevant script before shipping a change to the interface, and record the result in
  `VALIDATION.md`.
- Live AI calls, provider billing, Safari and the macOS Keychain are not covered by automated tests. They
  are checked by hand and recorded in `VALIDATION.md`.
- The maintainer decides any other exception and writes it down here.
