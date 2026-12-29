#!/usr/bin/env python3
"""Task 24: Autonomous testing framework with test generation"""
import random

def target(x):
    if x < 0: return -x
    return x

class Fuzzer:
    def __init__(self, fn, oracle):
        self.fn = fn
        self.oracle = oracle
        self.cases = []
        self.failures = []
    def generate(self, n=200):
        for _ in range(n):
            x = random.randint(-100, 100)
            got, expected = self.fn(x), self.oracle(x)
            self.cases.append((x, got, expected))
            if got != expected:
                self.failures.append((x, got, expected))
        return self.failures

def main():
    print("Starting Task 24: Autonomous testing")
    f = Fuzzer(target, lambda x: abs(x))
    fails = f.generate(500)
    print(f"Generated {len(f.cases)} cases, failures={len(fails)}")
    print("Task 24 COMPLETE")
    return True

if __name__ == "__main__": main()
