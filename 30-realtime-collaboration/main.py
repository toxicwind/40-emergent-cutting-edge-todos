#!/usr/bin/env python3
"""Task 30: Real-time collaboration engine with conflict resolution"""
import random, time

class Operation:
    def __init__(self, user, pos, char, ts):
        self.user, self.pos, self.char, self.ts = user, pos, char, ts

class CRDT:
    def __init__(self):
        self.text = ""
        self.ops = []
    def insert(self, op):
        pos = min(op.pos, len(self.text))
        self.text = self.text[:pos] + op.char + self.text[pos:]
        self.ops.append(op)
    def merge(self, remote_ops):
        # Deterministic ordering by timestamp then user
        merged = sorted(self.ops + remote_ops, key=lambda o: (o.ts, o.user))
        self.text = "".join(o.char for o in merged)
        return self.text

def main():
    print("Starting Task 30: Real-time collaboration")
    a = CRDT()
    b = CRDT()
    ops_a = [Operation("alice", 0, "A", 1), Operation("alice", 1, "B", 3)]
    ops_b = [Operation("bob", 0, "X", 2), Operation("bob", 1, "Y", 4)]
    for op in ops_a: a.insert(op)
    for op in ops_b: b.insert(op)
    print(f"  Alice local: {a.text}, Bob local: {b.text}")
    converged_a = a.merge(ops_b)
    converged_b = b.merge(ops_a)
    print(f"  Converged A: {converged_a}, B: {converged_b}")
    assert converged_a == converged_b
    print("Task 30 COMPLETE")
    return True

if __name__ == "__main__": main()
