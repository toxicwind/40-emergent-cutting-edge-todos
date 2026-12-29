#!/usr/bin/env python3
"""Task 16: Emergent pattern recognition with unsupervised clustering"""
import random
import math

class KMeans:
    def __init__(self, k=3, max_iter=100):
        self.k = k
        self.max_iter = max_iter
        self.centroids = []
    
    def fit(self, data):
        # Initialize centroids randomly
        self.centroids = random.sample(data, self.k)
        for _ in range(self.max_iter):
            # Assign clusters
            clusters = [[] for _ in range(self.k)]
            for point in data:
                dists = [sum((p-c)**2 for p,c in zip(point, cen)) for cen in self.centroids]
                clusters[dists.index(min(dists))].append(point)
            # Update centroids
            new_centroids = []
            for c in clusters:
                if c:
                    new_centroids.append([sum(p[i] for p in c)/len(c) for i in range(len(c[0]))])
                else:
                    new_centroids.append(random.choice(data))
            if new_centroids == self.centroids:
                break
            self.centroids = new_centroids
        return clusters
    
    def predict(self, point):
        dists = [sum((p-c)**2 for p,c in zip(point, cen)) for cen in self.centroids]
        return dists.index(min(dists))

def main():
    print("Starting Task 16: Emergent pattern recognition")
    # Generate 3 clusters
    data = []
    for _ in range(50):
        data.append([random.gauss(0, 0.5), random.gauss(0, 0.5)])
    for _ in range(50):
        data.append([random.gauss(5, 0.5), random.gauss(5, 0.5)])
    for _ in range(50):
        data.append([random.gauss(10, 0.5), random.gauss(0, 0.5)])
    
    km = KMeans(k=3)
    clusters = km.fit(data)
    print(f"Cluster sizes: {[len(c) for c in clusters]}")
    print(f"Centroids: {[[round(c,2) for c in cen] for cen in km.centroids]}")
    # Test prediction
    test_point = [5.1, 4.9]
    cluster = km.predict(test_point)
    print(f"Test point {test_point} -> cluster {cluster}")
    print("Task 16 COMPLETE")
    return True

if __name__ == "__main__":
    main()
