from dotenv import load_dotenv
import os
from pathlib import Path

base_path = Path(__file__).resolve().parent.parent.parent
dotenv_path = base_path / '.env'

load_dotenv(dotenv_path=dotenv_path)

TOKEN = os.getenv("TOKEN_BOT")

# URL for chatting with an QWEN model.
Gemma_MODEL_URL = "http://localhost:11434/api/generate"

# URL for sending requests to the bot.
SEND_REQUEST_BOT_URL = f"https://tapi.bale.ai/{TOKEN}"

# URL for search digikala.
DIGIKALA_SEARCH_URL = "https://api.digikala.com/v1/search/"

# URL for connect to database
DATABASE_URL = "sqlite:///./ai_shoping.db"