import base64

XOR_KEY = b"\x5a\x3c\x91\xe7\x2b\xf4\x68\x0d\xa1\xc3\x57\x9e\x44\xb2\x6f\x18"

def encode(s: str) -> str:
    raw = s.encode()
    x = bytes(b ^ XOR_KEY[i % len(XOR_KEY)] for i, b in enumerate(raw))
    return base64.b64encode(x).decode()

if __name__ == "__main__":
    for name, val in [
        ("_BOT_TOKEN_ENC", "123456:ABC-DEF..."),
        ("_ADMIN_CHAT_ID_ENC", "123456789"),
        ("_API_ID_ENC", "1234567"),
        ("_API_HASH_ENC", "abcdef..."),
    ]:
        print(f'{name} = "{encode(val)}"')
