import subprocess
import sys
from datetime import datetime
from pathlib import Path
import os

from alembic import command, environment

from discord.app_commands import command



REPORT_PATH = Path("data/exports/training_pipeline_report.txt")


PIPELINE_STEPS = [
    (
        "Tests automatisés",
        [sys.executable, "-m", "pytest"],
    ),
    (
        "Construction du Feature Store",
        [sys.executable, "-m", "scripts.build_feature_store"],
    ),
    (
        "Export du dataset d'entraînement",
        [sys.executable, "-m", "scripts.export_training_dataset"],
    ),
    (
        "Comparaison des modèles",
        [sys.executable, "-m", "ml.compare_models"],
    ),
    (
        "Benchmark Rules Engine contre ML",
        [sys.executable, "-m", "ml.benchmark_rules_vs_ml"],
    ),
]


def run_step(name: str, command: list[str]) -> dict:
    print("\n" + "=" * 60)
    print(f"🚀 {name}")
    print("=" * 60)

    started_at = datetime.now()

    environment = os.environ.copy()
    environment["PYTHONUTF8"] = "1"
    environment["PYTHONIOENCODING"] = "utf-8"

    process = subprocess.run(
        command,
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        env=environment,
)

    finished_at = datetime.now()
    duration = (finished_at - started_at).total_seconds()

    if process.stdout:
        print(process.stdout)

    if process.stderr:
        print(process.stderr)

    success = process.returncode == 0

    if success:
        print(f"✅ {name} terminé en {duration:.2f} secondes")
    else:
        print(f"❌ {name} a échoué")

    return {
        "name": name,
        "command": " ".join(command),
        "success": success,
        "return_code": process.returncode,
        "duration": duration,
        "stdout": process.stdout,
        "stderr": process.stderr,
    }


def write_report(results: list[dict]) -> None:
    REPORT_PATH.parent.mkdir(
        parents=True,
        exist_ok=True,
    )

    lines = [
        "BOTPRONOIA - RAPPORT DU PIPELINE D'ENTRAÎNEMENT",
        "================================================",
        f"Date : {datetime.now().isoformat()}",
        "",
    ]

    for result in results:
        status = "SUCCESS" if result["success"] else "FAILED"

        lines.extend(
            [
                f"[{status}] {result['name']}",
                f"Commande : {result['command']}",
                f"Durée : {result['duration']:.2f} secondes",
                f"Code retour : {result['return_code']}",
                "",
                "Sortie :",
                result["stdout"] or "Aucune sortie.",
                "",
            ]
        )

        if result["stderr"]:
            lines.extend(
                [
                    "Erreurs / avertissements :",
                    result["stderr"],
                    "",
                ]
            )

        lines.append("-" * 60)

    REPORT_PATH.write_text(
        "\n".join(lines),
        encoding="utf-8",
    )


def main():
    print("🧠 BOTPRONOIA — PIPELINE D'ENTRAÎNEMENT")
    print("=======================================")

    results = []

    for name, command in PIPELINE_STEPS:
        result = run_step(name, command)
        results.append(result)

        if not result["success"]:
            print(
                "\n🛑 Pipeline interrompu pour éviter "
                "d'utiliser des données ou un modèle invalides."
            )
            break

    write_report(results)

    successful_steps = sum(
        1 for result in results if result["success"]
    )

    print("\n" + "=" * 60)
    print("📊 RÉSUMÉ")
    print("=" * 60)
    print(f"Étapes réussies : {successful_steps}/{len(PIPELINE_STEPS)}")
    print(f"Rapport : {REPORT_PATH}")

    if successful_steps == len(PIPELINE_STEPS):
        print("\n🏆 Pipeline terminé avec succès.")
        print("Le meilleur modèle est disponible dans :")
        print("ml/models/best_model.joblib")
    else:
        raise SystemExit(1)


if __name__ == "__main__":
    main()