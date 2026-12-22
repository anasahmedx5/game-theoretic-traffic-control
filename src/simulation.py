import os
import pandas as pd
from src.environment import TrafficIntersectionEnv
from src.agents import GreedyAgent, RandomAgent, NashEquilibriumAgent, AdaptiveBeliefAgent


def run_all_simulations(payoff_model, msne_result: dict, rounds: int = 500, output_csv: str = "data/agent_decisions.csv"):
    actions, u1, u2 = payoff_model.get_2x2_matrices()

    scenarios = {
        "1_Greedy_Baseline": (
            GreedyAgent("NS_Greedy", actions),
            GreedyAgent("EW_Greedy", actions),
        ),
        "2_Random_Baseline": (
            RandomAgent("NS_Random", actions, seed=10),
            RandomAgent("EW_Random", actions, seed=20),
        ),
        "3_Static_MSNE": (
            NashEquilibriumAgent("NS_MSNE", actions, msne_result["sigma1"], seed=30),
            NashEquilibriumAgent("EW_MSNE", actions, msne_result["sigma2"], seed=40),
        ),
        "4_Adaptive_Belief_BR": (
            AdaptiveBeliefAgent("NS_Adaptive", actions, u1, is_player1=True, seed=50),
            AdaptiveBeliefAgent("EW_Adaptive", actions, u2, is_player1=False, seed=60),
        ),
    }

    records = []
    for scenario_name, (agent_ns, agent_ew) in scenarios.items():
        env = TrafficIntersectionEnv(payoff_model, ns_arrival_rate=0.60, ew_arrival_rate=0.50, seed=100)
        for _ in range(rounds):
            obs_ns, obs_ew = env.get_observations()
            act_ns = agent_ns.select_action(obs_ns)
            act_ew = agent_ew.select_action(obs_ew)

            step_info = env.step(act_ns, act_ew)

            agent_ns.update(act_ns, act_ew, step_info["ns_payoff"])
            agent_ew.update(act_ew, act_ns, step_info["ew_payoff"])

            ns_belief_go = agent_ns.get_belief()[0] if hasattr(agent_ns, "get_belief") else 0.5
            ew_belief_go = agent_ew.get_belief()[0] if hasattr(agent_ew, "get_belief") else 0.5

            records.append({
                "scenario": scenario_name,
                "round": step_info["round"],
                "ns_action": act_ns,
                "ew_action": act_ew,
                "ns_payoff": step_info["ns_payoff"],
                "ew_payoff": step_info["ew_payoff"],
                "total_payoff": step_info["ns_payoff"] + step_info["ew_payoff"],
                "ns_belief_ew_go": round(float(ns_belief_go), 4),
                "ew_belief_ns_go": round(float(ew_belief_go), 4),
                "collision": step_info["collision"],
                "avg_queue_length": step_info["avg_queue_length"],
            })

    df = pd.DataFrame(records)
    os.makedirs(os.path.dirname(output_csv), exist_ok=True)
    df.to_csv(output_csv, index=False)
    print(f"\nSaved {len(df)} simulation records to '{output_csv}'.")
    return df
