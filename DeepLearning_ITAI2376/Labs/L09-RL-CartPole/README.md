# L09 — RL Foundations: Teach an Agent to Balance a Pole

## What I Did

Trained a reinforcement learning agent to solve CartPole-v1 using Q-learning. Started with a completely random agent as a baseline, then implemented ε-greedy exploration and Bellman equation Q-table updates to produce an agent that learns to balance the pole through reward signals alone.

## What I Learned

- RL flips the supervised learning script: no labels, only delayed reward signals
- The ε-greedy strategy solves the explore/exploit tradeoff — explore broadly early, exploit knowledge later
- The Bellman equation is elegant: future expected reward = current reward + discounted best future reward
- The trained agent dramatically outperformed the random baseline in episode duration

## Challenges

Tuning the learning rate and discount factor (γ) required experimentation — too high a learning rate caused instability, too low made convergence painfully slow. Getting the state discretization right for the continuous CartPole observation space was also non-trivial.

## Technologies Used

Python · Gymnasium (`CartPole-v1`) · NumPy · Matplotlib · Google Colab

## How to Run

Open `L09_Francisco_Medina_ITAI2376.ipynb` in [Google Colab](https://colab.research.google.com/) and run all cells in order. No GPU required.
