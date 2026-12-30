import json

import ollama


class VerifierAgent:

    def __init__(self):
        self.name = "Verifier Agent"
        self.model = "qwen2.5:7b"

    def run(self, state):

        print(f"\n[{self.name}] Vérification des résultats...")

        logs_results = state.get("logs_results")
        network_results = state.get("network_results")

        # Première vérification avec Python.
        issues = []

        if not logs_results:
            issues.append("Aucun résultat disponible pour les logs.")

        if not network_results:
            issues.append("Aucun résultat disponible pour le réseau.")

        # Préparation des observations pour Qwen.
        observations = {
            "logs_results": logs_results,
            "network_results": network_results,
            "python_issues": issues,
        }

        # Analyse des observations par le LLM.
        response = ollama.chat(
            model=self.model,
            format="json",
            messages=[
                {
                    "role": "system",
                    "content": (
                        "Tu es un agent de vérification en cybersécurité. "
                        "Analyse les observations fournies. "
                        "Identifie les contradictions, les informations "
                        "manquantes et les conclusions insuffisamment "
                        "justifiées. Ne considère jamais une suspicion "
                        "comme une preuve de compromission. "
                        "Réponds uniquement en JSON avec trois champs : "
                        "status, issues et explanation. "
                        "status doit être verified ou issues_found. "
                        "issues doit être une liste de problèmes. "
                        "explanation doit être une explication courte."
                    ),
                },
                {
                    "role": "user",
                    "content": json.dumps(observations, ensure_ascii=False),
                },
            ],
        )

        llm_result = json.loads(response["message"]["content"])

        # Combinaison des problèmes Python et LLM.
        all_issues = issues + llm_result.get("issues", [])

        verification = {
            "status": ("issues_found" if all_issues else "verified"),
            "issues": all_issues,
            "explanation": llm_result.get("explanation", "Aucune explication fournie."),
        }

        state.update("verification", verification)

        print(f"[{self.name}] Statut : {verification['status']}")
        print(f"[{self.name}] Explication : {verification['explanation']}")
        print(f"[{self.name}] Vérification terminée.")

        return verification
