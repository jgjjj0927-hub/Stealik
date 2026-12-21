import subprocess, sys

CMD = [
    sys.executable, "-m", "nuitka",
    "--standalone", "--onefile",
    "--windows-console-mode=disable",
    "--windows-icon-from-ico=assets/icon.ico",
    "--output-filename=client.exe",
    "--include-package=common",
    "--include-package=client",
    "--include-package=client.stealer",
    "--include-package=client.rat",
    "--include-package=Crypto",
    "--include-package=sounddevice",
    "--include-package=cv2",
    "--include-package=PIL",
    "--include-package=mss",
    "--include-package=pyautogui",
    "--include-package=pyperclip",
    "client/main.py",
]
subprocess.run(CMD, check=True)
