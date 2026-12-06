# Hesab Assist

### Persian Rule-Based Accounting Support Chatbot

![Version](https://img.shields.io/badge/version-1.0.0-blue)
![Language](https://img.shields.io/badge/JavaScript-ES%20Modules-F7DF1E)
![Unit Tests](https://img.shields.io/badge/unit%20tests-28%20passed-brightgreen)
![Browser Tests](https://img.shields.io/badge/browser%20tests-22%20passed-brightgreen)
![BDD Tests](https://img.shields.io/badge/BDD-20%20passed-brightgreen)
![Total Tests](https://img.shields.io/badge/total-70%20passed-brightgreen)
[![CI](https://github.com/ParniyaSarparastpour/accounting-support-chatbot/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/ParniyaSarparastpour/accounting-support-chatbot/actions/workflows/ci.yml)
![Interface](https://img.shields.io/badge/interface-Persian%20RTL-001D56)


## Live Demo

[![Launch Live Demo](https://img.shields.io/badge/Launch-Live%20Demo-0078D4?style=for-the-badge)](https://parniyasarparastpour.github.io/accounting-support-chatbot/)

Try Hesab Assist directly in your browser.
No installation, backend service, or API key is required.


## Project Overview

Hesab Assist is a Persian, right-to-left (RTL), rule-based customer
support chatbot designed to demonstrate accounting software assistance,
modular frontend development, conversation management, and automated
software testing.

The application provides deterministic responses to common accounting
support questions through a responsive conversational interface.

## Application Screenshots

### Welcome Screen and Conversation Interface

<table>
  <tr>
    <td align="center" width="50%">
      <img src="screenshots/01-welcome.png"
           width="320"
           alt="Hesab Assist welcome screen">
    </td>
    <td align="center" width="50%">
      <img src="screenshots/02-conversation.png"
           width="320"
           alt="Rule-based conversation interface">
    </td>
  </tr>
  <tr>
    <td align="center"><b>Welcome Screen</b></td>
    <td align="center"><b>Conversation Interface</b></td>
  </tr>
</table>

### Conversation History and Response Indicator

<table>
  <tr>
    <td align="center" width="50%">
      <img src="screenshots/03-history.png"
           width="320"
           alt="Persistent conversation history">
    </td>
    <td align="center" width="50%">
      <img src="screenshots/05-typing-indicator.png"
           width="320"
           alt="Typing indicator and cancellation control">
    </td>
  </tr>
  <tr>
    <td align="center"><b>Conversation History</b></td>
    <td align="center"><b>Typing Indicator and Cancellation</b></td>
  </tr>
</table>

### Responsive Mobile Interface

<p align="center">
  <img src="screenshots/04-mobile-view.png"
       width="260"
       alt="Responsive Persian chatbot mobile interface">
</p>

<p align="center">
  Mobile viewport emulation (390 x 740)
</p>

## Key Features

### Rule-Based Response Engine

- Six accounting support FAQ categories.
- Deterministic keyword-based response selection.
- Persian and Arabic character normalization.
- Unknown-query fallback.
- Input validation and length restrictions.

### Conversation Management

- Creation of independent conversations.
- Persistent conversation history using LocalStorage.
- Retrieval and deletion of saved conversations.
- Message timestamps.
- Response copying.
- Simulated typing indicator.
- Cancellation of pending responses.

### User Interface

- Persian RTL interface.
- Responsive desktop and mobile layouts.
- Suggested questions.
- Keyboard-based message submission.
- Keyboard focus indicators.
- Reduced-motion styling.
- Independent visual identity.
- Self-hosted Vazirmatn Persian font.

## Technology Stack

| Technology | Purpose |
|---|---|
| HTML5 | Application structure |
| CSS3 | Responsive interface and visual design |
| JavaScript ES Modules | Application logic and modular architecture |
| LocalStorage | Client-side conversation persistence |
| Node.js Test Runner | Automated unit testing |
| Python | Browser testing infrastructure |
| pytest | Test execution and regression testing |
| Selenium WebDriver | End-to-end browser automation |
| Behave / Gherkin | Behavior-driven acceptance testing |
| Page Object Model | Encapsulated browser interactions |
| Microsoft Edge | Validated browser testing environment |
| GitHub Actions | Continuous integration and diagnostic workflows |
| Git and GitHub | Version control and project documentation |

## Software Architecture



```mermaid
graph TD
    A[HTML and CSS] --> B[Application Controller]
    B --> C[FAQ Response Engine]
    B --> D[Conversation Storage]
    C --> E[Text Normalization and Keyword Matching]
    D --> F[Browser LocalStorage]
    G[Node.js Unit Tests] -.-> C
    G -.-> D
    H[pytest and Selenium] -.-> A
    H -.-> B
    I[Gherkin Scenarios] --> J[Behave Steps and Hooks]
    J --> K[Selenium Page Object]
    K -.-> A
```


The application separates presentation, interaction logic,
response selection, and persistence.

The FAQ engine and storage modules can be tested independently
from the browser interface.

## Project Structure

```text
accounting-support-chatbot/
├── .github/
│   └── workflows/
│       ├── ci.yml
│       └── diagnostics.yml
├── assets/
│   └── fonts/
│       ├── OFL.txt
│       ├── README.md
│       └── Vazirmatn-variable.woff2
├── css/
│   └── style.css
├── docs/
│   ├── ci-engineering-report.md
│   ├── bdd-testing-guide.md
│   ├── requirements-traceability-matrix.md
│   └── validation-log.md
├── features/
│   ├── chatbot.feature
│   ├── environment.py
│   ├── pages/
│   │   ├── __init__.py
│   │   └── chatbot_page.py
│   └── steps/
│       └── chatbot_steps.py
├── js/
│   ├── chatbot.mjs
│   ├── script.js
│   └── storage.mjs
├── screenshots/
│   ├── 01-welcome.png
│   ├── 02-conversation.png
│   ├── 03-history.png
│   ├── 04-mobile-view.png
│   └── 05-typing-indicator.png
├── tests/
│   ├── unit/
│   │   ├── chatbot.test.mjs
│   │   └── storage.test.mjs
│   ├── conftest.py
│   └── test_foundation.py
├── .gitignore
├── favicon.svg
├── index.html
├── requirements-dev.txt
└── README.md
```

## Running the Application

### Requirements

- A modern web browser.
- Python for the local development server.

No application package installation, backend service,
or API key is required.

### Local Execution

From the repository root:

```powershell
python -m http.server 8000 --bind 127.0.0.1
```

Open the following address in a browser:

```text
http://127.0.0.1:8000/
```

Click the floating chat launcher to start a conversation. The default HTTP server
uses platform MIME mappings; if `.mjs` modules are rejected, use a server
configured to return `application/javascript` for `.js` and `.mjs`. The test
servers already enforce this mapping.

## Automated Software Testing

The project uses automated unit tests and browser-based
functional and regression tests, as well as behavior-driven
acceptance tests using Behave, Gherkin and Selenium.

### Development Environment

```powershell
py -3.11 -m venv .venv

.\.venv\Scripts\Activate.ps1

python -m pip install -r requirements-dev.txt
```

### Unit Testing

Requires Node.js 22 or later.

```powershell
node --test tests/unit/chatbot.test.mjs tests/unit/storage.test.mjs
```

### Browser Testing

```powershell
python -m pytest tests/test_foundation.py --browser=edge -v --tb=short
```

The browser tests automatically start an isolated local server.

Microsoft Edge is the default browser. Chrome can also be selected:

```powershell
python -m pytest tests/test_foundation.py --browser=chrome -v --tb=short
```

A compatible browser driver is required.

### Behavior-Driven Acceptance Testing

```powershell
python -m behave --dry-run --format plain
python -m behave -D browser=edge -D headless=true --format plain --no-capture
```

The BDD suite uses 15 scenario definitions (20 executable cases,
including six FAQ examples), a Page Object Model and environment hooks
for a local HTTP server and fresh browser sessions. To run a smoke test:

```powershell
python -m behave --tags=@smoke -D browser=edge -D headless=false --format plain --no-capture
```

See the [BDD testing guide](docs/bdd-testing-guide.md) and
[requirements traceability matrix](docs/requirements-traceability-matrix.md).

## Recorded Validation Results

Latest reported full validation: December 6, 2026.

| Test Suite | Passed | Failed |
|---|---:|---:|
| Rule-based FAQ engine | 19 | 0 |
| Storage and state management | 9 | 0 |
| Browser functional testing | 19 | 0 |
| UI regression testing | 3 | 0 |
| BDD acceptance testing | 20 | 0 |
| **Total automated tests** | **70** | **0** |
| Earlier manual UI validation (separate run) | 7 | 0 |

### Execution Environment

| Component | Version |
|---|---|
| Operating system | Windows 11 |
| Python | 3.11.9 |
| Node.js | 24.22.1 |
| pytest | 9.2.0 |
| Selenium | 4.54.0 |
| Behave | 1.3.3 |
| Microsoft Edge | 158.0.4370.61 |

### Latest Test Suite Execution Times

| Suite | Execution time |
|---|---:|
| JavaScript unit tests | 215.5736 ms |
| pytest / Selenium browser tests | 122.78 s |
| Behave / Selenium acceptance tests | 37.504 s |

All three final local runs returned exit code 0; the BDD run
reported 139 passed steps and no skipped scenarios. The tests
overlap in functionality; counts are executable cases, not unique features.

These values represent reported test-suite execution durations,
not chatbot response latency benchmarks.

### Regression Validation

The automated suite verifies previously identified issues:

- Welcome screen visibility after message submission.
- Keyboard submission using Enter.
- Compact welcome layout without unnecessary scrolling
  at the tested viewport sizes.
- Scrollability of longer conversations.
- Conversation persistence and isolation.
- Pending response cancellation.

Chrome automation was blocked by a driver distribution
access restriction. Successful browser validation was
completed using Microsoft Edge. A local HTTP server connection reset
(WinError 10054) occurred during the final BDD run without causing
a scenario failure; its precise cause has not been established.
A prior deletion-test error caused by an unhandled confirmation dialog
was fixed in the Page Object and verified by retest and full regression.

Passing the implemented test suite does not establish
complete code coverage or the absence of all software defects.

Additional validation details are available in the
[development validation log](docs/validation-log.md).

## Continuous Integration

GitHub Actions runs three jobs on `windows-2025` for pushes and pull
requests targeting `main`, and supports manual dispatch. The browser
jobs use headless Microsoft Edge and install the pinned Python dependencies.
JUnit reports are uploaded with 14-day retention.

The first CI run failed because the default Python HTTP server on the
runner served both `.mjs` files as `text/plain`. Edge rejected the modules,
preventing chatbot initialization. Explicit JavaScript MIME mappings in
both test servers and the diagnostic workflow corrected this issue without
changing the application logic or acceptance criteria.

| Independent CI evidence | Result |
|---|---|
| Hesab Assist CI #3, commit `356f47e` | 3/3 jobs successful; 2m 48s |
| JavaScript unit job | 28/28 passed; 199.7829 ms |
| pytest JUnit report | 22/22 passed; 126.381 s |
| Behave JUnit report | 20/20 passed; 43.882122 s |
| **Total automated CI cases** | **70/70 passed; zero failed or skipped** |
| Browser Diagnostics #2 | Successful; 1m 7s; captured console empty |

See the [CI engineering report](docs/ci-engineering-report.md) for root
cause, corrective action, evidence and remaining limitations. The repository
is private; workflow links and the dynamic badge may require authorized access.

## Current Limitations

- Responses are generated using predefined rules.
- The system does not use a trained machine learning model.
- The system is not connected to a real accounting platform.
- No backend service or remote database is implemented.
- Conversation history is specific to the browser and origin.
- Responses are generic educational examples rather than
  verified product-specific instructions.
- Automated cross-browser validation remains incomplete.
- CI installation and execution succeeded on the selected Windows runner; other OS/browser combinations remain unverified.
- Failure screenshot capture for error statuses has not been deliberately tested.
- The standalone development server and future hosting must serve JavaScript modules with a valid MIME type.
- No quantitative code coverage measurement or production deployment is claimed.

Users should not enter confidential financial, personal,
or authentication information.

## Development Roadmap

- [x] Core application implementation
- [x] Modular JavaScript architecture
- [x] Persian RTL responsive interface
- [x] Rule-based FAQ response engine
- [x] Persistent conversation management
- [x] Automated unit testing
- [x] Automated browser and regression testing
- [x] Initial GitHub repository
- [x] Application screenshot documentation
- [x] Behavior-driven development (BDD) test adaptation
- [x] Full local regression validation (70 executable cases)
- [x] Requirements traceability and BDD documentation
- [x] Continuous integration — three successful jobs and diagnostic retest
- [x] Public demonstration deployment
- [x] Version 1.0.0 release


### Google Drive Portfolio

[Access the Complete Portfolio — Google Drive](https://drive.google.com/drive/folders/1F9dH79MSfwCd0IHhPI-bvhJZCjCpA03-)

Detailed bilingual engineering reports for Hesab Assist v1.0.0 (December 2026).

| Report | English | Persian |
|---|---|---|
| Project Overview | [PDF](docs/portfolio/01_Project_Overview_EN.pdf) | [PDF](docs/portfolio/01_Project_Overview_FA.pdf) |
| Technical Engineering Report | [PDF](docs/portfolio/02_Technical_Engineering_Report_EN.pdf) | [PDF](docs/portfolio/02_Technical_Engineering_Report_FA.pdf) |
| Software Testing & Quality Assurance | [PDF](docs/portfolio/03_Software_Testing_QA_Report_EN.pdf) | [PDF](docs/portfolio/03_Software_Testing_QA_Report_FA.pdf) |
| CI Engineering & Root Cause Analysis | [PDF](docs/portfolio/04_CI_Engineering_Root_Cause_Report_EN.pdf) | [PDF](docs/portfolio/04_CI_Engineering_Root_Cause_Report_FA.pdf) |

These reports document the implementation, recorded validation evidence, engineering decisions and known limitations.


## Developer

**Parnia Sarparastpour**

GitHub:
[ParniyaSarparastpour](https://github.com/ParniyaSarparastpour)

## Third-Party Assets

The application uses the Vazirmatn Persian font, distributed
under the SIL Open Font License 1.1.

See:

- [Font documentation](assets/fonts/README.md)
- [Font license](assets/fonts/OFL.txt)

Third-party code and assets remain subject to their
respective licenses and attribution requirements.


## Project Status

Version 1.0.0 — initial stable release.

The application is publicly available through GitHub Pages and has been validated through automated local and continuous integration testing.

