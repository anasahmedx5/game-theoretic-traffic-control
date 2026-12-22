import numpy as np


class TrafficIntersectionEnv:
    def __init__(
        self,
        payoff_model,
        ns_arrival_rate: float = 0.60,
        ew_arrival_rate: float = 0.50,
        seed: int = 42,
    ):
        self.payoff_model = payoff_model
        self.actions, self.u1, self.u2 = payoff_model.get_2x2_matrices()
        self.ns_arrival_rate = ns_arrival_rate
        self.ew_arrival_rate = ew_arrival_rate
        self.rng = np.random.default_rng(seed)
        self.reset()

    def reset(self):
        self.ns_queue = 5
        self.ew_queue = 5
        self.step_count = 0

    def get_observations(self):
        return (
            {"my_queue": self.ns_queue, "opp_queue": self.ew_queue},
            {"my_queue": self.ew_queue, "opp_queue": self.ns_queue},
        )

    def step(self, ns_action: str, ew_action: str):
        self.step_count += 1
        i = self.actions.index(ns_action)
        j = self.actions.index(ew_action)

        ns_payoff = float(self.u1[i, j])
        ew_payoff = float(self.u2[i, j])

        self.ns_queue += int(self.rng.poisson(self.ns_arrival_rate * 3))
        self.ew_queue += int(self.rng.poisson(self.ew_arrival_rate * 3))

        collision = 0
        if ns_action == "Go" and ew_action == "Go":
            collision = 1
        elif ns_action == "Go" and ew_action == "Yield":
            self.ns_queue -= min(self.ns_queue, 4)
        elif ns_action == "Yield" and ew_action == "Go":
            self.ew_queue -= min(self.ew_queue, 4)

        self.ns_queue = min(self.ns_queue, 50)
        self.ew_queue = min(self.ew_queue, 50)

        return {
            "round": self.step_count,
            "ns_action": ns_action,
            "ew_action": ew_action,
            "ns_payoff": ns_payoff,
            "ew_payoff": ew_payoff,
            "collision": collision,
            "avg_queue_length": (self.ns_queue + self.ew_queue) / 2.0,
        }
