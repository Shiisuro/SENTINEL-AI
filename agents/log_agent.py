from tools.log_tools import analyze_logs


class LogAgent:

    def __init__(self):
        self.name = "Log Agent"

    def run(self, state):

        print(f"\n[{self.name}] Analyse des logs...")

        results = analyze_logs()

        state.update("logs_results", results)

        print(f"[{self.name}] Résultats enregistrés dans le Shared State.")
        print(f"[{self.name}] Analyse terminée.")

        return results
