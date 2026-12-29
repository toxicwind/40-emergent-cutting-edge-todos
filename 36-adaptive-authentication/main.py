#!/usr/bin/env python3
"""Task 36: Adaptive authentication system with risk scoring"""
import random

class RiskEngine:
    def __init__(self):
        self.factors = {"new_device": 0.3, "odd_hour": 0.2, "foreign_ip": 0.4, "impossible_travel": 0.5}
        self.baseline = 0.1
    def score(self, signals):
        return min(1.0, self.baseline + sum(self.factors.get(s, 0) for s in signals))
    def require_mfa(self, signals, threshold=0.5):
        score = self.score(signals)
        return score >= threshold, score

def main():
    print("Starting Task 36: Adaptive authentication")
    e = RiskEngine()
    for signals in [[], ["new_device"], ["new_device", "foreign_ip"], ["odd_hour", "impossible_travel"]]:
        mfa, score = e.require_mfa(signals)
        print(f"  signals={signals} -> risk={score:.2f} MFA={'REQUIRED' if mfa else 'NOT REQUIRED'}")
    print("Task 36 COMPLETE")
    return True

if __name__ == "__main__": main()
