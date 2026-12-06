from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class ChatbotPage:

    LAUNCHER = (By.ID, "chatBtn")
    PANEL = (By.ID, "chatPopup")
    CLOSE_BUTTON = (By.ID, "closeChat")


    WELCOME = (By.ID, "chatWelcome")
    QUICK_QUESTIONS = (By.ID, "quickQuestions")


    MESSAGE_INPUT = (By.ID, "chatInput")
    SEND_BUTTON = (By.ID, "sendBtn")
    STOP_BUTTON = (By.ID, "stopBtn")


    CHAT_BODY = (By.ID, "chatBody")
    MESSAGES = (By.ID, "chatMessages")

    USER_MESSAGES = (
        By.CSS_SELECTOR,
        "#chatMessages .user",
    )

    BOT_MESSAGES = (
        By.CSS_SELECTOR,
        "#chatMessages .bot",
    )

    MESSAGE_CONTENT = (
        By.CSS_SELECTOR,
        ".message-content",
    )

    COPY_BUTTONS = (
        By.CSS_SELECTOR,
        "#chatMessages .copy-button",
    )

    TYPING_INDICATOR = (
        By.ID,
        "typingIndicator",
    )


    HISTORY_BUTTON = (By.ID, "historyBtn")
    HISTORY_VIEW = (By.ID, "chatHistory")
    HISTORY_LIST = (By.ID, "historyList")
    HISTORY_EMPTY = (By.ID, "historyEmpty")

    BACK_BUTTON = (By.ID, "backToChat")
    NEW_CHAT_BUTTON = (By.ID, "newChatBtn")

    HISTORY_ITEMS = (
        By.CSS_SELECTOR,
        "#historyList li",
    )

    HISTORY_OPEN = (
        By.CSS_SELECTOR,
        ".history-open",
    )

    HISTORY_DELETE = (
        By.CSS_SELECTOR,
        ".history-delete",
    )

    VALID_INTENTS = {
        "invoice",
        "financial_report",
        "password",
        "backup",
        "user_management",
        "installation",
    }

    def __init__(self, driver, base_url, timeout=10):
        self.driver = driver
        self.base_url = base_url

        self.wait = WebDriverWait(
            driver,
            timeout,
            poll_frequency=0.1,
        )


    def find(self, locator):

        return self.wait.until(
            EC.presence_of_element_located(locator)
        )

    def find_all(self, locator):

        return self.driver.find_elements(*locator)

    def click(self, locator):

        element = self.wait.until(
            EC.element_to_be_clickable(locator)
        )

        element.click()

    def is_visible(self, locator):

        elements = self.find_all(locator)

        return any(
            element.is_displayed()
            for element in elements
        )

    def wait_visible(self, locator):

        return self.wait.until(
            EC.visibility_of_element_located(locator)
        )

    def wait_hidden(self, locator):

        return self.wait.until(
            EC.invisibility_of_element_located(locator)
        )


    def open(self):

        self.driver.get(self.base_url)
        self.wait_visible(self.LAUNCHER)

    def reload(self):

        self.driver.refresh()
        self.wait_visible(self.LAUNCHER)


    def open_chatbot(self):

        if not self.is_visible(self.PANEL):
            self.click(self.LAUNCHER)

        self.wait_visible(self.PANEL)

    def close_chatbot(self):

        if self.is_visible(self.PANEL):
            self.click(self.CLOSE_BUTTON)

        self.wait_hidden(self.PANEL)

    def close_with_escape(self):

        self.driver.switch_to.active_element.send_keys(
            Keys.ESCAPE
        )

        self.wait_hidden(self.PANEL)


    def select_suggested_question(self, intent):

        if intent not in self.VALID_INTENTS:
            raise ValueError(
                f"Unknown suggested intent: {intent}"
            )

        locator = (
            By.CSS_SELECTOR,
            f'#quickQuestions button[data-intent="{intent}"]',
        )

        self.click(locator)


    def type_message(self, text):

        field = self.wait_visible(self.MESSAGE_INPUT)

        field.clear()

        if text:
            field.send_keys(text)

    def submit_with_button(self):

        self.click(self.SEND_BUTTON)

    def submit_with_enter(self):

        field = self.wait_visible(self.MESSAGE_INPUT)
        field.send_keys(Keys.ENTER)

    def send_message(self, text):

        self.type_message(text)
        self.submit_with_button()

    def submit_empty_message(self):

        self.type_message("")
        self.submit_with_enter()

    def input_value(self):

        return self.find(
            self.MESSAGE_INPUT
        ).get_attribute("value")


    def user_message_count(self):

        return len(
            self.find_all(self.USER_MESSAGES)
        )

    def bot_message_count(self):

        return len(
            self.find_all(self.BOT_MESSAGES)
        )

    @staticmethod
    def message_text(element):

        content = element.find_elements(
            By.CSS_SELECTOR,
            ".message-content",
        )

        if not content:
            content = element.find_elements(
                By.CSS_SELECTOR,
                ".message-bubble",
            )

        if content:
            return content[0].text.strip()

        raise AssertionError(
            "Message content element was not found."
        )

    def latest_user_message(self):

        messages = self.find_all(
            self.USER_MESSAGES
        )

        assert messages, "No user messages found."

        return self.message_text(messages[-1])

    def latest_bot_response(self):

        messages = self.find_all(
            self.BOT_MESSAGES
        )

        assert messages, "No bot responses found."

        return self.message_text(messages[-1])

    def wait_for_new_response(self, previous_count):

        self.wait.until(
            lambda driver:
            self.bot_message_count() > previous_count
        )

        return self.latest_bot_response()

    def conversation_messages(self):

        elements = self.find_all(
            (
                By.CSS_SELECTOR,
                "#chatMessages .message",
            )
        )

        messages = []

        for element in elements:
            classes = (
                element.get_attribute("class") or ""
            ).split()

            if "user" in classes:
                role = "user"

            elif "bot" in classes:
                role = "bot"

            else:
                continue

            messages.append(
                {
                    "role": role,
                    "text": self.message_text(element),
                }
            )

        return messages


    def wait_for_typing(self):

        self.wait_visible(
            self.TYPING_INDICATOR
        )

    def wait_for_typing_to_finish(self):

        self.wait_hidden(
            self.TYPING_INDICATOR
        )

    def stop_response(self):

        self.click(self.STOP_BUTTON)

        self.wait_for_typing_to_finish()


    def copy_latest_response(self):

        buttons = [
            button
            for button in self.find_all(self.COPY_BUTTONS)
            if button.is_displayed()
            and button.is_enabled()
        ]

        assert buttons, "No usable copy button found."

        buttons[-1].click()

    def read_clipboard(self):

        result = self.driver.execute_async_script(
            """
            const done = arguments[arguments.length - 1];

            if (!navigator.clipboard) {
                done({
                    ok: false,
                    error: "Clipboard API unavailable"
                });
                return;
            }

            navigator.clipboard.readText()
                .then(text => done({
                    ok: true,
                    text: text
                }))
                .catch(error => done({
                    ok: false,
                    error: String(error)
                }));
            """
        )

        if not result.get("ok"):
            raise AssertionError(
                "Clipboard read failed: "
                + result.get("error", "Unknown error")
            )

        return result["text"]


    def open_history(self):

        self.click(self.HISTORY_BUTTON)
        self.wait_visible(self.HISTORY_VIEW)

    def back_to_conversation(self):

        self.click(self.BACK_BUTTON)
        self.wait_hidden(self.HISTORY_VIEW)

    def start_new_conversation(self):

        self.click(self.NEW_CHAT_BUTTON)

        self.wait_hidden(self.HISTORY_VIEW)
        self.wait_visible(self.WELCOME)

    def history_count(self):

        return len(
            self.find_all(self.HISTORY_ITEMS)
        )

    def reopen_conversation(self, index=0):

        items = self.find_all(
            self.HISTORY_ITEMS
        )

        assert items, "No saved conversations found."

        items[index].find_element(
            *self.HISTORY_OPEN
        ).click()

        self.wait_hidden(self.HISTORY_VIEW)
        self.wait_visible(self.MESSAGES)


    def delete_conversation(self, index=0):
        """Confirm deletion and verify history item removal."""

        items = self.find_all(
            self.HISTORY_ITEMS
        )

        assert items, "No saved conversations found."

        previous_count = len(items)

        items[index].find_element(
            *self.HISTORY_DELETE
        ).click()

        # Wait for the native confirmation dialog.
        alert = self.wait.until(
            EC.alert_is_present()
        )

        # Verify that the expected confirmation is shown.
        actual_prompt = alert.text.strip()
        expected_prompt = "این گفتگو حذف شود؟"

        assert actual_prompt == expected_prompt, (
            f"Unexpected confirmation text: "
            f"{actual_prompt!r}"
        )

        # Confirm deletion as a real user would.
        alert.accept()

        # Verify that the conversation was removed.
        self.wait.until(
            lambda driver:
            self.history_count() == previous_count - 1
        )

        assert self.history_count() == previous_count - 1, (
            "Conversation was not removed from history."
        )


    def history_titles(self):

        titles = self.find_all(
            (
                By.CSS_SELECTOR,
                "#historyList .history-title",
            )
        )

        return [
            title.text.strip()
            for title in titles
        ]
