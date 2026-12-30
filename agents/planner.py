import json

import ollama


class SentinelPlanner:

    def __init__(self):
        self.model = "qwen2.5:7b"

        self.available_agents = {
            "log_agent": "Analyse les journaux et événements système.",
            "network_agent": "Analyse les connexions et événements réseau.",
        }

        self.execution_order = [
            "log_agent",
            "network_agent",
        ]

    def plan(self, mission):

        agents_description = json.dumps(
            self.available_agents,
            ensure_ascii=False,
        )

        response = ollama.chat(
            model=self.model,
            format="json",
            messages=[
                {
                    "role": "system",
                    "content": (
                        "Tu es le planificateur de SENTINEL AI, "
                        "une plateforme d'analyse de cybersécurité. "
                        "Choisis uniquement les agents nécessaires "
                        "à la mission. "
                        f"Agents disponibles : {agents_description}. "
                        "Réponds uniquement en JSON avec deux champs : "
                        "selected_agents (liste d'identifiants) et "
                        "reason (explication courte). "
                        "N'invente aucun agent. "
                        "Si aucun agent ne correspond, retourne "
                        "une liste vide."
                    ),
                },
                {
                    "role": "user",
                    "content": mission,
                },
            ],
        )

        raw_content = response.message.content
        plan = json.loads(raw_content)

        selected_agents = plan.get("selected_agents", [])

        if not isinstance(selected_agents, list):
            raise ValueError("La liste des agents est invalide.")

        selected_agents = [
            agent
            for agent in selected_agents
            if isinstance(agent, str) and agent in self.available_agents
        ]

        selected_agents = list(dict.fromkeys(selected_agents))

        # Respect des dépendances entre agents.
        ordered_agents = [
            agent for agent in self.execution_order if agent in selected_agents
        ]

        return {
            "selected_agents": ordered_agents,
            "reason": plan.get(
                "reason",
                "Aucune explication fournie.",
            ),
        }


if __name__ == "__main__":

    planner = SentinelPlanner()

    mission = (
        "Analyse les logs suspects et vérifie "
        "si le réseau présente des activités inhabituelles."
    )

    result = planner.plan(mission)

    print("\n===== PLAN DE SENTINEL AI =====")
    print("Mission :", mission)
    print("Agents sélectionnés :", result["selected_agents"])
    print("Raison :", result["reason"])
