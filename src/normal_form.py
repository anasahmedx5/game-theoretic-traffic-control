import numpy as np


class NormalFormGame:
    def __init__(self, actions_p1, actions_p2, u1: np.ndarray, u2: np.ndarray):
        self.actions_p1 = list(actions_p1)
        self.actions_p2 = list(actions_p2)
        self.u1 = np.array(u1, dtype=float)
        self.u2 = np.array(u2, dtype=float)

    def expected_payoff_p1(self, sigma1: np.ndarray, belief_theta2: np.ndarray) -> float:
        return float(np.asarray(sigma1, dtype=float) @ self.u1 @ np.asarray(belief_theta2, dtype=float))

    def expected_payoff_p2(self, belief_theta1: np.ndarray, sigma2: np.ndarray) -> float:
        return float(np.asarray(belief_theta1, dtype=float) @ self.u2 @ np.asarray(sigma2, dtype=float))

    def display_matrix(self, title: str = "Normal Form Payoff Matrix"):
        print(f"\n=== {title} ===")
        corner = "NS / EW"
        header = f"{corner:<15}" + "".join([f"{a:<18}" for a in self.actions_p2])
        print(header)
        print("-" * len(header))
        for i, a1 in enumerate(self.actions_p1):
            row_str = f"{a1:<15}"
            for j in range(len(self.actions_p2)):
                cell = f"({self.u1[i, j]:+.1f}, {self.u2[i, j]:+.1f})"
                row_str += f"{cell:<18}"
            print(row_str)
