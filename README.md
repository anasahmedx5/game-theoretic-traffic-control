# Intelligent Smart Traffic Control Using Game Theory

## Overview

This project implements a **Game Theory-based Smart Traffic Control System** that models a four-way road intersection as a strategic interaction between two intelligent agents.

The intersection is divided into two competing players:

- **Player 1 (North-South):** Controls traffic moving in the North-South direction.
- **Player 2 (East-West):** Controls traffic moving in the East-West direction.

Each agent independently chooses whether to allow traffic to pass (`Go`) or wait (`Yield`). Their decisions affect traffic flow, waiting queues, collision risks, and overall system performance.

The project applies fundamental Game Theory concepts to analyze strategic behavior, calculate Nash Equilibria, and compare different decision-making strategies through simulations.

## Project Objectives

- Model a traffic intersection as a strategic game between two players.
- Construct payoff matrices representing traffic outcomes.
- Identify strictly dominated strategies using Iterated Elimination of Strictly Dominated Strategies (IESDS).
- Calculate pure and mixed-strategy Nash Equilibria.
- Implement beliefs, expected utility, and best-response strategies.
- Develop adaptive agents that learn from observed opponent behavior.
- Compare different agent strategies through repeated simulations.
- Visualize traffic behavior using an interactive Pygame simulation.

## Game Theory Model

### Players and Actions

| Component | Description |
|---|---|
| Player 1 | North-South Traffic Controller |
| Player 2 | East-West Traffic Controller |
| Action 1 | Go |
| Action 2 | Yield |

### Payoff Structure

The game uses four possible outcomes:

| Player 1 | Player 2 | Outcome |
|---|---|---|
| Go | Go | Collision |
| Go | Yield | North-South traffic flows |
| Yield | Go | East-West traffic flows |
| Yield | Yield | Mutual waiting / Gridlock |

The payoff model considers four parameters:

- **Green Reward:** Reward for successfully passing the intersection.
- **Wait Penalty:** Cost of waiting.
- **Collision Penalty:** Significant negative payoff for conflicting movements.
- **Gridlock Penalty:** Negative payoff when both directions wait.

The default payoff values are:

```python
green_reward = 6.0
wait_penalty = -2.0
collision_penalty = -12.0
gridlock_penalty = -5.0
```

These parameters are configurable and can also be loaded from the intersection dataset.

## Implemented Game Theory Concepts

### 1. Normal Form Game

Represents the interaction between the two traffic controllers using payoff matrices.

Both players select their strategies simultaneously, and each outcome produces a payoff for both players.

### 2. Extensive Form Game

Models the intersection as a sequential decision-making game.

The first player makes a decision, followed by the second player, who observes the first player's action.

The game is analyzed using **Backward Induction** to determine the optimal decision path.

### 3. Iterated Elimination of Strictly Dominated Strategies (IESDS)

The project introduces an expanded 3×3 game with an additional action:

- Go
- Yield
- Reckless_Rush

IESDS identifies and eliminates strictly dominated strategies iteratively until no more dominated strategies remain.

### 4. Beliefs and Best Response

Agents maintain beliefs about the probability of their opponent selecting each action.

For example:

```python
belief = [0.4, 0.6]
```

This represents an estimated probability distribution over the opponent's actions.

The agent calculates the expected payoff of its available actions and selects the action that maximizes its expected utility.

### 5. Pure Strategy Nash Equilibrium

Identifies strategy profiles where neither player can improve their payoff by unilaterally changing their strategy.

### 6. Mixed Strategy Nash Equilibrium (MSNE)

Calculates the probability distributions over available actions that make each player indifferent between their strategies.

The implementation uses expected payoff equations to calculate the equilibrium probabilities in a 2×2 game.

## Intelligent Agents

The project implements four different traffic control strategies:

| Agent | Strategy |
|---|---|
| Greedy Agent | Always chooses Go. |
| Random Agent | Randomly selects between Go and Yield. |
| Nash Equilibrium Agent | Selects actions according to the calculated mixed Nash equilibrium probabilities. |
| Adaptive Belief Agent | Updates beliefs about opponent behavior and selects a best response. |

### Adaptive Belief Agent

The adaptive agent is one of the main components of the project.

Its decision-making process consists of:

1. Maintaining estimated probabilities of the opponent's actions.
2. Calculating expected payoffs based on current beliefs.
3. Considering traffic queue observations when selecting an action.
4. Selecting the action with the highest expected payoff.
5. Occasionally exploring alternative actions.
6. Updating its beliefs after observing the opponent's decision.

This allows the agent to adapt its strategy based on the opponent's observed behavior rather than relying on a fixed strategy.

## Simulation and Performance Analysis

The project evaluates the four strategies through repeated simulations.

Each strategy is tested for **500 rounds**, with both agents interacting inside a simulated traffic environment.

The environment models:

- Vehicle arrivals from both directions.
- Traffic queues.
- Traffic flow and queue reduction.
- Collision events.
- Individual and combined player payoffs.

### Performance Metrics

The simulation records several metrics to evaluate the strategies:

- Average Total Payoff
- Cumulative System Payoff
- Collision Rate
- Average Queue Length
- Opponent Belief Evolution

### Generated Visualizations

The analysis module generates three performance visualizations:

| Visualization | Purpose |
|---|---|
| Safety and Waiting Comparison | Compares collision rates and average queue lengths. |
| Cumulative Payoff | Tracks cumulative system performance across simulation rounds. |
| Belief Convergence | Shows how adaptive agents update their beliefs over time. |

Generated results are saved inside the `results/` directory.

## Interactive Traffic Visualization

The project also includes a real-time traffic intersection simulation developed using **Pygame**.

It visually represents:

- A four-way road intersection.
- Moving vehicles with different vehicle types.
- Traffic lights and countdown timers.
- North-South and East-West traffic movement.
- Live agent decisions and accumulated payoffs.
- Opponent beliefs and collision events.

Users can switch between the four decision-making strategies during the simulation.

### Controls

| Key | Strategy |
|---|---|
| 1 | Greedy Baseline |
| 2 | Random Baseline |
| 3 | Static Mixed Nash |
| 4 | Adaptive Belief + Best Response |

## Dataset

The project uses `data/intersections.csv` to define different traffic intersections and their payoff parameters.

The dataset includes:

| Column | Description |
|---|---|
| intersection_id | Unique intersection identifier |
| name | Intersection name |
| ns_arrival_rate | North-South vehicle arrival rate |
| ew_arrival_rate | East-West vehicle arrival rate |
| green_reward | Reward for successful traffic flow |
| wait_penalty | Penalty for waiting |
| collision_penalty | Penalty for collisions |
| gridlock_penalty | Penalty for mutual waiting |

The current main program loads the first intersection from the dataset to configure the payoff model.

## Project Structure

```text
game-theory/
│
├── data/
│   ├── intersections.csv
│   └── agent_decisions.csv
│
├── results/
│   ├── performance_summary.csv
│   ├── 1_safety_and_wait_comparison.png
│   ├── 2_cumulative_payoff.png
│   └── 3_belief_convergence.png
│
├── src/
│   ├── agents.py
│   ├── analysis.py
│   ├── environment.py
│   ├── equilibrium.py
│   ├── extensive_form.py
│   ├── normal_form.py
│   ├── payoff.py
│   ├── simulation.py
│   └── strategies.py
│
├── main.py
├── visual_sim.py
├── test_nash.py
├── test_payoff.py
├── requirements.txt
└── README.md
```

## Technologies Used

- **Python** – Main programming language.
- **NumPy** – Payoff matrices, probability distributions, and numerical calculations.
- **Pandas** – Dataset handling and simulation results.
- **Matplotlib** – Performance analysis and visualization.
- **Pygame** – Interactive traffic simulation.

## Installation and Usage

### 1. Clone the Repository

```bash
git clone https://github.com/anasahmedx5/game-theory.git
cd game-theory
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Run the Project

```bash
python main.py
```

The main program will:

1. Load the intersection dataset.
2. Construct and display payoff matrices.
3. Perform IESDS analysis.
4. Calculate beliefs and best responses.
5. Find pure and mixed Nash Equilibria.
6. Display the extensive form game tree.
7. Run simulations for all four agent strategies.
8. Generate performance reports and plots.
9. Launch the interactive Pygame traffic simulation.

### 4. Run Individual Tests

To test Nash Equilibrium calculations:

```bash
python test_nash.py
```

To inspect the payoff matrix:

```bash
python test_payoff.py
```

## Project Focus

This project demonstrates how Game Theory can be applied to intelligent traffic management by modeling competing traffic controllers as rational decision-making agents.

It combines strategic analysis, equilibrium computation, adaptive beliefs, best-response decision-making, and multi-agent simulation to investigate how different strategies influence traffic safety and efficiency.