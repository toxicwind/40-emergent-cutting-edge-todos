#!/usr/bin/env python3
"""Task 37: Emergent data compression with dictionary evolution"""
import random

class AdaptiveDictionary:
    def __init__(self, max_size=16):
        self.max_size = max_size
        self.dict = {}
        self.next_code = 256
    def compress(self, tokens):
        out = []
        for tok in tokens:
            if tok in self.dict:
                out.append(self.dict[tok])
            else:
                out.append(tok)
                if len(self.dict) < self.max_size:
                    self.dict[tok] = self.next_code
                    self.next_code += 1
        return out
    def decompress(self, codes):
        inv = {v:k for k,v in self.dict.items()}
        return [inv.get(c, c) for c in codes]

def main():
    print("Starting Task 37: Emergent data compression")
    d = AdaptiveDictionary(10)
    vocab = ["alpha", "beta", "gamma", "delta", "epsilon"]
    stream = [random.choice(vocab) for _ in range(100)]
    comp = d.compress(stream)
    decomp = d.decompress(comp)
    assert stream == decomp
    orig_bytes = sum(len(s) for s in stream)
    comp_bytes = sum(len(str(c)) if isinstance(c,str) else 2 for c in comp)
    print(f"Original={orig_bytes} bytes, Compressed={comp_bytes} bytes, dict={len(d.dict)}, lossless={stream==decomp}")
    print("Task 37 COMPLETE")
    return True

if __name__ == "__main__": main()
