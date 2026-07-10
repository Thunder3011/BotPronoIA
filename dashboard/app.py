import streamlit as st

from dashboard.api_client import (
    check_api_health,
    predict_match,
)


st.set_page_config(
    page_title="BotPronoIA",
    page_icon="⚽",
    layout="wide",
)

st.title("⚽ BotPronoIA")
st.caption("Dashboard de prédiction et d’analyse football")

health = check_api_health()

if health["available"]:
    st.success("API BotPronoIA connectée")
else:
    st.error("API indisponible")
    st.code(health.get("error", "Erreur inconnue"))

st.divider()

st.subheader("🧠 Prédire un match")

left_column, right_column = st.columns(2)

with left_column:
    home_team = st.text_input(
        "Équipe à domicile",
        value="Arsenal",
    )

with right_column:
    away_team = st.text_input(
        "Équipe à l’extérieur",
        value="Chelsea",
    )

predict_button = st.button(
    "Lancer la prédiction",
    type="primary",
    use_container_width=True,
)

if predict_button:
    home_team = home_team.strip()
    away_team = away_team.strip()

    if not home_team or not away_team:
        st.warning("Renseigne les deux équipes.")

    elif home_team.lower() == away_team.lower():
        st.warning(
            "Les équipes doivent être différentes."
        )

    elif not health["available"]:
        st.error(
            "L’API doit être démarrée avant la prédiction."
        )

    else:
        with st.spinner("Analyse du match en cours..."):
            result = predict_match(
                home_team=home_team,
                away_team=away_team,
            )

        if not result["success"]:
            st.error(
                f"Prédiction impossible : "
                f"{result.get('error', 'Erreur inconnue')}"
            )

        else:
            prediction = result["data"]

            st.divider()

            st.subheader(
                f"{prediction['home_team']} "
                f"contre {prediction['away_team']}"
            )

            home_column, draw_column, away_column = st.columns(3)

            with home_column:
                st.metric(
                    label=f"Victoire {prediction['home_team']}",
                    value=(
                        f"{prediction['home_win_probability']:.2f} %"
                    ),
                )

            with draw_column:
                st.metric(
                    label="Match nul",
                    value=(
                        f"{prediction['draw_probability']:.2f} %"
                    ),
                )

            with away_column:
                st.metric(
                    label=f"Victoire {prediction['away_team']}",
                    value=(
                        f"{prediction['away_win_probability']:.2f} %"
                    ),
                )

            predicted_result = prediction["predicted_result"]

            result_labels = {
                "HOME": prediction["home_team"],
                "DRAW": "Match nul",
                "AWAY": prediction["away_team"],
            }

            st.success(
                "Pronostic principal : "
                f"**{result_labels.get(predicted_result, predicted_result)}**"
            )

            st.caption(
                f"Modèle utilisé : {prediction['model_name']}"
            )

            chart_data = {
                prediction["home_team"]: (
                    prediction["home_win_probability"]
                ),
                "Nul": prediction["draw_probability"],
                prediction["away_team"]: (
                    prediction["away_win_probability"]
                ),
            }

            st.bar_chart(chart_data)