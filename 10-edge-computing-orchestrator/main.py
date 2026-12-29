#!/usr/bin/env python3
"""Task 10: Edge computing orchestrator with task offloading"""
import random
import time

class EdgeNode:
    def __init__(self, node_id, compute_power=100):
        self.id = node_id
        self.compute_power = compute_power
        self.load = 0
        self.tasks = []
    
    def can_accept(self, task_cost):
        return self.load + task_cost <= self.compute_power
    
    def assign(self, task):
        self.tasks.append(task)
        self.load += task["cost"]
    
    def process(self):
        completed = []
        for t in self.tasks:
            t["remaining"] -= self.compute_power // len(self.tasks) if self.tasks else 0
            if t["remaining"] <= 0:
                completed.append(t)
        for t in completed:
            self.tasks.remove(t)
            self.load -= t["cost"]
        return completed

class Orchestrator:
    def __init__(self, n_edges=4):
        self.edges = [EdgeNode(f"edge_{i}", random.randint(50, 150)) for i in range(n_edges)]
        self.cloud = EdgeNode("cloud", 500)
    
    def offload(self, task):
        # Try edge nodes first (lower latency)
        for edge in sorted(self.edges, key=lambda e: e.load):
            if edge.can_accept(task["cost"]):
                edge.assign(task)
                return edge.id
        # Fall back to cloud
        if self.cloud.can_accept(task["cost"]):
            self.cloud.assign(task)
            return self.cloud.id
        return None
    
    def run(self, n_tasks=50):
        completed = 0
        for i in range(n_tasks):
            task = {"id": f"task_{i}", "cost": random.randint(5, 30), "remaining": random.randint(10, 50)}
            node = self.offload(task)
            if node:
                print(f"  Task {i} -> {node}")
            else:
                print(f"  Task {i} -> REJECTED")
        
        # Process
        for _ in range(100):
            for edge in self.edges + [self.cloud]:
                done = edge.process()
                completed += len(done)
        print(f"Completed: {completed}/{n_tasks}")
        return completed

def main():
    print("Starting Task 10: Edge computing orchestrator")
    orch = Orchestrator(4)
    completed = orch.run(20)
    print(f"Offloading {'SUCCESS' if completed >= 15 else 'PARTIAL'}")
    print("Task 10 COMPLETE")
    return True

if __name__ == "__main__":
    main()
