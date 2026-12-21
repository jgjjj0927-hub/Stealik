import os, zipfile, platform, socket, subprocess, tempfile, uuid
from pathlib import Path

def zip_dir(src: str, dst: str = None, max_total: int = 45 * 1024 * 1024) -> str:
    dst = dst or tempfile.mktemp(suffix=".zip")
    total = 0
    with zipfile.ZipFile(dst, "w", zipfile.ZIP_DEFLATED) as z:
        for root, dirs, files in os.walk(src, onerror=lambda e: None):
            for fn in files:
                p = os.path.join(root, fn)
                try:
                    sz = os.path.getsize(p)
                    if total + sz > max_total:
                        continue
                    z.write(p, os.path.relpath(p, src))
                    total += sz
                except Exception:
                    pass
    return dst

def hwid() -> str:
    return str(uuid.getnode())

def get_ip() -> str:
    try:
        return socket.gethostbyname(socket.gethostname())
    except Exception:
        return "0.0.0.0"

def run_ps(cmd: str, timeout: int = 30) -> str:
    try:
        r = subprocess.run(["powershell", "-NoProfile", "-Command", cmd],
                           capture_output=True, text=True, timeout=timeout)
        return r.stdout + r.stderr
    except Exception as e:
        return str(e)
