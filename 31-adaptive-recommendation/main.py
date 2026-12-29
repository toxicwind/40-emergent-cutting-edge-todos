#!/usr/bin/env python3
"""Task 31: Adaptive recommendation system with preference learning"""
import random

class Recommender:
    def __init__(self, n_items=10):
        self.weights = [random.uniform(0, 1) for _ in range(n_items)]
        self.interactions = 0
    def recommend(self, k=3):
        return sorted(range(len(self.weights)), key=lambda i: self.weights[i], reverse=True)[:k]
    def feedback(self, item, liked):
        self.interactions += 1
        lr = 0.1
        delta = lr * (1 if liked else -1)
        self.weights[item] = max(0.0, min(1.0, self.weights[item] + delta))

def main():
    print("Starting Task 31: Adaptive recommendation")
    r = Recommender(10)
    print(f"  Initial top-3: {r.recommend()}")
    for _ in range(100):
        item = random.randrange(10)
        r.feedback(item, item < 3)
    print(f"  Learned top-3: {r.recommend()}")
    print("Task 31 COMPLETE")
    return True

if __name__ == "__main__": main()
