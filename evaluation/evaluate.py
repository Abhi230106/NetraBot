"""
Evaluation Module for Netra Bot Inspection System.
Evaluates Q-Learning Agent and Fixed Inspection Baseline on unseen test scenarios.
"""

import numpy as np
import pandas as pd
import os
import config
from environment.inspection_env import NetraBotInspectionEnv
from baseline.fixed_policy import FixedInspectionPolicy

def evaluate_policy(policy, is_rl=True, num_episodes=config.NUM_EVAL_EPISODES, seed=config.RANDOM_SEED):
    """
    Evaluate a policy (Q-Learning Agent or Fixed Policy Baseline) on test scenarios.
    
    Returns:
        metrics (dict): Comprehensive evaluation metrics dictionary
        df_episodes (pd.DataFrame): Per-episode metrics
    """
    env = NetraBotInspectionEnv(seed=seed)
    
    records = []
    
    tp, fn, tn, fp = 0, 0, 0, 0
    total_rewards = []
    total_steps = []
    total_costs = []
    
    eval_base_seed = seed + 10000
    
    for ep in range(1, num_episodes + 1):
        state_idx = env.reset(seed=eval_base_seed + ep)
        ground_truth = env.ground_truth  # 0: TRUE_GOOD, 1: TRUE_DEFECTIVE
        done = False
        
        ep_reward = 0.0
        ep_steps = 0
        ep_cost = 0.0
        final_decision = None
        
        while not done:
            if is_rl:
                action = policy.choose_action(state_idx, evaluation=True)
            else:
                action = policy.choose_action(state_idx)
                
            if action in [0, 1, 2, 3]:
                ep_cost += abs(config.ACTION_COSTS[action])
                
            next_state_idx, reward, done, info = env.step(action)
            state_idx = next_state_idx
            ep_reward += reward
            ep_steps += 1
            
            if done:
                final_decision = info.get("decision", "NONE")
                outcome = info.get("outcome", "UNKNOWN")

        # Confusion Matrix Categorization
        if ground_truth == 0:  # TRUE_GOOD
            if final_decision == "PASS":
                tp += 1
                is_correct = True
            else:
                fn += 1
                is_correct = False
        else:  # TRUE_DEFECTIVE
            if final_decision == "FAIL" or outcome == "MAX_STEPS_EXCEEDED":
                tn += 1
                is_correct = True
            else:
                fp += 1
                is_correct = False
                
        total_rewards.append(ep_reward)
        total_steps.append(ep_steps)
        total_costs.append(ep_cost)
        
        records.append({
            "episode": ep,
            "ground_truth": "TRUE_GOOD" if ground_truth == 0 else "TRUE_DEFECTIVE",
            "decision": final_decision,
            "is_correct": is_correct,
            "reward": ep_reward,
            "steps": ep_steps,
            "inspection_cost": ep_cost
        })
        
    df_episodes = pd.DataFrame(records)
    
    total_good = tp + fn
    total_defective = tn + fp
    total_all = total_good + total_defective
    
    accuracy = ((tp + tn) / total_all) * 100.0 if total_all > 0 else 0.0
    correct_pass_rate = (tp / total_good) * 100.0 if total_good > 0 else 0.0
    correct_fail_rate = (tn / total_defective) * 100.0 if total_defective > 0 else 0.0
    false_pass_rate = (fp / total_defective) * 100.0 if total_defective > 0 else 0.0
    false_fail_rate = (fn / total_good) * 100.0 if total_good > 0 else 0.0
    
    avg_reward = float(np.mean(total_rewards))
    avg_steps = float(np.mean(total_steps))
    avg_cost = float(np.mean(total_costs))
    
    metrics = {
        "Accuracy (%)": round(accuracy, 2),
        "Correct PASS Rate (%)": round(correct_pass_rate, 2),
        "Correct FAIL Rate (%)": round(correct_fail_rate, 2),
        "False PASS Rate (%)": round(false_pass_rate, 2),
        "False FAIL Rate (%)": round(false_fail_rate, 2),
        "Average Reward": round(avg_reward, 2),
        "Average Steps": round(avg_steps, 2),
        "Average Inspection Cost": round(avg_cost, 2),
        "Success Rate (%)": round(accuracy, 2),
        "True Positive (Correct PASS)": tp,
        "False Negative (False FAIL)": fn,
        "True Negative (Correct FAIL)": tn,
        "False Positive (False PASS)": fp
    }
    
    return metrics, df_episodes

def evaluate_agent(agent, num_episodes=config.NUM_EVAL_EPISODES, seed=config.RANDOM_SEED):
    """Wrapper to evaluate Q-Learning Agent."""
    return evaluate_policy(agent, is_rl=True, num_episodes=num_episodes, seed=seed)

def evaluate_baseline(num_episodes=config.NUM_EVAL_EPISODES, seed=config.RANDOM_SEED):
    """Wrapper to evaluate Fixed Inspection Policy Baseline."""
    baseline = FixedInspectionPolicy()
    return evaluate_policy(baseline, is_rl=False, num_episodes=num_episodes, seed=seed)

def compare_policies(agent_metrics, baseline_metrics):
    """
    Generate comparative Markdown and CSV tables.
    """
    comparison_keys = [
        "Accuracy (%)",
        "Correct PASS Rate (%)",
        "Correct FAIL Rate (%)",
        "False PASS Rate (%)",
        "False FAIL Rate (%)",
        "Average Reward",
        "Average Steps",
        "Average Inspection Cost",
        "Success Rate (%)"
    ]
    
    table_data = []
    for key in comparison_keys:
        table_data.append({
            "Metric": key,
            "Fixed Policy": baseline_metrics.get(key, 0.0),
            "Q-Learning": agent_metrics.get(key, 0.0)
        })
        
    df_comparison = pd.DataFrame(table_data)
    
    # Save CSV
    csv_path = os.path.join(config.TABLES_DIR, "comparison_results.csv")
    df_comparison.to_csv(csv_path, index=False)
    
    # Save Markdown table
    md_path = os.path.join(config.TABLES_DIR, "comparison_results.md")
    with open(md_path, "w") as f:
        f.write("# Inspection Policy Performance Comparison\n\n")
        f.write(df_comparison.to_markdown(index=False))
        f.write("\n")
        
    return df_comparison
