import hashlib
from pathlib import Path

import requests


class DownloadManager:

    def download_file(self, url: str, output_path: str, force: bool = False):
        output_path = Path(output_path)
        output_path.parent.mkdir(parents=True, exist_ok=True)

        if output_path.exists() and not force:
            print(f"⏭️ Déjà téléchargé : {output_path}")
            return str(output_path)

        response = requests.get(url, timeout=30)
        response.raise_for_status()

        output_path.write_text(response.text, encoding="utf-8")

        print(f"✅ Téléchargé : {output_path}")
        return str(output_path)

    def file_checksum(self, path: str):
        file_path = Path(path)

        sha256 = hashlib.sha256()

        with file_path.open("rb") as file:
            for chunk in iter(lambda: file.read(8192), b""):
                sha256.update(chunk)

        return sha256.hexdigest()