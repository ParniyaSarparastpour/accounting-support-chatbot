# CI Engineering Report — Hesab Assist

**Maintainer:** Parnia Sarparastpour
**Date:** 2026-12-06
**Validated revision:** `356f47e` (main)

## 1. Objective and architecture

Independent execution of the existing rule-based chatbot regression and acceptance suites on GitHub Actions. `ci.yml` defines three parallel jobs on `windows-2025`: Node.js unit tests, pytest/Selenium browser regression, and Behave/Gherkin acceptance tests. It triggers on pushes and pull requests targeting main and manual dispatch, uses read-only contents permission, timeouts and concurrency cancellation. Python 3.11.9 and Node.js 24.22.1 are requested; Python dependencies are pinned in requirements-dev.txt. Browser tests use headless Edge. JUnit artifacts are retained for 14 days. `diagnostics.yml` is manually dispatched for HTTP and browser diagnostics. No production service is deployed by either workflow.

## 2. Failure investigation

Initial CI (`c328fee`) took 5m 41s, with one successful job and two unsuccessful jobs. pytest collected 22 cases, all unsuccessful (21 timeouts and one non-interactable element). Behave reported 20 scenario errors, 21 passed steps, 20 errored steps and 98 skipped steps. The browser received application files with HTTP 200, but the chat panel remained hidden after a real launcher click. Subsequent functionality could not be assessed independently in those failed cases.

A diagnostic workflow was introduced in `0a3351a`. It inspected actual HTTP content types, browser console, DOM state and screenshots. Edge version 158.0.4370.45 was reported in the failed diagnostic. The local system had valid JavaScript MIME mappings for both extensions, whereas the runner returned:

| Resource | HTTP status | Runner content type before fix |
|---|---:|---|
| js/script.js | 200 | application/javascript |
| js/chatbot.mjs | 200 | text/plain |
| js/storage.mjs | 200 | text/plain |

Two severe console messages confirmed strict module MIME rejection. Before and after the click, aria-expanded remained false, the panel retained its hidden class, and computed display was none. This identifies the shared root cause: module loading failed before the application could register its launcher event handler. HTTP success alone was insufficient.

## 3. Corrective implementation

Explicit `.js` and `.mjs` mappings to `application/javascript` were added using HTTP handler subclasses in `tests/test_foundation.py`, `features/environment.py` and the diagnostic workflow. Application HTML, CSS and JavaScript and test acceptance criteria were unchanged. A temporary pytest collection error arose when a fixture decorator was attached to the handler class; moving it directly above `base_url` restored collection and execution. BDD evidence capture was extended from failed to failed/error/hook_error statuses, subject to a live driver; this change has not been deliberately failure-tested.

## 4. Verification results

| Suite | Initial CI | Post-fix local | Corrected CI |
|---|---|---|---|
| Node.js | Job successful | 28/28, 215.5736 ms | 28/28, 199.7829 ms |
| pytest | 0/22 | 22/22, 122.78 s | 22/22, XML 126.381 s |
| Behave | 0/20 (20 errors) | 20/20, 139 steps, 37.504 s | 20/20, XML 43.882122 s |

All post-fix local suites returned exit code zero. The corrected CI run passed all 70 executable cases (28 unit, 22 pytest, 20 BDD), with no failures or skips. The supplied Node.js job log confirms version 24.22.1, 28 passes, zero failures, cancellations, skips or todo cases. CI #3 succeeded in 2m 48s; jobs took 31s (unit), 2m 44s (browser) and 2m 34s (BDD), including setup and reporting. The two successful JUnit reports contain zero failures, errors and skips. The corrected diagnostics workflow #2 succeeded in 1m 7s and its captured browser console is an empty JSON array. Before/after screenshots and page HTML are present. The after-click image shows the open chat panel. Exact post-fix HTTP header text and raw CI BDD step summary were not supplied, so they are not quoted as verified measurements. Suite durations and job durations measure different scopes; none is an application performance benchmark.

## 5. Evidence and reproducibility

- [CI run #3](https://github.com/ParniyaSarparastpour/accounting-support-chatbot/actions/runs/47686703613) — success summary and three successful jobs.
- [Diagnostic run #2](https://github.com/ParniyaSarparastpour/accounting-support-chatbot/actions/runs/47686859411) — successful diagnostic job.
- Supplied CI #3 JavaScript job log: Node.js 24.22.1, 28/28 passed, 199.7829 ms.
- Supplied `pytest-results (1).zip`: `pytest-results.xml`.
- Supplied `behave-results (1).zip`: `behave-junit/TESTS-chatbot.xml`.
- Supplied `browser-diagnostics.zip`: `before-click.png`, `after-click.png`, `page.html`, `browser-console.json`.
- Local terminal logs and failed CI reports document the baseline, correction and retest. Git output confirms clean main synchronized with origin/main at `356f47e`.

The XML files and console JSON were inspected directly for this report. Workflow status and durations come from supplied screenshots, not live access to the private repository. Preserve original artifacts outside the repository as needed; GitHub retention is limited. Do not commit raw logs or screenshots containing unnecessary environment or personal information.

## 6. Remaining limitations

WinError 10054 occurred during reload-related execution locally and in successful CI BDD XML; no scenario failed, but its precise cause remains unknown. Chrome automation, broader OS/browser combinations, physical mobile hardware, code coverage, comprehensive security/accessibility assessment, and failure screenshot capture are not validated. The test HTTP mapping does not automatically configure a separate development or production host. Public distribution requires confirmation of rights. No ML model, backend or production deployment is claimed.

## 7. Engineering relevance

This case documents evidence-based root cause analysis, HTTP module compatibility, independent automated validation, and corrective regression testing without weakening acceptance criteria. The portfolio redevelopment and test preparation were AI-assisted; these records distinguish observed outcomes from unverified claims. See [validation log](validation-log.md), [BDD guide](bdd-testing-guide.md), and [requirements matrix](requirements-traceability-matrix.md).
