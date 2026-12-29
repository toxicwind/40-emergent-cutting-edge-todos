#!/usr/bin/env python3
"""Task 35: Real-time analytics engine with stream aggregation"""
import random
from collections import defaultdict, deque

class StreamAggregator:
    def __init__(self, window=20):
        self.window = window
        self.data = defaultdict(deque)
    def push(self, key, value):
        q = self.data[key]
        q.append(value)
        if len(q) > self.window: q.popleft()
    def stats(self, key):
        q = self.data[key]
        if not q: return None
        mean = sum(q)/len(q)
        var = sum((x-mean)**2 for x in q)/len(q)
        return mean, var**0.5, len(q)

def main():
    print("Starting Task 35: Real-time analytics")
    agg = StreamAggregator(20)
    for _ in range(200):
        agg.push("api", random.gauss(50, 10))
        agg.push("db", random.gauss(20, 5))
    for k in ["api", "db"]:
        mean, std, n = agg.stats(k)
        print(f"  {k}: mean={mean:.2f} std={std:.2f} n={n}")
    print("Task 35 COMPLETE")
    return True

if __name__ == "__main__": main()
