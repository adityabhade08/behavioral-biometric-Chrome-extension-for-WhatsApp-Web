import time

class TypingProfile:
    def __init__(self):
        self.last_time = None
        self.intervals = []

    def record_key(self):
        now = time.time()
        if self.last_time:
            self.intervals.append(now - self.last_time)
        self.last_time = now

    def features(self):
        if len(self.intervals) < 5:
            return None
        avg = sum(self.intervals) / len(self.intervals)
        variance = sum((x - avg) ** 2 for x in self.intervals) / len(self.intervals)
        return {
            "avg_interval": avg,
            "std_dev": variance ** 0.5
        }
