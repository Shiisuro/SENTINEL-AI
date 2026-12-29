from tools.log_tools import analyze_logs


class LogAgent:

    def __init__(self):
        self.name = "Log Agent"

    def run(self):
        print(f"\n[{self.name}] Analyse des logs...")

        results = analyze_logs()

        print(f"[{self.name}] Analyse terminée.")

        return results
