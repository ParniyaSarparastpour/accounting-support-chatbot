export const FAQ = [
  {
    intent: "invoice",
    question: "چطور فاکتور صادر کنم؟",
    keywords: ["فاکتور", "صورتحساب", "صورت حساب"],
    answer: "برای صدور فاکتور، در نرم‌افزار حسابداری بخش فروش یا فاکتورها را پیدا کنید. اطلاعات مشتری و اقلام را وارد کنید، مبلغ و مالیات را بررسی کنید و سپس فاکتور را ثبت کنید. نام گزینه‌ها در محصولات مختلف متفاوت است."
  },
  {
    intent: "financial_report",
    question: "گزارش مالی ماهانه",
    keywords: ["گزارش", "سود و زیان", "ترازنامه", "تراز آزمایشی"],
    answer: "برای مشاهده گزارش مالی ماهانه، در بخش گزارش‌ها نوع گزارش و بازه زمانی موردنظر را انتخاب کنید. پیش از خروجی گرفتن، از ثبت و بررسی اسناد همان دوره مطمئن شوید."
  },
  {
    intent: "password",
    question: "بازیابی رمز عبور",
    keywords: ["رمز", "گذرواژه", "پسورد", "فراموشی رمز"],
    answer: "در صفحه ورود گزینه بازیابی یا فراموشی رمز عبور را انتخاب کنید و مراحل تأیید هویت را طبق راهنمای محصول انجام دهید. اگر دسترسی ندارید با مدیر سامانه تماس بگیرید. رمز عبور یا کد تأیید را در گفتگو وارد نکنید."
  },
  {
    intent: "backup",
    question: "پشتیبان‌گیری از داده‌ها",
    keywords: ["پشتیبان", "بکاپ", "نسخه پشتیبان", "backup"],
    answer: "برای پشتیبان‌گیری، از قابلیت پشتیبان‌گیری رسمی نرم‌افزار استفاده کنید. نسخه پشتیبان را در محل مجاز و امن نگه دارید و امکان بازیابی آن را طبق دستورالعمل محصول بررسی کنید."
  },
  {
    intent: "user_management",
    question: "تعریف کاربر جدید",
    keywords: ["کاربر", "سطح دسترسی", "مجوز دسترسی", "دسترسی غیرمجاز"],
    answer: "مدیر مجاز سامانه می‌تواند از بخش مدیریت کاربران، کاربر جدید ایجاد و نقش مناسب را تعیین کند. فقط سطح دسترسی ضروری را اختصاص دهید و تغییرات را طبق سیاست سازمان ثبت کنید."
  },
  {
    intent: "installation",
    question: "نصب روی سیستم جدید",
    keywords: ["نصب", "سیستم جدید", "رایانه جدید", "انتقال نرم افزار"],
    answer: "ابتدا نوع نرم‌افزار (تحت وب یا نصب‌شدنی) و پیش‌نیازهای آن را از مستندات رسمی بررسی کنید. برای نصب یا انتقال داده، از روش مورد تأیید سازنده و نسخه پشتیبان معتبر استفاده کنید."
  }
];

export const UNKNOWN_REPLY = "متوجه منظورت نشدم. لطفاً سوالت را درباره فاکتور، گزارش مالی، رمز عبور، پشتیبان‌گیری، مدیریت کاربران یا نصب نرم‌افزار واضح‌تر بپرس.";
export const MAX_MESSAGE_LENGTH = 1000;

export function normalizeText(value) {
  if (typeof value !== "string") return "";
  return value.normalize("NFKC")
    .toLowerCase()
    .replace(/[يى]/g, "ی")
    .replace(/ك/g, "ک")
    .replace(/[\u0640\u064B-\u065F\u0670]/g, "")
    .replace(/[\u200B-\u200F\u202A-\u202E\u2066-\u2069\uFEFF]/g, " ")
    .replace(/[\p{P}\s]+/gu, " ")
    .trim();
}

export function cleanMessage(value) {
  if (typeof value !== "string") return null;
  const text = value.trim();
  if (!text || text.length > MAX_MESSAGE_LENGTH || !normalizeText(text)) return null;
  return text;
}

export function getReply(text, preferredIntent = null) {
  const normalized = normalizeText(text);
  if (!normalized) return { intent: null, text: UNKNOWN_REPLY };
  const exact = FAQ.find(item => normalizeText(item.question) === normalized);
  const preferred = FAQ.find(item => item.intent === preferredIntent);
  const matches = FAQ.map(item => ({
    item,
    score: Math.max(0, ...item.keywords.map(keyword => {
      const token = normalizeText(keyword);
      return normalized.includes(token) ? token.length : 0;
    }))
  })).filter(match => match.score > 0).sort((a, b) => b.score - a.score);
  const match = preferred || exact || matches[0]?.item;
  return match ? { intent: match.intent, text: match.answer } : { intent: null, text: UNKNOWN_REPLY };
}
