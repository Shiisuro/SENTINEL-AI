import json
from agents.report_agent import ReportAgent
from agents.shared_state import SentinelState

if __name__ == "__main__":

    state = SentinelState("Analyser les activités suspectes du système.")

    state.update(
        "plan",
        {
            "selected_agents": ["log_agent", "network_agent"],
            "reason": "Analyse croisée des logs et du réseau.",
        },
    )

    state.update(
        "logs_results",
        [
            "Tentative de connexion échouée",
            "Adresse IP inconnue détectée",
            "Connexion inhabituelle",
        ],
    )

    state.update(
        "network_results",
        [
            "Connexion détectée depuis une IP inconnue",
            "Trafic réseau inhabituel",
            "Port inhabituel détecté",
        ],
    )

    state.update(
        "verification",
        {
            "status": "issues_found",
            "issues": ["Activités suspectes détectées."],
            "explanation": (
                "Plusieurs observations sont suspectes, "
                "sans preuve de compromission."
            ),
        },
    )

    report_agent = ReportAgent()
    report = report_agent.run(state)

    print("\n========== RAPPORT SENTINEL AI ==========")
    print(json.dumps(report, indent=4, ensure_ascii=False))
