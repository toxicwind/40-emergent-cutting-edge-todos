#!/usr/bin/env python3
"""Task 27: Emergent knowledge graph with relationship discovery"""
import random

class KnowledgeGraph:
    def __init__(self):
        self.edges = {}
    def observe(self, entities):
        for i in range(len(entities)):
            for j in range(i+1, len(entities)):
                pair = tuple(sorted((entities[i], entities[j])))
                self.edges[pair] = self.edges.get(pair, 0) + 1
    def discover(self, min_support=2):
        return [pair for pair, count in self.edges.items() if count >= min_support]

def main():
    print("Starting Task 27: Emergent knowledge graph")
    kg = KnowledgeGraph()
    topics = ["AI", "Bun", "Effect", "LG", "pens", "Raft", "Q-learning"]
    for _ in range(100):
        kg.observe(random.sample(topics, 3))
    discovered = kg.discover(3)
    print(f"Discovered {len(discovered)} strong relationships:")
    for a, b in sorted(discovered)[:10]:
        print(f"  {a} <-> {b} (support={kg.edges[(a,b)]})")
    print("Task 27 COMPLETE")
    return True

if __name__ == "__main__": main()
