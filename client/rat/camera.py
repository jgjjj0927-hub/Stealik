import tempfile

def snap() -> str | None:
    try:
        import cv2
        cap = cv2.VideoCapture(0)
        if not cap.isOpened():
            return None
        ret, frame = cap.read()
        cap.release()
        if not ret:
            return None
        p = tempfile.mktemp(suffix=".jpg")
        cv2.imwrite(p, frame)
        return p
    except Exception:
        return None
