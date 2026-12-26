"""Shared pre-dispatch gate for a single run in a Python host."""
import json
from pathlib import Path
from threading import Lock

LIMITS = json.loads((Path(__file__).resolve().parents[1] / 'references/limits.json').read_text())


class Budget:
    def __init__(self, mode, **lower):
        self.remaining = LIMITS[mode].copy()
        for key, value in lower.items():
            if type(value) is not int or value < 0:
                raise ValueError(key)
            self.remaining[key] = min(self.remaining[key], value)
        self.lock = Lock()
        self.stopped = not all(self.remaining.values())

    def dispatch(self, operation, *, tokens=0, actions=0, screenshots=0):
        cost = dict(tokens=tokens, actions=actions, screenshots=screenshots)
        if (any(type(n) is not int or n < 0 for n in cost.values())
                or screenshots > actions or not any(cost.values())):
            raise ValueError(cost)
        with self.lock:
            after = {k: v - cost[k] for k, v in self.remaining.items()}
            if self.stopped or min(after.values()) < 0:
                self.stopped = True
                raise RuntimeError('Critics budget exhausted')
            self.remaining = after
            self.stopped = not all(after.values())
        return operation()
