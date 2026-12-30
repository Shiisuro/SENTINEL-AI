import streamlit as st

from agents.orchestrator import SentinelOrchestrator
from agents.report_history import ReportHistory

st.set_page_config(
    page_title="SENTINEL AI",
    page_icon="🛡️",
    layout="wide",
)

st.title("🛡️ SENTINEL AI")
st.subheader("Plateforme d'analyse de sécurité multi-agents")
st.write(
    "Soumets une mission pour lancer l'analyse des logs, "
    "du réseau, la vérification et la génération d'un rapport."
)

if "last_result" not in st.session_state:
    st.session_state.last_result = None

mission = st.text_area(
    "Mission à analyser",
    placeholder="Exemple : Analyse les événements suspects et recherche "
    "d'éventuelles incohérences réseau.",
    height=120,
)

if st.button("🚀 Lancer l'analyse", type="primary"):
    if not mission.strip():
        st.warning("Saisis une mission avant de lancer l'analyse.")
    else:
        try:
            with st.spinner("Les agents analysent la mission..."):
                orchestrator = SentinelOrchestrator()
                st.session_state.last_result = orchestrator.run(mission)

            st.success("Analyse terminée.")
        except Exception as error:
            st.error(f"Une erreur est survenue : {error}")

result = st.session_state.last_result

if result:
    report = result.get("final_report")

    if report:
        st.divider()
        st.header("📋 Rapport d'analyse")

        st.subheader("Résumé")
        st.write(report.get("summary", "Aucun résumé disponible."))

        risk_level = report.get("risk_level", "unknown")
        st.metric("Niveau de risque", risk_level.upper())

        st.subheader("Constatations")
        for finding in report.get("findings", []):
            st.write(f"• {finding}")

        st.subheader("Recommandations")
        for recommendation in report.get("recommendations", []):
            st.write(f"• {recommendation}")

    verification = result.get("verification")

    if verification:
        st.divider()
        st.header("🔎 Vérification")
        st.write(f"**Statut :** {verification.get('status', 'Inconnu')}")
        st.write(
            verification.get(
                "explanation",
                "Aucune explication disponible.",
            )
        )

st.divider()
st.header("📚 Historique des rapports")

try:
    history = ReportHistory()
    reports = history.get_reports()

    if reports:
        for report in reports:
            with st.expander(
                f"{report.get('generated_at', 'Date inconnue')} "
                f"— Risque : {report.get('risk_level', 'Inconnu')}"
            ):
                st.write(report.get("summary", "Aucun résumé disponible."))
                st.caption(report.get("filename", ""))
    else:
        st.info("Aucun rapport enregistré pour le moment.")

except Exception as error:
    st.error(f"Impossible de charger l'historique : {error}")
