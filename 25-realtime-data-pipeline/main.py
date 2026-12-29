#!/usr/bin/env python3
"""Task 25: Real-time data pipeline with stream processing"""
import random, time

class Pipeline:
    def __init__(self):
        self.stages = []
        self.count = 0
    def add(self, name, fn):
        self.stages.append((name, fn))
    def push(self, item):
        for name, fn in self.stages:
            item = fn(item)
            if item is None: return None
        self.count += 1
        return item

def main():
    print("Starting Task 25: Real-time data pipeline")
    p = Pipeline()
    p.add("parse", lambda s: int(s) if s.lstrip("-").isdigit() else None)
    p.add("filter", lambda x: x if x > 0 else None)
    p.add("transform", lambda x: x * x)
    results = []
    for _ in range(100):
        r = p.push(str(random.randint(-10, 10)))
        if r is not None: results.append(r)
    print(f"Processed {p.count}/100 events, avg={sum(results)/len(results):.1f}")
    print("Task 25 COMPLETE")
    return True

if __name__ == "__main__": main()
