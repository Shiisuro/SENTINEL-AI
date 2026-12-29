from agents.shared_state import SentinelState
from agents.verifier_agent import VerifierAgent


if __name__ == "__main__":

    state = SentinelState(
        "Vérifier une éventuelle incohérence entre les analyses."
    )

    # Simulation des résultats du Log Agent.
    state.update(
        "logs_results",
        ["Adresse IP inconnue détectée"]
    )

    # Simulation des résultats du Network Agent.
    state.update(
        "network_results",
        ["Trafic réseau habituel"]
    )

    # Lancement du Verifier Agent.
    verifier = VerifierAgent()
    result = verifier.run(state)

    print("\n===== RÉSULTAT DU TEST =====")
    print(result)