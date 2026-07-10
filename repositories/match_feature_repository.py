from models.match_feature import MatchFeature
from repositories.base_repository import BaseRepository


class MatchFeatureRepository(BaseRepository):

    def get_by_match_id(self, match_id: int):
        return (
            self.session.query(MatchFeature)
            .filter(MatchFeature.match_id == match_id)
            .first()
        )

    def save(self, match_id: int, features: dict):
        entity = self.get_by_match_id(match_id)

        if entity is None:
            entity = MatchFeature(match_id=match_id)
            self.add(entity)

        entity.home_form_score = features.get("home_form_score")
        entity.away_form_score = features.get("away_form_score")
        entity.form_diff = features.get("form_diff")

        entity.home_attack_score = features.get("home_attack_score")
        entity.away_attack_score = features.get("away_attack_score")
        entity.attack_diff = features.get("attack_diff")

        entity.home_defense_score = features.get("home_defense_score")
        entity.away_defense_score = features.get("away_defense_score")
        entity.defense_diff = features.get("defense_diff")

        entity.home_avg_goals_for = features.get("home_avg_goals_for")
        entity.away_avg_goals_for = features.get("away_avg_goals_for")

        entity.home_avg_goals_against = features.get(
            "home_avg_goals_against"
        )
        entity.away_avg_goals_against = features.get(
            "away_avg_goals_against"
        )

        entity.home_clean_sheet_rate = features.get(
            "home_clean_sheet_rate"
        )
        entity.away_clean_sheet_rate = features.get(
            "away_clean_sheet_rate"
        )

        entity.home_btts_rate = features.get("home_btts_rate")
        entity.away_btts_rate = features.get("away_btts_rate")

        entity.home_over_25_rate = features.get("home_over_25_rate")
        entity.away_over_25_rate = features.get("away_over_25_rate")

        entity.venue_form_diff = features.get("venue_form_diff")
        entity.features_json = features

        self.session.flush()
        return entity