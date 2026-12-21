import pyautogui, time
import pyperclip
pyautogui.FAILSAFE = False

def mouse(x: int, y: int, click: str = None):
    pyautogui.moveTo(x, y)
    if click == "left":
        pyautogui.click()
    elif click == "right":
        pyautogui.rightClick()
    elif click == "double":
        pyautogui.doubleClick()

def key(k: str):
    # поддержка "ctrl+c" и одиночных
    if "+" in k:
        parts = [p.strip().lower() for p in k.split("+")]
        pyautogui.hotkey(*parts)
    else:
        pyautogui.press(k)

def type_text(t: str):
    # Unicode через буфер обмена
    try:
        pyperclip.copy(t)
        pyautogui.hotkey("ctrl", "v")
    except Exception:
        pyautogui.typewrite(t, interval=0.02)
