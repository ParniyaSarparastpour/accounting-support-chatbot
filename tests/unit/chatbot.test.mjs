import { test } from "node:test";
import assert from "node:assert/strict";
import { FAQ, normalizeText, cleanMessage, getReply, UNKNOWN_REPLY, MAX_MESSAGE_LENGTH } from "../../js/chatbot.mjs";

// Expected intents are independent of the lookup algorithm.
const cases = [
  ["چطور فاکتور صادر کنم؟", "invoice"],
  ["گزارش مالی ماهانه", "financial_report"],
  ["بازیابی رمز عبور", "password"],
  ["پشتیبان‌گیری از داده‌ها", "backup"],
  ["تعریف کاربر جدید", "user_management"],
  ["نصب روی سیستم جدید", "installation"],
  ["صدور صورت حساب", "invoice"],
  ["چطور گزارش سود و زیان بگیرم؟", "financial_report"],
  ["پسورد خودم را فراموش کردم", "password"],
  ["بكاپ بگيرم؟", "backup"],
  ["سطح دسترسی همکارم", "user_management"],
  ["نرم‌افزار روی رایانه جدید", "installation"],
  ["دسترسی غیرمجاز هنگام صدور فاکتور", "user_management"]
];
for (const [question, intent] of cases) {
  test(`routes ${question} -> ${intent}`, () => {
    const result = getReply(question);
    assert.equal(result.intent, intent);
    assert.ok(result.text.length > 10);
  });
}

test("all FAQ IDs unique and complete", () => {
  assert.equal(FAQ.length, 6);
  assert.equal(new Set(FAQ.map(item => item.intent)).size, 6);
  for (const item of FAQ) {
    assert.ok(item.question && item.answer && item.keywords.length);
  }
});
test("normalizes Arabic/Persian characters and zero-width spacing", () => {
  assert.equal(normalizeText("  پشتيبان‌گيري   از داده‌ها؟  "), "پشتیبان گیری از داده ها");
  assert.equal(normalizeText("كاربر"), "کاربر");
});
test("unknown question produces the fallback without guessing", () => {
  assert.deepEqual(getReply("هوا چطور است؟"), { intent: null, text: UNKNOWN_REPLY });
  assert.equal(getReply("سلام", "invalid-intent").intent, null);
});
test("a suggested question can explicitly select its valid FAQ", () => {
  assert.equal(getReply("گزارش مالی ماهانه", "financial_report").intent, "financial_report");
});
test("empty and invisible-only input rejected", () => {
  for (const value of ["", "   ", "\u200c\u200b", null, undefined, 7]) assert.equal(cleanMessage(value), null);
});
test("message length boundary and trim", () => {
  assert.equal(cleanMessage("  سلام  "), "سلام");
  assert.equal(cleanMessage("a".repeat(MAX_MESSAGE_LENGTH))?.length, MAX_MESSAGE_LENGTH);
  assert.equal(cleanMessage("a".repeat(MAX_MESSAGE_LENGTH + 1)), null);
});
