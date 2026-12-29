#!/usr/bin/env python3
"""Task 26: Adaptive load balancer with traffic prediction"""
import random

class Server:
    def __init__(self, sid):
        self.id = sid
        self.load = 0
        self.capacity = 100
        self.requests = 0

class LoadBalancer:
    def __init__(self, n=4):
        self.servers = [Server(f"s{i}") for i in range(n)]
        self.ewma = [0.0]*n
    def route(self, cost):
        # Predict next load via EWMA
        idx = min(range(len(self.servers)), key=lambda i: self.ewma[i])
        s = self.servers[idx]
        s.load += cost
        s.requests += 1
        self.ewma[idx] = 0.7 * s.load + 0.3 * self.ewma[idx]
        return s.id
    def drain(self):
        for s in self.servers: s.load = max(0, s.load - 10)
        for i,s in enumerate(self.servers): self.ewma[i] = 0.7*s.load + 0.3*self.ewma[i]

def main():
    print("Starting Task 26: Adaptive load balancer")
    lb = LoadBalancer(4)
    for i in range(100):
        lb.route(random.randint(1, 10))
        if i % 10 == 0: lb.drain()
    print("Distribution:", [(s.id, s.requests, s.load) for s in lb.servers])
    print("Task 26 COMPLETE")
    return True

if __name__ == "__main__": main()
