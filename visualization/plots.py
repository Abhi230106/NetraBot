"""
Visualization Module for Netra Bot Q-Learning Inspection Project.
Generates all 10 required evaluation and training performance graphs.
"""

import os
import matplotlib
matplotlib.use('Agg')  # Headless backend
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import config
from environment.inspection_env import NetraBotInspectionEnv

# Styling configuration
plt.style.use('seaborn-v0_8-whitegrid' if 'seaborn-v0_8-whitegrid' in plt.style.available else 'default')
TITLE_FONT = {'fontsize': 14, 'fontweight': 'bold', 'color': '#1a202c'}
LABEL_FONT = {'fontsize': 12, 'fontweight': 'bold', 'color': '#2d3748'}

def plot_reward_vs_episode(df_history, output_dir=config.FIGURES_DIR):
    """Plot 1: Q-Learning Reward vs Episode with Moving Average Smoothing."""
    plt.figure(figsize=(10, 6), dpi=300)
    episodes = df_history["episode"].values
    rewards = df_history["reward"].values
    
    # Calculate 100-episode moving average
    window = 100
    moving_avg = df_history["reward"].rolling(window=window, min_periods=1).mean().values
    
    plt.plot(episodes, rewards, color='#cbd5e0', alpha=0.5, label='Raw Episode Reward')
    plt.plot(episodes, moving_avg, color='#2b6cb0', linewidth=2.5, label=f'{window}-Episode Moving Avg')
    
    plt.title("Q-Learning Reward vs Episode", **TITLE_FONT, pad=15)
    plt.xlabel("Episode Number", **LABEL_FONT)
    plt.ylabel("Cumulative Reward", **LABEL_FONT)
    plt.grid(True, linestyle='--', alpha=0.6)
    plt.legend(loc='lower right', frameon=True, facecolor='white', framealpha=0.9)
    plt.tight_layout()
    
    filepath = os.path.join(output_dir, "01_q_learning_reward_vs_episode.png")
    plt.savefig(filepath)
    plt.close()

def plot_episode_length_vs_episode(df_history, output_dir=config.FIGURES_DIR):
    """Plot 2: Q-Learning Episode Length vs Episode."""
    plt.figure(figsize=(10, 6), dpi=300)
    episodes = df_history["episode"].values
    steps = df_history["steps"].values
    moving_avg = df_history["steps"].rolling(window=100, min_periods=1).mean().values
    
    plt.plot(episodes, steps, color='#e2e8f0', alpha=0.4, label='Raw Steps per Episode')
    plt.plot(episodes, moving_avg, color='#dd6b20', linewidth=2.5, label='100-Episode Moving Avg Steps')
    
    plt.title("Q-Learning Episode Length (Steps) vs Episode", **TITLE_FONT, pad=15)
    plt.xlabel("Episode Number", **LABEL_FONT)
    plt.ylabel("Inspection Steps per Episode", **LABEL_FONT)
    plt.grid(True, linestyle='--', alpha=0.6)
    plt.legend(loc='upper right', frameon=True, facecolor='white', framealpha=0.9)
    plt.tight_layout()
    
    filepath = os.path.join(output_dir, "02_q_learning_episode_length_vs_episode.png")
    plt.savefig(filepath)
    plt.close()

def plot_epsilon_vs_episode(df_history, output_dir=config.FIGURES_DIR):
    """Plot 3: Q-Learning Epsilon vs Episode."""
    plt.figure(figsize=(10, 6), dpi=300)
    episodes = df_history["episode"].values
    epsilons = df_history["epsilon"].values
    
    plt.plot(episodes, epsilons, color='#805ad5', linewidth=2.5, label='Epsilon (Exploration Rate)')
    
    plt.title("Q-Learning Epsilon (Exploration Rate) vs Episode", **TITLE_FONT, pad=15)
    plt.xlabel("Episode Number", **LABEL_FONT)
    plt.ylabel("Epsilon Value", **LABEL_FONT)
    plt.grid(True, linestyle='--', alpha=0.6)
    plt.legend(loc='upper right', frameon=True, facecolor='white', framealpha=0.9)
    plt.tight_layout()
    
    filepath = os.path.join(output_dir, "03_q_learning_epsilon_vs_episode.png")
    plt.savefig(filepath)
    plt.close()

def plot_comparison_bar(metric_name, fixed_val, rl_val, filename, color_fixed='#e53e3e', color_rl='#38a169', y_label=None, output_dir=config.FIGURES_DIR):
    """Utility function to render comparative bar plots."""
    plt.figure(figsize=(7, 5), dpi=300)
    categories = ['Fixed Policy', 'Q-Learning']
    values = [fixed_val, rl_val]
    colors = [color_fixed, color_rl]
    
    bars = plt.bar(categories, values, color=colors, width=0.45, edgecolor='#2d3748', linewidth=1.2)
    
    for bar in bars:
        height = bar.get_height()
        plt.text(bar.get_x() + bar.get_width()/2., height + (max(values)*0.02 if max(values) > 0 else 0.1),
                 f"{height:.2f}", ha='center', va='bottom', fontsize=11, fontweight='bold')
                 
    plt.title(f"Fixed Policy vs Q-Learning: {metric_name}", **TITLE_FONT, pad=15)
    plt.ylabel(y_label if y_label else metric_name, **LABEL_FONT)
    plt.grid(axis='y', linestyle='--', alpha=0.6)
    plt.tight_layout()
    
    filepath = os.path.join(output_dir, filename)
    plt.savefig(filepath)
    plt.close()

def plot_confusion_matrix(rl_metrics, output_dir=config.FIGURES_DIR):
    """Plot 9: Q-Learning Confusion Matrix."""
    plt.figure(figsize=(7, 6), dpi=300)
    
    tp = rl_metrics["True Positive (Correct PASS)"]
    fn = rl_metrics["False Negative (False FAIL)"]
    tn = rl_metrics["True Negative (Correct FAIL)"]
    fp = rl_metrics["False Positive (False PASS)"]
    
    cm = np.array([[tp, fn], [fp, tn]])
    
    labels = [
        [f"Correct PASS\n(TP: {tp})", f"False FAIL\n(FN: {fn})"],
        [f"False PASS\n(FP: {fp})", f"Correct FAIL\n(TN: {tn})"]
    ]
    
    plt.imshow(cm, interpolation='nearest', cmap=plt.cm.Blues)
    plt.title("Q-Learning Inspection Confusion Matrix", **TITLE_FONT, pad=15)
    plt.colorbar()
    
    tick_marks = np.arange(2)
    plt.xticks(tick_marks, ['Actual Good', 'Actual Defective'], **LABEL_FONT)
    plt.yticks(tick_marks, ['Actual Good', 'Actual Defective'], **LABEL_FONT)
    
    for i in range(2):
        for j in range(2):
            color = "white" if cm[i, j] > np.max(cm)/2 else "black"
            plt.text(j, i, labels[i][j], horizontalalignment="center", verticalalignment="center",
                     color=color, fontsize=12, fontweight='bold')
                     
    plt.ylabel("True Component Ground Truth", **LABEL_FONT)
    plt.xlabel("Predicted Inspection Decision", **LABEL_FONT)
    plt.tight_layout()
    
    filepath = os.path.join(output_dir, "09_q_learning_confusion_matrix.png")
    plt.savefig(filepath)
    plt.close()

def plot_q_value_heatmap(agent, output_dir=config.FIGURES_DIR):
    """Plot 10: Q-Value Distribution Heatmap for Representative Inspection States."""
    plt.figure(figsize=(11, 7), dpi=300)
    
    # Select 8 key representative states
    sample_states = [
        (0, 2, 0, 0, 0),  # Clearly Good, High Conf, Initial
        (2, 2, 2, 0, 0),  # Clearly Defective, High Conf, Initial
        (1, 1, 1, 0, 0),  # Borderline, Med Conf, Initial
        (1, 1, 2, 0, 0),  # Borderline, High Defect Risk, Initial
        (2, 0, 0, 1, 0),  # Poor Alignment, Initial
        (0, 1, 1, 0, 0),  # Hidden surface defect
        (0, 2, 0, 0, 1),  # Good, Basic Done
        (1, 2, 2, 0, 2)   # Defective, Detailed Done
    ]
    
    state_indices = [NetraBotInspectionEnv.state_to_index(s) for s in sample_states]
    q_subtable = agent.q_table[state_indices]
    
    state_labels = [
        "1. Good, High Conf",
        "2. Defective, High Conf",
        "3. Borderline Good",
        "4. Borderline High Risk",
        "5. Poor Alignment Error",
        "6. Surface Defect",
        "7. Good (Basic Done)",
        "8. Defective (Detailed Done)"
    ]
    
    action_labels = [config.ACTION_NAMES[a] for a in range(6)]
    
    plt.imshow(q_subtable, aspect='auto', cmap='viridis')
    plt.title("Q-Value Action Selection Heatmap across Representative Inspection States", **TITLE_FONT, pad=15)
    plt.colorbar(label='Learned Q-Value')
    
    plt.xticks(np.arange(6), action_labels, rotation=30, ha='right', **LABEL_FONT)
    plt.yticks(np.arange(len(state_labels)), state_labels, **LABEL_FONT)
    
    for i in range(len(state_labels)):
        for j in range(6):
            val = q_subtable[i, j]
            color = "white" if val < np.mean(q_subtable) else "black"
            plt.text(j, i, f"{val:.1f}", ha='center', va='center', color=color, fontsize=10, fontweight='bold')
            
    plt.tight_layout()
    filepath = os.path.join(output_dir, "10_q_value_action_heatmap.png")
    plt.savefig(filepath)
    plt.close()

def generate_all_plots(df_history, fixed_metrics, rl_metrics, agent):
    """
    Generate and save all 10 required visualization plots.
    """
    print("[*] Generating 10 Required Visualizations...")
    
    # Plots 1-3: Training History
    plot_reward_vs_episode(df_history)
    plot_episode_length_vs_episode(df_history)
    plot_epsilon_vs_episode(df_history)
    
    # Plots 4-8: Policy Performance Comparisons
    plot_comparison_bar("Accuracy", fixed_metrics["Accuracy (%)"], rl_metrics["Accuracy (%)"],
                        "04_fixed_vs_q_learning_accuracy.png", y_label="Accuracy (%)")
                        
    plot_comparison_bar("False PASS Rate", fixed_metrics["False PASS Rate (%)"], rl_metrics["False PASS Rate (%)"],
                        "05_fixed_vs_q_learning_false_pass_rate.png", color_fixed='#e53e3e', color_rl='#38a169', y_label="False PASS Rate (%)")
                        
    plot_comparison_bar("False FAIL Rate", fixed_metrics["False FAIL Rate (%)"], rl_metrics["False FAIL Rate (%)"],
                        "06_fixed_vs_q_learning_false_fail_rate.png", color_fixed='#dd6b20', color_rl='#319795', y_label="False FAIL Rate (%)")
                        
    plot_comparison_bar("Average Inspection Steps", fixed_metrics["Average Steps"], rl_metrics["Average Steps"],
                        "07_fixed_vs_q_learning_avg_steps.png", color_fixed='#e53e3e', color_rl='#3182ce', y_label="Steps per Episode")
                        
    plot_comparison_bar("Average Inspection Cost", fixed_metrics["Average Inspection Cost"], rl_metrics["Average Inspection Cost"],
                        "08_fixed_vs_q_learning_avg_cost.png", color_fixed='#d69e2e', color_rl='#805ad5', y_label="Cost per Episode")
                        
    # Plot 9: Confusion Matrix
    plot_confusion_matrix(rl_metrics)
    
    # Plot 10: Q-Value Heatmap
    plot_q_value_heatmap(agent)
    
    print("[+] All 10 plots successfully saved in results/figures/")
