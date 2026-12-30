import json
from datetime import datetime
from pathlib import Path

import ollama


class ReportAgent:

    def __init__(self):
        self.name = "Report Agent"
        self.model = "qwen2.5:7b"
        self.reports_dir = Path(__file__).resolve().parent.parent / "reports"

    def run(self, state):

        print(f"\n[{self.name}] Génération du rapport...")

        verification = state.get("verification")
        errors = state.get("errors") or []
        agent_status = state.get("agent_status") or {}
        mission_status = state.get("mission_status", "unknown")

        observations = {
            "mission": state.get("mission"),
            "plan": state.get("plan"),
            "logs_results": state.get("logs_results"),
            "network_results": state.get("network_results"),
            "security_findings": state.get("security_findings"),
            "verification": verification,
        }

        # Détecter les échecs des agents précédents.
        failed_agents = [
            agent for agent, status in agent_status.items() if status != "success"
        ]

        analysis_incomplete = (
            bool(errors) or bool(failed_agents) or mission_status == "partial_failure"
        )

        verification_available = (
            isinstance(verification, dict) and verification.get("llm_available") is True
        )

        if analysis_incomplete:
            print(
                f"[{self.name}] Attention : analyse incomplète. "
                "Rapport prudent en cours de génération."
            )

            findings = [
                "L'analyse n'a pas pu être menée à son terme.",
                "Aucune conclusion fiable sur l'absence ou la présence "
                "d'une menace ne peut être tirée.",
            ]

            findings.extend(f"Agent en échec : {agent}" for agent in failed_agents)

            findings.extend(
                (
                    f"Erreur signalée : {error.get('error', str(error))}"
                    if isinstance(error, dict)
                    else f"Erreur signalée : {error}"
                )
                for error in errors
            )

            report = {
                "summary": (
                    "L'analyse est incomplète en raison d'un ou plusieurs "
                    "échecs techniques. Il est impossible de conclure "
                    "que le système est sain ou compromis."
                ),
                "risk_level": "medium",
                "findings": findings,
                "recommendations": [
                    "Corriger les erreurs signalées avant de relancer l'analyse.",
                    "Relancer les agents qui ont échoué.",
                    "Ne pas considérer cette analyse comme une validation "
                    "de la sécurité du système.",
                ],
                "verification_status": (
                    verification.get("status", "unavailable")
                    if isinstance(verification, dict)
                    else "unavailable"
                ),
                "verification_complete": False,
            }

        else:
            print(f"[{self.name}] Analyse des observations par Qwen...")

            response = ollama.chat(
                model=self.model,
                format="json",
                messages=[
                    {
                        "role": "system",
                        "content": (
                            "Tu es le Report Agent de SENTINEL AI. "
                            "Produis un rapport de cybersécurité à partir "
                            "des observations fournies. N'invente aucune "
                            "information. Ne présente jamais une suspicion "
                            "comme une compromission confirmée. "
                            "Le niveau de risque doit être low, medium "
                            "ou high. Réponds uniquement en JSON avec "
                            "les champs summary, risk_level, findings "
                            "et recommendations. findings et recommendations "
                            "doivent être des listes de chaînes."
                        ),
                    },
                    {
                        "role": "user",
                        "content": json.dumps(
                            observations,
                            ensure_ascii=False,
                        ),
                    },
                ],
            )

            report = json.loads(response.message.content)

            if not isinstance(report, dict):
                raise ValueError("Le rapport doit être un objet JSON.")

            required_fields = [
                "summary",
                "risk_level",
                "findings",
                "recommendations",
            ]

            if not all(field in report for field in required_fields):
                raise ValueError("Le rapport généré est incomplet.")

            if not isinstance(report["summary"], str):
                raise ValueError("Le résumé doit être une chaîne.")

            if report["risk_level"] not in ["low", "medium", "high"]:
                raise ValueError("Niveau de risque invalide.")

            for field in ["findings", "recommendations"]:
                if not isinstance(report[field], list):
                    raise ValueError(f"{field} doit être une liste.")

                if not all(isinstance(item, str) for item in report[field]):
                    raise ValueError(
                        f"Tous les éléments de {field} doivent être des chaînes."
                    )

            report["verification_status"] = (
                verification.get("status", "unknown")
                if isinstance(verification, dict)
                else "unavailable"
            )

            report["verification_complete"] = verification_available

            if not verification_available:
                report["findings"].append(
                    "Attention : la vérification LLM n'a pas abouti. "
                    "Les conclusions doivent être examinées manuellement."
                )

        # Ajouter les informations communes et sauvegarder le rapport.
        report["generated_at"] = (
            datetime.now().astimezone().isoformat(timespec="seconds")
        )

        self.reports_dir.mkdir(parents=True, exist_ok=True)

        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S_%f")
        filename = f"sentinel_report_{timestamp}.json"
        report_path = self.reports_dir / filename

        with report_path.open("w", encoding="utf-8") as file:
            json.dump(report, file, indent=4, ensure_ascii=False)

        state.update("final_report", report)
        state.update("report_path", str(report_path))

        print(f"[{self.name}] Rapport généré.")
        print(f"[{self.name}] Niveau de risque : {report['risk_level']}")
        print(
            f"[{self.name}] Vérification complète : "
            f"{report['verification_complete']}"
        )
        print(f"[{self.name}] Rapport sauvegardé : {report_path}")

        return report
