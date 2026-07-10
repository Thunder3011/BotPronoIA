from core.database import get_session
from repositories.import_log_repository import ImportLogRepository


class ImportService:

    def run_import(
        self,
        source: str,
        callback,
        competition=None,
        season=None,
        file_path=None,
    ):
        session = get_session()
        log = None

        try:
            repository = ImportLogRepository(session)

            log = repository.start_import(
                source=source,
                competition=competition,
                season=season,
                file_path=file_path,
            )

            session.commit()

            rows = callback()

            repository.finish_success(log, rows)
            session.commit()

            print(f"✅ Import terminé ({rows} lignes)")
            return rows

        except Exception as e:
            session.rollback()

            if log is not None:
                try:
                    repository = ImportLogRepository(session)
                    repository.finish_failed(log, str(e))
                    session.commit()
                except Exception:
                    session.rollback()

            raise

        finally:
            session.close()