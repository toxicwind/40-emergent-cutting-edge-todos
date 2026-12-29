#!/usr/bin/env python3
"""Task 32: Emergent fault tolerance with redundancy adaptation"""
import random

class Replica:
    def __init__(self, rid):
        self.id = rid
        self.alive = True
    def check(self):
        if self.alive and random.random() < 0.05: self.alive = False
        return self.alive

class FaultTolerantSystem:
    def __init__(self, n=3):
        self.replicas = [Replica(f"r{i}") for i in range(n)]
        self.min_replicas = 2
        self.adaptations = 0
    def step(self):
        for r in self.replicas: r.check()
        alive = sum(1 for r in self.replicas if r.alive)
        if alive < self.min_replicas:
            self.replicas.append(Replica(f"r{len(self.replicas)}"))
            self.adaptations += 1
        return alive

def main():
    print("Starting Task 32: Emergent fault tolerance")
    s = FaultTolerantSystem(3)
    min_alive = 99
    for i in range(100):
        alive = s.step()
        min_alive = min(min_alive, alive)
    print(f"Min alive={min_alive}, replicas={len(s.replicas)}, adaptations={s.adaptations}")
    print("Task 32 COMPLETE")
    return True

if __name__ == "__main__": main()
