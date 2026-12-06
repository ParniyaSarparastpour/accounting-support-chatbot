export const STORAGE_KEY = "hesab-assist.conversations.v1";
export function emptyState() { return { version: 1, activeId: null, conversations: [] }; }
const validDate = value => typeof value === "string" && Number.isFinite(Date.parse(value));
const validMessage = message => message && ["user", "bot"].includes(message.role) && typeof message.text === "string" && message.text.length > 0 && validDate(message.createdAt);

export function isValidState(state) {
  if (!state || state.version !== 1 || !Array.isArray(state.conversations)) return false;
  const ids = new Set();
  for (const conversation of state.conversations) {
    if (!conversation || typeof conversation.id !== "string" || !conversation.id || ids.has(conversation.id) || !validDate(conversation.createdAt) || !validDate(conversation.updatedAt) || !Array.isArray(conversation.messages) || !conversation.messages.length || conversation.messages[0]?.role !== "user" || !conversation.messages.every(validMessage)) return false;
    ids.add(conversation.id);
  }
  return state.activeId === null || ids.has(state.activeId);
}

export function loadState(storage) {
  try {
    const raw = storage.getItem(STORAGE_KEY);
    if (raw === null) return { state: emptyState(), issue: null };
    const state = JSON.parse(raw);
    if (!isValidState(state)) throw new Error("Invalid saved state");
    return { state, issue: null };
  } catch {
    return { state: emptyState(), issue: "read" };
  }
}

export function saveState(storage, state) {
  if (!isValidState(state)) return false;
  try {
    storage.setItem(STORAGE_KEY, JSON.stringify(state));
    return true;
  } catch { return false; }
}

export function activeConversation(state) {
  return state.conversations.find(item => item.id === state.activeId) ?? null;
}

export function appendMessage(state, id, role, text, createdAt = new Date().toISOString()) {
  if (!["user", "bot"].includes(role) || typeof text !== "string" || !text || !validDate(createdAt)) throw new Error("Invalid message");
  let conversation = state.conversations.find(item => item.id === id);
  if (!conversation) {
    if (role !== "user") throw new Error("A conversation must start with a user message");
    conversation = { id, createdAt, updatedAt: createdAt, messages: [] };
    state.conversations.push(conversation);
  }
  conversation.messages.push({ role, text, createdAt });
  conversation.updatedAt = createdAt;
  return conversation;
}

export function deleteConversation(state, id) {
  state.conversations = state.conversations.filter(item => item.id !== id);
  if (state.activeId === id) state.activeId = null;
}

export function sortedConversations(state) {
  return [...state.conversations].sort((a, b) => Date.parse(b.updatedAt) - Date.parse(a.updatedAt));
}
