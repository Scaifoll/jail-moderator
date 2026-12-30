import os
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()
BOT_TOKEN = os.getenv("BOT_TOKEN")
ADMIN_IDS = {int(x) for x in os.getenv("ADMIN_IDS", "").split(",") if x.strip()}
REPORT_CHANNEL_ID = int(os.getenv("REPORT_CHANNEL_ID") or "0")
Path("data").mkdir(exist_ok=True)
