cd /d C:\Users\User\Stealik-main
for /d /r . %d in (__pycache__) do @if exist "%d" rd /s /q "%d"
python client\main.py
