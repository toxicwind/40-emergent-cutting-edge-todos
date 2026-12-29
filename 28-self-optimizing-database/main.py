#!/usr/bin/env python3
"""Task 28: Self-optimizing database with query plan evolution"""
import random

class QueryPlan:
    def __init__(self, name, cost):
        self.name = name
        self.cost = cost
        self.runs = 0
        self.total_time = 0.0
    def execute(self):
        t = self.cost + random.uniform(-0.1*self.cost, 0.1*self.cost)
        self.runs += 1
        self.total_time += t
        return t
    @property
    def avg(self):
        return self.total_time / self.runs if self.runs else float("inf")

class Optimizer:
    def __init__(self):
        self.plans = [QueryPlan("seq_scan", 10.0), QueryPlan("index_scan", 3.0), QueryPlan("bitmap_scan", 5.0)]
        self.active = 0
    def run(self, n=100):
        for _ in range(n):
            self.active = min(range(len(self.plans)), key=lambda i: self.plans[i].avg)
            self.plans[self.active].execute()
        return self.plans[self.active].name

def main():
    print("Starting Task 28: Self-optimizing database")
    o = Optimizer()
    best = o.run(100)
    print("Plan stats:", [(p.name, round(p.avg,3), p.runs) for p in o.plans])
    print(f"Winning plan: {best}")
    print("Task 28 COMPLETE")
    return True

if __name__ == "__main__": main()
