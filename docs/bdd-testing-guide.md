# BDD Acceptance Testing Guide — Hesab Assist

**Maintainer:** Parnia Sarparastpour
**Validated:** 2026-12-06, local Windows 11 / Edge 158.0.4370.61 and GitHub Actions Windows runner

## Purpose and provenance

Hesab Assist is an independent portfolio redevelopment of a Persian, RTL, rule-based accounting support interface. The application does not use a backend, AI model or company database. This acceptance suite adapts the BDD approach from earlier university coursework targeting a different interface; it is a separate, AI-assisted implementation for the current application. It must not be presented as the original coursework implementation or as a production deployment.

## Test architecture

```text
features/
  chatbot.feature          # Gherkin behavior specifications
  environment.py           # local HTTP server, browser lifecycle, permissions
  pages/
    __init__.py
    chatbot_page.py        # Page Object: locators, interactions, explicit waits
  steps/
    chatbot_steps.py       # Given/When/Then bindings and acceptance assertions
```

The runner maps Gherkin steps to Python functions, which use the Page Object to interact with actual browser elements. The environment starts a loopback-only HTTP server on an ephemeral port and creates isolated browser sessions for scenarios. Clipboard permission is granted for the local test origin when needed. The test code uses explicit waits for observable UI states. The server explicitly maps `.js` and `.mjs` to `application/javascript` to avoid platform MIME differences. Failure screenshots are intended to be stored under `test-artifacts/bdd/`, ignored by Git. Capture is attempted for failed, error and hook_error statuses when a driver exists; deliberate failure validation remains pending.

## Setup

From the repository root in PowerShell, activate the existing Python virtual environment (or create one with Python 3.11). A compatible Edge WebDriver must be accessible locally or through Selenium Manager. The recorded environment includes Python 3.11.9, Selenium 4.54.0, pytest 9.2.0, Behave 1.3.3 and Node.js 24.22.1. The verified dependency manifest includes pytest 9.2.0, Selenium 4.54.0 and Behave 1.3.3; installation succeeded in CI.

```powershell
python -m pip install -r requirements-dev.txt
python -m behave --version
```

No manually started HTTP server is needed. The Chrome option is not a validated alternative because the earlier driver download was blocked.

## Run the suite

```powershell
python -m behave --dry-run --format plain
python -m behave --tags=@smoke -D browser=edge -D headless=false --format plain --no-capture
python -m behave -D browser=edge -D headless=true --format plain --no-capture
$LASTEXITCODE
```

Dry run validates step matching, not behavior. The smoke run uses a visible browser; the full run uses headless Edge. A nonzero exit code requires investigation. Read it immediately after the command.

Targeted runs use the same options with `--tags=@faq`, `--tags="@BDD003 or @BDD004 or @BDD005"`, `--tags="@BDD007 or @BDD008 or @BDD009"`, or `--tags="@history or @persistence"`. For example:

```powershell
python -m behave --tags=@BDD013 -D browser=edge -D headless=true --format plain --no-capture
```

## Acceptance design

| Tag | Behavior | Cases | Final result |
|---|---|---:|---|
| BDD001 | Open/close and welcome | 1 | PASS |
| BDD002 | Six suggested FAQ intents | 6 | PASS |
| BDD003 | Send button | 1 | PASS |
| BDD004 | Enter submission | 1 | PASS |
| BDD005 | Empty submission | 1 | PASS |
| BDD006 | Unknown-query fallback | 1 | PASS |
| BDD007 | Actual clipboard content | 1 | PASS |
| BDD008 | Typing lifecycle | 1 | PASS |
| BDD009 | Response cancellation | 1 | PASS |
| BDD010 | Saved history | 1 | PASS |
| BDD011 | New conversation | 1 | PASS |
| BDD012 | Reopen and compare recorded messages | 1 | PASS |
| BDD013 | Confirm deletion and empty history | 1 | PASS |
| BDD014 | Reload persistence | 1 | PASS |
| BDD015 | Separate conversation independence | 1 | PASS |

FAQ expectations use independently specified text fragments, not a call to the production reply algorithm. Clipboard validation seeds a distinct sentinel and compares the resulting clipboard against the actual response. Persistence compares recorded UI messages with restored messages. Cancellation observes the absence of a delayed response over a bounded 1.2-second window, not indefinitely. These checks complement the unit and pytest suites; they do not represent entirely disjoint functionality.

## Recorded validation

The full BDD run reported one feature, 20 scenarios and 139 steps passed, no failed or skipped cases, exit code 0, and 37.504 seconds of reported duration. All results are from user-provided Windows terminal output. Earlier staged runs detected two undefined steps, corrected by aligning Gherkin wording, and one unhandled native deletion confirmation, corrected by explicit alert detection and acceptance. BDD013 passed both its targeted retest and the full run.

The latest local run also emitted a local HTTP `ConnectionResetError` (WinError 10054) following reload validation. It did not cause a scenario error or nonzero exit code; the precise cause is unconfirmed. Keep this diagnostic visible for future investigation.

The initial CI run encountered 20 scenario errors because `.mjs` modules were served as `text/plain`. The corrected run (CI #3, commit `356f47e`) produced a JUnit report with 20 cases, zero failures, errors or skips, and 43.882122 seconds recorded duration. The CI BDD step count has not been checked against the raw console log. A connection reset was also present in the successful XML report. See the [CI engineering report](ci-engineering-report.md).

CI uses the following reporting command:

```powershell
python -m behave -D browser=edge -D headless=true --format plain --no-capture --junit --junit-directory test-artifacts/behave-junit
```

## Complementary regression commands

```powershell
node --test tests/unit/chatbot.test.mjs tests/unit/storage.test.mjs
python -m pytest tests/test_foundation.py --browser=edge -v --tb=short
python -m behave -D browser=edge -D headless=true --format plain --no-capture
```

Run sequentially and record each exit code. The latest full regression produced 28 unit, 22 pytest and 20 BDD passes. Durations are runner-reported, not application latency benchmarks. See [RTM](requirements-traceability-matrix.md) and [validation log](validation-log.md).

## Limitations and maintenance

Chrome execution, physical mobile devices, measured code coverage and comprehensive accessibility/security testing are not validated. CI is validated for the selected Windows runner, not every platform. The suite does not establish accounting-answer correctness or production readiness. Keep test expectations independent; investigate whether failures originate in the application, test implementation or environment before changing either. Update requirements, tests and validation evidence together. Public distribution remains subject to confirmation of applicable rights.
