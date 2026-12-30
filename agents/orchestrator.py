from agents.report_agent import ReportAgent
from agents.log_agent import LogAgent
from agents.network_agent import NetworkAgent
from agents.planner import SentinelPlanner
from agents.shared_state import SentinelState
from agents.verifier_agent import VerifierAgent


class SentinelOrchestrator:

    def __init__(self):
        self.planner = SentinelPlanner()
        self.log_agent = LogAgent()
        self.network_agent = NetworkAgent()
        self.verifier_agent = VerifierAgent()
        self.report_agent = ReportAgent()

    def run(self, mission):

        print("\n================================")
        print("      SENTINEL AI ORCHESTRATOR")
        print("================================")
        print(f"\nMission reçue : {mission}")

        state = SentinelState(mission)

        # 1. Planification
        try:
            plan = self.planner.plan(mission)
            state.update("plan", plan)

            print("\n[ORCHESTRATOR] Plan établi.")
            print("Agents sélectionnés :", plan["selected_agents"])
            print("Raison :", plan["reason"])

        except Exception as error:
            state.record_agent_failure("planner", error)
            state.finish()
            state.display()
            return state.data

        selected_agents = plan["selected_agents"]

        # Refus des missions hors du périmètre de SENTINEL AI.
        if not selected_agents:
            state.update(
                "mission_status",
                "rejected",
            )
            state.update(
                "rejection_reason",
                "Cette mission ne concerne pas les capacités de cybersécurité disponibles.",
            )

            print("\n[ORCHESTRATOR] Mission refusée.")
            print(state.get("rejection_reason"))

            state.display()
            return state.data

        # 2. Exécution du Log Agent
        if "log_agent" in selected_agents:

            try:
                self.log_agent.run(state)
                state.record_agent_success("log_agent")

            except Exception as error:
                state.record_agent_failure("log_agent", error)
                print(f"[ORCHESTRATOR] Échec du Log Agent : {error}")

        # 3. Exécution du Network Agent
        if "network_agent" in selected_agents:

            if (
                "log_agent" in selected_agents
                and state.get("agent_status").get("log_agent") != "success"
            ):
                state.record_agent_failure(
                    "network_agent",
                    "Exécution annulée : le Log Agent a échoué.",
                )

            else:
                try:
                    self.network_agent.run(state)
                    state.record_agent_success("network_agent")

                except Exception as error:
                    state.record_agent_failure("network_agent", error)
                    print(f"[ORCHESTRATOR] Échec du Network Agent : {error}")

        # 4. Vérification des résultats
        analysis_failed = any(
            state.get("agent_status").get(agent) == "failed"
            for agent in selected_agents
        )

        if selected_agents and not analysis_failed:

            try:
                self.verifier_agent.run(state)
                state.record_agent_success("verifier_agent")

            except Exception as error:
                state.record_agent_failure("verifier_agent", error)
                print(f"[ORCHESTRATOR] Échec du Verifier Agent : {error}")

        elif analysis_failed:
            print(
                "\n[ORCHESTRATOR] Vérification ignorée : "
                "une analyse nécessaire a échoué."
            )

        # 5. Génération du rapport
        if state.get("errors"):
            print("\n[ORCHESTRATOR] Attention : " "la mission contient des erreurs.")

        try:
            self.report_agent.run(state)
            state.record_agent_success("report_agent")

        except Exception as error:
            state.record_agent_failure("report_agent", error)
            print(f"[ORCHESTRATOR] Échec du Report Agent : {error}")

        # 6. État final
        state.finish()

        print("\n[ORCHESTRATOR] Mission terminée.")
        print("[ORCHESTRATOR] Statut :", state.get("mission_status"))

        state.display()

        return state.data


if __name__ == "__main__":

    orchestrator = SentinelOrchestrator()

    final_results = orchestrator.run(
        "Analyse les logs suspects et vérifie si le réseau présente des activités inhabituelles."
    )

    print("\n========== RAPPORT GLOBAL ==========")
    print(final_results)
