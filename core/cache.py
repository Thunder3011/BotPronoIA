import time


class SimpleCache:
    def __init__(self, ttl_seconds: int = 300):
        self.ttl_seconds = ttl_seconds
        self.store = {}

    def get(self, key: str):
        item = self.store.get(key)

        if not item:
            return None

        value, expires_at = item

        if time.time() > expires_at:
            del self.store[key]
            return None

        return value

    def set(self, key: str, value):
        expires_at = time.time() + self.ttl_seconds
        self.store[key] = (value, expires_at)

    def clear(self):
        self.store.clear()


cache = SimpleCache(ttl_seconds=300)