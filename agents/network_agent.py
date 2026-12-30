import json

import ollama

from tools.network_tools import analyze_network


class NetworkAgent:

    def __init__(self):
        self.name = "Network Agent"
        self.model = "qwen2.5:7b"

    def run(self, state):

        print(f"\n[{self.name}] Analyse du réseau...")

        logs_results = state.get("logs_results") or []

        print(f"\n[{self.name}] Contexte reçu du Log Agent :")
        print(logs_results)

        network_results = analyze_network()

        observations = {
            "logs_observations": logs_results,
            "network_observations": network_results,
        }

        response = ollama.chat(
            model=self.model,
            format="json",
            messages=[
                {
                    "role": "system",
                    "content": (
                        "Tu es un analyste réseau en cybersécurité. "
                        "Compare les observations des logs et du réseau. "
                        "Identifie les correspondances, incohérences "
                        "et éventuels signaux suspects. "
                        "N'invente aucune information. "
                        "Retourne un JSON avec les champs "
                        "'correlations', 'findings' et 'explanation'. "
                        "Les champs correlations et findings doivent "
                        "être des listes de chaînes de caractères."
                    ),
                },
                {
                    "role": "user",
                    "content": json.dumps(observations, ensure_ascii=False),
                },
            ],
        )

        analysis = json.loads(response.message.content)

        if not isinstance(analysis.get("correlations"), list):
            raise ValueError("Format invalide : correlations doit être une liste.")

        if not isinstance(analysis.get("findings"), list):
            raise ValueError("Format invalide : findings doit être une liste.")

        combined_findings = {
            **observations,
            "cross_analysis": analysis,
        }

        state.update("network_results", network_results)
        state.update("security_findings", combined_findings)

        print(f"\n[{self.name}] Analyse croisée terminée.")
        print(analysis)

        return combined_findings
