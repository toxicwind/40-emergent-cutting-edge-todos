#!/usr/bin/env python3
"""Task 14: Adaptive security monitor with threat pattern learning"""
import random

class ThreatDetector:
    def __init__(self):
        self.patterns = {}
        self.threshold = 0.7
    
    def learn_pattern(self, event_type, features):
        if event_type not in self.patterns:
            self.patterns[event_type] = {"count": 0, "avg_features": [0.0]*len(features)}
        p = self.patterns[event_type]
        p["count"] += 1
        for i, f in enumerate(features):
            p["avg_features"][i] = (p["avg_features"][i] * (p["count"]-1) + f) / p["count"]
    
    def score_threat(self, event_type, features):
        if event_type not in self.patterns:
            return 0.5  # unknown
        p = self.patterns[event_type]
        # Cosine similarity to known pattern
        dot = sum(a*b for a,b in zip(p["avg_features"], features))
        norm1 = sum(a**2 for a in p["avg_features"])**0.5
        norm2 = sum(b**2 for b in features)**0.5
        sim = dot / (norm1 * norm2) if norm1 * norm2 > 0 else 0
        return 1 - sim  # higher = more anomalous

def main():
    print("Starting Task 14: Adaptive security monitor")
    detector = ThreatDetector()
    threats = 0
    # Learn normal patterns
    for _ in range(100):
        features = [random.gauss(0, 0.5) for _ in range(5)]
        detector.learn_pattern("login", features)
    
    # Test with mix of normal and anomalous
    for i in range(50):
        if random.random() < 0.2:
            features = [random.uniform(2, 5) for _ in range(5)]  # anomaly
        else:
            features = [random.gauss(0, 0.5) for _ in range(5)]
        score = detector.score_threat("login", features)
        if score > detector.threshold:
            threats += 1
            if threats <= 5:
                print(f"  Threat #{threats}: score={score:.3f}")
    print(f"Total threats detected: {threats}/50")
    print("Task 14 COMPLETE")
    return True

if __name__ == "__main__":
    main()
