#!/usr/bin/env python3
"""Task 3: Emergent swarm intelligence with particle swarm optimization"""
import random
import math

class Particle:
    def __init__(self, dims=2):
        self.position = [random.uniform(-10, 10) for _ in range(dims)]
        self.velocity = [random.uniform(-1, 1) for _ in range(dims)]
        self.best_pos = list(self.position)
        self.best_val = float('inf')
    
    def evaluate(self, func):
        val = func(self.position)
        if val < self.best_val:
            self.best_val = val
            self.best_pos = list(self.position)
        return val
    
    def update(self, global_best, w=0.7, c1=1.5, c2=1.5):
        for i in range(len(self.position)):
            r1, r2 = random.random(), random.random()
            self.velocity[i] = (w * self.velocity[i] +
                                c1 * r1 * (self.best_pos[i] - self.position[i]) +
                                c2 * r2 * (global_best[i] - self.position[i]))
            self.position[i] += self.velocity[i]

def sphere(x):
    return sum(v**2 for v in x)

def main():
    print("Starting Task 3: Emergent swarm intelligence (PSO)")
    swarm = [Particle(2) for _ in range(30)]
    global_best = None
    global_best_val = float('inf')
    
    for iteration in range(50):
        for p in swarm:
            val = p.evaluate(sphere)
            if val < global_best_val:
                global_best_val = val
                global_best = list(p.position)
        for p in swarm:
            p.update(global_best)
        if iteration % 10 == 0:
            print(f"Iter {iteration}: best_val={global_best_val:.6f} pos={[round(v,4) for v in global_best]}")
    
    print(f"Final best: {global_best_val:.6f} at {[round(v,4) for v in global_best]}")
    print("Task 3 COMPLETE")
    return True

if __name__ == "__main__":
    main()
