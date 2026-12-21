import requests, os
from common.config import BOT_TOKEN, ADMIN_CHAT_ID

BASE = f"https://api.telegram.org/bot{BOT_TOKEN}"

def send_message(text: str, chat_id: int = None):
    chat_id = chat_id or ADMIN_CHAT_ID
    return requests.post(f"{BASE}/sendMessage", json={
        "chat_id": chat_id, "text": text[:4096],
        "parse_mode": "HTML", "disable_web_page_preview": True,
    }, timeout=30).json()

def send_document(path: str, caption: str = "", chat_id: int = None):
    chat_id = chat_id or ADMIN_CHAT_ID
    with open(path, "rb") as f:
        return requests.post(f"{BASE}/sendDocument",
            data={"chat_id": chat_id, "caption": caption[:1024]},
            files={"document": (os.path.basename(path), f)},
            timeout=120).json()

def send_photo(path: str, caption: str = "", chat_id: int = None):
    chat_id = chat_id or ADMIN_CHAT_ID
    with open(path, "rb") as f:
        return requests.post(f"{BASE}/sendPhoto",
            data={"chat_id": chat_id, "caption": caption[:1024]},
            files={"photo": (os.path.basename(path), f)},
            timeout=60).json()

def get_updates(offset: int = None, timeout: int = 25):
    params = {"timeout": timeout, "allowed_updates": ["message", "callback_query"]}
    if offset:
        params["offset"] = offset
    return requests.get(f"{BASE}/getUpdates", params=params, timeout=timeout + 10).json().get("result", [])

def answer_callback(callback_id: str, text: str = ""):
    return requests.post(f"{BASE}/answerCallbackQuery", json={
        "callback_query_id": callback_id, "text": text[:200],
    }, timeout=15).json()
