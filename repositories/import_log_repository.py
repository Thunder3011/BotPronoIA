from datetime import datetime, timezone

from models.import_log import ImportLog
from repositories.base_repository import BaseRepository


class ImportLogRepository(BaseRepository):

    def start_import(self, source, competition=None, season=None, file_path=None):
        log = ImportLog(
            source=source,
            competition=competition,
            season=season,
            file_path=file_path,
            status="RUNNING",
        )

        self.add(log)
        self.session.flush()

        return log

    def finish_success(self, log, rows_count):
        log.status = "SUCCESS"
        log.rows_count = rows_count
        log.finished_at = datetime.now(timezone.utc)

        return log

    def finish_failed(self, log, error_message):
        log.status = "FAILED"
        log.error_message = str(error_message)
        log.finished_at = datetime.now(timezone.utc)

        return log