from database.database import execute_query, fetch_all, fetch_one


def save_match(match):
    execute_query("""
        INSERT INTO matches (
            external_id,
            league_id,
            season_id,
            home_team,
            away_team,
            match_date,
            home_score,
            away_score,
            status
        )
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        ON CONFLICT(external_id)
        DO UPDATE SET
            home_team = excluded.home_team,
            away_team = excluded.away_team,
            match_date = excluded.match_date,
            home_score = excluded.home_score,
            away_score = excluded.away_score,
            status = excluded.status
    """, (
        match.external_id,
        None,
        match.season,
        match.home_team,
        match.away_team,
        match.match_date,
        match.home_score,
        match.away_score,
        match.status
    ))


def save_matches(matches):
    for match in matches:
        save_match(match)

    print(f"✅ {len(matches)} matchs enregistrés dans SQLite.")


def count_matches():
    row = fetch_one("SELECT COUNT(*) AS total FROM matches")
    return row["total"] if row else 0


def list_matches(limit=10):
    return fetch_all("""
        SELECT id, home_team, away_team, match_date, home_score, away_score, status
        FROM matches
        ORDER BY match_date ASC
        LIMIT ?
    """, (limit,))


def search_matches_by_team(team_name, limit=10):
    like = f"%{team_name}%"
    return fetch_all("""
        SELECT id, home_team, away_team, match_date, home_score, away_score, status
        FROM matches
        WHERE home_team LIKE ? OR away_team LIKE ?
        ORDER BY match_date ASC
        LIMIT ?
    """, (like, like, limit))
