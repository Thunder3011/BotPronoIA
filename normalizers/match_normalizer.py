from schemas.match_data import MatchData


def normalize_openfootball_match(raw_match) -> MatchData:
    return MatchData(
        source=raw_match.source,
        external_id=raw_match.external_id,
        sport=raw_match.sport,
        competition=raw_match.competition,
        season=raw_match.season,
        home_team=raw_match.home_team,
        away_team=raw_match.away_team,
        match_date=raw_match.match_date,
        home_score=raw_match.home_score,
        away_score=raw_match.away_score,
        status=raw_match.status,
        stadium=raw_match.stadium,
        referee=raw_match.referee,
    )