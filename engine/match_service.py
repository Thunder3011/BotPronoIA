from collectors.data_collector import collect_matches
from database.repositories.matches import (
    save_matches,
    count_matches,
    list_matches,
    search_matches_by_team,
)


def sync_all_matches():
    matches = collect_matches()
    save_matches(matches)
    return len(matches)


def sync_league_matches(league_id: int):
    # Ancienne commande gardée pour ne pas casser le bot.
    # Pour l'instant, on synchronise toutes les sources disponibles.
    return sync_all_matches()


def get_database_stats():
    return count_matches()


def get_next_matches(limit=10):
    return list_matches(limit)


def get_team_matches(team_name: str, limit=10):
    return search_matches_by_team(team_name, limit)


def get_team_form(team_name: str):
    rows = search_matches_by_team(team_name, 10)

    form = {
        "team": team_name,
        "matches": 0,
        "wins": 0,
        "draws": 0,
        "losses": 0,
        "points": 0,
    }

    for row in rows:
        if row["home_score"] is None or row["away_score"] is None:
            continue

        form["matches"] += 1
        is_home = row["home_team"].lower() == team_name.lower()
        team_score = row["home_score"] if is_home else row["away_score"]
        opp_score = row["away_score"] if is_home else row["home_score"]

        if team_score > opp_score:
            form["wins"] += 1
            form["points"] += 3
        elif team_score == opp_score:
            form["draws"] += 1
            form["points"] += 1
        else:
            form["losses"] += 1

    return form
