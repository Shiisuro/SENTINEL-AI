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

        observations = {
            "mission": state.get("mission"),
            "plan": state.get("plan"),
            "logs_results": state.get("logs_results"),
            "network_results": state.get("network_results"),
            "verification": state.get("verification"),
        }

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
                    "content": json.dumps(observations, ensure_ascii=False),
                },
            ],
        )

        report = json.loads(response["message"]["content"])

        required_fields = [
            "summary",
            "risk_level",
            "findings",
            "recommendations",
        ]

        if not all(field in report for field in required_fields):
            raise ValueError("Le rapport généré est incomplet.")

        if report["risk_level"] not in ["low", "medium", "high"]:
            raise ValueError("Niveau de risque invalide.")

        if not isinstance(report["findings"], list):
            raise ValueError("Les findings doivent être une liste.")

        if not isinstance(report["recommendations"], list):
            raise ValueError("Les recommandations doivent être une liste.")

        # Ajout de la date de génération.
        report["generated_at"] = (
            datetime.now().astimezone().isoformat(timespec="seconds")
        )

        # Création du dossier si nécessaire.
        self.reports_dir.mkdir(parents=True, exist_ok=True)

        # Création d'un nom de fichier unique.
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S_%f")
        filename = f"sentinel_report_{timestamp}.json"
        report_path = self.reports_dir / filename

        # Sauvegarde du rapport.
        with report_path.open("w", encoding="utf-8") as file:
            json.dump(report, file, indent=4, ensure_ascii=False)

        # Enregistrement dans le Shared State.
        state.update("final_report", report)
        state.update("report_path", str(report_path))

        print(f"[{self.name}] Rapport généré.")
        print(f"[{self.name}] Niveau de risque : {report['risk_level']}")
        print(f"[{self.name}] Rapport sauvegardé : {report_path}")

        return report
