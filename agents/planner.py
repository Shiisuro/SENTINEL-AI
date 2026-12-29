import json
import ollama


class SentinelPlanner:

    def __init__(self):
        self.model = "qwen2.5:7b"

        self.available_agents = {
            "log_agent": "Analyse les journaux et événements système.",
            "network_agent": "Analyse les connexions et événements réseau.",
        }

    def plan(self, mission):

        agents_description = json.dumps(self.available_agents, ensure_ascii=False)

        response = ollama.chat(
            model=self.model,
            format="json",
            messages=[
                {
                    "role": "system",
                    "content": (
                        "Tu es le planificateur de SENTINEL AI, "
                        "une plateforme d'analyse de cybersécurité. "
                        "Tu dois choisir les agents nécessaires "
                        "pour réaliser une mission. "
                        "Agents disponibles : "
                        f"{agents_description}. "
                        "Réponds uniquement avec un JSON contenant "
                        "deux champs : selected_agents (une liste "
                        "d'identifiants d'agents) et reason "
                        "(une explication courte). "
                        "N'invente aucun agent. "
                        "Si la mission ne concerne aucun agent "
                        "disponible, retourne une liste vide."
                    ),
                },
                {
                    "role": "user",
                    "content": mission,
                },
            ],
        )

        raw_content = response["message"]["content"]
        plan = json.loads(raw_content)

        selected_agents = plan.get("selected_agents", [])

        if not isinstance(selected_agents, list):
            raise ValueError("La liste des agents est invalide.")

        # Sécurité : seuls les agents autorisés sont acceptés.
        selected_agents = [
            agent for agent in selected_agents if agent in self.available_agents
        ]

        return {
            "selected_agents": list(dict.fromkeys(selected_agents)),
            "reason": plan.get("reason", "Aucune explication fournie."),
        }


if __name__ == "__main__":

    planner = SentinelPlanner()

    mission = "Analyse les connexions réseau inhabituelles."

    result = planner.plan(mission)

    print("\n===== PLAN DE SENTINEL AI =====")
    print("Mission :", mission)
    print("Agents sélectionnés :", result["selected_agents"])
    print("Raison :", result["reason"])
