import numpy as np


class BaseTrafficAgent:
    def __init__(self, name: str, actions: list):
        self.name = name
        self.actions = list(actions)

    def select_action(self, observation: dict = None) -> str:
        raise NotImplementedError

    def update(self, my_action: str, opponent_action: str, payoff: float):
        pass


class GreedyAgent(BaseTrafficAgent):
    def select_action(self, observation: dict = None) -> str:
        return "Go"


class RandomAgent(BaseTrafficAgent):
    def __init__(self, name: str, actions: list, seed: int = 42):
        super().__init__(name, actions)
        self.rng = np.random.default_rng(seed)

    def select_action(self, observation: dict = None) -> str:
        return str(self.rng.choice(self.actions))


class NashEquilibriumAgent(BaseTrafficAgent):
    def __init__(self, name: str, actions: list, mixed_probs: np.ndarray, seed: int = 42):
        super().__init__(name, actions)
        self.mixed_probs = np.asarray(mixed_probs, dtype=float)
        self.rng = np.random.default_rng(seed)

    def select_action(self, observation: dict = None) -> str:
        return str(self.rng.choice(self.actions, p=self.mixed_probs))


class AdaptiveBeliefAgent(BaseTrafficAgent):
    def __init__(self, name: str, actions: list, payoff_matrix: np.ndarray, is_player1: bool = True, seed: int = 42):
        super().__init__(name, actions)
        self.payoff_matrix = np.array(payoff_matrix, dtype=float)
        self.is_player1 = is_player1
        self.opponent_counts = np.ones(len(actions), dtype=float)
        self.rng = np.random.default_rng(seed)

    def get_belief(self) -> np.ndarray:
        return self.opponent_counts / np.sum(self.opponent_counts)

    def select_action(self, observation: dict = None) -> str:
        belief = self.get_belief()
        expected_u = (self.payoff_matrix @ belief) if self.is_player1 else (belief @ self.payoff_matrix)

        if observation is not None:
            my_q = observation.get("my_queue", 0)
            opp_q = observation.get("opp_queue", 0)
            expected_u = expected_u.copy()
            expected_u[0] += 0.15 * (my_q - opp_q)

        if self.rng.random() < 0.05:
            return str(self.rng.choice(self.actions))

        return self.actions[int(np.argmax(expected_u))]

    def update(self, my_action: str, opponent_action: str, payoff: float):
        if opponent_action in self.actions:
            self.opponent_counts[self.actions.index(opponent_action)] += 1.0
