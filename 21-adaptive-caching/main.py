#!/usr/bin/env python3
"""Task 21: Adaptive caching system with eviction policy learning"""
import random
from collections import OrderedDict

class AdaptiveCache:
    def __init__(self, size=10):
        self.size = size
        self.cache = OrderedDict()
        self.hits = 0
        self.misses = 0
        self.freq = {}
    def get(self, key):
        if key in self.cache:
            self.hits += 1
            self.freq[key] = self.freq.get(key, 0) + 1
            self.cache.move_to_end(key)
            return self.cache[key]
        self.misses += 1
        return None
    def put(self, key, value):
        if key in self.cache:
            self.cache.move_to_end(key)
            self.cache[key] = value
            return
        if len(self.cache) >= self.size:
            # LFU-inspired eviction among LRU half
            items = list(self.cache.items())
            victim = min(items[:max(1, len(items)//2)], key=lambda kv: self.freq.get(kv[0], 0))[0]
            del self.cache[victim]
            self.freq.pop(victim, None)
        self.cache[key] = value
        self.freq[key] = 1

def main():
    print("Starting Task 21: Adaptive caching")
    c = AdaptiveCache(8)
    keys = [f"k{i}" for i in range(20)]
    for _ in range(200):
        k = random.choice(keys[:5]) if random.random() < 0.8 else random.choice(keys)
        v = c.get(k)
        if v is None: c.put(k, k.upper())
    rate = c.hits / (c.hits + c.misses)
    print(f"Hits={c.hits} Misses={c.misses} hit_rate={rate:.3f}")
    print("Task 21 COMPLETE")
    return True

if __name__ == "__main__": main()
