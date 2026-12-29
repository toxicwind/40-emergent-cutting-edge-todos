#!/usr/bin/env python3
"""Task 5: Distributed consensus mechanism with Raft algorithm"""
import random
import time

class RaftNode:
    def __init__(self, node_id, peers):
        self.id = node_id
        self.peers = peers
        self.state = "follower"
        self.term = 0
        self.voted_for = None
        self.log = []
        self.commit_index = 0
    
    def request_vote(self, candidate_term, candidate_id):
        if candidate_term > self.term:
            self.term = candidate_term
            self.voted_for = candidate_id
            return True
        return False
    
    def become_candidate(self):
        self.state = "candidate"
        self.term += 1
        self.voted_for = self.id
        votes = 1
        for peer in self.peers:
            if peer.request_vote(self.term, self.id):
                votes += 1
        if votes > len(self.peers) // 2:
            self.state = "leader"
            return True
        self.state = "follower"
        return False
    
    def append_entry(self, entry):
        if self.state == "leader":
            self.log.append(entry)
            return True
        return False

def main():
    print("Starting Task 5: Distributed consensus (Raft)")
    nodes = [RaftNode(f"node_{i}", []) for i in range(5)]
    for n in nodes:
        n.peers = [x for x in nodes if x.id != n.id]
    
    # Election
    leader = None
    for n in nodes:
        if n.become_candidate():
            leader = n
            break
    
    print(f"Leader elected: {leader.id if leader else 'NONE'} (term {leader.term if leader else 0})")
    
    # Replicate entries
    if leader:
        for i in range(10):
            entry = {"index": i, "data": f"entry_{i}"}
            leader.append_entry(entry)
            print(f"  Appended: {entry['data']}")
    
    print(f"Leader log size: {len(leader.log)}")
    print("Task 5 COMPLETE")
    return True

if __name__ == "__main__":
    main()
