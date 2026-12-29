#!/usr/bin/env python3
"""Task 6: Real-time anomaly detection system with statistical thresholds"""
import random
import math

class AnomalyDetector:
    def __init__(self, window=50, threshold=3.0):
        self.window = window
        self.threshold = threshold
        self.data = []
    
    def add(self, value):
        self.data.append(value)
        if len(self.data) > self.window:
            self.data.pop(0)
    
    def is_anomaly(self, value):
        if len(self.data) < 10:
            return False
        mean = sum(self.data) / len(self.data)
        std = math.sqrt(sum((x - mean)**2 for x in self.data) / len(self.data))
        if std == 0:
            return False
        z_score = abs(value - mean) / std
        return z_score > self.threshold

def main():
    print("Starting Task 6: Real-time anomaly detection")
    detector = AnomalyDetector(window=50, threshold=3.0)
    anomalies = 0
    for i in range(200):
        # Normal data with occasional anomalies
        if random.random() < 0.05:
            val = random.uniform(50, 100)  # anomaly
        else:
            val = random.gauss(10, 2)  # normal
        is_anom = detector.is_anomaly(val)
        if is_anom:
            anomalies += 1
            if anomalies <= 5:
                print(f"  Anomaly #{anomalies}: value={val:.2f} at step {i}")
        detector.add(val)
    print(f"Total anomalies detected: {anomalies}/200")
    print("Task 6 COMPLETE")
    return True

if __name__ == "__main__":
    main()
