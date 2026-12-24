import os
import pandas as pd
import matplotlib.pyplot as plt


def analyze_and_plot(csv_path: str = "data/agent_decisions.csv", results_dir: str = "results"):
    os.makedirs(results_dir, exist_ok=True)
    df = pd.read_csv(csv_path)

    summary = df.groupby("scenario").agg(
        avg_total_payoff=("total_payoff", "mean"),
        cumulative_payoff=("total_payoff", "sum"),
        collision_rate_pct=("collision", lambda x: x.mean() * 100.0),
        avg_queue_length=("avg_queue_length", "mean"),
    ).reset_index()

    print("\n=== Simulation Performance Summary ===")
    print(summary.to_string(index=False))
    summary.to_csv(os.path.join(results_dir, "performance_summary.csv"), index=False)

    fig, axes = plt.subplots(1, 2, figsize=(12, 5))
    colors = ["#d9534f", "#f0ad4e", "#5bc0de", "#5cb85c"]

    axes[0].bar(summary["scenario"], summary["collision_rate_pct"], color=colors)
    axes[0].set_title("Collision Rate (%) by Strategy")
    axes[0].set_ylabel("Collision Percentage (%)")
    axes[0].tick_params(axis="x", rotation=20)

    axes[1].bar(summary["scenario"], summary["avg_queue_length"], color=colors)
    axes[1].set_title("Average Intersection Queue Length (Wait Time)")
    axes[1].set_ylabel("Avg Vehicles Waiting")
    axes[1].tick_params(axis="x", rotation=20)

    plt.tight_layout()
    plt.savefig(os.path.join(results_dir, "1_safety_and_wait_comparison.png"), dpi=300)
    plt.close()

    plt.figure(figsize=(10, 5))
    for scenario_name, group in df.groupby("scenario"):
        cum_payoff = group["total_payoff"].cumsum()
        plt.plot(group["round"], cum_payoff, label=scenario_name, linewidth=2)
    plt.title("Cumulative System Payoff Across 500 Rounds")
    plt.xlabel("Simulation Round")
    plt.ylabel("Cumulative Payoff (NS + EW)")
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig(os.path.join(results_dir, "2_cumulative_payoff.png"), dpi=300)
    plt.close()

    adaptive_df = df[df["scenario"] == "4_Adaptive_Belief_BR"]
    plt.figure(figsize=(10, 5))
    plt.plot(adaptive_df["round"], adaptive_df["ns_belief_ew_go"], label="NS Belief: P(EW = Go)", linewidth=2)
    plt.plot(adaptive_df["round"], adaptive_df["ew_belief_ns_go"], label="EW Belief: P(NS = Go)", linewidth=2)
    plt.title("Agent Belief Evolution Over Time (Adaptive Belief + Best Response)")
    plt.xlabel("Simulation Round")
    plt.ylabel("Estimated Opponent 'Go' Probability")
    plt.ylim(0, 1)
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig(os.path.join(results_dir, "3_belief_convergence.png"), dpi=300)
    plt.close()

    print(f"Charts saved inside '{results_dir}/'.")
    return summary
