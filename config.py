"""
Centralized Configuration for Q-Learning Based Adaptive Inspection Decision System for Netra Bot.
"""

import os

# Base Directories
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
RESULTS_DIR = os.path.join(BASE_DIR, "results")
FIGURES_DIR = os.path.join(RESULTS_DIR, "figures")
TABLES_DIR = os.path.join(RESULTS_DIR, "tables")
Q_TABLE_DIR = os.path.join(RESULTS_DIR, "q_table")
DOCS_DIR = os.path.join(BASE_DIR, "docs")
POSTER_DIR = os.path.join(BASE_DIR, "poster")

# Ensure required directories exist
for d in [RESULTS_DIR, FIGURES_DIR, TABLES_DIR, Q_TABLE_DIR, DOCS_DIR, POSTER_DIR]:
    os.makedirs(d, exist_ok=True)

# Discrete State Space Definitions
DEVIATION_LEVELS = {0: "Within tolerance", 1: "Near tolerance", 2: "Outside tolerance"}
CONFIDENCE_LEVELS = {0: "Low", 1: "Medium", 2: "High"}
DEFECT_PROB_LEVELS = {0: "Low", 1: "Medium", 2: "High"}
ALIGNMENT_LEVELS = {0: "Good", 1: "Poor"}
INSPECTION_STATUS_LEVELS = {0: "Initial", 1: "Basic Done", 2: "Detailed Done"}

# Discrete Action Space Definitions
ACTION_NAMES = {
    0: "Basic Inspection",
    1: "Detailed Inspection",
    2: "Defect Inspection",
    3: "Re-check / Re-capture",
    4: "PASS",
    5: "FAIL"
}

NUM_ACTIONS = len(ACTION_NAMES)

# Reward Function Parameters (Cost-Aware Quality Inspection)
REWARD_CORRECT_PASS = 10.0
REWARD_CORRECT_FAIL = 10.0
PENALTY_FALSE_PASS = -25.0
PENALTY_FALSE_FAIL = -15.0

COST_BASIC_INSPECTION = -2.0
COST_DETAILED_INSPECTION = -2.0
COST_DEFECT_INSPECTION = -3.0
COST_RECHECK = -3.0
PENALTY_MAX_STEPS = -20.0

ACTION_COSTS = {
    0: COST_BASIC_INSPECTION,
    1: COST_DETAILED_INSPECTION,
    2: COST_DEFECT_INSPECTION,
    3: COST_RECHECK,
    4: 0.0,
    5: 0.0
}

# Q-Learning Hyperparameters
ALPHA = 0.1             # Learning Rate
GAMMA = 0.95            # Discount Factor
EPSILON_START = 1.0     # Initial Exploration Rate
EPSILON_MIN = 0.01      # Minimum Exploration Rate
EPSILON_DECAY = 0.9992  # Epsilon Decay Factor per Episode

NUM_TRAIN_EPISODES = 5000
NUM_EVAL_EPISODES = 1000
MAX_STEPS_PER_EPISODE = 6
RANDOM_SEED = 42
