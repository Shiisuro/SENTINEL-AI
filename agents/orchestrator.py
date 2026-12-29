from agents.log_agent import LogAgent
from agents.network_agent import NetworkAgent
from agents.planner import SentinelPlanner


class SentinelOrchestrator:

    def __init__(self):
        self.planner = SentinelPlanner()
        self.log_agent = LogAgent()
        self.network_agent = NetworkAgent()

    def run(self, mission):

        print("\n================================")
        print("      SENTINEL AI ORCHESTRATOR")
        print("================================")

        print(f"\nMission reçue : {mission}")

        # Le Planner construit le plan avec Qwen.
        plan = self.planner.plan(mission)

        print("\n[ORCHESTRATOR] Plan établi.")
        print("Agents sélectionnés :", plan["selected_agents"])
        print("Raison :", plan["reason"])

        results = {
            "mission": mission,
            "plan": plan,
            "agents_results": {},
        }

        # Python exécute uniquement les agents sélectionnés.
        for agent_name in plan["selected_agents"]:

            if agent_name == "log_agent":
                results["agents_results"]["logs"] = self.log_agent.run()

            elif agent_name == "network_agent":
                results["agents_results"]["network"] = self.network_agent.run()

        print("\n[ORCHESTRATOR] Mission terminée.")

        return results


if __name__ == "__main__":

    orchestrator = SentinelOrchestrator()

    final_results = orchestrator.run("Prépare-moi une recette de gâteau au chocolat.")

    print("\n========== RAPPORT GLOBAL ==========")
    print(final_results)
