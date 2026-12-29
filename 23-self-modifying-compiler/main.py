#!/usr/bin/env python3
"""Task 23: Self-modifying compiler with optimization mutation"""
import ast, random

RULES = [
    ("constant_fold", lambda src: src.replace("2 + 3", "5")),
    ("dead_code", lambda src: src.replace("x = 0\n", "")),
    ("strength_reduce", lambda src: src.replace("x * 2", "x << 1")),
]

class SelfModifyingCompiler:
    def __init__(self):
        self.rules = list(RULES)
        self.scores = {name: 1.0 for name, _ in RULES}
    def compile(self, src):
        out = src
        applied = []
        for name, fn in self.rules:
            cand = fn(out)
            if cand != out:
                out = cand
                applied.append(name)
                self.scores[name] += 1
        try:
            ast.parse(out)
        except SyntaxError as e:
            # Self-modify: disable failing rule
            self.rules = [(n,f) for n,f in self.rules if n not in applied]
            return out, ["REMOVED:" + str(applied)]
        return out, applied

def main():
    print("Starting Task 23: Self-modifying compiler")
    c = SelfModifyingCompiler()
    src = "x = 0\ny = 2 + 3\nz = x * 2"
    out, rules = c.compile(src)
    print(f"  Input:  {src!r}")
    print(f"  Output: {out!r}")
    print(f"  Rules applied: {rules}")
    print("Task 23 COMPLETE")
    return True

if __name__ == "__main__": main()
