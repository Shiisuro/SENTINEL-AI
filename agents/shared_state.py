class SentinelState:

    def __init__(self, mission):

        self.data = {
            "mission": mission,
            "plan": {},
            "logs_results": [],
            "network_results": [],
            "security_findings": [],
            "final_report": None,
        }

    def update(self, key, value):

        self.data[key] = value

    def get(self, key):

        return self.data.get(key)

    def display(self):

        print("\n===== SHARED STATE =====")

        for key, value in self.data.items():
            print(f"{key} : {value}")


if __name__ == "__main__":

    state = SentinelState("Analyse les activités suspectes du système.")

    state.update("logs_results", ["Connexion suspecte détectée"])

    state.update("network_results", ["Trafic réseau inhabituel"])

    state.display()
