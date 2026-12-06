# Development validation log

## Historical validation (before BDD)

| Run | Scope | Result | Evidence / limitation |
|---|---|---|---|
| Original baseline | Local HTTP loading and sample reply | Observed | User-provided Windows terminal output and screenshot |
| Stage 1.2 manual checks | Nine UI checks | 7 passed, 2 failed | User-confirmed TC-004 welcome visibility and TC-006 Enter submission failures |
| Rewrite unit run | FAQ and storage modules | 28 passed, 0 failed | Node.js v22.16.0 in the assistant's execution environment |
| Rewrite browser verification | Actual browser navigation | Blocked, not executed | Browser environment reported ERR_BLOCKED_BY_ADMINISTRATOR; no UI pass result claimed |
| Windows unit run | FAQ and storage | 28 passed | User-provided Node.js 24.22.1 output |
| Windows Chrome Selenium setup | 19 collected | 19 setup errors; test bodies not executed | ChromeDriver download HTTP 403 / AccessDenied |
| Compact welcome UI | Seven manual checks | 7 passed | User confirmation, screenshot |
| Edge WebDriver smoke test | Browser initialization | Passed | Edge 158.0.4370.61 |
| Edge initial browser suite | Functional regression | 19 passed | 103.91 s |
| Edge additional UI regression | TC-020, TC-021, TC-022 | 3 passed | 22.39 s; 19 deselected |
| Windows final unit suite | FAQ and storage | 28 passed, 0 failed | 184.3737 ms |
| Windows final Edge suite | Functional and UI regression | 22 passed, 0 failed | 122.79 s |
| Stylesheet cleanup | Formatting and consolidation of panel size tokens | Pending runtime revalidation at that stage | CSS parsed successfully; no new browser execution claimed |

The historical table is retained from the supplied log. The original implementation and portfolio rewrite are separate milestones. Earlier university BDD tests targeted another interface; the current suite is a separate adaptation.

## Subsequent validation — December 6, 2026

| Run | Scope | Result | Evidence / limitation |
|---|---|---|---|
| Post-cleanup unit run | FAQ and storage | 28 passed | 220.9646 ms |
| Post-cleanup Edge run | Functional and UI regression | 22 passed | 132.13 s |
| Initial BDD dry run | 20 cases, 139 step occurrences | 2 undefined, 137 matched | No runtime execution |
| Corrected dry run | 20 cases, 139 step occurrences | All matched, exit 0 | No runtime execution |
| BDD smoke | BDD001 | 1 passed, 7 steps | Headed Edge; 1.206 s |
| BDD FAQ | BDD002, BDD006 | 7 passed, 41 steps | Headless Edge; 13.573s |
| BDD messaging | BDD003–005 | 3 passed, 23 steps | 5.688 s |
| BDD clipboard/lifecycle | BDD007–009 | 3 passed, 19 steps | 7.144 s |
| BDD history/persistence | BDD010–015 | 5 passed, 1 error | 46 steps passed, 1 error, 92 skipped; 14.590 s; exit 1 |
| BDD013 retest | Confirm deletion | 1 passed, 7 steps | 2.232 s; exit 0 |
| Final regression: unit | FAQ and storage | 28 passed, 0 failed, 0 skipped | 232.9208 ms; exit 0 |
| Final regression: pytest | Browser and UI regression | 22 passed, 0 failed | 124.70 s; exit 0 |
| Final regression: BDD | All acceptance scenarios | 20 passed, 139 steps passed, 0 failed/skipped | 38.788 s; exit 0; HTTP connection-reset diagnostic observed |

## Recorded environment

Windows 11; Python 3.11.9; Node.js 24.22.1; pytest 9.2.0; Selenium 4.54.0; Edge 158.0.4370.61; Behave 1.3.3. Versions are from prior recorded environment and terminal evidence, not a fresh environment inventory. Final BDD execution used headless Edge; the initial smoke used headed Edge.

## Defect and environment tracking

| ID | Issue | Resolution / status |
|---|---|---|
| BUG-001 | Welcome remains visible after suggested question | TC-004 and BDD002 passed after redevelopment |
| BUG-002 | Enter submission fails | TC-006 and BDD004 passed after redevelopment |
| BUG-003 | Unnecessary welcome scrolling | TC-020 and TC-021 passed; TC-022 confirms long conversation scrolling |
| ENV-001 | ChromeDriver download blocked | Edge workaround verified; Chrome restriction unresolved |
| BDD-ISSUE-001 | UnexpectedAlertPresentException during deletion | Page Object waits for, checks and accepts native confirmation before counting items; targeted and full retest passed; application source unchanged for this fix |
| BDD-ISSUE-002 | Two undefined Gherkin steps in BDD014/015 | Wording aligned with existing bindings; dry run and full execution passed |
| ENV-002 | Local HTTP ConnectionResetError / WinError 10054 | Observed during history run and final BDD run; no final scenario failure; exact cause unconfirmed, remains open as diagnostic |

## Pre-CI evidence summary

The pre-CI sequential local regression runs report 70/70 automated cases passed: 19 FAQ unit, 9 storage unit, 22 pytest browser and 20 BDD cases (15 definitions, 139 step occurrences). All three exit codes were zero. Runner-reported durations sum to 163.7209208 seconds; this is not end-to-end wall-clock time or a performance benchmark. Seven manual checks passed at an earlier milestone, not rerun as part of this final regression. Repeated runs and BDD steps are not counted as additional cases.

Evidence consists of user-provided Windows terminal logs and manual confirmations, plus supplied test source listings. The earlier assistant-environment unit result is retained as historical evidence, not an additional Windows run. These pre-CI results were not independently reproduced in this documentation step. At that milestone, no code coverage percentage, cross-browser certification, comprehensive security or accessibility assessment, CI execution, production deployment or public distribution permission was claimed. See [requirements matrix](requirements-traceability-matrix.md) and [BDD guide](bdd-testing-guide.md).

## CI investigation and post-fix validation — December 6, 2026

| Run / event | Result | Evidence |
|---|---|---|
| Initial CI, `c328fee` | 1/3 jobs successful; 22 pytest failures; 20 BDD errors | 5m 41s workflow; failure logs and XML |
| Initial diagnostic workflow, `0a3351a` | Smoke failed; two severe console messages | Both `.mjs` responses HTTP 200 / text/plain; panel remained hidden |
| Fixture placement mistake during correction | Collection error; corrected | Decorator moved from class to base_url function; 22 cases collected |
| Post-fix local smoke | pytest 1/1; BDD 1/1, 7 steps | 11.29 s and 1.389 s; remaining BDD cases intentionally excluded by tag |
| Post-fix local unit | 28/28 passed | 215.5736 ms; exit 0 |
| Post-fix local pytest | 22/22 passed | 122.78 s; exit 0 |
| Post-fix local BDD | 20/20 scenarios, 139/139 steps passed | 37.504 s; exit 0; WinError 10054 observed |
| CI #3, `356f47e` | 3/3 jobs successful | 2m 48s; screenshot and JUnit artifacts |
| CI pytest | 22/22 passed | XML 126.381 s; zero failures, errors, skips |
| CI Behave | 20/20 passed | XML 43.882122 s; zero failures, errors, skips; WinError 10054 recorded |
| CI JavaScript | 28/28 passed | Node.js 24.22.1; 199.7829 ms; zero failed, cancelled, skipped or todo; supplied job log |
| Diagnostics #2 | Successful | 1m 7s; before/after screenshots, page HTML and empty console JSON |

| ID | Status |
|---|---|
| CI-ISSUE-001 | Resolved in the test environments: explicit `.js` and `.mjs` MIME mapping; local regression and independent CI passed |
| CI-ISSUE-002 | Resolved: pytest fixture decorator placement; collection and full regression passed |
| CI-ISSUE-003 | Capture condition extended to failed, error and hook_error; deliberate failure verification pending |
| ENV-002 | Open, non-blocking connection reset; exact cause unconfirmed |

Latest local total: 70/70 executable cases, all three exit codes zero; durations are suite measurements, not application latency. CI #3 confirms 70/70 cases (28 unit, 22 pytest, 20 BDD), zero failures or skips, and all three jobs succeeded. The exact CI BDD step count remains unverified against the raw step log. No new manual UI checks or cross-browser tests are claimed. See [CI engineering report](ci-engineering-report.md). The repository remained private and synchronized at `356f47e` in the supplied Git output.
