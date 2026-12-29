#!/usr/bin/env python3
"""
Self-modifying AI agent prototype using meta-learning loops.
This is a simple demonstration of an agent that can modify its own learning strategy.
"""

import numpy as np
import random
from collections import deque
import copy

class SimpleAgent:
    def __init__(self, learning_rate=0.1, discount_factor=0.99):
        self.q_table = {}  # state -> action -> value
        self.learning_rate = learning_rate
        self.discount_factor = discount_factor
        self.exploration_rate = 1.0
        self.exploration_decay = 0.995
        self.exploration_min = 0.01
        self.step_count = 0
        
    def choose_action(self, state, actions):
        """Choose action using epsilon-greedy strategy"""
        self.step_count += 1
        if random.random() < self.exploration_rate:
            return random.choice(actions)
        else:
            # Get Q-values for all actions, default to 0 if not seen before
            q_values = [self.q_table.get((state, action), 0.0) for action in actions]
            max_q = max(q_values)
            # Find all actions with max Q-value to handle ties
            best_actions = [action for action, q in zip(actions, q_values) if q == max_q]
            return random.choice(best_actions)
    
    def update_q_table(self, state, action, reward, next_state, done):
        """Update Q-table using Bellman equation"""
        key = (state, action)
        current_q = self.q_table.get(key, 0.0)
        
        if done:
            new_q = reward
        else:
            next_q_values = [value for (s, a), value in self.q_table.items() if s == next_state]
            max_next_q = max(next_q_values) if next_q_values else 0.0
            new_q = current_q + self.learning_rate * (reward + self.discount_factor * max_next_q - current_q)
        
        self.q_table[key] = new_q
    
    def learn(self, state, action, reward, next_state, done):
        """Perform learning update"""
        self.update_q_table(state, action, reward, next_state, done)
    
    def self_modify(self):
        """Self-modification mechanism - adjust learning rate based on performance"""
        # Simple self-modification: adjust learning rate based on performance trends
        if self.step_count > 10:
            # Calculate average reward over last 100 steps (simplified)
            recent_rewards = []
            # In a real implementation, we'd track rewards, but for demo we'll just adjust
            if self.exploration_rate > self.exploration_min:
                # Reduce exploration as we learn
                self.exploration_rate = max(self.exploration_min, self.exploration_rate * 0.99)
                # Slightly reduce learning rate to stabilize
                self.learning_rate = max(0.01, self.learning_rate * 0.9)
                # Slightly increase discount factor for long-term thinking
                self.discount_factor = min(0.999, self.discount_factor + 0.001)
                print(f"Self-modification: exploration_rate={self.exploration_rate:.4f}, learning_rate={self.learning_rate:.4f}, discount_factor={self.discount_factor:.4f}")
    
    def reset_exploration(self):
        """Reset exploration rate to start value"""
        self.exploration_rate = 1.0

class Environment:
    """Simple environment for testing the agent"""
    def __init__(self):
        self.states = ['A', 'B', 'C', 'D']
        self.actions = ['left', 'right', 'up', 'down']
        self.rewards = {'A': 1, 'B': 2, 'C': -1, 'D': 0}
        self.transitions = {
            'A': {'left': 'B', 'right': 'A', 'up': 'A', 'down': 'A'},
            'B': {'left': 'A', 'right': 'C', 'up': 'B', 'down': 'B'},
            'C': {'left': 'B', 'right': 'D', 'up': 'C', 'down': 'C'},
            'D': {'left': 'C', 'right': 'D', 'up': 'D', 'down': 'D'}
        }
        self.current_state = 'A'
    
    def step(self, action):
        """Take a step in the environment"""
        if action in self.transitions[self.current_state]:
            next_state = self.transitions[self.current_state][action]
            reward = self.rewards[next_state]
            done = False  # No terminal state in this simple example
            return next_state, reward, next_state, done
        else:
            return self.current_state, 0, self.current_state, True  # Invalid action

def run_episode(agent, env, max_steps=100):
    """Run a single episode"""
    state = env.current_state
    total_reward = 0
    
    for step in range(max_steps):
        actions = env.actions
        action = agent.choose_action(state, actions)
        next_state, reward, _, done = env.step(action)
        
        agent.learn(state, action, reward, next_state, done)
        total_reward += reward
        
        state = next_state
        
        if done:
            break
            
    agent.self_modify()
    return total_reward

def main():
    print("Starting self-modifying AI agent prototype...")
    env = Environment()
    agent = SimpleAgent(learning_rate=0.5, discount_factor=0.9)
    
    # Run multiple episodes to see self-modification in action
    for episode in range(10):
        reward = run_episode(agent, env)
        print(f"Episode {episode+1}: Total reward = {reward}")
        print(f"Exploration rate: {agent.exploration_rate:.4f}, Learning rate: {agent.learning_rate:.4f}")
    
    print("\nFinal Q-table:")
    for (state, action), value in sorted(agent.q_table.items()):
        print(f"  {state} -> {action}: {value:.4f}")

if __name__ == "__main__":
    main()