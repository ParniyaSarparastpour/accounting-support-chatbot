import { test } from "node:test";
import assert from "node:assert/strict";
import { STORAGE_KEY, emptyState, isValidState, loadState, saveState, activeConversation, appendMessage, deleteConversation, sortedConversations } from "../../js/storage.mjs";

const t1 = "2026-01-01T10:00:00.000Z";
const t2 = "2026-01-01T10:01:00.000Z";
const memoryStorage = () => {
  const values = new Map();
  return { getItem: key => values.get(key) ?? null, setItem: (key, value) => values.set(key, value) };
};

test("missing local storage entry returns empty state", () => {
  assert.deepEqual(loadState(memoryStorage()), { state: emptyState(), issue: null });
});
test("conversation starts on first user message and stores both roles", () => {
  const state = emptyState();
  state.activeId = "a";
  appendMessage(state, "a", "user", "فاکتور", t1);
  appendMessage(state, "a", "bot", "پاسخ", t2);
  assert.equal(activeConversation(state).messages.length, 2);
  assert.equal(activeConversation(state).createdAt, t1);
  assert.equal(activeConversation(state).updatedAt, t2);
  assert.ok(isValidState(state));
});
test("persisted data round trip preserves actual messages", () => {
  const state = emptyState();
  appendMessage(state, "a", "user", "پشتیبان گیری", t1);
  state.activeId = "a";
  const storage = memoryStorage();
  assert.equal(saveState(storage, state), true);
  assert.deepEqual(loadState(storage), { state, issue: null });
});
test("corrupt JSON fails safely", () => {
  const storage = memoryStorage();
  storage.setItem(STORAGE_KEY, "{ broken");
  assert.deepEqual(loadState(storage), { state: emptyState(), issue: "read" });
});
test("invalid schema or active ID rejected", () => {
  assert.equal(isValidState({ version: 2, activeId: null, conversations: [] }), false);
  assert.equal(isValidState({ version: 1, activeId: "missing", conversations: [] }), false);
  assert.equal(saveState(memoryStorage(), { version: 1, activeId: "missing", conversations: [] }), false);
});
test("storage denied or quota errors do not crash", () => {
  const blocked = { getItem() { throw new Error("denied"); }, setItem() { throw new Error("quota"); } };
  assert.deepEqual(loadState(blocked), { state: emptyState(), issue: "read" });
  assert.equal(saveState(blocked, emptyState()), false);
});
test("deleting active conversation resets active ID only", () => {
  const state = emptyState();
  appendMessage(state, "a", "user", "one", t1);
  appendMessage(state, "b", "user", "two", t2);
  state.activeId = "a";
  deleteConversation(state, "a");
  assert.equal(state.activeId, null);
  assert.deepEqual(state.conversations.map(c => c.id), ["b"]);
  assert.ok(isValidState(state));
});
test("new conversations remain independent and history sorts by update time", () => {
  const state = emptyState();
  appendMessage(state, "a", "user", "one", t1);
  appendMessage(state, "b", "user", "two", t2);
  assert.deepEqual(sortedConversations(state).map(c => c.id), ["b", "a"]);
  assert.deepEqual(state.conversations.map(c => c.id), ["a", "b"]);
  assert.equal(state.conversations[0].messages[0].text, "one");
});
test("invalid message and bot-only new conversation rejected", () => {
  assert.throws(() => appendMessage(emptyState(), "a", "bot", "response", t1));
  assert.throws(() => appendMessage(emptyState(), "a", "user", "", t1));
});
