class ExtensiveFormIntersectionGame:
    def __init__(self, green_reward=6.0, wait_penalty=-2.0, collision_penalty=-12.0, gridlock_penalty=-5.0):
        self.tree = {
            "player": "Player 1 (North-South)",
            "node": "Node_A (Root)",
            "actions": {
                "Go": {
                    "player": "Player 2 (East-West)",
                    "node": "Node_B (Observes NS=Go)",
                    "actions": {
                        "Go": {"terminal": "T1 (Collision)", "payoffs": (collision_penalty, collision_penalty)},
                        "Yield": {"terminal": "T2 (NS Flows)", "payoffs": (green_reward, wait_penalty)},
                    },
                },
                "Yield": {
                    "player": "Player 2 (East-West)",
                    "node": "Node_C (Observes NS=Yield)",
                    "actions": {
                        "Go": {"terminal": "T3 (EW Flows)", "payoffs": (wait_penalty, green_reward)},
                        "Yield": {"terminal": "T4 (Gridlock)", "payoffs": (gridlock_penalty, gridlock_penalty)},
                    },
                },
            },
        }

    def solve_backward_induction(self):
        node_b = self.tree["actions"]["Go"]["actions"]
        best_p2_after_go = max(node_b.items(), key=lambda item: item[1]["payoffs"][1])

        node_c = self.tree["actions"]["Yield"]["actions"]
        best_p2_after_yield = max(node_c.items(), key=lambda item: item[1]["payoffs"][1])

        if best_p2_after_go[1]["payoffs"][0] >= best_p2_after_yield[1]["payoffs"][0]:
            p1_choice = "Go"
            outcome = best_p2_after_go[1]
        else:
            p1_choice = "Yield"
            outcome = best_p2_after_yield[1]

        return {
            "p1_optimal_move": p1_choice,
            "equilibrium_path": f"NS:{p1_choice} -> EW:{best_p2_after_go[0] if p1_choice == 'Go' else best_p2_after_yield[0]}",
            "terminal_node": outcome["terminal"],
            "payoffs": outcome["payoffs"],
        }

    def display_tree(self):
        print("\n=== Extensive Form Game Tree ===")
        print(f"Root [{self.tree['node']}] - {self.tree['player']}")
        for a1, branch1 in self.tree["actions"].items():
            print(f"  |-- {a1} ---> [{branch1['node']}] - {branch1['player']}")
            for a2, leaf in branch1["actions"].items():
                print(f"  |     +-- {a2} ---> {leaf['terminal']} : Payoffs {leaf['payoffs']}")
        sol = self.solve_backward_induction()
        print(f"Backward Induction Result: {sol['equilibrium_path']} with payoffs {sol['payoffs']}")
        return sol
