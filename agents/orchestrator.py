from agents.report_agent import ReportAgent
from agents.log_agent import LogAgent
from agents.network_agent import NetworkAgent
from agents.planner import SentinelPlanner
from agents.shared_state import SentinelState
from agents.verifier_agent import VerifierAgent


class SentinelOrchestrator:

    def __init__(self):
        self.planner = SentinelPlanner()
        self.log_agent = LogAgent()
        self.network_agent = NetworkAgent()
        self.verifier_agent = VerifierAgent()
        self.report_agent = ReportAgent()

    def run(self, mission):

        print("\n================================")
        print("      SENTINEL AI ORCHESTRATOR")
        print("================================")

        print(f"\nMission reçue : {mission}")

        # 1. Planification
        plan = self.planner.plan(mission)

        print("\n[ORCHESTRATOR] Plan établi.")
        print("Agents sélectionnés :", plan["selected_agents"])
        print("Raison :", plan["reason"])

        # 2. Création de l'état partagé
        state = SentinelState(mission)
        state.update("plan", plan)

        # 3. Exécution des agents d'analyse
        for agent_name in plan["selected_agents"]:

            if agent_name == "log_agent":
                self.log_agent.run(state)

            elif agent_name == "network_agent":
                self.network_agent.run(state)

        # 4. Vérification des résultats
        if plan["selected_agents"]:
            self.verifier_agent.run(state)

        print("\n[ORCHESTRATOR] Mission terminée.")

        # 5. Génération du rapport final.
        self.report_agent.run(state)

        # 5. Affichage de l'état final
        state.display()

        return state.data


if __name__ == "__main__":

    orchestrator = SentinelOrchestrator()

    final_results = orchestrator.run(
        "Analyse les logs suspects et vérifie si le réseau présente des activités inhabituelles."
    )

    print("\n========== RAPPORT GLOBAL ==========")
    print(final_results)
