#!/usr/bin/env python3
"""Task 4: Adaptive neural architecture search with mutation and selection"""
import random
import math

class Network:
    def __init__(self, layers):
        self.layers = layers  # list of layer sizes
        self.fitness = 0.0
    
    def mutate(self):
        # Mutate layer sizes
        idx = random.randrange(len(self.layers))
        self.layers[idx] = max(1, self.layers[idx] + random.choice([-1, 0, 1]))
        # Occasionally add/remove layer
        if random.random() < 0.1:
            if len(self.layers) < 5 and random.random() < 0.5:
                self.layers.insert(random.randrange(len(self.layers)), random.randint(2, 8))
            elif len(self.layers) > 2:
                del self.layers[random.randrange(len(self.layers))]
    
    def evaluate(self, data):
        # Simulate fitness based on architecture simplicity + capacity
        params = sum(self.layers[i]*self.layers[i+1] for i in range(len(self.layers)-1))
        # Prefer moderate complexity
        self.fitness = 1.0 / (1.0 + abs(params - 100) / 50.0) + random.uniform(0, 0.1)
        return self.fitness

def main():
    print("Starting Task 4: Adaptive neural architecture search")
    population = [Network([random.randint(2, 8) for _ in range(random.randint(2, 4))]) for _ in range(20)]
    
    for gen in range(30):
        for net in population:
            net.evaluate(None)
        population.sort(key=lambda n: n.fitness, reverse=True)
        # Selection + mutation
        new_pop = population[:5]
        while len(new_pop) < 20:
            parent = random.choice(population[:10])
            child = Network(list(parent.layers))
            child.mutate()
            new_pop.append(child)
        population = new_pop
        if gen % 5 == 0:
            print(f"Gen {gen}: best_fitness={population[0].fitness:.4f} arch={population[0].layers}")
    
    print(f"Final best: fitness={population[0].fitness:.4f} arch={population[0].layers}")
    print("Task 4 COMPLETE")
    return True

if __name__ == "__main__":
    main()
