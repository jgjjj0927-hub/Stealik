import tempfile, wave, io
import sounddevice as sd

def record(seconds: int = 60) -> str:
    buf = io.BytesIO()
    frames = []
    def cb(indata, nframes, t, status):
        frames.append(indata.copy())
    with sd.InputStream(samplerate=44100, channels=1, dtype="int16", callback=cb):
        sd.sleep(seconds * 1000)
    p = tempfile.mktemp(suffix=".wav")
    with wave.open(p, "wb") as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(44100)
        for f in frames:
            wf.writeframes(f.tobytes())
    return p
