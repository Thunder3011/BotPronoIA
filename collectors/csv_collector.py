import csv
from schemas.match_data import MatchData


def get_matches_from_csv(path="data/historical_matches.csv"):
    matches = []

    with open(path, mode="r", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        for row in reader:
            matches.append(
                MatchData(
                    source=row["source"],
                    external_id=row["external_id"],
                    sport=row["sport"],
                    competition=row["competition"],
                    season=row["season"],
                    home_team=row["home_team"],
                    away_team=row["away_team"],
                    match_date=row["match_date"],
                    home_score=int(row["home_score"]) if row["home_score"] else None,
                    away_score=int(row["away_score"]) if row["away_score"] else None,
                    status=row["status"],
                )
            )

    return matches


if __name__ == "__main__":
    matches = get_matches_from_csv()
    print(f"{len(matches)} matchs chargés depuis le CSV.")
    for match in matches:
        print(match)