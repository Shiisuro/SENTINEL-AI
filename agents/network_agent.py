from tools.network_tools import analyze_network


class NetworkAgent:

    def __init__(self):
        self.name = "Network Agent"

    def run(self, state):

        print(f"\n[{self.name}] Analyse du réseau...")

        # Récupération des résultats du Log Agent.
        logs_results = state.get("logs_results")

        print(f"\n[{self.name}] Contexte reçu du Log Agent :")
        print(logs_results)

        # Analyse du réseau.
        network_results = analyze_network()

        # Mise en commun des observations.
        combined_findings = {
            "logs_observations": logs_results,
            "network_observations": network_results,
        }

        # Enregistrement dans le Shared State.
        state.update("network_results", network_results)
        state.update("security_findings", combined_findings)

        print(f"\n[{self.name}] Analyse croisée terminée.")
        print(f"[{self.name}] Résultats enregistrés.")

        return combined_findings
