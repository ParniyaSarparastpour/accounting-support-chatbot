
# Hesab Assist

### Persian Rule-Based Accounting Support Chatbot

![Version](https://img.shields.io/badge/version-1.0%20candidate-blue)
![Language](https://img.shields.io/badge/JavaScript-ES%20Modules-F7DF1E)
![Unit Tests](https://img.shields.io/badge/unit%20tests-28%20passed-brightgreen)
![Browser Tests](https://img.shields.io/badge/browser%20tests-22%20passed-brightgreen)
![Interface](https://img.shields.io/badge/interface-Persian%20RTL-001D56)

## Project Overview

Hesab Assist is a Persian, right-to-left (RTL), rule-based customer
support chatbot designed to demonstrate accounting software assistance,
modular frontend development, conversation management, and automated
software testing.

The application provides deterministic responses to common accounting
support questions through a responsive conversational interface.

This project is an independent portfolio redevelopment of an earlier
customer-support interface designed and prototyped by Parnia
Sarparastpour, with AI-assisted code redevelopment and test preparation.

The original prototype and the subsequent portfolio redevelopment
represent separate development milestones.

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
| Microsoft Edge | Validated browser testing environment |
| Git and GitHub | Version control and project documentation |

## Software Architecture

```mermaid
flowchart TD
    A["Presentation Layer<br/>HTML and CSS"]
    B["Application Controller<br/>script.js"]
    C["FAQ Response Engine<br/>chatbot.mjs"]
    D["Conversation Management<br/>storage.mjs"]
    E["Text Normalization<br/>Keyword Matching"]
    F["Browser LocalStorage"]
    G["Automated Unit Tests"]
    H["Browser Regression Tests"]

    A <--> B
    B <--> C
    B <--> D
    C --> E
    D <--> F
    G -.-> C
    G -.-> D
    H -.-> A
    H -.-> B
```

The application separates presentation, interaction logic,
response selection, and persistence.

The FAQ engine and storage modules can be tested independently
from the browser interface.

## Project Structure

```text
accounting-support-chatbot/
├── assets/
│   └── fonts/
│       ├── OFL.txt
│       ├── README.md
│       └── Vazirmatn-variable.woff2
├── css/
│   └── style.css
├── docs/
│   └── validation-log.md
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

Click the floating chat launcher to start a conversation.

## Automated Software Testing

The project uses automated unit tests and browser-based
functional and regression tests.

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

## Recorded Validation Results

Latest reported full validation: December 6, 2026.

| Test Suite | Passed | Failed |
|---|---:|---:|
| Rule-based FAQ engine | 19 | 0 |
| Storage and state management | 9 | 0 |
| Browser functional testing | 19 | 0 |
| UI regression testing | 3 | 0 |
| **Total automated tests** | **50** | **0** |
| Manual UI validation | 7 | 0 |

### Execution Environment

| Component | Version |
|---|---|
| Operating system | Windows 11 |
| Python | 3.11.9 |
| Node.js | 24.22.1 |
| pytest | 9.2.0 |
| Selenium | 4.54.0 |
| Microsoft Edge | 158.0.4370.61 |

### Latest Test Suite Execution Times

| Suite | Execution time |
|---|---:|
| JavaScript unit tests | 220.96 ms |
| Selenium browser tests | 132.13 s |

These values represent test-suite execution durations,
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
completed using Microsoft Edge.

Passing the implemented test suite does not establish
complete code coverage or the absence of all software defects.

Additional validation details are available in the
[development validation log](docs/validation-log.md).

## Current Limitations

- Responses are generated using predefined rules.
- The system does not use a trained machine learning model.
- The system is not connected to a real accounting platform.
- No backend service or remote database is implemented.
- Conversation history is specific to the browser and origin.
- Responses are generic educational examples rather than
  verified product-specific instructions.
- Automated cross-browser validation remains incomplete.
- Behavior-driven testing and continuous integration
  are not yet completed.

Users should not enter confidential financial, personal,
or authentication information.

## Development Roadmap

- [x] Independent portfolio redevelopment
- [x] Modular JavaScript architecture
- [x] Persian RTL responsive interface
- [x] Rule-based FAQ response engine
- [x] Persistent conversation management
- [x] Automated unit testing
- [x] Automated browser and regression testing
- [x] Initial GitHub repository
- [x] Application screenshot documentation
- [ ] Behavior-driven development (BDD) test adaptation
- [ ] Continuous integration
- [ ] Public demonstration deployment
- [ ] Version 1.0.0 release

## Author and Attribution

**Parnia Sarparastpour**

Original interface design and frontend prototype, with
subsequent portfolio development and validation supported
by AI-assisted coding and test preparation.

The original prototype and the later redevelopment are
documented as separate project milestones.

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

Validated development candidate for version 1.0.

This repository currently documents the rule-based
implementation and its recorded software validation.

Public distribution is subject to confirmation of
applicable rights. No production deployment is claimed.
