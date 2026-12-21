import subprocess, sys

CMD = [
    sys.executable, "-m", "nuitka",
    "--standalone", "--onefile",
    "--windows-console-mode=disable",
    "--windows-icon-from-ico=assets/icon.ico",
    "--output-filename=server.exe",
    "--include-package=common",
    "--include-package=server",
    "--include-package=server.ui",
    "--include-package=PyQt6",
    "server/main.py",
]
subprocess.run(CMD, check=True)
