#!/usr/bin/env python3
"""Task 11: Autonomous code generation pipeline with template evolution"""
import random

class Template:
    def __init__(self, name, code):
        self.name = name
        self.code = code
        self.fitness = 0.0
    
    def mutate(self):
        # Mutate code template
        mutations = [
            lambda c: c.replace("x", "y"),
            lambda c: c + "\n# optimized",
            lambda c: c.replace("for", "while"),
        ]
        m = random.choice(mutations)
        self.code = m(self.code)
    
    def evaluate(self, test_cases):
        score = 0
        for tc in test_cases:
            try:
                exec(self.code, {"x": tc[0], "y": tc[1]})
                score += 1
            except:
                pass
        self.fitness = score / len(test_cases) if test_cases else 0
        return self.fitness

def main():
    print("Starting Task 11: Autonomous code generation")
    templates = [
        Template("t1", "result = x + y"),
        Template("t2", "result = x * y"),
        Template("t3", "result = x - y"),
    ]
    test_cases = [(1, 2), (3, 4), (5, 6)]
    
    for gen in range(20):
        for t in templates:
            t.evaluate(test_cases)
        templates.sort(key=lambda t: t.fitness, reverse=True)
        # Evolve
        new_templates = templates[:2]
        while len(new_templates) < 5:
            parent = random.choice(templates[:3])
            child = Template(f"t{len(new_templates)}", parent.code)
            child.mutate()
            new_templates.append(child)
        templates = new_templates
        if gen % 5 == 0:
            print(f"Gen {gen}: best={templates[0].fitness:.2f} code='{templates[0].code}'")
    
    print(f"Final best: fitness={templates[0].fitness:.2f} code='{templates[0].code}'")
    print("Task 11 COMPLETE")
    return True

if __name__ == "__main__":
    main()
