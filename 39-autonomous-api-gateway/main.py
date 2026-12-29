#!/usr/bin/env python3
"""Task 39: Autonomous API gateway with rate limiting adaptation"""
import random, time

class Endpoint:
    def __init__(self, name, capacity=10):
        self.name = name
        self.capacity = capacity
        self.requests = []
    def allow(self, ts=None):
        ts = ts or time.time()
        self.requests = [t for t in self.requests if ts - t < 1.0]
        if len(self.requests) < self.capacity:
            self.requests.append(ts)
            return True
        return False
    def adapt(self, load_ratio):
        if load_ratio > 0.8: self.capacity = min(50, self.capacity + 1)
        elif load_ratio < 0.3: self.capacity = max(2, self.capacity - 1)

def main():
    print("Starting Task 39: Autonomous API gateway")
    ep = Endpoint("/api/tasks", 5)
    allowed = rejected = 0
    for i in range(100):
        if ep.allow(ts=i*0.01): allowed += 1
        else: rejected += 1
        if i % 20 == 0: ep.adapt(len(ep.requests)/ep.capacity)
    print(f"Allowed={allowed}, Rejected={rejected}, adapted capacity={ep.capacity}")
    print("Task 39 COMPLETE")
    return True

if __name__ == "__main__": main()
