import base64

_XOR_KEY = b"\x5a\x3c\x91\xe7\x2b\xf4\x68\x0d\xa1\xc3\x57\x9e\x44\xb2\x6f\x18"

def _d(s: str) -> bytes:
    raw = base64.b64decode(s)
    return bytes(b ^ _XOR_KEY[i % len(_XOR_KEY)] for i, b in enumerate(raw))

# Заполни через tools/encode.py
_BOT_TOKEN_ENC = "REPLACE_ME"
_ADMIN_CHAT_ID_ENC = "REPLACE_ME"
_API_ID_ENC = "REPLACE_ME"
_API_HASH_ENC = "REPLACE_ME"

BOT_TOKEN = _d(_BOT_TOKEN_ENC).decode()
ADMIN_CHAT_ID = int(_d(_ADMIN_CHAT_ID_ENC).decode())
API_ID = int(_d(_API_ID_ENC).decode())
API_HASH = _d(_API_HASH_ENC).decode()

HEARTBEAT_SEC = 30
SCREEN_FPS = 5
AUDIO_MAX_SEC = 60
