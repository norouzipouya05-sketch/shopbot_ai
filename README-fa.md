
---

# 📄 README-fa.md (فارسی)

```markdown
# 🤖 ShopBot AI – دستیار خرید هوشمند تلگرام با هوش مصنوعی

[![Python](https://img.shields.io/badge/Python-3.11+-blue.svg)](https://python.org)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.115+-teal.svg)](https://fastapi.tiangolo.com)
[![Ollama](https://img.shields.io/badge/LLM-Ollama%20Gemma-purple.svg)](https://ollama.com)
[![SQLModel](https://img.shields.io/badge/ORM-SQLModel-orange.svg)](https://sqlmodel.tiangolo.com)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

یه ربات تلگرام هوشمند که **چت با هوش مصنوعی** رو با **جستجوی زنده محصولات دیجی‌کالا**، **پیشنهاد متناسب با شرایط کاربر** و **ذخیره‌سازی محصولات در دیتابیس** ترکیب می‌کنه.

این ربات مثل یه چت‌بات معمولی باهات حرف می‌زنه، ولی تا بحث خرید شد — خودکار می‌ره از دیجی‌کالا محصولات رو جستجو می‌کنه، فایل اکسل می‌سازه، با توجه به نیازت بهترین رو پیشنهاد می‌ده، و می‌تونه اطلاعات محصولات رو برای مراجعه‌های بعدی توی دیتابیس ذخیره کنه.

---

## ✨ ویژگی‌های کلیدی

### 🤖 ویژگی‌های ربات
- 🧠 **شخصیت دوگانه**: چت عادی یا دستیار خرید (تشخیص خودکار با هوش مصنوعی)
- 🔌 **مدل زبانی محلی**: استفاده از Ollama (مدل `gemma3:1b`) با پرامپت نویسی سفارشی
- 🔍 **جستجوی زنده**: دریافت اطلاعات واقعی از API دیجی‌کالا
- 📊 **خروجی اکسل**: ساخت و ارسال خودکار فایل اکسل از نتایج
- 💾 **ذخیره‌سازی هوشمند**: ذخیره خودکار اطلاعات محصولات در صورت رضایت کاربر
- 🔎 **جستجوی ذخیره‌شده‌ها**: بازیابی محصولات ذخیره‌شده قبلی با درخواست کاربر

### 🏗️ ویژگی‌های بک‌اند
- 🚀 **API با FastAPI**: رابط RESTful برای مدیریت محصولات
- 📦 **ORM با SQLModel**: عملیات تمیز دیتابیس با Type Safety
- 📄 **مستندات خودکار**: Swagger UI در `/docs`
- ⚡ **تماماً Async**: ساخته‌شده با `httpx` و `asyncio`
- 🏛️ **معماری ماژولار**: جداسازی تمیز بخش‌ها (بات، هوش مصنوعی، جستجو، API، دیتابیس)

---

## 🛠️ تکنولوژی‌ها

| دسته‌بندی         | تکنولوژی                       |
|-------------------|--------------------------------|
| زبان              | Python 3.11+                   |
| فریم‌ورک بات      | Telegram Bot API               |
| هوش مصنوعی        | Ollama + Gemma 3B              |
| API بک‌اند        | FastAPI + Uvicorn              |
| ORM دیتابیس       | SQLModel + SQLite              |
| HTTP Async        | httpx                          |
| خروجی داده        | xlsxwriter                     |
| منبع جستجو        | Digikala API                   |
| مدیریت تنظیمات    | python-dotenv + Pydantic       |

---

## 🚀 راه‌اندازی سریع

### پیش‌نیازها
- Python 3.11+
- [Ollama](https://ollama.com) نصب‌شده با مدل `gemma3:1b`
- توکن ربات تلگرام (از [@BotFather](https://t.me/BotFather))

### نصب

```bash
# کلون کردن مخزن
git clone https://github.com/YOUR_USERNAME/shopbot-ai.git
cd shopbot-ai

# ساخت محیط مجازی
python -m venv venv
source venv/bin/activate  # تو ویندوز: venv\Scripts\activate

# نصب کتابخونه‌ها
pip install -r requirements.txt

# تنظیم متغیرهای محیطی
cp .env.example .env
# فایل .env رو با توکن رباتت ویرایش کن