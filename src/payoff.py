import numpy as np


class TrafficPayoffModel:
    def __init__(
        self,
        green_reward: float = 6.0,
        wait_penalty: float = -2.0,
        collision_penalty: float = -12.0,
        gridlock_penalty: float = -5.0,
    ):
        self.green_reward = green_reward
        self.wait_penalty = wait_penalty
        self.collision_penalty = collision_penalty
        self.gridlock_penalty = gridlock_penalty

    def get_2x2_matrices(self):
        actions = ["Go", "Yield"]
        u1 = np.array([
            [self.collision_penalty, self.green_reward],
            [self.wait_penalty, self.gridlock_penalty],
        ], dtype=float)
        u2 = np.array([
            [self.collision_penalty, self.wait_penalty],
            [self.green_reward, self.gridlock_penalty],
        ], dtype=float)
        return actions, u1, u2

    def get_3x3_dominance_matrices(self):
        actions = ["Go", "Yield", "Reckless_Rush"]
        u1 = np.array([
            [self.collision_penalty, self.green_reward, -14.0],
            [self.wait_penalty, self.gridlock_penalty, -4.0],
            [self.collision_penalty - 4.0, self.green_reward - 3.0, -20.0],
        ], dtype=float)
        u2 = np.array([
            [self.collision_penalty, self.wait_penalty, self.collision_penalty - 4.0],
            [self.green_reward, self.gridlock_penalty, self.green_reward - 3.0],
            [-14.0, -4.0, -20.0],
        ], dtype=float)
        return actions, u1, u2
