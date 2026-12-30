class SentinelState:

    def __init__(self, mission):

        self.data = {
            "mission": mission,
            "plan": {},
            "logs_results": [],
            "network_results": [],
            "security_findings": [],
            "verification": None,
            "final_report": None,
            "report_path": None,
            "agent_status": {},
            "errors": [],
            "mission_status": "running",
        }

    def update(self, key, value):

        self.data[key] = value

    def get(self, key, default=None):
        return self.data.get(key, default)

    def record_agent_success(self, agent_name):

        self.data["agent_status"][agent_name] = "success"

    def record_agent_failure(self, agent_name, error):

        self.data["agent_status"][agent_name] = "failed"

        self.data["errors"].append(
            {
                "agent": agent_name,
                "error": str(error),
            }
        )

    def finish(self):

        if self.data["errors"]:
            self.data["mission_status"] = "partial_failure"
        else:
            self.data["mission_status"] = "completed"

    def display(self):

        print("\n===== SHARED STATE =====")

        for key, value in self.data.items():
            print(f"{key} : {value}")


if __name__ == "__main__":

    state = SentinelState("Analyse les activités suspectes du système.")

    state.update(
        "logs_results",
        ["Connexion suspecte détectée"],
    )

    state.record_agent_success("log_agent")

    state.record_agent_failure(
        "network_agent",
        "Erreur de connexion à Ollama",
    )

    state.finish()
    state.display()
