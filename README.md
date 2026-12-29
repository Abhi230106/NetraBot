# NetraBot RL: Q-learning for adaptive inspection

A reinforcement learning mini-project I did with a team of three. It's inspired by Netra Bot, a visual quality inspection system for automotive seat covers, but it's a separate project: we simulate the inspection line and teach an agent when it's worth scanning a part again and when it should just decide.

## The idea

A fixed inspection routine runs every scan on every part. That wastes time on parts that are obviously fine or obviously broken, and it still gets borderline parts wrong. We framed inspection as a decision process instead. At each step the agent picks one of six actions:

| Action | Reward |
|---|---|
| Basic inspection | -2 |
| Detailed inspection | -2 |
| Surface defect inspection | -3 |
| Re-capture after realigning the camera | -3 |
| PASS | +10 if right, -25 if a bad part gets through |
| FAIL | +10 if right, -15 if a good part gets scrapped |

Letting a defect through costs more than scrapping a good part, which is how it works on a real line.

The state is five readings, each bucketed into a few levels: deviation from tolerance, measurement confidence, defect probability, camera alignment, and how much inspecting has already been done. That gives 162 states, small enough for a plain Q-table you can read row by row.

Training uses standard tabular Q-learning with a learning rate of 0.1, a discount of 0.95 and epsilon-greedy exploration that decays over 5,000 training episodes.

## Results

On 1,000 simulated test parts, from `results/tables/comparison_results.md`:

| Metric | Fixed routine | Q-learning |
|---|---|---|
| Accuracy | 79.1% | 100% |
| Good parts wrongly failed | 38.9% | 0% |
| Bad parts wrongly passed | 0% | 0% |
| Average steps per part | 3.1 | 1.0 |
| Average inspection cost | 4.31 | 0 |

These come from our own simulator, where the first reading already carries enough information to decide. The agent learned to decide immediately, which is why it needs one step on average. A real camera line would be noisier, so read this as a check that the method works rather than a production number.

## Running it

```bash
pip install -r requirements.txt
python main.py
```

That trains the agent, evaluates it and the fixed routine on the same test parts, prints the comparison, and saves ten charts to `results/figures/` and the tables to `results/tables/`.

## Layout

```
environment/    the simulated inspection line
agent/          the Q-learning agent
baseline/       the fixed inspection routine
training/       training loop
evaluation/     evaluation and comparison
visualization/  charts
results/        figures, tables and the saved Q-table
docs/           project report and presentation notes
config.py       all settings in one place
main.py         runs everything
```

## Team

Built by Abhiram Y and two teammates at Amrita Vishwa Vidyapeetham.

## License

All rights reserved. You're welcome to read the code here, but please ask us before you use, copy or change any of it. The details are in [LICENSE](LICENSE).
