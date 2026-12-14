"""Télécharge la table PUDL ``out_eia__yearly_generators`` (EIA-860/923, annuelle).

Le fichier parquet n'est pas versionné dans le dépôt : lancer ce script une fois
avant toute analyse.

    python download_data.py            # télécharge dans data/ s'il manque
    python download_data.py --force    # retélécharge même s'il existe déjà

Source : Public Utility Data Liberation (PUDL), Catalyst Cooperative,
https://catalystcoop-pudl.readthedocs.io (licence CC-BY-4.0).
"""

import argparse
import hashlib
import sys
import urllib.request
from pathlib import Path

URL = (
    "https://s3.us-west-2.amazonaws.com/pudl.catalyst.coop/stable/"
    "out_eia__yearly_generators.parquet"
)
# MD5 du fichier utilisé dans notre analyse (PUDL « stable », téléchargé le 14/12/2026).
# Si PUDL publie une nouvelle version, l'empreinte change : le script prévient
# mais garde le fichier.
EXPECTED_MD5 = "2de9832fef715fb9a2e0e98cac570a9b"

DATA_DIR = Path(__file__).resolve().parent / "data"
DEST = DATA_DIR / "out_eia__yearly_generators.parquet"


def md5sum(path: Path) -> str:
    h = hashlib.md5()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def download(url: str, dest: Path) -> None:
    tmp = dest.with_suffix(".part")
    with urllib.request.urlopen(url) as resp, tmp.open("wb") as out:
        total = int(resp.headers.get("Content-Length", 0))
        done = 0
        while chunk := resp.read(1 << 20):
            out.write(chunk)
            done += len(chunk)
            if total:
                print(f"\r  {done / 1e6:5.1f} / {total / 1e6:.1f} Mo", end="", flush=True)
    print()
    tmp.replace(dest)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--force", action="store_true", help="retélécharger même si le fichier existe")
    args = parser.parse_args()

    DATA_DIR.mkdir(parents=True, exist_ok=True)
    if DEST.exists() and not args.force:
        print(f"Déjà présent : {DEST}")
    else:
        print(f"Téléchargement de {URL}")
        download(URL, DEST)
        print(f"Enregistré dans {DEST}")

    digest = md5sum(DEST)
    if digest != EXPECTED_MD5:
        print(
            f"ATTENTION : MD5 {digest} différent de la référence {EXPECTED_MD5}.\n"
            "PUDL a probablement publié une nouvelle version ; les résultats peuvent varier légèrement.",
            file=sys.stderr,
        )
    else:
        print("Empreinte MD5 vérifiée.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
