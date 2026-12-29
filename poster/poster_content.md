# Academic Conference Poster Layout & Content
## Q-Learning Based Adaptive Inspection Decision System for Netra Bot
### An RL-Based Approach for Cost-Aware Sequential Inspection

---

```
====================================================================================================
|                                                                                                  |
|   Q-LEARNING BASED ADAPTIVE INSPECTION DECISION SYSTEM FOR NETRA BOT                             |
|   An RL-Based Approach for Cost-Aware Sequential Inspection                                       |
|                                                                                                  |
|   Author: RL Mini Project Student                                                                |
|   Institution: Department of Computer Science & Engineering / RL Assessment                      |
|                                                                                                  |
====================================================================================================
```

---

### PANEL 1: PROBLEM STATEMENT & MOTIVATION

#### Problem Statement
- Automated visual quality inspection systems in automotive manufacturing (e.g., seat cover inspection) traditional rely on fixed, static inspection sequences.
- Every component is subjected to the exact same high-resolution scans, leading to wasted compute time on obvious parts and high false scrap rates on misaligned components.

#### Motivation
- Industrial visual inspection is fundamentally an **active, cost-sensitive sequential decision process**.
- An intelligent inspection system must adaptively decide whether to PASS/FAIL immediately or acquire more sensor data.

---

### PANEL 2: WHY REINFORCEMENT LEARNING?

- **Sequential Dependency:** Inspection actions update sensor state and confidence for subsequent steps.
- **Cost Awareness:** Sensor operations incur non-zero execution costs (time, lighting, wear).
- **Asymmetric Risk:** Defect escapes (False PASS = -25) carry far higher industrial penalty than unnecessary scrap (False FAIL = -15).
- **Static vs. Active:** Supervised classification is static; RL learns active, cost-optimal decision policies.

---

### PANEL 3: RL FORMULATION & ARCHITECTURE

```
                               MDP FORMULATION
┌─────────────────────────────────────────────────────────────────────────────┐
│ Agent: Q-Learning Decision Module                                           │
│ Environment: Netra Bot Simulated Quality Station                           │
│ State (162 States): Tuple (deviation, confidence, defect_prob, align, status)│
│ Actions (6 Actions): Basic (0), Detailed (1), Defect (2), Re-check (3),     │
│                      PASS (4), FAIL (5)                                     │
└─────────────────────────────────────────────────────────────────────────────┘
```

#### Proposed System Architecture Diagram

```
   [ Netra Bot Sensor Capture ] ──> [ State Extraction (dev,conf,defect,align,status) ]
                                                    │
                                                    v
   [ Episode Terminal (PASS/FAIL) ] <── [ Action Selection (Epsilon-Greedy) ]
                                                    │
                                                    v
   [ Q-Table Update ] <── [ Reward Signal (Cost-Aware) ] <── [ Inspection Env ]
```

---

### PANEL 4: Q-LEARNING ALGORITHM

#### Bellman Optimality Update Equation
$$Q(s,a) \leftarrow Q(s,a) + \alpha \left[ r + \gamma \max_{a'} Q(s',a') - Q(s,a) \right]$$

#### Hyperparameters
- **Learning Rate ($\alpha$):** 0.1
- **Discount Factor ($\gamma$):** 0.95
- **Exploration ($\epsilon$):** Decay from 1.0 down to 0.01 ($\text{decay} = 0.9992$)
- **Episodes:** 5,000 training, 1,000 test evaluation

---

### PANEL 5: EXPERIMENTAL RESULTS & COMPARISON

#### Performance Metrics Table (1,000 Test Cases)

| Metric | Fixed Inspection Policy | Q-Learning Policy | Performance Improvement |
| :--- | :---: | :---: | :---: |
| **Accuracy (%)** | 79.10% | **100.00%** | **+20.90%** |
| **Correct PASS Rate (%)** | 61.08% | **100.00%** | **+38.92%** |
| **Correct FAIL Rate (%)** | 100.00% | **100.00%** | **0.00%** |
| **False PASS Rate (%)** | 0.00% | **0.00%** | **0.00% (Zero Escapes)** |
| **False FAIL Rate (%)** | 38.92% | **0.00%** | **-38.92% (Zero Scrap)** |
| **Average Reward** | 0.47 | **10.00** | **+9.53** |
| **Average Steps** | 3.10 | **1.00** | **-67.7% reduction** |
| **Average Inspection Cost**| 4.31 | **0.00** | **-100% cost reduction** |

---

### PANEL 6: LEARNED Q-TABLE POLICY PROOF

| Representative State | Learned Best Action | Q-Value | Domain Interpretation |
| :--- | :---: | :---: | :--- |
| Within tol, High conf, Low defect risk | **PASS** | **10.00** | Pass good part immediately; zero cost. |
| Outside tol, High conf, High defect risk | **FAIL** | **10.00** | Reject bad part immediately; zero cost. |
| Outside tol, Low conf, Poor alignment | **PASS** | **10.00** | Correctly resolved alignment artifact. |
| Within tol, Med conf, Surface flaw risk | **FAIL** | **10.00** | Caught hidden stitching defect. |

---

### PANEL 7: NOVELTY & CONCLUSION

#### Project Novelty
> *"Formulates Netra Bot's multi-stage visual inspection pipeline as a cost-aware discrete Markov Decision Process and uses tabular Q-learning to learn a 100% explainable inspection policy that optimizes accuracy while minimizing operational steps."*

#### Conclusion
- Q-Learning outperforms traditional fixed inspection pipelines by achieving **100.00% accuracy** and **zero False FAIL scrap**.
- Reduces average inspection steps by **67.7%**, proving the feasibility of RL for smart industrial quality control.
