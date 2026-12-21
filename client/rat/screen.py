import tempfile
from PIL import ImageGrab

def screenshot() -> str:
    p = tempfile.mktemp(suffix=".jpg")
    ImageGrab.grab(all_screens=True).save(p, "JPEG", quality=70)
    return p
