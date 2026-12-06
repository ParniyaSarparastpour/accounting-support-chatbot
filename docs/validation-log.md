# Development validation log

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
| Stylesheet cleanup | Formatting and consolidation of panel size tokens | Pending runtime revalidation | CSS parsed successfully; no new browser execution claimed |

The original implementation and the portfolio rewrite are separate development milestones. The earlier Behave/Gherkin tests were written for a different application interface; adaptation and independent execution are pending.

## Recorded environment (December 6, 2026)

Windows 11; Python 3.11.9; Node.js 24.22.1; pytest 9.2.0; Selenium 4.54.0; Edge 158.0.4370.61. Behave 1.3.3 installed, BDD not executed.

## Defect tracking

| ID | Issue | Evidence / status |
|---|---|---|
| BUG-001 | Welcome remains visible after suggested question | TC-004 parameterized tests passed after redevelopment |
| BUG-002 | Enter submission fails | TC-006 passed after redevelopment |
| BUG-003 | Unnecessary welcome scrolling | TC-020 and TC-021 passed; TC-022 confirms long conversation scrolling |
| ENV-001 | ChromeDriver download blocked | Edge workaround verified; Chrome restriction unresolved |

The latest reported runs contain 50 distinct automated test cases (28 unit and 22 browser) and seven manual UI checks. Repeated runs are not counted as new cases. All test evidence from Windows is user-provided terminal output or manual confirmation. Results precede the stylesheet cleanup; rerun before committing. Test success is not a coverage measurement or production-readiness guarantee.
