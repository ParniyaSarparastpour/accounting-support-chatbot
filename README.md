# Hesab Assist

A Persian (RTL) rule-based accounting support chatbot built with HTML, CSS and native JavaScript modules. An independent portfolio redevelopment of an earlier customer-support interface prototype by Parnia Sarparastpour, with AI-assisted code redevelopment and test preparation. The original prototype and this later redevelopment are separate milestones.

## Features

- Six FAQ categories: invoicing, financial reports, password recovery, backup, user management and installation.
- Deterministic keyword matching, Persian/Arabic character normalization and an unknown-query fallback.
- Suggested questions, keyboard submission, message timestamps, copy response, simulated typing and cancellation.
- Conversation creation, retrieval and deletion with browser LocalStorage persistence.
- Responsive RTL interface, keyboard focus indicators and reduced-motion styling.
- Self-hosted Vazirmatn font; see `assets/fonts/OFL.txt` and `assets/fonts/README.md` for attribution and licensing.

This educational demo is not connected to an accounting product, backend, AI model or company database. Answers are generic examples, not verified product instructions. Conversation records are stored in the browser; do not enter confidential or personal information.

## Run locally

From the repository root, with Python installed:

```powershell
python -m http.server 8000 --bind 127.0.0.1
```

Open http://127.0.0.1:8000/ and click the chat launcher. No application package installation or API key is required.

## Architecture

| File | Responsibility |
|---|---|
| `index.html`, `css/style.css` | Presentation and responsive interface |
| `js/chatbot.mjs` | FAQ matching and text normalization |
| `js/storage.mjs` | Conversation state and persistence |
| `js/script.js` | UI controller, events and cancellation |
| `tests/unit/` | Node.js unit tests |
| `tests/conftest.py` | Browser selection and lifecycle |
| `tests/test_foundation.py` | pytest/Selenium browser and regression tests |
| `docs/validation-log.md` | Recorded validation history and limitations |

## Automated testing

Use Node.js 22+ and Python 3.11. Install development dependencies in a virtual environment on Windows:

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements-dev.txt
node --test tests/unit/chatbot.test.mjs tests/unit/storage.test.mjs
python -m pytest tests/test_foundation.py --browser=edge -v --tb=short
```

The browser suite starts its own local server and isolated browser instances. Edge is the default; `--browser=chrome` selects Chrome. A compatible WebDriver and access to its distribution service or a locally available driver are required.

### Recorded validation — December 6, 2026

| Suite | Passed | Failed |
|---|---:|---:|
| FAQ engine | 19 | 0 |
| Storage and state | 9 | 0 |
| Browser functional and regression tests (Edge) | 22 | 0 |
| **Total automated** | **50** | **0** |

Seven manual UI checks also passed. The full unit suite took 184.37 ms and the browser suite took 122.79 s in the reported Windows run. These are test-suite durations, not chatbot response-time benchmarks. Chrome automation was blocked by a driver download restriction; cross-browser validation is not claimed. A passing suite is not proof of complete code coverage or absence of defects.

## Status

Validated development candidate for v1.0, before final stylesheet cleanup verification. BDD adaptation, release documentation and public deployment are pending. See [validation history](docs/validation-log.md). No production deployment is claimed.

## Attribution and publication

The original design and prototype are distinguished from the subsequent portfolio redevelopment. Third-party test implementations are not included as original work without appropriate attribution and permission. Public distribution is subject to confirmation of applicable rights; the font retains its own license.
