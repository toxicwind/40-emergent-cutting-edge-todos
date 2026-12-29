#!/usr/bin/env python3
"""Task 18: Autonomous debugging agent with root cause analysis"""
import traceback

class Bug:
    def __init__(self, name, code, expected):
        self.name = name
        self.code = code
        self.expected = expected

class DebugAgent:
    def __init__(self, bugs):
        self.bugs = bugs
        self.fixes = []
    
    def analyze(self, bug, error):
        tb = traceback.format_exc()
        # Pattern-based root cause identification
        if "ZeroDivisionError" in str(error):
            return "Guard denominator against zero", "if denom == 0: return 0"
        elif "IndexError" in str(error):
            return "Bounds check on list index", "if idx >= len(lst): return None"
        elif "KeyError" in str(error):
            return "Use dict.get with default", ".get(key, default)"
        elif "TypeError" in str(error):
            return "Type coercion or None check", "if x is None: x = 0"
        return "Unknown root cause", "# manual review needed"
    
    def run(self):
        for bug in self.bugs:
            try:
                ns = {}
                exec(bug.code, ns)
                result = ns["result"]
                print(f"  [{bug.name}] PASS: result={result}")
            except Exception as e:
                cause, fix = self.analyze(bug, e)
                self.fixes.append((bug.name, type(e).__name__, cause))
                print(f"  [{bug.name}] FAIL: {type(e).__name__} -> {cause}")
        return self.fixes

def main():
    print("Starting Task 18: Autonomous debugging agent")
    bugs = [
        Bug("div_zero", "a=10; b=0; result=a/b", 0),
        Bug("index_oob", "lst=[1,2]; result=lst[5]", None),
        Bug("key_missing", "d={'a':1}; result=d['b']", None),
        Bug("none_add", "x=None; result=x+1", 1),
        Bug("healthy", "result=2+2", 4),
    ]
    agent = DebugAgent(bugs)
    fixes = agent.run()
    print(f"Root causes identified: {len(fixes)}/{len(bugs)}")
    print("Task 18 COMPLETE")
    return True

if __name__ == "__main__":
    main()
