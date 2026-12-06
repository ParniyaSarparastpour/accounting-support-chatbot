import os
import re
import sys

from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from threading import Thread

from selenium import webdriver



FEATURES_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = FEATURES_DIR.parent

ARTIFACTS_DIR = PROJECT_ROOT / "test-artifacts" / "bdd"

if str(FEATURES_DIR) not in sys.path:
    sys.path.insert(0, str(FEATURES_DIR))

from pages.chatbot_page import ChatbotPage



SUPPORTED_BROWSERS = {"edge", "chrome"}

WINDOW_WIDTH = 1280
WINDOW_HEIGHT = 950

WAIT_TIMEOUT = 10



class QuietHTTPRequestHandler(SimpleHTTPRequestHandler):
    """Serve JavaScript modules consistently across platforms."""

    extensions_map = {
        **SimpleHTTPRequestHandler.extensions_map,
        ".js": "application/javascript",
        ".mjs": "application/javascript",
    }

    def log_message(self, format, *args):
        pass



def parse_boolean(value):

    normalized = str(value).strip().lower()

    if normalized in {"true", "1", "yes", "on"}:
        return True

    if normalized in {"false", "0", "no", "off"}:
        return False

    raise ValueError(f"Invalid boolean value: {value}")


def create_browser(browser_name, headless=True):

    if browser_name == "edge":
        options = webdriver.EdgeOptions()
        driver_class = webdriver.Edge

    elif browser_name == "chrome":
        options = webdriver.ChromeOptions()
        driver_class = webdriver.Chrome

    else:
        raise ValueError(
            f"Unsupported browser: {browser_name}"
        )

    if headless:
        options.add_argument("--headless=new")

    options.add_argument(
        f"--window-size={WINDOW_WIDTH},{WINDOW_HEIGHT}"
    )

    options.add_argument("--disable-notifications")

    options.add_experimental_option(
        "prefs",
        {
            "profile.default_content_setting_values.clipboard": 1
        },
    )

    driver = driver_class(options=options)

    try:
        driver.set_page_load_timeout(30)
        driver.set_script_timeout(15)
        return driver

    except Exception:
        driver.quit()
        raise


def grant_clipboard_permissions(driver, base_url):

    driver.execute_cdp_cmd(
        "Browser.grantPermissions",
        {
            "origin": base_url,
            "permissions": [
                "clipboardReadWrite",
                "clipboardSanitizedWrite",
            ],
        },
    )


def safe_filename(name):
    cleaned = re.sub(
        r"[^a-zA-Z0-9_-]+",
        "_",
        name,
    )

    return cleaned.strip("_")[:100] or "scenario"


def before_all(context):

    userdata = context.config.userdata

    context.browser_name = userdata.get(
        "browser",
        "edge",
    ).lower()

    if context.browser_name not in SUPPORTED_BROWSERS:
        raise ValueError(
            "Browser must be 'edge' or 'chrome'."
        )

    context.headless = parse_boolean(
        userdata.get("headless", "true")
    )

    os.environ.setdefault("SE_AVOID_STATS", "true")

    handler = partial(
        QuietHTTPRequestHandler,
        directory=str(PROJECT_ROOT),
    )

    context.server = ThreadingHTTPServer(
        ("127.0.0.1", 0),
        handler,
    )

    context.server_thread = Thread(
        target=context.server.serve_forever,
        daemon=True,
    )

    context.server_thread.start()

    context.base_url = (
        f"http://127.0.0.1:{context.server.server_port}"
    )

    print(f"\nBDD server: {context.base_url}")
    print(f"Browser: {context.browser_name}")
    print(f"Headless: {context.headless}")


def before_scenario(context, scenario):
    context.driver = None
    context.page = None

    context.driver = create_browser(
        context.browser_name,
        context.headless,
    )

    try:
        if "clipboard" in scenario.effective_tags:
            grant_clipboard_permissions(
                context.driver,
                context.base_url,
            )

        context.page = ChatbotPage(
            driver=context.driver,
            base_url=context.base_url,
            timeout=WAIT_TIMEOUT,
        )

        context.previous_bot_count = 0
        context.recorded_messages = None
        context.expected_clipboard = None

    except Exception:
        context.driver.quit()
        context.driver = None
        raise


def after_scenario(context, scenario):
    driver = getattr(context, "driver", None)

    if driver is None:
        return

    try:
        if scenario.status.name in {"failed", "error", "hook_error"}:
            ARTIFACTS_DIR.mkdir(
                parents=True,
                exist_ok=True,
            )

            filename = (
                f"{scenario.line}-"
                f"{safe_filename(scenario.name)}.png"
            )

            screenshot_path = ARTIFACTS_DIR / filename

            saved = driver.save_screenshot(
                str(screenshot_path)
            )

            if saved:
                print(
                    f"\nFailure screenshot: {screenshot_path}"
                )
            else:
                print("\nFailure screenshot could not be saved.")

    except Exception as error:
        print(
            f"\nUnable to capture failure evidence: {error}"
        )

    finally:
        driver.quit()
        context.driver = None


def after_all(context):
    server = getattr(context, "server", None)
    thread = getattr(context, "server_thread", None)

    if server is not None:
        server.shutdown()
        server.server_close()

    if thread is not None:
        thread.join(timeout=5)

    print("\nBDD environment closed.")
