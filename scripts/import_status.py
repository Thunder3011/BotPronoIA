from core.database import get_session
from models.import_log import ImportLog


def main():
    session = get_session()

    try:
        logs = (
            session.query(ImportLog)
            .order_by(ImportLog.created_at.desc())
            .limit(20)
            .all()
        )

        print("📋 Historique des imports")
        print("------------------------")

        for log in logs:
            print(
                f"[{log.status}] "
                f"{log.source} | "
                f"{log.competition} | "
                f"{log.season} | "
                f"{log.rows_count} lignes"
            )

            if log.error_message:
                print(f"   ❌ {log.error_message}")

    finally:
        session.close()


if __name__ == "__main__":
    main()