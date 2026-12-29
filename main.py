"""
Main Orchestration Script for Q-Learning Based Adaptive Inspection Decision System for Netra Bot.

Execution Command:
    python main.py
"""

import os
import sys
import numpy as np
import pandas as pd

# Add current directory to Python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

import config
from environment.inspection_env import NetraBotInspectionEnv
from agent.q_learning_agent import QLearningAgent
from training.train import train_q_learning
from evaluation.evaluate import evaluate_agent, evaluate_baseline, compare_policies
from visualization.plots import generate_all_plots

def run_q_table_analysis(agent):
    """
    Perform Q-Table analysis on representative inspection states for viva demonstration.
    """
    print("\n" + "="*80)
    print("                      Q-TABLE LEARNED POLICY ANALYSIS")
    print("="*80)
    
    sample_states = [
        (0, 2, 0, 0, 0),  # Within tolerance, High confidence, Low defect risk, Good align, Initial
        (2, 2, 2, 0, 0),  # Outside tolerance, High confidence, High defect risk, Good align, Initial
        (1, 1, 1, 0, 0),  # Near tolerance, Med confidence, Med defect risk, Good align, Initial
        (1, 1, 2, 0, 0),  # Near tolerance, Med confidence, High defect risk, Good align, Initial
        (2, 0, 0, 1, 0),  # Outside tolerance (due to poor alignment), Low confidence, Poor align, Initial
        (0, 1, 1, 0, 0),  # Within tolerance, Med confidence, Med defect risk, Good align, Initial
        (0, 2, 0, 0, 1),  # Within tolerance, High confidence, Low defect risk, Good align, Basic Done
        (1, 2, 2, 0, 2)   # Near tolerance, High confidence, High defect risk, Good align, Detailed Done
    ]
    
    analysis_records = []
    
    for state in sample_states:
        idx = NetraBotInspectionEnv.state_to_index(state)
        q_vals = agent.q_table[idx]
        best_action_idx = int(np.argmax(q_vals))
        best_q_val = float(q_vals[best_action_idx])
        best_action_name = config.ACTION_NAMES[best_action_idx]
        state_desc = NetraBotInspectionEnv.get_state_description(state)
        
        analysis_records.append({
            "State Tuple": str(state),
            "State Description": state_desc,
            "Best Learned Action": best_action_name,
            "Q-Value": round(best_q_val, 2)
        })
        
    df_q_analysis = pd.DataFrame(analysis_records)
    
    # Save CSV and Markdown
    csv_path = os.path.join(config.TABLES_DIR, "q_table_analysis.csv")
    md_path = os.path.join(config.TABLES_DIR, "q_table_analysis.md")
    
    df_q_analysis.to_csv(csv_path, index=False)
    with open(md_path, "w") as f:
        f.write("# Q-Table Representative Policy Analysis\n\n")
        f.write(df_q_analysis.to_markdown(index=False))
        f.write("\n")
        
    print(df_q_analysis[["State Tuple", "Best Learned Action", "Q-Value"]].to_string(index=False))
    print("\n[+] Q-table analysis saved to results/tables/q_table_analysis.csv")
    return df_q_analysis

def main():
    print("================================================================================")
    print("      Q-LEARNING BASED ADAPTIVE INSPECTION DECISION SYSTEM FOR NETRA BOT       ")
    print("================================================================================")
    
    # Step 1: Train Q-Learning Agent
    agent, df_history = train_q_learning(
        num_episodes=config.NUM_TRAIN_EPISODES,
        seed=config.RANDOM_SEED
    )
    
    # Save training history CSV
    df_history.to_csv(os.path.join(config.TABLES_DIR, "training_history.csv"), index=False)
    
    # Step 2: Evaluate Trained Q-Learning Agent
    print("\n[*] Evaluating Q-Learning Policy on 1,000 test scenarios...")
    rl_metrics, df_rl_episodes = evaluate_agent(
        agent,
        num_episodes=config.NUM_EVAL_EPISODES,
        seed=config.RANDOM_SEED
    )
    
    # Step 3: Evaluate Fixed Inspection Baseline Policy
    print("[*] Evaluating Fixed Inspection Policy Baseline on identical test scenarios...")
    fixed_metrics, df_fixed_episodes = evaluate_baseline(
        num_episodes=config.NUM_EVAL_EPISODES,
        seed=config.RANDOM_SEED
    )
    
    # Step 4: Compare Policies
    df_comparison = compare_policies(rl_metrics, fixed_metrics)
    
    print("\n" + "="*80)
    print("                        EXPERIMENTAL EVALUATION RESULTS")
    print("="*80)
    print(df_comparison.to_string(index=False))
    print("="*80)
    
    # Step 5: Generate 10 Visualizations
    generate_all_plots(df_history, fixed_metrics, rl_metrics, agent)
    
    # Step 6: Perform Q-Table Analysis for Viva Demonstration
    run_q_table_analysis(agent)
    
    print("\n================================================================================")
    print("  [SUCCESS] All execution steps completed. Results, graphs & tables saved.      ")
    print("================================================================================")

if __name__ == "__main__":
    main()
