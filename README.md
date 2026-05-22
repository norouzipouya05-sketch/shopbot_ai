# 🤖 ShopBot AI – Intelligent Telegram Shopping Assistant with LLM

[![Python](https://img.shields.io/badge/Python-3.11+-blue.svg)](https://python.org)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.115+-teal.svg)](https://fastapi.tiangolo.com)
[![Ollama](https://img.shields.io/badge/LLM-Ollama%20Gemma-purple.svg)](https://ollama.com)
[![SQLModel](https://img.shields.io/badge/ORM-SQLModel-orange.svg)](https://sqlmodel.tiangolo.com)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

An intelligent Telegram bot that combines **LLM-powered conversation** with **real-time Digikala product search**, **contextual product recommendation**, and **persistent product storage** via a FastAPI backend and SQLite database.

The bot behaves like a normal AI chatbot until you mention shopping — then it automatically searches products, generates Excel reports, recommends the best match based on your specific needs, and can store/retrieve product data from a local database.

---

## ✨ Key Features

### 🤖 Bot Features
- 🧠 **Dual Personality Bot**: Normal chat vs. Shopping assistant (automatic intent detection via LLM)
- 🔌 **Local LLM Integration**: Uses Ollama (`gemma3:1b`) with custom prompt engineering
- 🔍 **Real-time Product Search**: Fetches live data from Digikala API
- 📊 **Excel Report Generation**: Automatically creates and sends product lists
- 💾 **Smart Persistence**: Automatically saves product data when user expresses satisfaction
- 🔎 **Database Search**: Retrieves previously saved products upon user request

### 🏗️ Backend Features
- 🚀 **FastAPI Backend**: RESTful API for product management
- 📦 **SQLModel ORM**: Clean database operations with type safety
- 📄 **Auto-generated API Docs**: Swagger UI at `/docs`
- ⚡ **Fully Async**: Built with `httpx` and `asyncio` for high performance
- 🏛️ **Modular Architecture**: Clean separation of concerns (bot, AI, search, API, database)

---

## 🛠️ Tech Stack

| Category          | Technology                     |
|-------------------|--------------------------------|
| Language          | Python 3.11+                   |
| Bot Framework     | Telegram Bot API               |
| AI/LLM            | Ollama + Gemma 3B              |
| Backend API       | FastAPI + Uvicorn              |
| Database ORM      | SQLModel + SQLite              |
| Async HTTP        | httpx                          |
| Data Export       | xlsxwriter                     |
| Search Source     | Digikala API                   |
| Config Management | python-dotenv + Pydantic       |

---

## 🚀 Quick Start

### Prerequisites
- Python 3.11+
- [Ollama](https://ollama.com) installed with `gemma3:1b` model
- Telegram Bot Token (from [@BotFather](https://t.me/BotFather))

### Installation

```bash
# Clone the repository
git clone https://github.com/YOUR_USERNAME/shopbot-ai.git
cd shopbot-ai

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Setup environment
cp .env.example .env
# Edit .env with your bot token