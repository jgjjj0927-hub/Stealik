import subprocess

def run(ps: str) -> str:
    try:
        r = subprocess.run(["powershell", "-NoProfile", "-Command", ps],
                           capture_output=True, text=True, timeout=60)
        return (r.stdout + r.stderr)[:3500]
    except Exception as e:
        return str(e)

def run_cmd(cmd: str) -> str:
    try:
        r = subprocess.run(cmd, shell=True, capture_output=True, text=True, timeout=60)
        return (r.stdout + r.stderr)[:3500]
    except Exception as e:
        return str(e)
