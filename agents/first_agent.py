import ollama
from tools.log_tools import analyze_logs
from tools.network_tools import analyze_network
class FirstAgent:
    def __init__(self, name):
        self.name = name

    def think(self, mission):
        print(f"\n[{self.name}] Mission reçue : {mission}")

        response = ollama.chat(
            model="qwen2.5:7b",
            messages=[
                {
                    "role": "system",
                    "content": "Tu es le cerveau de SENTINEL AI. Choisis l'outil adapté à la mission."
                },
                {
                    "role": "user",
                    "content": mission
                }
            ],
            tools=[
                {
                    "type": "function",
                    "function": {
                        "name": "analyze_logs",
                        "description": "Analyse les logs de sécurité.",
                        "parameters": {
                            "type": "object",
                            "properties": {},
                            "required": []
                        }
                    }
                },
                {
                    "type": "function",
                    "function": {
                        "name": "analyze_network",
                        "description": "Analyse le réseau et ses événements.",
                        "parameters": {
                            "type": "object",
                            "properties": {},
                            "required": []
                        }
                    }
                }
            ]
        )

        tool_calls = response.message.tool_calls

        if tool_calls:
            action = tool_calls[0].function.name
            print(f"[{self.name}] Outil demandé par Qwen : {action}")
            return action

        print("[AGENT] Aucun outil sélectionné.")
        return "unknown"

        action = response["message"]["content"].strip()

        print(f"[{self.name}] Décision de Qwen : {action}")

        return action

    def act(self, action):
        if action == "analyze_logs":
            print("[AGENT] Je lance l'analyse des logs.")

            results = analyze_logs()

        elif action == "analyze_network":
            print("[AGENT] Je lance l'analyse réseau.")

            results = analyze_network()

        else:
            print("[AGENT] Je ne sais pas traiter cette mission.")
            return

        print("[AGENT] Résultats reçus :")

        for event in results:
            print(f"- {event}")
            return results

    def run(self, mission):
        action = self.think(mission)

        results = self.act(action)

        if results is None:
            print("[AGENT] Impossible de poursuivre la mission.")
            return

        print("\n[AGENT] J'envoie les résultats à Qwen pour analyse...")

        response = ollama.chat(
            model="qwen2.5:7b",
            messages=[
                {
                    "role": "system",
                    "content": "Tu es l'agent SENTINEL AI. Analyse les résultats de l'outil et rédige une conclusion claire sur les événements détectés. N'invente aucune information."
                },
                {
                    "role": "user",
                    "content": f"Mission : {mission}\nRésultats : {results}"
                }
            ]
        )

        print("\n[SENTINEL] Analyse finale :")
        print(response.message.content)


agent = FirstAgent("SENTINEL")

agent.run("Analyse les logs de sécurité")
