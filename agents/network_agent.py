from tools.network_tools import analyze_network


class NetworkAgent:

    def __init__(self):
        self.name = "Network Agent"

    def run(self):
        print(f"\n[{self.name}] Analyse du réseau...")

        results = analyze_network()

        print(f"[{self.name}] Analyse terminée.")

        return results
