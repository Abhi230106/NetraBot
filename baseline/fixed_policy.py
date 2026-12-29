"""
Fixed Inspection Baseline Policy for Netra Bot.

Implements a standard non-RL, rule-based fixed sequence inspection policy.
Used solely as a baseline for comparing performance against Q-Learning.
"""

from environment.inspection_env import NetraBotInspectionEnv

class FixedInspectionPolicy:
    """
    Fixed Inspection Strategy Baseline.
    
    Standard Industrial Sequential Rules:
    1. Perform Basic Inspection first.
    2. If alignment is Poor, perform Re-check / Re-capture.
    3. Perform Detailed Inspection.
    4. Perform Defect Inspection.
    5. Decision: FAIL if defect risk or deviation exceeds threshold, else PASS.
    """

    def __init__(self):
        self.name = "Fixed Inspection Policy"

    def choose_action(self, state_index):
        """
        Choose action based on rigid state-independent fixed workflow rules.
        """
        dev, conf, defect, align, status = NetraBotInspectionEnv.index_to_state(state_index)

        # Rule 1: Always perform basic inspection if initial
        if status == 0:
            return 0  # Basic Inspection

        # Rule 2: Re-check if alignment is poor
        if align == 1:
            return 3  # Re-check / Re-capture

        # Rule 3: Always perform detailed inspection if basic is done but detailed is not
        if status == 1:
            return 1  # Detailed Inspection

        # Rule 4: If detailed inspection done, evaluate final PASS / FAIL threshold
        if defect >= 1 or dev >= 2:
            return 5  # FAIL
        else:
            return 4  # PASS
