class VerifierAgent:

    def __init__(self):
        self.name = "Verifier Agent"

    def run(self, state):

        print(f"\n[{self.name}] Vérification des résultats...")

        logs_results = state.get("logs_results")
        network_results = state.get("network_results")

        issues = []

        # Vérifier la présence des résultats.
        if not logs_results:
            issues.append("Aucun résultat disponible pour les logs.")

        if not network_results:
            issues.append("Aucun résultat disponible pour le réseau.")

        # Vérifier les observations liées aux IP inconnues.
        if logs_results and network_results:

            logs_unknown_ip = any("IP inconnue" in result for result in logs_results)

            network_unknown_ip = any(
                "IP inconnue" in result for result in network_results
            )

            if logs_unknown_ip and network_unknown_ip:
                print(
                    f"[{self.name}] Observation cohérente : "
                    "IP inconnue détectée dans les deux analyses."
                )

            elif logs_unknown_ip and not network_unknown_ip:
                issues.append(
                    "Les logs signalent une IP inconnue, "
                    "mais le réseau ne confirme pas cette observation."
                )

        verification = {
            "status": "verified" if not issues else "issues_found",
            "issues": issues,
        }

        state.update("verification", verification)

        print(f"[{self.name}] Statut : {verification['status']}")
        print(f"[{self.name}] Vérification terminée.")

        return verification
