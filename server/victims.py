import time

class Victim:
    def __init__(self, hwid: str, ip: str, chat_id: int, hostname: str = "unknown"):
        self.hwid = hwid
        self.ip = ip
        self.chat_id = chat_id
        self.hostname = hostname
        self.last_seen = time.time()
        self.status = "online"

class VictimStore:
    def __init__(self):
        self._v = {}
    def add(self, v: Victim):
        self._v[v.hwid] = v
    def get(self, hwid: str):
        return self._v.get(hwid)
    def all(self):
        return list(self._v.values())
    def remove(self, hwid: str):
        self._v.pop(hwid, None)
