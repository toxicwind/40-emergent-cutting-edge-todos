#!/usr/bin/env python3
"""Task 7: Self-healing distributed system with auto-recovery"""
import random
import time

class Node:
    def __init__(self, node_id):
        self.id = node_id
        self.alive = True
        self.health = 100
        self.recovery_attempts = 0
    
    def fail(self):
        self.alive = False
        self.health = 0
    
    def heal(self):
        if not self.alive:
            self.recovery_attempts += 1
            success = random.random() > 0.3
            if success:
                self.alive = True
                self.health = 100
            return success
        return True
    
    def check_health(self):
        if self.alive:
            self.health = max(0, self.health - random.randint(0, 5))
            if self.health < 20:
                self.fail()
        return self.health

class Cluster:
    def __init__(self, n=5):
        self.nodes = [Node(f"node_{i}") for i in range(n)]
    
    def simulate(self, steps=50):
        healed = 0
        failed = 0
        for step in range(steps):
            for n in self.nodes:
                n.check_health()
                if not n.alive:
                    failed += 1
                    if n.heal():
                        healed += 1
            if step % 10 == 0:
                alive = sum(1 for n in self.nodes if n.alive)
                print(f"Step {step}: {alive}/{len(self.nodes)} alive, healed={healed}, failed={failed}")
        alive = sum(1 for n in self.nodes if n.alive)
        print(f"Final: {alive}/{len(self.nodes)} alive, total healed={healed}")
        return alive == len(self.nodes)

def main():
    print("Starting Task 7: Self-healing distributed system")
    cluster = Cluster(5)
    result = cluster.simulate(50)
    print(f"Self-healing {'SUCCESS' if result else 'PARTIAL'}")
    print("Task 7 COMPLETE")
    return True

if __name__ == "__main__":
    main()
