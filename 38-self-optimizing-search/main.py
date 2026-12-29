#!/usr/bin/env python3
"""Task 38: Self-optimizing search engine with relevance tuning"""
import random

class SearchEngine:
    def __init__(self, docs):
        self.docs = docs
        self.weights = {"title": 1.0, "body": 1.0, "tag": 1.0}
    def search(self, query):
        q = query.lower()
        results = []
        for d in self.docs:
            score = (self.weights["title"] * (q in d["title"].lower())) + \
                    (self.weights["body"] * (q in d["body"].lower())) + \
                    (self.weights["tag"] * (q in d["tag"].lower()))
            if score > 0: results.append((score, d["id"]))
        return sorted(results, reverse=True)
    def tune(self, query, relevant_id):
        # Boost field that contributed to relevant doc
        for d in self.docs:
            if d["id"] == relevant_id:
                q = query.lower()
                if q in d["title"].lower(): self.weights["title"] += 0.1
                elif q in d["body"].lower(): self.weights["body"] += 0.1
                elif q in d["tag"].lower(): self.weights["tag"] += 0.1

def main():
    print("Starting Task 38: Self-optimizing search engine")
    docs = [
        {"id": 1, "title": "Bun runtime", "body": "fast JavaScript", "tag": "bun"},
        {"id": 2, "title": "Effect guide", "body": "typed effects", "tag": "effect"},
        {"id": 3, "title": "LG TV", "body": "webOS", "tag": "lg"},
    ]
    se = SearchEngine(docs)
    print(f"  Initial search 'effect': {se.search('effect')}")
    for _ in range(10): se.tune("effect", 2)
    print(f"  Weights after feedback: {se.weights}")
    print("Task 38 COMPLETE")
    return True

if __name__ == "__main__": main()
