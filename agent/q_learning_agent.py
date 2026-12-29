"""
Tabular Q-Learning Agent Implementation for Netra Bot Adaptive Inspection.
Explicitly implements standard Q-Learning with Epsilon-Greedy Exploration.
"""

import numpy as np
import os
import config

class QLearningAgent:
    """
    Tabular Q-Learning Agent.
    
    Q-Learning Update Rule:
    Q(s, a) <- Q(s, a) + alpha * [r + gamma * max_a' Q(s', a') - Q(s, a)]
    """

    def __init__(
        self,
        num_states=162,
        num_actions=6,
        alpha=config.ALPHA,
        gamma=config.GAMMA,
        epsilon_start=config.EPSILON_START,
        epsilon_min=config.EPSILON_MIN,
        epsilon_decay=config.EPSILON_DECAY,
        seed=config.RANDOM_SEED
    ):
        self.num_states = num_states
        self.num_actions = num_actions
        self.alpha = alpha
        self.gamma = gamma
        self.epsilon = epsilon_start
        self.epsilon_min = epsilon_min
        self.epsilon_decay = epsilon_decay
        self.rng = np.random.RandomState(seed)
        
        # Explicit Q-Table: Shape (num_states, num_actions)
        self.q_table = self.initialize_q_table()

    def initialize_q_table(self):
        """Initialize the Q-table with zeros."""
        return np.zeros((self.num_states, self.num_actions), dtype=np.float64)

    def choose_action(self, state_index, evaluation=False):
        """
        Choose an action using Epsilon-Greedy Policy (or Pure Greedy during Evaluation).
        
        Args:
            state_index (int): State index [0, 161]
            evaluation (bool): If True, use pure greedy selection (epsilon = 0)
            
        Returns:
            int: Selected action index [0, 5]
        """
        if not evaluation and self.rng.rand() < self.epsilon:
            # Exploration: Choose random action
            return self.rng.choice(self.num_actions)
        else:
            # Exploitation: Choose action with maximum Q-value for current state
            # Break ties randomly to avoid bias towards action 0
            q_values = self.q_table[state_index]
            max_q = np.max(q_values)
            best_actions = np.where(q_values == max_q)[0]
            return self.rng.choice(best_actions)

    def update_q_value(self, state_index, action_index, reward, next_state_index, done):
        """
        Perform Q-learning temporal difference update step.
        
        Q(s,a) <- Q(s,a) + alpha * [reward + gamma * max_a' Q(s',a') - Q(s,a)]
        """
        current_q = self.q_table[state_index, action_index]
        
        if done:
            target_q = reward
        else:
            max_next_q = np.max(self.q_table[next_state_index])
            target_q = reward + self.gamma * max_next_q
            
        td_error = target_q - current_q
        self.q_table[state_index, action_index] += self.alpha * td_error
        
        return td_error

    def decay_epsilon(self):
        """Decay epsilon value after each episode down to epsilon_min."""
        self.epsilon = max(self.epsilon_min, self.epsilon * self.epsilon_decay)

    def save_q_table(self, filepath=None):
        """Save Q-table to disk as a .npy file."""
        if filepath is None:
            filepath = os.path.join(config.Q_TABLE_DIR, "q_table.npy")
        np.save(filepath, self.q_table)

    def load_q_table(self, filepath=None):
        """Load Q-table from disk."""
        if filepath is None:
            filepath = os.path.join(config.Q_TABLE_DIR, "q_table.npy")
        self.q_table = np.load(filepath)
