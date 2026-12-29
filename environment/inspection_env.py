"""
Simulated Netra Bot Quality Inspection Environment for Reinforcement Learning.

Provides a cost-aware sequential visual inspection simulator with discrete state
and action spaces designed specifically for tabular Q-Learning.
"""

import numpy as np
import config

class NetraBotInspectionEnv:
    """
    Simulated Netra Bot Inspection Environment.
    
    State Representation:
    Tuple: (deviation, confidence, defect_probability, alignment, inspection_status)
    - deviation: 0 (Within tolerance), 1 (Near tolerance), 2 (Outside tolerance)
    - confidence: 0 (Low), 1 (Medium), 2 (High)
    - defect_probability: 0 (Low), 1 (Medium), 2 (High)
    - alignment: 0 (Good), 1 (Poor)
    - inspection_status: 0 (Initial), 1 (Basic Done), 2 (Detailed Done)

    Action Representation:
    0 = Basic Inspection
    1 = Detailed Inspection
    2 = Defect Inspection
    3 = Re-check / Re-capture
    4 = PASS
    5 = FAIL
    """

    def __init__(self, seed=None):
        self.num_states = 3 * 3 * 3 * 2 * 3  # 162 states
        self.num_actions = config.NUM_ACTIONS
        self.rng = np.random.RandomState(seed if seed is not None else config.RANDOM_SEED)
        self.current_state = None
        self.ground_truth = None  # 0: TRUE_GOOD, 1: TRUE_DEFECTIVE
        self.step_count = 0
        self.max_steps = config.MAX_STEPS_PER_EPISODE
        
    @staticmethod
    def state_to_index(state_tuple):
        """Map state tuple (dev, conf, defect, align, status) to integer index [0, 161]."""
        dev, conf, defect, align, status = state_tuple
        return (dev * 54) + (conf * 18) + (defect * 6) + (align * 3) + status

    @staticmethod
    def index_to_state(index):
        """Map integer index [0, 161] back to state tuple (dev, conf, defect, align, status)."""
        dev = index // 54
        rem1 = index % 54
        conf = rem1 // 18
        rem2 = rem1 % 18
        defect = rem2 // 6
        rem3 = rem2 % 6
        align = rem3 // 3
        status = rem3 % 3
        return (dev, conf, defect, align, status)

    @staticmethod
    def get_state_description(state_tuple):
        """Return human-readable string representation of a state tuple."""
        dev, conf, defect, align, status = state_tuple
        return (
            f"Dev: {config.DEVIATION_LEVELS[dev]} | "
            f"Conf: {config.CONFIDENCE_LEVELS[conf]} | "
            f"DefectRisk: {config.DEFECT_PROB_LEVELS[defect]} | "
            f"Align: {config.ALIGNMENT_LEVELS[align]} | "
            f"Status: {config.INSPECTION_STATUS_LEVELS[status]}"
        )

    def reset(self, seed=None):
        """
        Reset environment and sample a new inspection scenario.
        Returns initial discrete state index.
        """
        if seed is not None:
            self.rng = np.random.RandomState(seed)

        self.step_count = 0
        
        # Scenario sampling probabilities
        scenario_type = self.rng.choice(
            [0, 1, 2, 3, 4, 5, 6],
            p=[0.25, 0.20, 0.15, 0.15, 0.10, 0.10, 0.05]
        )

        if scenario_type == 0:
            # Clearly Good Component
            self.ground_truth = 0  # TRUE_GOOD
            dev, conf, defect, align, status = 0, 2, 0, 0, 0

        elif scenario_type == 1:
            # Clearly Defective Component
            self.ground_truth = 1  # TRUE_DEFECTIVE
            dev, conf, defect, align, status = 2, 2, 2, 0, 0

        elif scenario_type == 2:
            # Borderline Good Component (Near tolerance, moderate uncertainty)
            self.ground_truth = 0  # TRUE_GOOD
            dev, conf, defect, align, status = 1, 1, 1, 0, 0

        elif scenario_type == 3:
            # Borderline Defective Component (Near tolerance, high defect probability)
            self.ground_truth = 1  # TRUE_DEFECTIVE
            dev, conf, defect, align, status = 1, 1, 2, 0, 0

        elif scenario_type == 4:
            # Low Confidence Initial Capture
            self.ground_truth = self.rng.choice([0, 1], p=[0.6, 0.4])
            dev = 1 if self.ground_truth == 1 else 0
            conf, defect, align, status = 0, 1, 0, 0

        elif scenario_type == 5:
            # Poor Alignment Error (Misalignment causes false deviation readings)
            self.ground_truth = 0  # TRUE_GOOD component misaligned
            dev, conf, defect, align, status = 2, 0, 0, 1, 0

        else:
            # Localized Surface Stitching Defect (Normal dimensions, surface flaw)
            self.ground_truth = 1  # TRUE_DEFECTIVE
            dev, conf, defect, align, status = 0, 1, 1, 0, 0

        self.current_state = (dev, conf, defect, align, status)
        return self.state_to_index(self.current_state)

    def step(self, action):
        """
        Execute an action in the environment.
        
        Returns:
            next_state_index (int), reward (float), done (bool), info (dict)
        """
        self.step_count += 1
        dev, conf, defect, align, status = self.current_state
        done = False
        reward = config.ACTION_COSTS[action]
        info = {
            "action_name": config.ACTION_NAMES[action],
            "ground_truth": "TRUE_GOOD" if self.ground_truth == 0 else "TRUE_DEFECTIVE",
            "decision": None
        }

        # Terminal Decisions
        if action == 4:  # PASS
            done = True
            info["decision"] = "PASS"
            if self.ground_truth == 0:
                reward = config.REWARD_CORRECT_PASS
                info["outcome"] = "CORRECT_PASS"
            else:
                reward = config.PENALTY_FALSE_PASS
                info["outcome"] = "FALSE_PASS"

        elif action == 5:  # FAIL
            done = True
            info["decision"] = "FAIL"
            if self.ground_truth == 1:
                reward = config.REWARD_CORRECT_FAIL
                info["outcome"] = "CORRECT_FAIL"
            else:
                reward = config.PENALTY_FALSE_FAIL
                info["outcome"] = "FALSE_FAIL"

        # Information-Gathering / Inspection Actions
        elif action == 0:  # Basic Inspection
            status = max(status, 1)
            conf = min(conf + 1, 2)
            if align == 0:
                if self.ground_truth == 0:
                    dev = 0 if self.rng.rand() < 0.8 else 1
                else:
                    dev = 2 if self.rng.rand() < 0.8 else 1
            info["outcome"] = "BASIC_INSPECTION_DONE"

        elif action == 1:  # Detailed Inspection
            status = 2
            conf = 2  # High confidence
            if self.ground_truth == 0:
                dev = 0
                defect = min(defect, 1)
            else:
                dev = 2
                defect = 2
            info["outcome"] = "DETAILED_INSPECTION_DONE"

        elif action == 2:  # Defect Inspection
            conf = max(conf, 2)
            if self.ground_truth == 1:
                defect = 2  # Uncovers defect clearly
            else:
                defect = 0  # Confirms no defect
            info["outcome"] = "DEFECT_INSPECTION_DONE"

        elif action == 3:  # Re-check / Re-capture
            if align == 1:
                align = 0  # Realignment successful
                if self.ground_truth == 0:
                    dev = 0  # Clears false deviation caused by alignment
                    defect = 0
                conf = max(conf, 1)
                info["outcome"] = "REALIGNED_AND_RECAPTURED"
            else:
                conf = min(conf + 1, 2)
                info["outcome"] = "RECAPTURED"

        # Enforce step limit if episode takes too long
        if not done and self.step_count >= self.max_steps:
            done = True
            reward = config.PENALTY_MAX_STEPS
            info["outcome"] = "MAX_STEPS_EXCEEDED"
            info["decision"] = "FORCED_FAIL"

        self.current_state = (dev, conf, defect, align, status)
        next_state_index = self.state_to_index(self.current_state)
        
        return next_state_index, reward, done, info
