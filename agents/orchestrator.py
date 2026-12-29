from agents.log_agent import LogAgent
from agents.network_agent import NetworkAgent


class SentinelOrchestrator:

    def __init__(self):
        self.log_agent = LogAgent()
        self.network_agent = NetworkAgent()

    def run(self, mission):

        print("\n================================")
        print("      SENTINEL AI ORCHESTRATOR")
        print("================================")

        print(f"\nMission reçue : {mission}")

        print("\n[ORCHESTRATOR] Lancement du Log Agent...")
        log_results = self.log_agent.run()

        print("\n[ORCHESTRATOR] Lancement du Network Agent...")
        network_results = self.network_agent.run()

        results = {"mission": mission, "logs": log_results, "network": network_results}

        print("\n[ORCHESTRATOR] Mission terminée.")

        return results


if __name__ == "__main__":

    orchestrator = SentinelOrchestrator()

    final_results = orchestrator.run(
        "Analyser les événements suspects du système et du réseau."
    )

    print("\n========== RAPPORT GLOBAL ==========")
    print(final_results)
