import ollama

from tools.log_tools import analyze_logs
from tools.network_tools import analyze_network


class FirstAgent:
    def __init__(self, name):
        self.name = name
        self.max_steps = 5

    def think(self, messages):
        response = ollama.chat(
            model="qwen2.5:7b",
            messages=messages,
            tools=[
                {
                    "type": "function",
                    "function": {
                        "name": "analyze_logs",
                        "description": "Analyse les logs de sécurité.",
                        "parameters": {
                            "type": "object",
                            "properties": {},
                            "required": [],
                        },
                    },
                },
                {
                    "type": "function",
                    "function": {
                        "name": "analyze_network",
                        "description": "Analyse le réseau et ses événements.",
                        "parameters": {
                            "type": "object",
                            "properties": {},
                            "required": [],
                        },
                    },
                },
            ],
        )

        return response

    def act(self, action):
        if action == "analyze_logs":
            print("[AGENT] Exécution de l'analyse des logs...")
            results = analyze_logs()

        elif action == "analyze_network":
            print("[AGENT] Exécution de l'analyse réseau...")
            results = analyze_network()

        else:
            print(f"[AGENT] Outil non autorisé : {action}")
            return None

        print("[AGENT] Résultats reçus :")

        for event in results:
            print(f"- {event}")

        return results

    def run(self, mission):
        print(f"\n[{self.name}] Mission reçue : {mission}")

        messages = [
            {
                "role": "system",
                "content": (
                    "Tu es le cerveau de SENTINEL AI, un agent spécialisé "
                    "dans l'analyse de sécurité informatique. "
                    "Tu dois utiliser les outils disponibles pour mener "
                    "une investigation approfondie. "
                    "IMPORTANT : si l'analyse des logs révèle une adresse IP "
                    "inconnue, une connexion inhabituelle ou une activité "
                    "suspecte, tu DOIS appeler analyze_network avant de conclure. "
                    "Ne demande jamais à l'utilisateur si tu dois lancer cet outil : "
                    "prends toi-même cette décision. "
                    "Après chaque outil, analyse ses résultats et décide "
                    "de la prochaine action. "
                    "Quand tu as suffisamment d'informations, donne une conclusion claire. "
                    "Ne demande jamais d'outil pour une mission sans rapport "
                    "avec la cybersécurité."
                ),
            },
            {
                "role": "user",
                "content": mission,
            },
        ]

        for step in range(self.max_steps):
            print(f"\n[AGENT] Étape de réflexion {step + 1}/{self.max_steps}")

            response = self.think(messages)
            messages.append(response.message)

            tool_calls = response.message.tool_calls

            if not tool_calls:
                print("\n[SENTINEL] Analyse finale :")
                print(response.message.content)
                return

            for tool_call in tool_calls:
                action = tool_call.function.name

                print(f"[SENTINEL] Qwen demande : {action}")

                results = self.act(action)

                if results is None:
                    print("[AGENT] Arrêt : outil non disponible.")
                    return

                messages.append(
                    {
                        "role": "tool",
                        "tool_name": action,
                        "content": "\n".join(results),
                    }
                )

        print("[AGENT] Limite d'actions atteinte. Arrêt de la mission.")


agent = FirstAgent("SENTINEL")
agent.run("Analyse les logs de sécurité")
