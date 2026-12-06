import { cleanMessage, getReply } from "./chatbot.mjs";
import { loadState, saveState, activeConversation, appendMessage, deleteConversation, sortedConversations } from "./storage.mjs";

const el = id => document.getElementById(id);
const ui = Object.fromEntries([
  "chatBtn", "chatPopup", "closeChat", "chatTitle", "historyBtn", "backToChat", "chatHistory",
  "historyEmpty", "historyList", "newChatBtn", "chatBody", "chatWelcome", "quickQuestions", "chatMessages",
  "typingIndicator", "chatInputBox", "chatInput", "sendBtn", "stopBtn", "chatStatus", "messageTemplate", "historyItemTemplate"
].map(id => [id, el(id)]));

const RESPONSE_DELAY_MS = 850;
let storage;
try { storage = window.localStorage; } catch { storage = null; }
const loaded = loadState(storage);
const state = loaded.state;
let storageIssue = Boolean(loaded.issue);
let view = "chat";
let pending = null;
let composing = false;
let notice = "";
let noticeError = false;
let noticeTimer = null;

const timeFormatter = new Intl.DateTimeFormat("fa-IR", { hour: "2-digit", minute: "2-digit" });
const dateFormatter = new Intl.DateTimeFormat("fa-IR", { month: "short", day: "numeric", hour: "2-digit", minute: "2-digit" });
const show = (element, visible) => element.classList.toggle("hidden", !visible);
const isOpen = () => !ui.chatPopup.classList.contains("hidden");
function makeConversationId() {
  return globalThis.crypto.randomUUID?.() ?? Array.from(globalThis.crypto.getRandomValues(new Uint8Array(16)), byte => byte.toString(16).padStart(2, "0")).join("");
}

function renderStatus() {
  ui.chatStatus.textContent = notice || (storageIssue ? "ذخیره‌سازی محلی در دسترس نبود یا داده ذخیره‌شده معتبر نبود." : "");
  ui.chatStatus.classList.toggle("error", notice ? noticeError : storageIssue);
}
function notify(message, error = false) {
  clearTimeout(noticeTimer);
  notice = message;
  noticeError = error;
  renderStatus();
  noticeTimer = setTimeout(() => { notice = ""; renderStatus(); }, 3500);
}
function persist() {
  storageIssue = !saveState(storage, state);
  renderStatus();
}
function scrollMessages() { ui.chatBody.scrollTop = ui.chatBody.scrollHeight; }

function makeMessage(message) {
  const node = ui.messageTemplate.content.firstElementChild.cloneNode(true);
  node.classList.add(message.role);
  node.querySelector(".message-content").textContent = message.text;
  const time = node.querySelector(".message-time");
  time.dateTime = message.createdAt;
  time.textContent = timeFormatter.format(new Date(message.createdAt));
  const copy = node.querySelector(".copy-button");
  if (message.role === "bot") {
    show(copy, true);
    copy.addEventListener("click", async () => {
      try {
        if (!navigator.clipboard?.writeText) throw new Error("Clipboard unavailable");
        await navigator.clipboard.writeText(message.text);
        notify("پاسخ کپی شد.");
      } catch { notify("کپی انجام نشد. متن پاسخ را به‌صورت دستی انتخاب کنید.", true); }
    });
  }
  return node;
}
function updateComposer() {
  const busy = pending !== null;
  show(ui.typingIndicator, view === "chat" && busy && pending.id === state.activeId);
  show(ui.sendBtn, !busy);
  show(ui.stopBtn, busy);
  ui.sendBtn.disabled = busy;
  ui.chatInput.readOnly = busy;
}
function renderConversation() {
  const conversation = activeConversation(state);
  const hasMessages = Boolean(conversation?.messages.length);
  show(ui.chatWelcome, !hasMessages);
  show(ui.chatMessages, hasMessages);
  ui.chatMessages.replaceChildren();
  if (hasMessages) {
    const fragment = document.createDocumentFragment();
    for (const message of conversation.messages) fragment.append(makeMessage(message));
    ui.chatMessages.append(fragment);
  }
  updateComposer();
  if (hasMessages) scrollMessages(); else ui.chatBody.scrollTop = 0;
}
function renderHistory() {
  const conversations = sortedConversations(state);
  const fragment = document.createDocumentFragment();
  show(ui.historyEmpty, conversations.length === 0);
  for (const conversation of conversations) {
    const node = ui.historyItemTemplate.content.firstElementChild.cloneNode(true);
    node.dataset.conversationId = conversation.id;
    const title = conversation.messages[0].text;
    const last = conversation.messages.at(-1);
    node.querySelector(".history-title").textContent = title;
    node.querySelector(".history-preview").textContent = last.text;
    const time = node.querySelector(".history-time");
    time.dateTime = conversation.updatedAt;
    time.textContent = dateFormatter.format(new Date(conversation.updatedAt));
    node.querySelector(".history-open").addEventListener("click", () => {
      if (state.activeId !== conversation.id) cancelPending();
      state.activeId = conversation.id;
      ui.chatInput.value = "";
      persist();
      setView("chat");
    });
    node.querySelector(".history-delete").addEventListener("click", () => {
      if (!window.confirm("این گفتگو حذف شود؟")) return;
      if (pending?.id === conversation.id) cancelPending();
      deleteConversation(state, conversation.id);
      persist();
      renderHistory();
      ui.newChatBtn.focus();
      notify("گفتگو حذف شد.");
    });
    fragment.append(node);
  }
  ui.historyList.replaceChildren(fragment);
}
function setView(nextView, focus = true) {
  view = nextView;
  const history = view === "history";
  ui.chatTitle.textContent = history ? "سوابق مکالمه" : "پشتیبان آنلاین";
  show(ui.closeChat, !history);
  show(ui.backToChat, history);
  show(ui.historyBtn, !history);
  show(ui.chatBody, !history);
  show(ui.chatInputBox, !history);
  show(ui.chatHistory, history);
  if (history) renderHistory(); else renderConversation();
  if (focus && isOpen()) (history ? ui.backToChat : ui.chatInput).focus();
}
function setOpen(open) {
  show(ui.chatPopup, open);
  ui.chatBtn.setAttribute("aria-expanded", String(open));
  ui.chatBtn.setAttribute("aria-label", open ? "بستن پشتیبان آنلاین" : "باز کردن پشتیبان آنلاین");
  if (open) setView(view); else ui.chatBtn.focus();
}
function cancelPending() {
  if (!pending) return false;
  clearTimeout(pending.timer);
  pending = null;
  updateComposer();
  return true;
}
function send(rawText, preferredIntent = null) {
  if (view !== "chat" || pending) return;
  const text = cleanMessage(rawText);
  if (text === null) return;
  const id = state.activeId ?? makeConversationId();
  state.activeId = id;
  const conversation = appendMessage(state, id, "user", text);
  ui.chatInput.value = "";
  // Append rather than rebuilding the live message log for each new message.
  show(ui.chatWelcome, false);
  show(ui.chatMessages, true);
  ui.chatMessages.append(makeMessage(conversation.messages.at(-1)));
  const reply = getReply(text, preferredIntent);
  const request = { id, timer: null };
  pending = request;
  request.timer = setTimeout(() => {
    if (pending !== request) return;
    pending = null;
    const target = state.conversations.find(item => item.id === id);
    if (target) {
      appendMessage(state, id, "bot", reply.text);
      if (view === "chat" && state.activeId === id) {
        ui.chatMessages.append(makeMessage(target.messages.at(-1)));
      } else if (view === "history") renderHistory();
      persist();
    }
    updateComposer();
    if (view === "chat") scrollMessages();
  }, RESPONSE_DELAY_MS);
  persist();
  updateComposer();
  scrollMessages();
  ui.chatInput.focus();
}

ui.chatBtn.addEventListener("click", () => setOpen(!isOpen()));
ui.closeChat.addEventListener("click", () => setOpen(false));
ui.historyBtn.addEventListener("click", () => setView("history"));
ui.backToChat.addEventListener("click", () => setView("chat"));
ui.newChatBtn.addEventListener("click", () => {
  cancelPending();
  state.activeId = null;
  ui.chatInput.value = "";
  persist();
  setView("chat");
});
ui.quickQuestions.addEventListener("click", event => {
  const button = event.target.closest("button[data-intent]");
  if (button && ui.quickQuestions.contains(button)) send(button.textContent.trim(), button.dataset.intent);
});
ui.chatInput.addEventListener("compositionstart", () => { composing = true; });
ui.chatInput.addEventListener("compositionend", () => { composing = false; });
ui.chatInputBox.addEventListener("submit", event => {
  event.preventDefault();
  if (!composing) send(ui.chatInput.value);
});
ui.stopBtn.addEventListener("click", () => {
  if (cancelPending()) notify("پاسخ متوقف شد.");
  ui.chatInput.focus();
});
document.addEventListener("keydown", event => {
  if (event.key === "Escape" && !event.isComposing && isOpen()) {
    if (view === "history") setView("chat"); else setOpen(false);
  }
});

setView("chat", false);
renderStatus();
