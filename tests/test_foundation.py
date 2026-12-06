from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from threading import Thread
import time

import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait

ROOT = Path(__file__).resolve().parents[1]
WAIT = 8
RESPONSE_WINDOW = 1.2
STORAGE_KEY = "hesab-assist.conversations.v1"



class JavaScriptHTTPRequestHandler(SimpleHTTPRequestHandler):
    """Serve JavaScript modules with explicit MIME types."""

    extensions_map = {
        **SimpleHTTPRequestHandler.extensions_map,
        ".js": "application/javascript",
        ".mjs": "application/javascript",
    }


@pytest.fixture(scope="session")
def base_url():
    handler = partial(
        JavaScriptHTTPRequestHandler,
        directory=str(ROOT),
    )

    server = ThreadingHTTPServer(
        ("127.0.0.1", 0),
        handler,
    )

    thread = Thread(
        target=server.serve_forever,
        daemon=True,
    )

    thread.start()

    try:
        yield f"http://127.0.0.1:{server.server_port}"
    finally:
        server.shutdown()
        server.server_close()
        thread.join()


def by_id(driver, identifier):
    return driver.find_element(By.ID, identifier)


def find(driver, selector):
    return driver.find_element(By.CSS_SELECTOR, selector)


def wait(driver, predicate, timeout=WAIT):
    return WebDriverWait(driver, timeout, poll_frequency=0.05).until(predicate)


def visible(driver, identifier):
    return wait(driver, EC.visibility_of_element_located((By.ID, identifier)))


def hidden(driver, identifier):
    wait(driver, EC.invisibility_of_element_located((By.ID, identifier)))


def open_chat(driver):
    by_id(driver, "chatBtn").click()
    visible(driver, "chatPopup")


def messages(driver, role=None):
    selector = ".message" + (f".{role}" if role else "")
    return driver.find_elements(By.CSS_SELECTOR, selector)


def wait_messages(driver, role, count):
    wait(driver, lambda d: len(messages(d, role)) == count)


def send(driver, question, enter=False):
    field = visible(driver, "chatInput")
    field.clear()
    field.send_keys(question)
    if enter:
        field.send_keys(Keys.ENTER)
    else:
        visible(driver, "sendBtn").click()


def open_history(driver):
    visible(driver, "historyBtn").click()
    visible(driver, "chatHistory")


def history_titles(driver):
    return [e.text for e in driver.find_elements(By.CSS_SELECTOR, ".history-title")]


def history_item(driver, title):
    return next(e for e in driver.find_elements(By.CSS_SELECTOR, ".history-item")
                if e.find_element(By.CSS_SELECTOR, ".history-title").text == title)


def test_launcher_close_escape_and_accessibility(browser):
    assert not by_id(browser, "chatPopup").is_displayed()
    assert by_id(browser, "chatBtn").get_attribute("aria-expanded") == "false"
    open_chat(browser)
    assert by_id(browser, "chatBtn").get_attribute("aria-expanded") == "true"
    assert visible(browser, "chatWelcome").is_displayed()
    by_id(browser, "closeChat").click()
    hidden(browser, "chatPopup")
    assert browser.switch_to.active_element.get_attribute("id") == "chatBtn"
    open_chat(browser)
    browser.switch_to.active_element.send_keys(Keys.ESCAPE)
    hidden(browser, "chatPopup")
    assert by_id(browser, "chatBtn").get_attribute("aria-expanded") == "false"


@pytest.mark.parametrize("intent, expected_text", [
    ("invoice", "صدور فاکتور"),
    ("financial_report", "گزارش مالی ماهانه"),
    ("password", "فراموشی رمز عبور"),
    ("backup", "پشتیبان‌گیری"),
    ("user_management", "مدیر مجاز"),
    ("installation", "پیش‌نیازهای"),
])
def test_tc004_suggested_question_hides_welcome_and_answers(browser, intent, expected_text):
    open_chat(browser)
    assert visible(browser, "chatWelcome").is_displayed()
    assert len(browser.find_elements(By.CSS_SELECTOR, "#quickQuestions button")) == 6
    button = find(browser, f'[data-intent="{intent}"]')
    question = button.text
    button.click()
    hidden(browser, "chatWelcome")
    hidden(browser, "quickQuestions")
    wait_messages(browser, "bot", 1)
    assert find(browser, ".message.user .message-content").text == question
    assert expected_text in find(browser, ".message.bot .message-content").text
    assert find(browser, ".message.bot time").get_attribute("datetime")


def test_tc006_enter_submits_once_and_unknown_has_fallback(browser):
    open_chat(browser)
    send(browser, "هوا چطور است؟", enter=True)
    wait_messages(browser, "bot", 1)
    assert len(messages(browser, "user")) == 1
    assert by_id(browser, "chatInput").get_attribute("value") == ""
    assert "متوجه منظورت نشدم" in find(browser, ".message.bot .message-content").text
    hidden(browser, "chatWelcome")


def test_empty_input_is_ignored(browser):
    open_chat(browser)
    send(browser, "   ", enter=True)
    assert not messages(browser)
    assert visible(browser, "chatWelcome").is_displayed()
    assert browser.execute_script("return localStorage.getItem(arguments[0])", STORAGE_KEY) is None


def test_empty_history_view_and_back(browser):
    open_chat(browser)
    open_history(browser)
    assert visible(browser, "historyEmpty").is_displayed()
    assert not history_titles(browser)
    hidden(browser, "chatInputBox")
    by_id(browser, "backToChat").click()
    visible(browser, "chatWelcome")


def test_history_back_and_page_reload_restore_real_messages(browser):
    open_chat(browser)
    send(browser, "فاکتور")
    wait_messages(browser, "bot", 1)
    expected = [m.find_element(By.CSS_SELECTOR, ".message-content").text for m in messages(browser)]
    open_history(browser)
    assert history_titles(browser) == ["فاکتور"]
    hidden(browser, "chatInputBox")
    by_id(browser, "backToChat").click()
    hidden(browser, "chatWelcome")
    assert [m.find_element(By.CSS_SELECTOR, ".message-content").text for m in messages(browser)] == expected
    browser.refresh()
    open_chat(browser)
    hidden(browser, "chatWelcome")
    assert [m.find_element(By.CSS_SELECTOR, ".message-content").text for m in messages(browser)] == expected


def test_new_reopen_delete_and_persist_conversations(browser):
    open_chat(browser)
    send(browser, "فاکتور")
    wait_messages(browser, "bot", 1)
    open_history(browser)
    by_id(browser, "newChatBtn").click()
    visible(browser, "chatWelcome")
    assert not messages(browser)
    send(browser, "نصب روی سیستم جدید")
    wait_messages(browser, "bot", 1)
    open_history(browser)
    assert history_titles(browser) == ["نصب روی سیستم جدید", "فاکتور"]
    history_item(browser, "فاکتور").find_element(By.CSS_SELECTOR, ".history-open").click()
    assert find(browser, ".message.user .message-content").text == "فاکتور"
    assert len(messages(browser)) == 2
    open_history(browser)
    history_item(browser, "فاکتور").find_element(By.CSS_SELECTOR, ".history-delete").click()
    wait(browser, EC.alert_is_present()).accept()
    wait(browser, lambda d: history_titles(d) == ["نصب روی سیستم جدید"])
    browser.refresh()
    open_chat(browser)
    open_history(browser)
    assert history_titles(browser) == ["نصب روی سیستم جدید"]


def test_typing_indicator_and_stop_prevent_late_reply(browser):
    open_chat(browser)
    send(browser, "فاکتور")
    visible(browser, "typingIndicator")
    visible(browser, "stopBtn").click()
    hidden(browser, "typingIndicator")
    time.sleep(RESPONSE_WINDOW)
    assert not messages(browser, "bot")
    assert len(messages(browser, "user")) == 1
    send(browser, "بازیابی رمز عبور", enter=True)
    wait_messages(browser, "bot", 1)
    assert "فراموشی رمز عبور" in find(browser, ".message.bot .message-content").text


def test_pending_answer_does_not_leak_into_new_conversation(browser):
    open_chat(browser)
    browser.execute_script("""
      document.getElementById('chatInput').value = 'فاکتور';
      document.getElementById('chatInputBox').requestSubmit();
      document.getElementById('historyBtn').click();
      document.getElementById('newChatBtn').click();
    """)
    visible(browser, "chatWelcome")
    send(browser, "رمز")
    wait_messages(browser, "bot", 1)
    time.sleep(RESPONSE_WINDOW)
    assert len(messages(browser, "bot")) == 1
    assert "فراموشی رمز عبور" in find(browser, ".message.bot .message-content").text
    open_history(browser)
    history_item(browser, "فاکتور").find_element(By.CSS_SELECTOR, ".history-open").click()
    assert len(messages(browser, "user")) == 1
    assert not messages(browser, "bot")


def test_clipboard_contains_the_actual_response(browser, base_url):
    browser.execute_cdp_cmd("Browser.grantPermissions", {
        "origin": base_url,
        "permissions": ["clipboardReadWrite", "clipboardSanitizedWrite"],
    })
    open_chat(browser)
    send(browser, "فاکتور")
    wait_messages(browser, "bot", 1)
    expected = find(browser, ".message.bot .message-content").text
    find(browser, ".message.bot .copy-button").click()
    wait(browser, lambda d: by_id(d, "chatStatus").text == "پاسخ کپی شد.")
    actual = browser.execute_async_script("""
      const done = arguments[arguments.length - 1];
      navigator.clipboard.readText().then(
        text => done({ok: true, text}),
        error => done({ok: false, error: String(error)})
      );
    """)
    assert actual["ok"], actual
    assert actual["text"] == expected


@pytest.mark.parametrize("width,height", [(390, 740), (700, 350)])
def test_responsive_panel_and_composer_remain_in_viewport(browser, width, height):
    browser.execute_cdp_cmd("Emulation.setDeviceMetricsOverride", {
        "width": width, "height": height, "deviceScaleFactor": 1, "mobile": False,
    })
    open_chat(browser)
    dimensions = browser.execute_script("""
      const panel = document.getElementById('chatPopup').getBoundingClientRect();
      const field = document.getElementById('chatInput').getBoundingClientRect();
      return { x:panel.x, y:panel.y, right:panel.right, bottom:panel.bottom,
               fieldTop:field.top, fieldBottom:field.bottom, w:innerWidth, h:innerHeight };
    """)
    assert dimensions["x"] >= 0 and dimensions["y"] >= 0
    assert dimensions["right"] <= dimensions["w"] + 1
    assert dimensions["bottom"] <= dimensions["h"] + 1
    assert dimensions["fieldTop"] >= 0 and dimensions["fieldBottom"] <= dimensions["h"] + 1
    assert browser.execute_script("return document.getElementById('chatBody').scrollTop") == 0
    send(browser, "فاکتور", enter=True)
    wait_messages(browser, "bot", 1)


def test_markup_is_displayed_as_literal_text(browser):
    open_chat(browser)
    text = "<img src=x onerror=alert(1)>"
    send(browser, text)
    wait_messages(browser, "bot", 1)
    assert find(browser, ".message.user .message-content").text == text
    assert not browser.find_elements(By.CSS_SELECTOR, ".message.user img")


def test_invalid_saved_state_does_not_crash(browser):
    browser.execute_script("localStorage.setItem(arguments[0], '{invalid')", STORAGE_KEY)
    browser.refresh()
    open_chat(browser)
    visible(browser, "chatWelcome")
    assert "معتبر نبود" in by_id(browser, "chatStatus").text
    send(browser, "فاکتور")
    wait_messages(browser, "bot", 1)
    assert by_id(browser, "chatStatus").text == ""


def assert_compact_welcome(browser, width, height):
    browser.set_window_size(width, height)
    browser.find_element(By.ID, "chatBtn").click()

    WebDriverWait(browser, 10).until(
        lambda driver: driver.find_element(
            By.ID, "chatWelcome"
        ).is_displayed()
    )

    browser.execute_async_script("""
        const done = arguments[arguments.length - 1];
        document.fonts.ready.then(() => done());
    """)

    body = browser.find_element(By.ID, "chatBody")

    questions = browser.find_elements(
        By.CSS_SELECTOR,
        "#quickQuestions button"
    )

    assert len(questions) == 6

    dimensions = browser.execute_script("""
        const body = arguments[0];

        return {
            clientHeight: body.clientHeight,
            scrollHeight: body.scrollHeight
        };
    """, body)

    assert (
        dimensions["scrollHeight"]
        <= dimensions["clientHeight"] + 2
    ), f"Unnecessary welcome scrolling: {dimensions}"

    for question in questions:
        assert question.is_displayed()

        visible = browser.execute_script("""
            const element = arguments[0];
            const container = arguments[1];

            const item = element.getBoundingClientRect();
            const parent = container.getBoundingClientRect();

            return (
                item.top >= parent.top - 2 &&
                item.bottom <= parent.bottom + 2 &&
                item.left >= parent.left - 2 &&
                item.right <= parent.right + 2
            );
        """, question, body)

        assert visible, (
            f"Question is clipped: {question.text}"
        )


def test_tc020_desktop_welcome_without_scroll(browser):
    assert_compact_welcome(browser, 1280, 950)


def test_tc021_mobile_welcome_without_scroll(browser):
    assert_compact_welcome(browser, 390, 740)


def test_tc022_long_conversation_remains_scrollable(browser):
    browser.set_window_size(1280, 950)
    browser.find_element(By.ID, "chatBtn").click()

    wait = WebDriverWait(browser, 10)

    message_input = browser.find_element(By.ID, "chatInput")

    for index in range(6):
        message_input.send_keys(f"Invoice question {index + 1}")

        browser.find_element(By.ID, "sendBtn").click()

        wait.until(
            lambda driver: len(
                driver.find_elements(
                    By.CSS_SELECTOR,
                    "#chatMessages .bot"
                )
            ) == index + 1
        )

    body = browser.find_element(By.ID, "chatBody")

    dimensions = browser.execute_script("""
        const body = arguments[0];

        return {
            clientHeight: body.clientHeight,
            scrollHeight: body.scrollHeight
        };
    """, body)

    assert (
        dimensions["scrollHeight"]
        > dimensions["clientHeight"]
    ), "Long conversation should be scrollable"

    browser.execute_script(
        "arguments[0].scrollTop = 0;", body
    )

    wait.until(
        lambda driver: driver.execute_script(
            "return arguments[0].scrollTop;", body
        ) <= 2
    )

    browser.execute_script("""
        arguments[0].scrollTop =
            arguments[0].scrollHeight;
    """, body)

    wait.until(
        lambda driver: driver.execute_script("""
            const body = arguments[0];

            return Math.abs(
                body.scrollHeight -
                body.clientHeight -
                body.scrollTop
            ) <= 2;
        """, body)
    )
