# Requirements Traceability Matrix — Hesab Assist

**Baseline:** local regression run, 2026-12-06. **Owner:** Parnia Sarparastpour. **Status:** validated release candidate for v1.0.0.

This retrospective matrix maps observed test assertions to requirements; it is not an original requirements specification. All references below correspond to tests reported as passing in the final Windows run. A test may support multiple requirements; do not sum matrix rows to calculate test totals.

## Reference key

- BDD: `features/chatbot.feature` (tags BDD001–BDD015; BDD002 has six examples).
- P: `tests/test_foundation.py` (exact function names below; parameterized functions expand into multiple cases).
- U: `tests/unit/chatbot.test.mjs` (exact test labels or parameterized routing group).
- S: `tests/unit/storage.test.mjs` (exact test labels).

## Functional requirements

| ID | Requirement / acceptance criterion | BDD | Supporting pytest reference (P) | Result |
|---|---|---|---|---|
| REQ-001 | Open and close panel; welcome visible when opened | BDD001 | `test_launcher_close_escape_and_accessibility` | PASS |
| REQ-002 | Six suggested questions hide welcome and yield relevant responses | BDD002 (6 examples) | `test_tc004_suggested_question_hides_welcome_and_answers` | PASS |
| REQ-003 | Send button records exact message, clears input and yields response | BDD003 | — | PASS |
| REQ-004 | Enter submits once, clears input and yields response | BDD004 | `test_tc006_enter_submits_once_and_unknown_has_fallback` | PASS |
| REQ-005 | Empty submission leaves welcome and no messages | BDD005 | `test_empty_input_is_ignored` | PASS |
| REQ-006 | Unknown query yields fallback | BDD006 | `test_tc006_enter_submits_once_and_unknown_has_fallback` | PASS |
| REQ-007 | Clipboard equals actual displayed response | BDD007 | `test_clipboard_contains_the_actual_response` | PASS |
| REQ-008 | Typing indicator and stop control appear; indicator disappears after reply | BDD008 | `test_typing_indicator_and_stop_prevent_late_reply` (partial) | PASS |
| REQ-009 | Stop cancels pending response within observation window; sending becomes available | BDD009 | `test_typing_indicator_and_stop_prevent_late_reply` | PASS |
| REQ-010 | History displays one saved conversation | BDD010 | `test_history_back_and_page_reload_restore_real_messages` | PASS |
| REQ-011 | New conversation starts with welcome and no messages | BDD011 | `test_new_reopen_delete_and_persist_conversations` | PASS |
| REQ-012 | Reopening restores recorded message content | BDD012 | `test_new_reopen_delete_and_persist_conversations` (partial) | PASS |
| REQ-013 | Confirm deletion; history becomes empty when last conversation removed | BDD013 | `test_new_reopen_delete_and_persist_conversations` (deletion and persistence) | PASS after fix |
| REQ-014 | Reload restores recorded conversation | BDD014 | `test_history_back_and_page_reload_restore_real_messages` | PASS |
| REQ-015 | Two conversations remain independent; original messages restored | BDD015 | `test_new_reopen_delete_and_persist_conversations` (partial) | PASS |

## Additional browser requirements

| ID | Requirement / acceptance criterion | Exact P reference | Result |
|---|---|---|---|
| REQ-016 | Escape closes panel; aria-expanded and close-button focus restoration behave correctly | `test_launcher_close_escape_and_accessibility` | PASS |
| REQ-017 | Six suggestions; selected question text matches user message; reply has datetime attribute | `test_tc004_suggested_question_hides_welcome_and_answers` (6) | PASS |
| REQ-018 | Whitespace-only input creates no storage entry | `test_empty_input_is_ignored` | PASS |
| REQ-019 | Empty history and return navigation work; composer hidden in history | `test_empty_history_view_and_back`; `test_history_back_and_page_reload_restore_real_messages` | PASS |
| REQ-020 | Deleted conversation stays deleted after reload | `test_new_reopen_delete_and_persist_conversations` | PASS |
| REQ-021 | Pending reply cannot leak into newly created conversation in tested sequence | `test_pending_answer_does_not_leak_into_new_conversation` | PASS |
| REQ-022 | Panel and composer fit tested viewport sizes (390×740, 700×350) | `test_responsive_panel_and_composer_remain_in_viewport` (2) | PASS |
| REQ-023 | Tested markup is rendered as literal text rather than an image | `test_markup_is_displayed_as_literal_text` | PASS |
| REQ-024 | Corrupt saved JSON does not prevent subsequent normal messaging | `test_invalid_saved_state_does_not_crash` | PASS |
| REQ-025 | All six suggestions fit compact desktop and narrow-window welcome views without unnecessary scrolling | `test_tc020_desktop_welcome_without_scroll`; `test_tc021_mobile_welcome_without_scroll` | PASS |
| REQ-026 | Long conversation scrolls to top and bottom | `test_tc022_long_conversation_remains_scrollable` | PASS |

## Unit-level requirements

| ID | Requirement / acceptance criterion | Exact U or S reference | Result |
|---|---|---|---|
| REQ-027 | Route 13 supplied queries to independently specified intents; nontrivial response text | U: `routes ${question} -> ${intent}` (13 cases) | PASS |
| REQ-028 | Six unique FAQ IDs with question, answer and keywords | U: `all FAQ IDs unique and complete` | PASS |
| REQ-029 | Normalize tested Arabic/Persian characters and zero-width spacing | U: `normalizes Arabic/Persian characters and zero-width spacing` | PASS |
| REQ-030 | Unknown query uses configured fallback; invalid explicit intent does not force a match in tested case | U: `unknown question produces the fallback without guessing` | PASS |
| REQ-031 | Valid explicit FAQ selection | U: `a suggested question can explicitly select its valid FAQ` | PASS |
| REQ-032 | Reject empty, invisible-only and tested invalid-type inputs | U: `empty and invisible-only input rejected` | PASS |
| REQ-033 | Trim text; accept maximum length and reject maximum plus one | U: `message length boundary and trim` | PASS |
| REQ-034 | Missing storage returns empty state | S: `missing local storage entry returns empty state` | PASS |
| REQ-035 | First user message creates conversation; roles and timestamps preserved | S: `conversation starts on first user message and stores both roles` | PASS |
| REQ-036 | Save/load round trip preserves state | S: `persisted data round trip preserves actual messages` | PASS |
| REQ-037 | Corrupt JSON returns safe empty state and read issue | S: `corrupt JSON fails safely` | PASS |
| REQ-038 | Reject invalid schema version or missing active ID | S: `invalid schema or active ID rejected` | PASS |
| REQ-039 | Handle simulated storage access and quota errors | S: `storage denied or quota errors do not crash` | PASS |
| REQ-040 | Delete active conversation, reset active ID, preserve other conversation | S: `deleting active conversation resets active ID only` | PASS |
| REQ-041 | Independent conversations; sort by update time without mutating original ordering | S: `new conversations remain independent and history sorts by update time` | PASS |
| REQ-042 | Reject bot-only new conversation and empty message | S: `invalid message and bot-only new conversation rejected` | PASS |

## Evidence and scope

| Suite | Executed cases | Passed | Failed | Skipped |
|---|---:|---:|---:|---:|
| FAQ unit | 19 | 19 | 0 | 0 |
| Storage unit | 9 | 9 | 0 | 0 |
| pytest browser | 22 | 22 | 0 | 0 |
| Behave acceptance | 20 | 20 | 0 | 0 |
| Total | 70 | 70 | 0 | 0 |

BDD: 15 definitions, 20 executable scenarios, 139 executed step occurrences. Evidence: user-provided local terminal output dated 2026-12-06 and supplied test source listing. See [validation log](validation-log.md) and [BDD guide](bdd-testing-guide.md).

The 42 requirement IDs are documentation identifiers assigned retrospectively, not 42 independent features or a code-coverage measure. Browser results apply to Edge on Windows; viewport checks are emulation/window resizing rather than physical mobile-device tests. No comprehensive accessibility, security, browser compatibility, accounting correctness or performance certification is implied. The cancellation assertion is bounded in time; local storage tests do not establish durable server-side persistence. Public release and CI remain pending.
