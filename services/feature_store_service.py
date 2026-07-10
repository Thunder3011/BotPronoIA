from core.database import get_session
from engine.elo_history_engine import EloHistoryEngine
from engine.feature_engine import FeatureEngine
from models.match import Match
from repositories.match_feature_repository import (
    MatchFeatureRepository,
)


class FeatureStoreService:

    def __init__(self):
        self.feature_engine = FeatureEngine()
        self.elo_history_engine = EloHistoryEngine()

    def build_all(
        self,
        limit: int | None = None,
    ):
        session = get_session()

        try:
            query = (
                session.query(Match)
                .filter(Match.home_score.isnot(None))
                .filter(Match.away_score.isnot(None))
                .order_by(
                    Match.match_date.asc(),
                    Match.id.asc(),
                )
            )

            if limit is not None:
                query = query.limit(limit)

            matches = query.all()

            elo_snapshots = (
                self.elo_history_engine
                .build_match_snapshots(matches)
            )

            repository = MatchFeatureRepository(session)

            saved_count = 0
            skipped_count = 0
            error_count = 0

            for index, match in enumerate(
                matches,
                start=1,
            ):
                try:
                    features = (
                        self.feature_engine
                        .build_match_features(
                            home_team=match.home_team_name,
                            away_team=match.away_team_name,
                            before_date=match.match_date,
                        )
                    )

                    if not features.get("available"):
                        skipped_count += 1
                        continue

                    features.update(
                        elo_snapshots.get(
                            match.id,
                            {
                                "home_elo": 1500.0,
                                "away_elo": 1500.0,
                                "elo_diff": 0.0,
                                "elo_expected_home": 0.5,
                                "elo_expected_away": 0.5,
                            },
                        )
                    )

                    repository.save(
                        match_id=match.id,
                        features=features,
                    )

                    saved_count += 1

                    if index % 250 == 0:
                        session.commit()

                        print(
                            f"⏳ {index}/{len(matches)} "
                            "matchs traités"
                        )

                except Exception as error:
                    error_count += 1
                    session.rollback()

                    print(
                        f"❌ Match {match.id} : {error}"
                    )

            session.commit()

            return {
                "total_matches": len(matches),
                "saved": saved_count,
                "skipped": skipped_count,
                "errors": error_count,
            }

        except Exception:
            session.rollback()
            raise

        finally:
            session.close()