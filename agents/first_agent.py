from tools.log_tools import analyze_logs
from tools.network_tools import analyze_network
class FirstAgent:
    def __init__(self, name):
        self.name = name

    def think(self, mission):
        print(f"\n[{self.name}] Mission reçue : {mission}")

        if "log" in mission.lower():
            action = "analyze_logs"

        elif "réseau" in mission.lower():
            action = "analyze_network"

        else:
            action = "unknown"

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

    def run(self, mission):
        action = self.think(mission)
        self.act(action)


agent = FirstAgent("SENTINEL")

agent.run("Analyse le réseau de l'entreprise")
