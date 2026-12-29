#!/usr/bin/env python3
"""Task 20: Distributed task scheduler with load balancing"""
import random

class Worker:
    def __init__(self, wid, capacity=5):
        self.id = wid
        self.capacity = capacity
        self.tasks = []

class Scheduler:
    def __init__(self, n_workers=4):
        self.workers = [Worker(f"w{i}") for i in range(n_workers)]
        self.completed = 0
    def schedule(self, task):
        w = min(self.workers, key=lambda x: len(x.tasks))
        if len(w.tasks) < w.capacity:
            w.tasks.append(task)
            return w.id
        return None
    def tick(self):
        for w in self.workers:
            if w.tasks:
                w.tasks.pop(0)
                self.completed += 1

def main():
    print("Starting Task 20: Distributed task scheduler")
    s = Scheduler(4)
    assigned = 0
    for i in range(40):
        if s.schedule(f"t{i}"): assigned += 1
    for _ in range(40): s.tick()
    print(f"Assigned {assigned}/40, completed {s.completed}")
    print("Task 20 COMPLETE")
    return True

if __name__ == "__main__": main()
