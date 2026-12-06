import time

from behave import given, when, then
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException



FAQ_TEST_CASES = {
    "invoice": (
        "چطور فاکتور صادر کنم؟",
        "صدور فاکتور",
    ),
    "financial_report": (
        "گزارش مالی ماهانه",
        "گزارش مالی",
    ),
    "password": (
        "بازیابی رمز عبور",
        "رمز عبور",
    ),
    "backup": (
        "پشتیبان‌گیری از داده‌ها",
        "پشتیبان‌گیری",
    ),
    "user_management": (
        "تعریف کاربر جدید",
        "مدیر مجاز",
    ),
    "installation": (
        "نصب روی سیستم جدید",
        "پیش‌نیاز",
    ),
}

CANCELLATION_OBSERVATION_SECONDS = 1.2


def normalize_text(text):

    return " ".join(
        text.replace("\u200c", " ")
        .replace("ي", "ی")
        .replace("ك", "ک")
        .split()
    )


def remember_response_count(context):

    context.previous_bot_count = (
        context.page.bot_message_count()
    )


def assert_response_contains(actual, expected):


    assert normalize_text(expected) in normalize_text(actual), (
        f"Expected response fragment: {expected!r}\n"
        f"Actual response: {actual!r}"
    )



@given("the Hesab Assist application is loaded")
def given_application_loaded(context):
    context.page.open()


@given("the chatbot is closed")
def given_chatbot_closed(context):
    context.page.close_chatbot()

    assert not context.page.is_visible(
        context.page.PANEL
    )


@given("the chatbot is open")
def given_chatbot_open(context):
    context.page.open_chatbot()


@given('the user has completed a conversation about "{intent}"')
def given_completed_conversation(context, intent):
    assert intent in FAQ_TEST_CASES, (
        f"Unsupported test intent: {intent}"
    )

    question, expected = FAQ_TEST_CASES[intent]

    remember_response_count(context)

    context.page.send_message(question)

    actual = context.page.wait_for_new_response(
        context.previous_bot_count
    )

    assert_response_contains(actual, expected)

    assert context.page.latest_user_message() == question

    context.page.wait_for_typing_to_finish()


@given("the current conversation messages are recorded")
def given_recorded_messages(context):
    context.recorded_messages = (
        context.page.conversation_messages()
    )

    roles = {
        message["role"]
        for message in context.recorded_messages
    }

    assert {"user", "bot"}.issubset(roles), (
        "Expected a completed conversation containing "
        "both user and chatbot messages."
    )



@when("the user opens the chatbot")
def when_open_chatbot(context):
    context.page.open_chatbot()


@when("the user closes the chatbot")
def when_close_chatbot(context):
    context.page.close_chatbot()



@when('the user selects the suggested question "{intent}"')
def when_select_suggested_question(context, intent):
    remember_response_count(context)

    context.page.select_suggested_question(intent)


@when('the user types "{question}"')
def when_type_message(context, question):
    context.page.type_message(question)


@when("submits the message using the send button")
def when_submit_with_button(context):
    remember_response_count(context)

    context.page.submit_with_button()


@when("submits the message using Enter")
def when_submit_with_enter(context):
    remember_response_count(context)

    context.page.submit_with_enter()


@when('the user sends "{question}"')
def when_send_message(context, question):
    remember_response_count(context)

    context.page.send_message(question)


@when("the user attempts to submit an empty message")
def when_submit_empty_message(context):
    remember_response_count(context)

    context.page.submit_empty_message()




@when("the user copies the latest chatbot response")
def when_copy_response(context):
    context.expected_clipboard = (
        context.page.latest_bot_response()
    )

    assert context.expected_clipboard, (
        "Cannot copy an empty response."
    )

    sentinel = "__HESAB_ASSIST_BDD_COPY_TEST__"

    result = context.driver.execute_async_script(
        """
        const value = arguments[0];
        const done = arguments[arguments.length - 1];

        if (!navigator.clipboard) {
            done({ok: false, error: "Clipboard unavailable"});
            return;
        }

        navigator.clipboard.writeText(value)
            .then(() => done({ok: true}))
            .catch(error => done({
                ok: false,
                error: String(error)
            }));
        """,
        sentinel,
    )

    assert result.get("ok"), (
        f"Could not initialize clipboard: {result}"
    )

    assert context.page.read_clipboard() == sentinel

    context.page.copy_latest_response()


@when("stops the pending response")
def when_stop_response(context):
    context.page.wait_for_typing()

    context.page.stop_response()

    context.cancelled_at = time.monotonic()




@when("the user opens conversation history")
def when_open_history(context):
    context.page.open_history()


@when("starts a new conversation")
def when_start_new_conversation(context):
    context.page.start_new_conversation()


@when("reopens the most recent conversation")
def when_reopen_recent_conversation(context):
    context.page.reopen_conversation(index=0)


@when("the user reopens the oldest conversation")
def when_reopen_oldest_conversation(context):
    context.page.reopen_conversation(index=-1)


@when("deletes the most recent conversation")
def when_delete_recent_conversation(context):
    context.page.delete_conversation(index=0)


@when("the user reloads the application")
def when_reload_application(context):
    context.page.reload()


@then("the chatbot panel should be visible")
def then_panel_visible(context):
    context.page.wait_visible(
        context.page.PANEL
    )


@then("the chatbot panel should be hidden")
def then_panel_hidden(context):
    context.page.wait_hidden(
        context.page.PANEL
    )


@then("the welcome screen should be visible")
@then("the welcome screen should remain visible")
def then_welcome_visible(context):
    context.page.wait_visible(
        context.page.WELCOME
    )


@then("the welcome screen should be hidden")
def then_welcome_hidden(context):
    context.page.wait_hidden(
        context.page.WELCOME
    )



@then("a new chatbot response should appear")
def then_new_response(context):
    context.page.wait_for_new_response(
        context.previous_bot_count
    )

    context.page.wait_for_typing_to_finish()


@then('the latest response should contain "{expected}"')
def then_response_contains(context, expected):
    actual = context.page.latest_bot_response()

    assert_response_contains(actual, expected)


@then('the latest user message should be "{expected}"')
def then_latest_user_message(context, expected):
    actual = context.page.latest_user_message()

    assert actual == expected, (
        f"Expected user message: {expected!r}\n"
        f"Actual user message: {actual!r}"
    )


@then("the message input should be empty")
def then_input_empty(context):
    actual = context.page.input_value()

    assert actual == "", (
        f"Expected an empty input, got: {actual!r}"
    )


@then("the conversation should contain {count:d} user message")
@then("the conversation should contain {count:d} user messages")
def then_user_message_count(context, count):
    actual = context.page.user_message_count()

    assert actual == count, (
        f"Expected {count} user messages, got {actual}."
    )


@then("the conversation should contain {count:d} bot message")
@then("the conversation should contain {count:d} bot messages")
def then_bot_message_count(context, count):
    actual = context.page.bot_message_count()

    assert actual == count, (
        f"Expected {count} bot messages, got {actual}."
    )



@then("the clipboard should contain the actual chatbot response")
def then_clipboard_contains_response(context):
    expected = context.expected_clipboard

    actual = WebDriverWait(
        context.driver,
        5,
        poll_frequency=0.1,
    ).until(
        lambda driver: (
            value
            if (value := context.page.read_clipboard()) == expected
            else False
        ),
        message="Clipboard did not receive the chatbot response.",
    )

    assert actual == expected, (
        f"Expected clipboard: {expected!r}\n"
        f"Actual clipboard: {actual!r}"
    )



@then("the typing indicator should be visible")
def then_typing_visible(context):
    context.page.wait_for_typing()


@then("the stop response button should be visible")
def then_stop_button_visible(context):
    context.page.wait_visible(
        context.page.STOP_BUTTON
    )


@then("the typing indicator should disappear")
def then_typing_hidden(context):
    context.page.wait_for_typing_to_finish()


@then("the send button should become available")
def then_send_button_available(context):
    context.page.wait.until(
        EC.element_to_be_clickable(
            context.page.SEND_BUTTON
        )
    )


@then("no delayed bot response should appear")
def then_no_delayed_response(context):
    expected_count = context.previous_bot_count

    actual_count = context.page.bot_message_count()

    assert actual_count == expected_count, (
        "A chatbot response appeared before cancellation "
        "could be verified."
    )

    elapsed = time.monotonic() - context.cancelled_at

    remaining = max(
        0,
        CANCELLATION_OBSERVATION_SECONDS - elapsed,
    )

    if remaining > 0:
        try:
            WebDriverWait(
                context.driver,
                remaining,
                poll_frequency=0.05,
            ).until(
                lambda driver: (
                    context.page.bot_message_count()
                    != expected_count
                )
            )

        except TimeoutException:
            pass

        else:
            raise AssertionError(
                "A delayed chatbot response appeared "
                "after cancellation."
            )

    assert context.page.bot_message_count() == expected_count

    context.page.wait_for_typing_to_finish()



@then("the history view should be visible")
def then_history_visible(context):
    context.page.wait_visible(
        context.page.HISTORY_VIEW
    )


@then("the history should contain {count:d} conversation")
@then("the history should contain {count:d} conversations")
def then_history_count(context, count):
    context.page.wait.until(
        lambda driver: (
            context.page.history_count() == count
        ),
        message=f"Expected {count} saved conversations.",
    )

    actual = context.page.history_count()

    assert actual == count, (
        f"Expected {count} conversations, got {actual}."
    )


@then("the empty history state should be visible")
def then_empty_history_visible(context):
    context.page.wait_visible(
        context.page.HISTORY_EMPTY
    )

    assert context.page.history_count() == 0


@then("the restored messages should match the recorded conversation")
def then_restored_messages_match(context):
    expected = context.recorded_messages

    assert expected, (
        "No original conversation was recorded."
    )

    context.page.wait.until(
        lambda driver: (
            context.page.conversation_messages()
            == expected
        ),
        message="Restored conversation did not match original messages.",
    )

    actual = context.page.conversation_messages()

    assert actual == expected, (
        f"Expected conversation: {expected!r}\n"
        f"Restored conversation: {actual!r}"
    )
