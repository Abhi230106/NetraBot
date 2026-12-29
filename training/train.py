"""
Training Module for Q-Learning Agent.
Executes training loop over multiple episodes, logs training history, and decays epsilon.
"""

import numpy as np
import pandas as pd
import config
from environment.inspection_env import NetraBotInspectionEnv
from agent.q_learning_agent import QLearningAgent

def train_q_learning(num_episodes=config.NUM_TRAIN_EPISODES, seed=config.RANDOM_SEED):
    """
    Train Q-Learning Agent in Netra Bot Inspection Environment.
    
    Returns:
        agent (QLearningAgent): Trained agent with learned Q-Table
        history (pd.DataFrame): Training metrics per episode
    """
    env = NetraBotInspectionEnv(seed=seed)
    agent = QLearningAgent(seed=seed)
    
    history_records = []
    
    print(f"[*] Starting Q-Learning Training for {num_episodes} episodes...")
    
    for ep in range(1, num_episodes + 1):
        # Set deterministic seed per episode for exact reproducibility
        state_idx = env.reset(seed=seed + ep)
        done = False
        
        ep_reward = 0.0
        ep_steps = 0
        ep_inspection_cost = 0.0
        final_outcome = None
        final_decision = None
        
        while not done:
            action = agent.choose_action(state_idx, evaluation=False)
            
            # Track inspection action cost
            if action in [0, 1, 2, 3]:
                ep_inspection_cost += abs(config.ACTION_COSTS[action])
                
            next_state_idx, reward, done, info = env.step(action)
            
            # Perform Q-Learning update step
            agent.update_q_value(state_idx, action, reward, next_state_idx, done)
            
            state_idx = next_state_idx
            ep_reward += reward
            ep_steps += 1
            
            if done:
                final_outcome = info.get("outcome", "UNKNOWN")
                final_decision = info.get("decision", "NONE")

        # Decay exploration rate after episode
        agent.decay_epsilon()
        
        history_records.append({
            "episode": ep,
            "reward": ep_reward,
            "steps": ep_steps,
            "epsilon": agent.epsilon,
            "decision": final_decision,
            "outcome": final_outcome,
            "inspection_cost": ep_inspection_cost,
            "is_correct": final_outcome in ["CORRECT_PASS", "CORRECT_FAIL"]
        })
        
        if ep % 1000 == 0 or ep == num_episodes:
            recent_avg_reward = np.mean([r["reward"] for r in history_records[-100:]])
            recent_accuracy = np.mean([r["is_correct"] for r in history_records[-100:]]) * 100.0
            print(f"Episode {ep:5d}/{num_episodes} | Epsilon: {agent.epsilon:.4f} | "
                  f"Avg Reward (last 100): {recent_avg_reward:6.2f} | Acc: {recent_accuracy:5.1f}%")

    agent.save_q_table()
    df_history = pd.DataFrame(history_records)
    print("[+] Training complete. Q-Table saved successfully.")
    
    return agent, df_history
