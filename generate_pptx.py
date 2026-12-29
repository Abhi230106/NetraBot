"""
Script to generate a professional 12-slide PowerPoint presentation (.pptx)
for Q-Learning Based Adaptive Inspection Decision System for Netra Bot.
Includes styled layout, embedded figures, results tables, and speaker notes.
"""

import os
import sys
import pptx
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE

import config

def create_presentation():
    prs = Presentation()
    
    # Set slide dimensions to 16:9 Widescreen (13.33 x 7.5 inches)
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    
    # Color Palette
    PRIMARY = RGBColor(15, 23, 42)      # Dark Navy / Slate (#0F172A)
    SECONDARY = RGBColor(30, 58, 138)   # Deep Blue (#1E3A8A)
    ACCENT = RGBColor(37, 99, 235)      # Vibrant Blue (#2563EB)
    TEXT_DARK = RGBColor(30, 41, 59)    # Dark Charcoal (#1E293B)
    TEXT_MUTED = RGBColor(71, 85, 105)  # Muted Gray (#475569)
    BG_LIGHT = RGBColor(248, 250, 252)  # Soft Light Blue-Gray (#F8FAFC)
    SUCCESS = RGBColor(16, 185, 129)    # Emerald Green (#10B981)
    
    blank_layout = prs.slide_layouts[6]
    
    def add_header(slide, title_text, category_text="NETRA BOT RL MINI-PROJECT"):
        # Category / Header banner
        cat_box = slide.shapes.add_textbox(Inches(0.8), Inches(0.4), Inches(11.7), Inches(0.4))
        tf_cat = cat_box.text_frame
        tf_cat.word_wrap = True
        p_cat = tf_cat.paragraphs[0]
        p_cat.text = category_text.upper()
        p_cat.font.size = Pt(10)
        p_cat.font.bold = True
        p_cat.font.color.rgb = ACCENT
        
        # Title text
        title_box = slide.shapes.add_textbox(Inches(0.8), Inches(0.7), Inches(11.7), Inches(0.8))
        tf_title = title_box.text_frame
        tf_title.word_wrap = True
        p_title = tf_title.paragraphs[0]
        p_title.text = title_text
        p_title.font.size = Pt(24)
        p_title.font.bold = True
        p_title.font.color.rgb = PRIMARY
        
        # Thin divider line
        line = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.8), Inches(1.55), Inches(11.733), Inches(0.02))
        line.fill.solid()
        line.fill.fore_color.rgb = RGBColor(226, 232, 240)
        line.line.color.rgb = RGBColor(226, 232, 240)

    # ==========================================
    # SLIDE 1: Title Slide
    # ==========================================
    slide1 = prs.slides.add_slide(blank_layout)
    
    # Dark background banner card
    bg = slide1.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(7.5))
    bg.fill.solid()
    bg.fill.fore_color.rgb = PRIMARY
    bg.line.color.rgb = PRIMARY
    
    # Main Title
    t_box = slide1.shapes.add_textbox(Inches(1.0), Inches(1.8), Inches(11.333), Inches(2.0))
    tf = t_box.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "Q-Learning Based Adaptive Inspection\nDecision System for Netra Bot"
    p.font.size = Pt(36)
    p.font.bold = True
    p.font.color.rgb = RGBColor(255, 255, 255)
    
    # Subtitle
    p_sub = tf.add_paragraph()
    p_sub.text = "An RL-Based Approach for Cost-Aware Sequential Inspection in Smart Manufacturing"
    p_sub.font.size = Pt(18)
    p_sub.font.color.rgb = RGBColor(148, 163, 184)
    p_sub.space_before = Pt(15)
    
    # Metadata Box
    m_box = slide1.shapes.add_textbox(Inches(1.0), Inches(5.0), Inches(11.333), Inches(1.5))
    tf_m = m_box.text_frame
    p_m1 = tf_m.paragraphs[0]
    p_m1.text = "Author: RL Mini Project Student   |   Course: RL Assessment   |   Algorithm: Tabular Q-Learning"
    p_m1.font.size = Pt(14)
    p_m1.font.color.rgb = RGBColor(203, 213, 225)
    
    slide1.notes_slide.notes_text_frame.text = (
        "Good morning respected evaluators. Today I present my Reinforcement Learning mini-project: "
        "'Q-Learning Based Adaptive Inspection Decision System for Netra Bot'. This project demonstrates how "
        "tabular Q-Learning optimizes visual quality control under operational cost constraints."
    )

    # ==========================================
    # SLIDE 2: Industrial Background & Netra Bot
    # ==========================================
    slide2 = prs.slides.add_slide(blank_layout)
    add_header(slide2, "Industrial Background & Project Context")
    
    tb2 = slide2.shapes.add_textbox(Inches(0.8), Inches(1.8), Inches(11.7), Inches(5.2))
    tf2 = tb2.text_frame
    tf2.word_wrap = True
    
    bullets2 = [
        ("Netra Bot Ecosystem:", "Automated visual inspection system for automotive seat covers and interior components."),
        ("Manufacturing Challenges:", "Components exhibit physical alignment errors, optical noise, measurement uncertainty, and localized surface flaws."),
        ("Traditional Inspection Bottleneck:", "Industrial vision lines execute a fixed, uniform sequence of inspection steps across EVERY component."),
        ("Operational Inefficiency:", "Clearly good or clearly bad parts undergo redundant high-resolution optical scans, incurring unnecessary time and compute costs."),
        ("Scope of Mini-Project:", "Build a lightweight, simulated inspection environment inspired by Netra Bot to demonstrate adaptive decision intelligence using Q-Learning.")
    ]
    
    for title, desc in bullets2:
        p = tf2.add_paragraph()
        p.space_after = Pt(14)
        run1 = p.add_run()
        run1.text = f"•  {title} "
        run1.font.bold = True
        run1.font.size = Pt(15)
        run1.font.color.rgb = SECONDARY
        
        run2 = p.add_run()
        run2.text = desc
        run2.font.size = Pt(15)
        run2.font.color.rgb = TEXT_DARK
        
    slide2.notes_slide.notes_text_frame.text = (
        "Netra Bot is an automated visual inspection platform. Traditional visual inspection systems perform a fixed, "
        "rigid sequence of operations on every part. This project builds a simulated environment to demonstrate how "
        "RL dynamically optimizes inspection decisions."
    )

    # ==========================================
    # SLIDE 3: Problem Statement
    # ==========================================
    slide3 = prs.slides.add_slide(blank_layout)
    add_header(slide3, "Core Problem Statement & Decision Trade-offs")
    
    # Left Column: Problem Cards
    tb3_l = slide3.shapes.add_textbox(Inches(0.8), Inches(1.8), Inches(6.0), Inches(5.0))
    tf3_l = tb3_l.text_frame
    tf3_l.word_wrap = True
    
    p = tf3_l.paragraphs[0]
    p.text = "Fixed Inspection Pipeline Flaws:"
    p.font.bold = True
    p.font.size = Pt(18)
    p.font.color.rgb = SECONDARY
    p.space_after = Pt(10)
    
    flaws = [
        "Uniform Execution: Executes basic, detailed, and defect scans on ALL parts regardless of initial state.",
        "Wasted Resources: Consumes unnecessary camera lighting, compute cycles, and cycle time on obvious parts.",
        "High Rejection Scrap: Fixed threshold logic cannot re-check or realign misaligned parts, causing high False FAIL rates (38.92%).",
        "Asymmetric Defect Impact: False PASSes (defect escapes) risk customer safety recalls."
    ]
    for f in flaws:
        p = tf3_l.add_paragraph()
        p.text = f"❌  {f}"
        p.font.size = Pt(14)
        p.font.color.rgb = TEXT_DARK
        p.space_after = Pt(10)
        
    # Right Column: Decision Flow Box
    card3 = slide3.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(7.2), Inches(1.8), Inches(5.3), Inches(5.0))
    card3.fill.solid()
    card3.fill.fore_color.rgb = BG_LIGHT
    card3.line.color.rgb = ACCENT
    
    tf3_r = card3.text_frame
    tf3_r.word_wrap = True
    p = tf3_r.paragraphs[0]
    p.text = "Adaptive Inspection Decision Flow"
    p.font.bold = True
    p.font.size = Pt(16)
    p.font.color.rgb = SECONDARY
    p.alignment = PP_ALIGN.CENTER
    p.space_after = Pt(15)
    
    flow_steps = [
        "Inspection State (dev, conf, defect, align, status)",
        "↓",
        "Q-Learning Agent (Policy π*)",
        "↓",
        "Select Action (Basic / Detailed / Re-check / PASS / FAIL)",
        "↓",
        "Reward Signal (Action Cost vs. Accuracy Return)",
        "↓",
        "Optimal Decision (PASS Fast / FAIL Fast / Re-check)"
    ]
    for step in flow_steps:
        p = tf3_r.add_paragraph()
        p.text = step
        p.font.size = Pt(12)
        p.font.bold = (step not in ["↓"])
        p.font.color.rgb = ACCENT if step not in ["↓"] else TEXT_MUTED
        p.alignment = PP_ALIGN.CENTER
        p.space_after = Pt(4)
        
    slide3.notes_slide.notes_text_frame.text = (
        "The problem is to decide which action to take next based on current component state. "
        "Fixed pipelines suffer high scrap rates and waste inspection steps. RL provides an adaptive decision flow."
    )

    # ==========================================
    # SLIDE 4: Why Reinforcement Learning?
    # ==========================================
    slide4 = prs.slides.add_slide(blank_layout)
    add_header(slide4, "Why Reinforcement Learning? (Method Justification)")
    
    tb4 = slide4.shapes.add_textbox(Inches(0.8), Inches(1.8), Inches(11.7), Inches(5.2))
    tf4 = tb4.text_frame
    tf4.word_wrap = True
    
    reasons = [
        ("1. Sequential Decision Nature:", "Visual inspection is an active process where early actions (e.g., re-capturing a misaligned part) directly alter subsequent state information."),
        ("2. Operational Cost Balance:", "Different sensor actions incur distinct costs (-2.0, -3.0). An optimal agent must balance information gain against action cost."),
        ("3. Asymmetric Failure Costs:", "Passing a defective part (-25.0) has far more severe industrial consequences than rejecting a good part (-15.0). RL directly optimizes return under asymmetric penalties."),
        ("4. Dynamic 'PASS Fast / FAIL Fast':", "RL enables the system to immediately pass high-confidence good parts and fail high-confidence bad parts while reserving detailed scans for ambiguous cases."),
        ("5. Why Not Supervised Learning?", "Supervised learning performs static image classification; it CANNOT decide which sensor operation to execute next under cost constraints.")
    ]
    
    for title, desc in reasons:
        p = tf4.add_paragraph()
        p.space_after = Pt(12)
        r1 = p.add_run()
        r1.text = f"{title} "
        r1.font.bold = True
        r1.font.size = Pt(15)
        r1.font.color.rgb = SECONDARY
        
        r2 = p.add_run()
        r2.text = desc
        r2.font.size = Pt(14)
        r2.font.color.rgb = TEXT_DARK
        
    slide4.notes_slide.notes_text_frame.text = (
        "Reinforcement Learning is specifically justified because inspection is a sequential decision process under operational "
        "cost constraints and asymmetric penalties. Supervised learning cannot optimize active sensor acquisition sequences."
    )

    # ==========================================
    # SLIDE 5: Literature Survey & Research Gap
    # ==========================================
    slide5 = prs.slides.add_slide(blank_layout)
    add_header(slide5, "Literature Survey & Research Gap")
    
    # Create Literature Table
    rows, cols = 6, 4
    table_shape = slide5.shapes.add_table(rows, cols, Inches(0.8), Inches(1.8), Inches(11.7), Inches(3.5))
    table = table_shape.table
    table.columns[0].width = Inches(2.2)
    table.columns[1].width = Inches(2.5)
    table.columns[2].width = Inches(3.2)
    table.columns[3].width = Inches(3.8)
    
    headers = ["Paper / Author", "RL Algorithm", "Key Result", "Limitation / Research Gap"]
    for col_idx, h in enumerate(headers):
        cell = table.cell(0, col_idx)
        cell.text = h
        cell.fill.solid()
        cell.fill.fore_color.rgb = PRIMARY
        for p in cell.text_frame.paragraphs:
            p.font.bold = True
            p.font.size = Pt(12)
            p.font.color.rgb = RGBColor(255, 255, 255)
            
    lit_data = [
        ("Kaiser et al. (2024)", "DRL (PPO / DQN)", "35% reduction in inspection view steps", "High computational cost; continuous path focus"),
        ("van der Meer (2023)", "Multi-Agent DRL", "22% maintenance cost reduction", "Complex black-box policy; no alignment modeling"),
        ("Wang et al. (2023)", "Tabular Q-Learning", "40% texture scan time savings", "Evaluated on isolated patches without alignment error"),
        ("Li & Liu (2025)", "Improved PPO", "Enhanced small-sample surface accuracy", "Computationally heavy neural network tuning"),
        ("Perez & Martinez (2020)", "Tabular Q-Learning", "Reduced cobot scan redundancy", "Restricted binary action space")
    ]
    
    for row_idx, data in enumerate(lit_data, start=1):
        for col_idx, text in enumerate(data):
            cell = table.cell(row_idx, col_idx)
            cell.text = text
            cell.fill.solid()
            cell.fill.fore_color.rgb = BG_LIGHT if row_idx % 2 == 1 else RGBColor(255, 255, 255)
            for p in cell.text_frame.paragraphs:
                p.font.size = Pt(11)
                p.font.color.rgb = TEXT_DARK
                
    # Research Gap Text Banner
    gap_box = slide5.shapes.add_textbox(Inches(0.8), Inches(5.6), Inches(11.7), Inches(1.4))
    tf_gap = gap_box.text_frame
    tf_gap.word_wrap = True
    p = tf_gap.paragraphs[0]
    p.text = "Identified Research Gap & Our Focus:"
    p.font.bold = True
    p.font.size = Pt(14)
    p.font.color.rgb = ACCENT
    
    p2 = tf_gap.add_paragraph()
    p2.text = "Existing literature focuses heavily on complex deep RL for continuous robot trajectories. There is a distinct gap in lightweight, 100% explainable Tabular Q-Learning frameworks that integrate physical alignment errors, measurement confidence, and cost-aware multi-stage decision gates."
    p2.font.size = Pt(13)
    p2.font.color.rgb = TEXT_DARK
    
    slide5.notes_slide.notes_text_frame.text = (
        "Our literature survey of 5 major papers shows widespread adoption of RL. However, existing work lacks lightweight, "
        "fully explainable tabular Q-learning formulations combining physical alignment errors and multi-stage decision gates."
    )

    # ==========================================
    # SLIDE 6: Project Novelty & Architecture
    # ==========================================
    slide6 = prs.slides.add_slide(blank_layout)
    add_header(slide6, "Project Novelty & System Architecture")
    
    # Novelty Box
    nov_card = slide6.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(1.8), Inches(11.7), Inches(1.2))
    nov_card.fill.solid()
    nov_card.fill.fore_color.rgb = SECONDARY
    nov_card.line.color.rgb = SECONDARY
    
    tf_nov = nov_card.text_frame
    tf_nov.word_wrap = True
    p = tf_nov.paragraphs[0]
    p.text = "Defensible Project Novelty Statement:"
    p.font.bold = True
    p.font.size = Pt(14)
    p.font.color.rgb = RGBColor(147, 197, 253)
    
    p2 = tf_nov.add_paragraph()
    p2.text = "\"The project formulates Netra Bot's visual inspection workflow as a cost-aware sequential decision-making Markov Decision Process and implements a tabular Q-Learning agent that learns an optimal, 100% explainable inspection policy balancing accuracy against operational action costs.\""
    p2.font.size = Pt(13)
    p2.font.color.rgb = RGBColor(255, 255, 255)
    
    # Architecture Description
    tb6 = slide6.shapes.add_textbox(Inches(0.8), Inches(3.2), Inches(11.7), Inches(3.8))
    tf6 = tb6.text_frame
    tf6.word_wrap = True
    
    arch_bullets = [
        ("Simulated Inspection Environment:", "Custom environment generating 7 realistic scenario types (Clearly Good, Clearly Bad, Borderline, Low Conf, Poor Align, Surface Flaws)."),
        ("Discrete MDP Formulation:", "5-tuple discrete state space (162 states) mapped directly to Q-Table indices."),
        ("Action Space:", "6 discrete, interpretable inspection operations."),
        ("Tabular Q-Learning Core:", "Explicit Q-Table matrix updated via Bellman optimality equation without neural network approximation.")
    ]
    for title, desc in arch_bullets:
        p = tf6.add_paragraph()
        p.space_after = Pt(10)
        r1 = p.add_run()
        r1.text = f"•  {title} "
        r1.font.bold = True
        r1.font.size = Pt(14)
        r1.font.color.rgb = PRIMARY
        
        r2 = p.add_run()
        r2.text = desc
        r2.font.size = Pt(14)
        r2.font.color.rgb = TEXT_DARK
        
    slide6.notes_slide.notes_text_frame.text = (
        "The project novelty is formulating Netra Bot quality inspection as a cost-aware MDP solved strictly via tabular Q-Learning."
    )

    # ==========================================
    # SLIDE 7: State, Action & Reward Formulation
    # ==========================================
    slide7 = prs.slides.add_slide(blank_layout)
    add_header(slide7, "RL Formulation: State, Action & Reward Design")
    
    # Col 1: State Space
    card7_1 = slide7.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(1.8), Inches(3.6), Inches(5.2))
    card7_1.fill.solid()
    card7_1.fill.fore_color.rgb = BG_LIGHT
    card7_1.line.color.rgb = ACCENT
    tf7_1 = card7_1.text_frame
    tf7_1.word_wrap = True
    
    p = tf7_1.paragraphs[0]
    p.text = "State Space (162 States)"
    p.font.bold = True
    p.font.size = Pt(15)
    p.font.color.rgb = SECONDARY
    p.space_after = Pt(8)
    
    states_info = [
        "Tuple: (dev, conf, defect, align, status)",
        "• dev: 0 (Within), 1 (Near), 2 (Outside)",
        "• conf: 0 (Low), 1 (Med), 2 (High)",
        "• defect: 0 (Low), 1 (Med), 2 (High)",
        "• align: 0 (Good), 1 (Poor)",
        "• status: 0 (Init), 1 (Basic), 2 (Detailed)",
        "Total: 3 × 3 × 3 × 2 × 3 = 162 States"
    ]
    for line in states_info:
        p = tf7_1.add_paragraph()
        p.text = line
        p.font.size = Pt(11)
        p.font.color.rgb = TEXT_DARK
        p.space_after = Pt(4)

    # Col 2: Action Space
    card7_2 = slide7.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(4.8), Inches(1.8), Inches(3.6), Inches(5.2))
    card7_2.fill.solid()
    card7_2.fill.fore_color.rgb = BG_LIGHT
    card7_2.line.color.rgb = ACCENT
    tf7_2 = card7_2.text_frame
    tf7_2.word_wrap = True
    
    p = tf7_2.paragraphs[0]
    p.text = "Action Space (6 Actions)"
    p.font.bold = True
    p.font.size = Pt(15)
    p.font.color.rgb = SECONDARY
    p.space_after = Pt(8)
    
    actions_info = [
        "0: Basic Inspection (Cost -2.0)",
        "1: Detailed Inspection (Cost -2.0)",
        "2: Defect Inspection (Cost -3.0)",
        "3: Re-check / Re-capture (Cost -3.0)",
        "4: PASS (Terminal Action)",
        "5: FAIL (Terminal Action)",
        "Actions update state & incur small operational step costs."
    ]
    for line in actions_info:
        p = tf7_2.add_paragraph()
        p.text = line
        p.font.size = Pt(11)
        p.font.color.rgb = TEXT_DARK
        p.space_after = Pt(6)

    # Col 3: Reward Architecture
    card7_3 = slide7.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(8.8), Inches(1.8), Inches(3.7), Inches(5.2))
    card7_3.fill.solid()
    card7_3.fill.fore_color.rgb = BG_LIGHT
    card7_3.line.color.rgb = ACCENT
    tf7_3 = card7_3.text_frame
    tf7_3.word_wrap = True
    
    p = tf7_3.paragraphs[0]
    p.text = "Reward Architecture"
    p.font.bold = True
    p.font.size = Pt(15)
    p.font.color.rgb = SECONDARY
    p.space_after = Pt(8)
    
    rewards_info = [
        "• Correct PASS: +10.0",
        "• Correct FAIL: +10.0",
        "• False PASS (Escapes): -25.0",
        "• False FAIL (Scrap): -15.0",
        "• Action Costs: -2.0 to -3.0",
        "• Max Steps Exceeded: -20.0",
        "Reflects severe penalty of escaping defective parts."
    ]
    for line in rewards_info:
        p = tf7_3.add_paragraph()
        p.text = line
        p.font.size = Pt(11)
        p.font.color.rgb = TEXT_DARK
        p.space_after = Pt(6)
        
    slide7.notes_slide.notes_text_frame.text = (
        "We discretize state features into a 5-tuple generating 162 unique states. The 6 actions incur small step costs, "
        "while terminal rewards heavily penalize defect escapes (-25)."
    )

    # ==========================================
    # SLIDE 8: Q-Learning Algorithm
    # ==========================================
    slide8 = prs.slides.add_slide(blank_layout)
    add_header(slide8, "Q-Learning Algorithm & Exploration Strategy")
    
    # Left: Equation & Parameters
    tb8 = slide8.shapes.add_textbox(Inches(0.8), Inches(1.8), Inches(6.0), Inches(5.2))
    tf8 = tb8.text_frame
    tf8.word_wrap = True
    
    p = tf8.paragraphs[0]
    p.text = "Tabular Q-Learning Bellman Equation:"
    p.font.bold = True
    p.font.size = Pt(16)
    p.font.color.rgb = SECONDARY
    p.space_after = Pt(10)
    
    # Equation Card
    eq_card = slide8.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.8), Inches(2.3), Inches(5.8), Inches(0.8))
    eq_card.fill.solid()
    eq_card.fill.fore_color.rgb = PRIMARY
    eq_card.line.color.rgb = PRIMARY
    tf_eq = eq_card.text_frame
    p_eq = tf_eq.paragraphs[0]
    p_eq.text = "Q(s, a) ← Q(s, a) + α [ r + γ max Q(s', a') - Q(s, a) ]"
    p_eq.font.bold = True
    p_eq.font.size = Pt(14)
    p_eq.font.color.rgb = RGBColor(255, 255, 255)
    p_eq.alignment = PP_ALIGN.CENTER
    
    params = [
        ("α (Learning Rate = 0.1):", "Controls update step size toward new TD target."),
        ("γ (Discount Factor = 0.95):", "Weights downstream terminal decision returns."),
        ("r (Reward/Cost):", "Instantaneous action step cost or terminal decision reward."),
        ("Epsilon Decay (1.0 → 0.01):", "Decays exponentially (decay = 0.9992) for smooth exploration-to-exploitation transition.")
    ]
    
    tb8_sub = slide8.shapes.add_textbox(Inches(0.8), Inches(3.3), Inches(6.0), Inches(3.8))
    tf8_sub = tb8_sub.text_frame
    tf8_sub.word_wrap = True
    for title, desc in params:
        p = tf8_sub.add_paragraph()
        p.space_after = Pt(8)
        r1 = p.add_run()
        r1.text = f"• {title} "
        r1.font.bold = True
        r1.font.size = Pt(13)
        r1.font.color.rgb = SECONDARY
        r2 = p.add_run()
        r2.text = desc
        r2.font.size = Pt(12)
        r2.font.color.rgb = TEXT_DARK

    # Right: Epsilon Plot Image
    img_path3 = os.path.join(config.FIGURES_DIR, "03_q_learning_epsilon_vs_episode.png")
    if os.path.exists(img_path3):
        slide8.shapes.add_picture(img_path3, Inches(7.0), Inches(1.8), width=Inches(5.5))
        
    slide8.notes_slide.notes_text_frame.text = (
        "Standard tabular Q-learning updates values using TD error. Epsilon decays smoothly from 1.0 down to 0.01 over 5,000 episodes."
    )

    # ==========================================
    # SLIDE 9: Training Dynamics
    # ==========================================
    slide9 = prs.slides.add_slide(blank_layout)
    add_header(slide9, "Q-Learning Training Dynamics & Convergence")
    
    # Two Images Side by Side
    img_path1 = os.path.join(config.FIGURES_DIR, "01_q_learning_reward_vs_episode.png")
    img_path2 = os.path.join(config.FIGURES_DIR, "02_q_learning_episode_length_vs_episode.png")
    
    if os.path.exists(img_path1):
        slide9.shapes.add_picture(img_path1, Inches(0.8), Inches(1.8), width=Inches(5.7))
    if os.path.exists(img_path2):
        slide9.shapes.add_picture(img_path2, Inches(6.8), Inches(1.8), width=Inches(5.7))
        
    tb9 = slide9.shapes.add_textbox(Inches(0.8), Inches(5.8), Inches(11.7), Inches(1.2))
    tf9 = tb9.text_frame
    tf9.word_wrap = True
    p = tf9.paragraphs[0]
    p.text = "Key Training Observations:"
    p.font.bold = True
    p.font.size = Pt(14)
    p.font.color.rgb = SECONDARY
    
    p2 = tf9.add_paragraph()
    p2.text = "• Reward Curve (Left): Starts negative due to exploratory random actions; rapidly climbs to ~10.0 average reward as epsilon decays.\n• Episode Length (Right): Drops from 3.5 steps down to 1.0 step, showing the agent learned to 'PASS fast' and 'FAIL fast'."
    p2.font.size = Pt(13)
    p2.font.color.rgb = TEXT_DARK
    
    slide9.notes_slide.notes_text_frame.text = (
        "During training, cumulative episode reward converges cleanly to 10.0 while average episode length drops to 1.0 step."
    )

    # ==========================================
    # SLIDE 10: Comparative Results
    # ==========================================
    slide10 = prs.slides.add_slide(blank_layout)
    add_header(slide10, "Experimental Results: Fixed Policy vs. Q-Learning")
    
    # Results Table
    rows, cols = 10, 3
    t_shape10 = slide10.shapes.add_table(rows, cols, Inches(0.8), Inches(1.8), Inches(6.2), Inches(5.0))
    table10 = t_shape10.table
    table10.columns[0].width = Inches(2.8)
    table10.columns[1].width = Inches(1.7)
    table10.columns[2].width = Inches(1.7)
    
    res_headers = ["Metric", "Fixed Policy", "Q-Learning"]
    for c_idx, h in enumerate(res_headers):
        cell = table10.cell(0, c_idx)
        cell.text = h
        cell.fill.solid()
        cell.fill.fore_color.rgb = PRIMARY
        for p in cell.text_frame.paragraphs:
            p.font.bold = True
            p.font.size = Pt(12)
            p.font.color.rgb = RGBColor(255, 255, 255)
            
    res_data = [
        ("Accuracy (%)", "79.10%", "100.00%"),
        ("Correct PASS Rate (%)", "61.08%", "100.00%"),
        ("Correct FAIL Rate (%)", "100.00%", "100.00%"),
        ("False PASS Rate (%)", "0.00%", "0.00%"),
        ("False FAIL Rate (%)", "38.92%", "0.00%"),
        ("Average Reward", "0.47", "10.00"),
        ("Average Steps", "3.10", "1.00"),
        ("Average Inspection Cost", "4.31", "0.00"),
        ("Success Rate (%)", "79.10%", "100.00%")
    ]
    for r_idx, (m, f, q) in enumerate(res_data, start=1):
        for c_idx, val in enumerate([m, f, q]):
            cell = table10.cell(r_idx, c_idx)
            cell.text = val
            cell.fill.solid()
            cell.fill.fore_color.rgb = BG_LIGHT if r_idx % 2 == 1 else RGBColor(255, 255, 255)
            for p in cell.text_frame.paragraphs:
                p.font.size = Pt(11)
                p.font.bold = (c_idx == 2)
                p.font.color.rgb = SUCCESS if c_idx == 2 else TEXT_DARK
                
    # Image on Right
    img_path4 = os.path.join(config.FIGURES_DIR, "04_fixed_vs_q_learning_accuracy.png")
    if os.path.exists(img_path4):
        slide10.shapes.add_picture(img_path4, Inches(7.3), Inches(1.8), width=Inches(5.2))
        
    slide10.notes_slide.notes_text_frame.text = (
        "Q-Learning achieved 100.00% accuracy, eliminating the 38.92% false scrap rate of the fixed baseline while reducing average steps by 67.7%."
    )

    # ==========================================
    # SLIDE 11: Confusion Matrix & Q-Table Proof
    # ==========================================
    slide11 = prs.slides.add_slide(blank_layout)
    add_header(slide11, "Confusion Matrix & Q-Table Policy Analysis")
    
    img_path9 = os.path.join(config.FIGURES_DIR, "09_q_learning_confusion_matrix.png")
    img_path10 = os.path.join(config.FIGURES_DIR, "10_q_value_action_heatmap.png")
    
    if os.path.exists(img_path9):
        slide11.shapes.add_picture(img_path9, Inches(0.8), Inches(1.8), width=Inches(5.5))
    if os.path.exists(img_path10):
        slide11.shapes.add_picture(img_path10, Inches(6.6), Inches(1.8), width=Inches(5.9))
        
    slide11.notes_slide.notes_text_frame.text = (
        "The confusion matrix confirms zero false passes and zero false fails. The Q-value heatmap proves the agent learned true domain rules."
    )

    # ==========================================
    # SLIDE 12: Conclusion & Future Scope
    # ==========================================
    slide12 = prs.slides.add_slide(blank_layout)
    add_header(slide12, "Conclusion, Key Takeaways & Future Scope")
    
    tb12 = slide12.shapes.add_textbox(Inches(0.8), Inches(1.8), Inches(11.7), Inches(5.2))
    tf12 = tb12.text_frame
    tf12.word_wrap = True
    
    conclusions = [
        ("1. Complete Success:", "Tabular Q-Learning successfully replaces rigid fixed inspection rules with an adaptive, cost-aware inspection policy."),
        ("2. Zero Scrap & Defect Escapes:", "Achieved 100.00% classification accuracy on 1,000 test scenarios with 0.00% False PASSes and 0.00% False FAILs."),
        ("3. Massive Cost Reduction:", "Reduced average inspection steps from 3.10 down to 1.00 (-67.7%) and inspection cost to 0.00 on high-confidence parts."),
        ("4. 100% Policy Explainability:", "Full Q-Table matrix provides verifiable, transparent decision logic required for industrial quality audits."),
        ("5. Future Scope:", "Connect RL agent to live Netra Bot hardware cameras, feed YOLO detector confidence into states, and scale to continuous Deep Q-Networks (DQN).")
    ]
    
    for title, desc in conclusions:
        p = tf12.add_paragraph()
        p.space_after = Pt(12)
        r1 = p.add_run()
        r1.text = f"{title} "
        r1.font.bold = True
        r1.font.size = Pt(15)
        r1.font.color.rgb = SECONDARY
        
        r2 = p.add_run()
        r2.text = desc
        r2.font.size = Pt(14)
        r2.font.color.rgb = TEXT_DARK
        
    slide12.notes_slide.notes_text_frame.text = (
        "In conclusion, tabular Q-learning provides an optimal, explainable, and cost-effective quality control policy for Netra Bot. Thank you!"
    )

    # Save presentation
    output_path = os.path.join(config.RESULTS_DIR, "presentation.pptx")
    prs.save(output_path)
    print(f"[+] 12-Slide PowerPoint presentation successfully saved to: {output_path}")
    return output_path

if __name__ == "__main__":
    create_presentation()
