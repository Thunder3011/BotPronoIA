from schemas.match_data import MatchData


def get_manual_world_cup_matches():
    return [
        MatchData(
            source="manual_openfootball",
            external_id="wc2026-france-maroc",
            sport="football",
            competition="World Cup 2026",
            season="2026",
            home_team="France",
            away_team="Maroc",
            match_date="2026-07-09T22:00:00+02:00",
            status="scheduled"
        ),
        MatchData(
            source="manual_openfootball",
            external_id="wc2026-spain-belgium",
            sport="football",
            competition="World Cup 2026",
            season="2026",
            home_team="Espagne",
            away_team="Belgique",
            match_date="2026-07-10T21:00:00+02:00",
            status="scheduled"
        ),
    ]


if __name__ == "__main__":
    matches = get_manual_world_cup_matches()

    for match in matches:
        print(match)