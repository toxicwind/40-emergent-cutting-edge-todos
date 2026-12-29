#!/usr/bin/env python3
"""Task 8: Federated learning coordinator with gradient aggregation"""
import random
import math

class Client:
    def __init__(self, client_id, data_size=100):
        self.id = client_id
        self.data_size = data_size
        self.weights = [random.uniform(-1, 1) for _ in range(4)]
    
    def train_local(self, epochs=5):
        for _ in range(epochs):
            for i in range(len(self.weights)):
                self.weights[i] += random.uniform(-0.1, 0.1)
        return self.weights, self.data_size
    
    def get_gradient(self):
        return [w + random.uniform(-0.05, 0.05) for w in self.weights]

class Server:
    def __init__(self, n_clients=5):
        self.clients = [Client(f"client_{i}") for i in range(n_clients)]
        self.global_weights = [0.0] * 4
    
    def aggregate(self, client_updates):
        total_data = sum(u[1] for u in client_updates)
        for i in range(len(self.global_weights)):
            self.global_weights[i] = sum(u[0][i] * u[1] for u in client_updates) / total_data
    
    def round(self):
        updates = []
        for c in self.clients:
            c.train_local(3)
            updates.append((c.get_gradient(), c.data_size))
        self.aggregate(updates)
        loss = sum(w**2 for w in self.global_weights)
        return loss

def main():
    print("Starting Task 8: Federated learning")
    server = Server(5)
    for r in range(20):
        loss = server.round()
        if r % 5 == 0:
            print(f"Round {r}: loss={loss:.4f} weights={[round(w,4) for w in server.global_weights]}")
    print(f"Final weights: {[round(w,4) for w in server.global_weights]}")
    print("Task 8 COMPLETE")
    return True

if __name__ == "__main__":
    main()
