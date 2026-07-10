from models.competition import Competition
from repositories.base_repository import BaseRepository


class CompetitionRepository(BaseRepository):

    def get_by_name_and_sport(
        self,
        name: str,
        sport: str = "football",
    ):
        return (
            self.session.query(Competition)
            .filter(Competition.name == name)
            .filter(Competition.sport == sport)
            .first()
        )

    def get_or_create(
        self,
        name: str | None,
        sport: str = "football",
        country: str | None = None,
    ):
        if not name:
            return None

        competition = self.get_by_name_and_sport(
            name=name,
            sport=sport,
        )

        if competition:
            if country and not competition.country:
                competition.country = country

            return competition

        competition = Competition(
            name=name,
            sport=sport,
            country=country,
        )

        self.add(competition)
        self.session.flush()

        return competition