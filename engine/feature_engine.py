from database.database import fetch_all


def get_team_basic_features(team_name: str):
    rows = fetch_all("""
        SELECT home_team, away_team, home_score, away_score, status
        FROM matches
        WHERE home_team = %s OR away_team = %s
        ORDER BY match_date DESC
        LIMIT 10
    """, (team_name, team_name))

    played = 0
    wins = 0
    draws = 0
    losses = 0
    goals_for = 0
    goals_against = 0

    for home_team, away_team, home_score, away_score, status in rows:
        if home_score is None or away_score is None:
            continue

        played += 1

        if home_team == team_name:
            gf = home_score
            ga = away_score
        else:
            gf = away_score
            ga = home_score

        goals_for += gf
        goals_against += ga

        if gf > ga:
            wins += 1
        elif gf == ga:
            draws += 1
        else:
            losses += 1

    if played == 0:
        return {
            "team": team_name,
            "played": 0,
            "message": "Pas encore assez de données."
        }

    return {
        "team": team_name,
        "played": played,
        "wins": wins,
        "draws": draws,
        "losses": losses,
        "goals_for": goals_for,
        "goals_against": goals_against,
        "avg_goals_for": round(goals_for / played, 2),
        "avg_goals_against": round(goals_against / played, 2),
        "form_score": round(((wins * 3) + draws) / (played * 3), 2)
    }


if __name__ == "__main__":
    print(get_team_basic_features("France"))