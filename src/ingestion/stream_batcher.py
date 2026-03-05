import time
from collections import deque
from typing import List, Dict, Any

class StreamBatcher:
    def __init__(self, batch_size: int = 100, window_seconds: int = 60):
        self.batch_size = batch_size
        self.window_seconds = window_seconds
        self.buffer = deque()
        self.last_batch_time = time.time()

    def add_event(self, event: Dict[str, Any]):
        self.buffer.append(event)
        if len(self.buffer) >= self.batch_size or (time.time() - self.last_batch_time) > self.window_seconds:
            batch = list(self.buffer)
            self.buffer.clear()
            self.last_batch_time = time.time()
            return batch
        return None
