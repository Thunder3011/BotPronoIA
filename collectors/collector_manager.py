from core.database import get_session
from core.logger import logger

from collectors.data_collector import collect_matches
from repositories.match_repository import MatchRepository
from validators.match_validator import MatchValidator


class CollectorManager:

    def __init__(self):
        self.session = get_session()
        self.match_repository = MatchRepository(self.session)

    def run(self):
        logger.info("Démarrage du CollectorManager")

        try:
            matches = collect_matches()

            saved_count = 0
            error_count = 0

            for match in matches:
                try:
                    MatchValidator.validate(match)
                    self.match_repository.save(match)
                    saved_count += 1

                except Exception as error:
                    error_count += 1
                    logger.error(f"Erreur sur le match {match}: {error}")

            self.session.commit()

            logger.info(
                f"CollectorManager terminé : {saved_count} sauvegardés, {error_count} erreurs"
            )

            print(f"✅ CollectorManager : {saved_count} matchs sauvegardés.")
            print(f"⚠️ Erreurs : {error_count}")

        except Exception as error:
            self.session.rollback()
            logger.error(f"Erreur critique CollectorManager : {error}")
            raise

        finally:
            self.session.close()

    def save_matches(self, matches):
        saved_count = 0
        error_count = 0

        try:
            for match in matches:
                try:
                    MatchValidator.validate(match)
                    self.match_repository.save(match)
                    saved_count += 1

                except Exception as error:
                    error_count += 1
                    logger.error(f"Erreur sur le match {match}: {error}")

            self.session.commit()

            print(f"✅ {saved_count} matchs sauvegardés.")
            print(f"⚠️ {error_count} erreurs.")

        except Exception as error:
            self.session.rollback()
            logger.error(f"Erreur critique import : {error}")
            raise

        finally:
            self.session.close()


if __name__ == "__main__":
    manager = CollectorManager()
    manager.run()