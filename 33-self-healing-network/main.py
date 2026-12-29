#!/usr/bin/env python3
"""Task 33: Self-healing network with path rerouting"""
import random

class Mesh:
    def __init__(self, n=6):
        self.nodes = list(range(n))
        self.links = {(i, (i+1)%n) for i in range(n)} | {((i+1)%n, i) for i in range(n)}
        self.repairs = 0
    def connected(self):
        seen = {0}
        stack = [0]
        while stack:
            u = stack.pop()
            for (a,b) in self.links:
                if a == u and b not in seen: seen.add(b); stack.append(b)
        return len(seen) == len(self.nodes)
    def damage(self):
        link = random.choice(list(self.links))
        self.links.discard(link)
        self.links.discard((link[1], link[0]))
    def heal(self):
        if not self.connected():
            # Add bypass link
            a, b = random.sample(self.nodes, 2)
            self.links.add((a,b)); self.links.add((b,a))
            self.repairs += 1

def main():
    print("Starting Task 33: Self-healing network")
    m = Mesh(6)
    for i in range(30):
        m.damage(); m.heal()
    print(f"Connected={m.connected()}, repairs={m.repairs}, links={len(m.links)//2}")
    print("Task 33 COMPLETE")
    return True

if __name__ == "__main__": main()
