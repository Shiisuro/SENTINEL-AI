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

        issues = []

        if not logs_results:
            issues.append("Aucun résultat disponible pour les logs.")

        if not network_results:
            issues.append("Aucun résultat disponible pour le réseau.")

        observations = {
            "logs_results": logs_results,
            "network_results": network_results,
            "python_issues": issues,
        }

        try:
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
                            "issues doit être une liste de chaînes. "
                            "explanation doit être une explication courte."
                        ),
                    },
                    {
                        "role": "user",
                        "content": json.dumps(
                            observations,
                            ensure_ascii=False,
                        ),
                    },
                ],
            )

            llm_result = json.loads(response.message.content)

            if not isinstance(llm_result, dict):
                raise ValueError("La réponse du modèle n'est pas un objet JSON.")

            llm_issues = llm_result.get("issues", [])

            if not isinstance(llm_issues, list):
                raise ValueError("Le champ issues doit être une liste.")

            if not all(isinstance(issue, str) for issue in llm_issues):
                raise ValueError("Les problèmes doivent être des chaînes.")

            issues.extend(llm_issues)

            explanation = llm_result.get(
                "explanation",
                "Aucune explication fournie.",
            )

            if not isinstance(explanation, str):
                raise ValueError("L'explication doit être une chaîne.")

            verification = {
                "status": "issues_found" if issues else "verified",
                "issues": issues,
                "explanation": explanation,
                "llm_available": True,
            }

        except Exception as error:

            print(f"[{self.name}] Erreur pendant l'analyse LLM : {error}")

            verification = {
                "status": "issues_found",
                "issues": issues + ["La vérification par le modèle LLM a échoué."],
                "explanation": (
                    "La vérification automatique n'a pas pu être terminée. "
                    "Les résultats doivent être examinés manuellement."
                ),
                "llm_available": False,
            }

        state.update("verification", verification)

        print(f"[{self.name}] Statut : {verification['status']}")
        print(f"[{self.name}] Explication : {verification['explanation']}")
        print(f"[{self.name}] Vérification terminée.")

        return verification
