import threading, time, io, tempfile, os, mss
from PIL import Image
from common.net import send_photo

class ScreenStream:
    def __init__(self, fps: int = 5, chat_id: int = None):
        self.fps = fps
        self.chat_id = chat_id
        self._stop = threading.Event()
        self._thread = None

    def start(self):
        if self._thread and self._thread.is_alive():
            return
        self._stop.clear()
        self._thread = threading.Thread(target=self._loop, daemon=True)
        self._thread.start()

    def stop(self):
        self._stop.set()
        if self._thread:
            self._thread.join(timeout=5)

    def _loop(self):
        sct = mss.mss()
        monitor = sct.monitors[1]
        interval = 1.0 / self.fps
        while not self._stop.is_set():
            t0 = time.time()
            try:
                shot = sct.grab(monitor)
                img = Image.frombytes("RGB", shot.size, shot.rgb)
                buf = io.BytesIO()
                img.save(buf, "JPEG", quality=60)
                p = tempfile.mktemp(suffix=".jpg")
                with open(p, "wb") as f:
                    f.write(buf.getvalue())
                send_photo(p, "stream", chat_id=self.chat_id)
                os.remove(p)
            except Exception:
                pass
            dt = time.time() - t0
            if dt < interval:
                time.sleep(interval - dt)
