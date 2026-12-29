#!/usr/bin/env python3
"""Task 13: Predictive maintenance system with failure forecasting"""
import random
import math

class Equipment:
    def __init__(self, eq_id):
        self.id = eq_id
        self.age = random.randint(0, 5)
        self.vibration = random.uniform(0.1, 0.5)
        self.temperature = random.uniform(60, 80)
        self.failure_prob = 0.0
    
    def update(self):
        self.age += 0.1
        self.vibration += random.uniform(-0.02, 0.05)
        self.temperature += random.uniform(-1, 2)
        # Failure probability increases with age and vibration
        self.failure_prob = min(1.0, 0.01 * self.age + 0.5 * self.vibration + 0.001 * (self.temperature - 70))
    
    def predict_failure(self, horizon=10):
        # Simple exponential failure model
        return 1 - math.exp(-self.failure_prob * horizon)

class MaintenanceScheduler:
    def __init__(self, n_eq=8):
        self.equipment = [Equipment(f"eq_{i}") for i in range(n_eq)]
    
    def run(self, steps=100):
        maintenance_count = 0
        failures = 0
        for step in range(steps):
            for eq in self.equipment:
                eq.update()
                fail_prob = eq.predict_failure()
                if fail_prob > 0.7:
                    # Schedule maintenance
                    eq.vibration = random.uniform(0.1, 0.3)
                    eq.temperature = random.uniform(60, 75)
                    eq.failure_prob = 0.0
                    maintenance_count += 1
                if random.random() < eq.failure_prob * 0.1:
                    failures += 1
            if step % 20 == 0:
                avg_prob = sum(e.predict_failure() for e in self.equipment) / len(self.equipment)
                print(f"Step {step}: avg_fail_prob={avg_prob:.3f} maintenance={maintenance_count} failures={failures}")
        print(f"Final: maintenance={maintenance_count} failures={failures}")
        return failures < 5

def main():
    print("Starting Task 13: Predictive maintenance")
    sched = MaintenanceScheduler(8)
    result = sched.run(100)
    print(f"Maintenance {'SUCCESS' if result else 'NEEDS IMPROVEMENT'}")
    print("Task 13 COMPLETE")
    return True

if __name__ == "__main__":
    main()
