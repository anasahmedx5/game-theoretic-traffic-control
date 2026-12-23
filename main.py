import numpy as np
import pandas as pd
from src.payoff import TrafficPayoffModel
from src.normal_form import NormalFormGame
from src.extensive_form import ExtensiveFormIntersectionGame
from src.strategies import iesds, best_response_p1
from src.equilibrium import find_pure_nash_equilibria, solve_2x2_mixed_nash
from src.simulation import run_all_simulations
from src.analysis import analyze_and_plot

from visual_sim import run_visual_simulation


def main():
    print("=================================================================")
    print("  INTELLIGENT SMART TRAFFIC CONTROL USING GAME THEORY (PYTHON)   ")
    print("=================================================================")

    intersections = pd.read_csv("data/intersections.csv")
    primary = intersections.iloc[0]
    print(f"Loaded Intersection: {primary['name']} ({primary['intersection_id']})")

    model = TrafficPayoffModel(
        green_reward=primary["green_reward"],
        wait_penalty=primary["wait_penalty"],
        collision_penalty=primary["collision_penalty"],
        gridlock_penalty=primary["gridlock_penalty"],
    )

    actions_2x2, u1_2x2, u2_2x2 = model.get_2x2_matrices()
    NormalFormGame(actions_2x2, actions_2x2, u1_2x2, u2_2x2).display_matrix("2x2 Normal Form Intersection Game")

    actions_3x3, u1_3x3, u2_3x3 = model.get_3x3_dominance_matrices()
    NormalFormGame(actions_3x3, actions_3x3, u1_3x3, u2_3x3).display_matrix("3x3 Expanded Game (Before IESDS)")

    iesds_res = iesds(actions_3x3, actions_3x3, u1_3x3, u2_3x3)
    print("\n=== Dominance & IESDS Reduction ===")
    for step in iesds_res["elimination_steps"]:
        print(" -", step)
    print("Rationalizable Strategies Remaining:", iesds_res["rationalizable_p1"])

    belief_ew = np.array([0.4, 0.6])
    br_ns, exp_ns = best_response_p1(u1_2x2, actions_2x2, belief_ew)
    print("\n=== Beliefs & Best Response ===")
    print(f"Given Belief theta_EW = {belief_ew}, Expected Payoffs for NS = {exp_ns} -> Best Response: {br_ns}")

    pure_ne = find_pure_nash_equilibria(actions_2x2, actions_2x2, u1_2x2, u2_2x2)
    print("\n=== Pure Strategy Nash Equilibria ===")
    for eq in pure_ne:
        print(f" - Profile {eq['profile']} -> Payoffs {eq['payoffs']}")

    msne = solve_2x2_mixed_nash(actions_2x2, actions_2x2, u1_2x2, u2_2x2)
    print("\n=== Mixed Strategy Nash Equilibrium (MSNE) ===")
    print(" - NS Mixed Strategy:", msne["p1_mixed_strategy"])
    print(" - EW Mixed Strategy:", msne["p2_mixed_strategy"])
    print(" - Expected Equilibrium Payoffs:", msne["expected_payoffs"])

    ext_game = ExtensiveFormIntersectionGame(
        green_reward=primary["green_reward"],
        wait_penalty=primary["wait_penalty"],
        collision_penalty=primary["collision_penalty"],
        gridlock_penalty=primary["gridlock_penalty"],
    )
    ext_game.display_tree()

    run_all_simulations(model, msne, rounds=500, output_csv="data/agent_decisions.csv")
    analyze_and_plot(csv_path="data/agent_decisions.csv", results_dir="results")


if __name__ == "__main__":
    main()
    run_visual_simulation()
