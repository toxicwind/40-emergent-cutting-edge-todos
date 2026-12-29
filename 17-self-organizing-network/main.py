#!/usr/bin/env python3
"""Task 17: Self-organizing network topology with dynamic routing"""
import random
import math

class Node:
    def __init__(self, nid):
        self.id = nid
        self.links = {}
    
    def add_link(self, other, cost=None):
        cost = cost or random.uniform(1, 10)
        self.links[other.id] = cost
        other.links[self.id] = cost

class Network:
    def __init__(self, n=8):
        self.nodes = [Node(f"n{i}") for i in range(n)]
        # Ring topology
        for i in range(n):
            self.nodes[i].add_link(self.nodes[(i+1)%n])
        # Random extra links
        for _ in range(n//2):
            a, b = random.sample(self.nodes, 2)
            a.add_link(b)
    
    def shortest_path(self, src, dst):
        # Dijkstra
        dist = {n.id: float('inf') for n in self.nodes}
        prev = {}
        dist[src.id] = 0
        unvisited = set(n.id for n in self.nodes)
        while unvisited:
            cur = min(unvisited, key=lambda x: dist[x])
            unvisited.remove(cur)
            if cur == dst.id:
                break
            node = next(n for n in self.nodes if n.id == cur)
            for nb, cost in node.links.items():
                if nb in unvisited and dist[cur] + cost < dist[nb]:
                    dist[nb] = dist[cur] + cost
                    prev[nb] = cur
        path = []
        cur = dst.id
        while cur in prev:
            path.append(cur)
            cur = prev[cur]
        path.append(src.id)
        return list(reversed(path)), dist[dst.id]
    
    def optimize(self):
        # Add shortcuts between distant nodes
        improved = 0
        for _ in range(20):
            a, b = random.sample(self.nodes, 2)
            path, cost = self.shortest_path(a, b)
            if len(path) > 3 and b.id not in a.links:
                a.add_link(b, random.uniform(1, 3))
                improved += 1
        return improved

def main():
    print("Starting Task 17: Self-organizing network")
    net = Network(8)
    for a, b in [(net.nodes[0], net.nodes[7]), (net.nodes[1], net.nodes[6])]:
        path, cost = net.shortest_path(a, b)
        print(f"  Before: {a.id} -> {b.id}: {path} cost={cost:.2f}")
    improved = net.optimize()
    print(f"  Added {improved} optimized links")
    for a, b in [(net.nodes[0], net.nodes[7]), (net.nodes[1], net.nodes[6])]:
        path, cost = net.shortest_path(a, b)
        print(f"  After:  {a.id} -> {b.id}: {path} cost={cost:.2f}")
    print("Task 17 COMPLETE")
    return True

if __name__ == "__main__":
    main()
