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
                MatchData(
            source="manual_openfootball",
            external_id="test-france-bresil-2024",
            sport="football",
            competition="Friendly",
            season="2024",
            home_team="France",
            away_team="Brésil",
            match_date="2024-06-01T20:00:00+02:00",
            home_score=2,
            away_score=1,
            status="finished"
        ),
        MatchData(
            source="manual_openfootball",
            external_id="test-maroc-espagne-2024",
            sport="football",
            competition="Friendly",
            season="2024",
            home_team="Maroc",
            away_team="Espagne",
            match_date="2024-06-02T20:00:00+02:00",
            home_score=1,
            away_score=1,
            status="finished"
        ),
    ]



if __name__ == "__main__":
    matches = get_manual_world_cup_matches()

    for match in matches:
        print(match)