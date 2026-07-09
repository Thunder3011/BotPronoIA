from pathlib import Path

from collectors.csv_collector import get_matches_from_csv


def get_all_csv_matches(folder="data/historical"):
    matches = []

    folder = Path(folder)

    csv_files = list(folder.rglob("*.csv"))

    print(f"📂 {len(csv_files)} fichiers CSV trouvés.")

    for csv_file in csv_files:
        print(f"📄 Lecture : {csv_file.name}")

        try:
            matches.extend(
                get_matches_from_csv(str(csv_file))
            )

        except Exception as e:
            print(f"❌ {csv_file.name} : {e}")

    print(f"⚽ {len(matches)} matchs chargés.")

    return matches


if __name__ == "__main__":
    get_all_csv_matches()