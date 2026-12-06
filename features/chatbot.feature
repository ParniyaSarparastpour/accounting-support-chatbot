
@acceptance
Feature: Hesab Assist accounting support chatbot

  As a Persian-speaking accounting software user
  I want to interact with a customer support chatbot
  So that I can obtain basic guidance and manage my conversations

  Background:
    Given the Hesab Assist application is loaded


  @BDD001 @smoke
  Scenario: Open and close the chatbot
    Given the chatbot is closed
    When the user opens the chatbot
    Then the chatbot panel should be visible
    And the welcome screen should be visible
    When the user closes the chatbot
    Then the chatbot panel should be hidden


  @BDD002 @faq @regression
  Scenario Outline: Ask a suggested accounting question
    Given the chatbot is open
    When the user selects the suggested question "<intent>"
    Then the welcome screen should be hidden
    And a new chatbot response should appear
    And the latest response should contain "<expected>"

    Examples:
      | intent           | expected       |
      | invoice          | صدور فاکتور     |
      | financial_report | گزارش مالی      |
      | password         | رمز عبور        |
      | backup           | پشتیبان‌گیری    |
      | user_management  | کاربران         |
      | installation     | پیش‌نیاز        |


  @BDD003 @messaging
  Scenario: Send a message using the send button
    Given the chatbot is open
    When the user types "چطور فاکتور صادر کنم؟"
    And submits the message using the send button
    Then the latest user message should be "چطور فاکتور صادر کنم؟"
    And the message input should be empty
    And a new chatbot response should appear
    And the latest response should contain "صدور فاکتور"


  @BDD004 @messaging @regression
  Scenario: Send a message using the Enter key
    Given the chatbot is open
    When the user types "چطور گزارش مالی بگیرم؟"
    And submits the message using Enter
    Then the latest user message should be "چطور گزارش مالی بگیرم؟"
    And the conversation should contain 1 user message
    And the message input should be empty
    And a new chatbot response should appear
    And the latest response should contain "گزارش"


  @BDD005 @validation
  Scenario: Reject an empty message
    Given the chatbot is open
    When the user attempts to submit an empty message
    Then the welcome screen should remain visible
    And the conversation should contain 0 user messages
    And the conversation should contain 0 bot messages


  @BDD006 @faq @validation
  Scenario: Respond safely to an unknown question
    Given the chatbot is open
    When the user sends "xyzq987"
    Then a new chatbot response should appear
    And the latest response should contain "متوجه منظورت نشدم"


  @BDD007 @clipboard
  Scenario: Copy the latest chatbot response
    Given the chatbot is open
    And the user has completed a conversation about "invoice"
    When the user copies the latest chatbot response
    Then the clipboard should contain the actual chatbot response


  @BDD008 @interaction
  Scenario: Display the typing indicator
    Given the chatbot is open
    When the user sends "گزارش مالی"
    Then the typing indicator should be visible
    And the stop response button should be visible
    And a new chatbot response should appear
    And the typing indicator should disappear


  @BDD009 @interaction @regression
  Scenario: Cancel a pending chatbot response
    Given the chatbot is open
    When the user sends "بازیابی رمز عبور"
    And stops the pending response
    Then the typing indicator should disappear
    And the send button should become available
    And no delayed bot response should appear


  @BDD010 @history
  Scenario: View saved conversation history
    Given the chatbot is open
    And the user has completed a conversation about "invoice"
    When the user opens conversation history
    Then the history view should be visible
    And the history should contain 1 conversation


  @BDD011 @history
  Scenario: Start a new conversation
    Given the chatbot is open
    And the user has completed a conversation about "invoice"
    When the user opens conversation history
    And starts a new conversation
    Then the welcome screen should be visible
    And the conversation should contain 0 user messages
    And the conversation should contain 0 bot messages


  @BDD012 @history
  Scenario: Reopen a previous conversation
    Given the chatbot is open
    And the user has completed a conversation about "invoice"
    And the current conversation messages are recorded
    When the user opens conversation history
    And reopens the most recent conversation
    Then the restored messages should match the recorded conversation


  @BDD013 @history
  Scenario: Delete a saved conversation
    Given the chatbot is open
    And the user has completed a conversation about "invoice"
    When the user opens conversation history
    And deletes the most recent conversation
    Then the history should contain 0 conversations
    And the empty history state should be visible


  @BDD014 @persistence @regression
  Scenario: Restore conversation messages after page reload
    Given the chatbot is open
    And the user has completed a conversation about "backup"
    And the current conversation messages are recorded
    When the user reloads the application
    And the user opens the chatbot
    Then the restored messages should match the recorded conversation


  @BDD015 @history @persistence
  Scenario: Keep separate conversations independent
    Given the chatbot is open
    And the user has completed a conversation about "invoice"
    And the current conversation messages are recorded
    When the user opens conversation history
    And starts a new conversation
    And the user sends "بازیابی رمز عبور"
    Then a new chatbot response should appear
    And the latest response should contain "رمز عبور"
    And the conversation should contain 1 user message
    When the user opens conversation history
    Then the history should contain 2 conversations
    When the user reopens the oldest conversation
    Then the restored messages should match the recorded conversation
