import base64, json
from Crypto.Cipher import AES

def dpapi_decrypt(blob: bytes, entropy: bytes = None) -> bytes:
    import ctypes
    from ctypes import wintypes
    class DATA_BLOB(ctypes.Structure):
        _fields_ = [("cbData", wintypes.DWORD), ("pbData", ctypes.POINTER(ctypes.c_char))]
    def _blob(b):
        return DATA_BLOB(len(b), ctypes.cast(ctypes.create_string_buffer(b, len(b)), ctypes.POINTER(ctypes.c_char)))
    crypt32 = ctypes.windll.crypt32
    kernel32 = ctypes.windll.kernel32
    in_blob = _blob(blob)
    out_blob = DATA_BLOB()
    ent = _blob(entropy) if entropy else None
    if not crypt32.CryptUnprotectData(ctypes.byref(in_blob), None, ctypes.byref(ent) if ent else None, None, None, 0, ctypes.byref(out_blob)):
        raise OSError("CryptUnprotectData failed")
    data = ctypes.string_at(out_blob.pbData, out_blob.cbData)
    kernel32.LocalFree(out_blob.pbData)
    return data

def aes_gcm_decrypt(key: bytes, blob: bytes) -> bytes:
    if blob[:3] in (b"v10", b"v11"):
        blob = blob[3:]
    nonce, ct, tag = blob[:12], blob[12:-16], blob[-16:]
    cipher = AES.new(key, AES.MODE_GCM, nonce=nonce)
    return cipher.decrypt_and_verify(ct, tag)

def chrome_key_from_local_state(local_state_path: str) -> bytes:
    with open(local_state_path, "r", encoding="utf-8") as f:
        ls = json.load(f)
    enc = base64.b64decode(ls["os_crypt"]["encrypted_key"])
    if enc[:5] != b"DPAPI":
        raise ValueError("unexpected key prefix")
    return dpapi_decrypt(enc[5:])

def decrypt_chrome_password(enc: bytes, key: bytes) -> str:
    if not enc:
        return ""
    if enc[:3] in (b"v10", b"v11"):
        return aes_gcm_decrypt(key, enc).decode("utf-8", "ignore")
    return dpapi_decrypt(enc).decode("utf-8", "ignore")
