import numpy as np
from src.payoff import TrafficPayoffModel
from src.equilibrium import find_pure_nash_equilibria, solve_2x2_mixed_nash

model = TrafficPayoffModel()
actions, u1, u2 = model.get_2x2_matrices()

pure_equilibria = find_pure_nash_equilibria(actions, actions, u1, u2)
print("=== Pure Strategy Nash Equilibria ===")
for eq in pure_equilibria:
    print("Profile:", eq["profile"], "| Payoffs:", eq["payoffs"])

msne = solve_2x2_mixed_nash(actions, actions, u1, u2)
print("\n=== Mixed Strategy Nash Equilibrium (MSNE) ===")
print("NS Mixed Strategy:", msne["p1_mixed_strategy"])
print("EW Mixed Strategy:", msne["p2_mixed_strategy"])
print("Expected Payoffs:", msne["expected_payoffs"])

eu_p1 = u1 @ msne["sigma2"]
assert np.isclose(eu_p1[0], eu_p1[1]), "Indifference check failed!"
print(f"Indifference Verified: E[Go]={eu_p1[0]:.4f} == E[Yield]={eu_p1[1]:.4f}")
