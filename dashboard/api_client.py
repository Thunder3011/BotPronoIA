import requests


API_BASE_URL = "http://127.0.0.1:8000"


def check_api_health() -> dict:
    try:
        response = requests.get(
            f"{API_BASE_URL}/health",
            timeout=5,
        )
        response.raise_for_status()
        return {
            "available": True,
            "data": response.json(),
        }

    except requests.RequestException as error:
        return {
            "available": False,
            "error": str(error),
        }


def predict_match(
    home_team: str,
    away_team: str,
) -> dict:
    try:
        response = requests.post(
            f"{API_BASE_URL}/predict",
            json={
                "home_team": home_team,
                "away_team": away_team,
            },
            timeout=30,
        )

        if response.status_code != 200:
            try:
                detail = response.json().get(
                    "detail",
                    "Erreur inconnue.",
                )
            except ValueError:
                detail = response.text

            return {
                "success": False,
                "status_code": response.status_code,
                "error": detail,
            }

        return {
            "success": True,
            "data": response.json(),
        }

    except requests.RequestException as error:
        return {
            "success": False,
            "error": str(error),
        }