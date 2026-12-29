#!/usr/bin/env python3
"""Task 34: Autonomous monitoring system with alert correlation"""
import random, time

class Alert:
    def __init__(self, source, kind, ts):
        self.source, self.kind, self.ts = source, kind, ts

class Correlator:
    def __init__(self, window=2.0):
        self.window = window
        self.alerts = []
        self.incidents = []
    def ingest(self, alert):
        self.alerts.append(alert)
        related = [a for a in self.alerts[:-1] if abs(a.ts - alert.ts) <= self.window]
        if len(related) >= 2 and alert.kind == "root":
            self.incidents.append((alert.source, len(related)+1))
        # prune
        self.alerts = [a for a in self.alerts if alert.ts - a.ts <= self.window]

def main():
    print("Starting Task 34: Autonomous monitoring")
    c = Correlator(window=1.0)
    t = time.time()
    for i in range(30):
        kind = "root" if i % 5 == 0 else "symptom"
        c.ingest(Alert(f"svc{i%3}", kind, t + i*0.1))
    print(f"Correlated {len(c.incidents)} incidents from 30 alerts")
    print("Sample:", c.incidents[:3])
    print("Task 34 COMPLETE")
    return True

if __name__ == "__main__": main()
