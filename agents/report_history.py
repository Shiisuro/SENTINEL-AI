import json
from pathlib import Path


class ReportHistory:

    def __init__(self):
        self.reports_dir = Path(__file__).resolve().parent.parent / "reports"

    def get_reports(self):

        reports = []

        if not self.reports_dir.exists():
            return reports

        for file_path in sorted(
            self.reports_dir.glob("sentinel_report_*.json"), reverse=True
        ):

            try:
                with file_path.open("r", encoding="utf-8") as file:
                    report = json.load(file)

                reports.append(
                    {
                        "filename": file_path.name,
                        "path": str(file_path),
                        "generated_at": report.get("generated_at"),
                        "risk_level": report.get("risk_level"),
                        "summary": report.get("summary"),
                    }
                )

            except (json.JSONDecodeError, OSError):
                print(f"[History] Impossible de lire : {file_path.name}")

        return reports

    def display(self):

        reports = self.get_reports()

        print("\n========== SENTINEL AI HISTORY ==========")

        if not reports:
            print("Aucun rapport enregistré.")
            return

        for index, report in enumerate(reports, start=1):

            print(f"\nMission n°{index}")
            print(f"Date : {report['generated_at']}")
            print(f"Risque : {report['risk_level']}")
            print(f"Résumé : {report['summary']}")
            print(f"Fichier : {report['filename']}")


if __name__ == "__main__":

    history = ReportHistory()
    history.display()
