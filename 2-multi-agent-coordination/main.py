#!/usr/bin/env python3
"""Task 2: Multi-agent coordination protocol with message passing and consensus"""
import random
import time
import json

class Agent:
    def __init__(self, agent_id):
        self.id = agent_id
        self.inbox = []
        self.state = {"value": None, "confidence": 0.0}
    
    def send(self, target, msg):
        target.inbox.append({"from": self.id, "msg": msg, "ts": time.time()})
    
    def process_inbox(self):
        for m in self.inbox:
            if m["msg"].get("type") == "proposal":
                self.state["value"] = m["msg"]["value"]
                self.state["confidence"] = m["msg"].get("confidence", 0.5)
        self.inbox.clear()
    
    def propose(self, value):
        return {"type": "proposal", "value": value, "confidence": random.uniform(0.5, 1.0)}

class Coordinator:
    def __init__(self, n_agents=5):
        self.agents = [Agent(f"agent_{i}") for i in range(n_agents)]
        self.consensus_value = None
    
    def round(self):
        # Each agent proposes a value
        proposals = []
        for a in self.agents:
            val = random.choice([10, 20, 30, 40, 50])
            prop = a.propose(val)
            proposals.append((a.id, prop))
        
        # Broadcast all proposals
        for a in self.agents:
            for other in self.agents:
                if other.id != a.id:
                    a.send(other, proposals[0][1])
        
        # Process
        for a in self.agents:
            a.process_inbox()
        
        # Consensus: majority vote
        values = [a.state["value"] for a in self.agents if a.state["value"] is not None]
        if values:
            from collections import Counter
            self.consensus_value = Counter(values).most_common(1)[0][0]
        
        return self.consensus_value

def main():
    print("Starting Task 2: Multi-agent coordination protocol")
    coord = Coordinator(n_agents=5)
    for i in range(10):
        cv = coord.round()
        print(f"Round {i+1}: Consensus value = {cv}")
    print(f"Final consensus: {coord.consensus_value}")
    print("Task 2 COMPLETE")
    return True

if __name__ == "__main__":
    main()
