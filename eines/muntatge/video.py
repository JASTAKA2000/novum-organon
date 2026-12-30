"""On és cada cosa d'un vídeo. Tot el motor de muntatge llegeix les rutes d'aquí.

Variables d'entorn:
  NO_VIDEO    carpeta del vídeo (per exemple 003-metre-montjuic). Obligatòria.
  NO_ARREL    arrel del repositori novum-organon (per defecte, dues carpetes amunt d'aquest fitxer).
  NO_VEU      carpeta de la veu (per defecte ~/veu/<vídeo>, amb subcarpetes ca, es, en).
  NO_TREBALL  carpeta on es desen els blocs, l'àudio i el vídeo final (per defecte ~/treball/<vídeo>).
  NO_PRINCIPAL idioma principal del vídeo: el de la pista d'àudio del fitxer que es puja i el que marca els temps dels
              plans, les boques i la durada dels blocs. Per defecte, «es» des del vídeo 005 (decisió de l'Arnau,
              29-12-2026) i «ca» abans.
  NO_OBERTURA nombre de blocs que van abans de la intro del canal (obertura en fred). Per defecte, 1 des del 005 i 0
              abans: el ganxo es veu i se sent primer, i la intro de 6 s ve just després.
"""
import os
from pathlib import Path

MOTOR = Path(__file__).resolve().parent
ARREL = Path(os.environ.get("NO_ARREL", MOTOR.parents[1]))
VIDEO = os.environ.get("NO_VIDEO", "")
if not VIDEO or "/" in VIDEO or VIDEO.startswith("."):
    raise SystemExit("Cal NO_VIDEO=<carpeta del vídeo>, per exemple 003-metre-montjuic")
CARPETA = ARREL / "videos" / VIDEO
ESCENES = Path(os.environ.get("NO_ESCENES", str(CARPETA / "muntatge")))   # NO_ESCENES: una altra carpeta de blocs (p. ex. muntatge25, un vídeo refet)
ARXIU = str(CARPETA / "arxiu") + "/"
VEU = os.environ.get("NO_VEU", str(Path.home() / "veu" / VIDEO))
R = Path(os.environ.get("NO_TREBALL", Path.home() / "treball" / VIDEO))
RETALLS = str(MOTOR / "retalls")
NUM = VIDEO.split("-")[0] if VIDEO else ""
NUMERO = int(NUM) if NUM.isdigit() else 0
PRINCIPAL = os.environ.get("NO_PRINCIPAL") or ("es" if NUMERO >= 5 else "ca")
if PRINCIPAL not in ("ca", "es", "en"):
    raise SystemExit("NO_PRINCIPAL ha de ser ca, es o en")
IDIOMES = [PRINCIPAL] + [l for l in ("ca", "es", "en") if l != PRINCIPAL]
OBERTURA = int(os.environ.get("NO_OBERTURA", "1" if NUMERO >= 5 else "0"))


def blocs():
    """Números dels blocs del vídeo: un fitxer bNN.py per bloc a videos/<vídeo>/muntatge/."""
    return sorted(int(p.stem[1:]) for p in ESCENES.glob("b[0-9][0-9].py"))


def comprova_obertura(llista):
    """L'obertura ha de deixar com a mínim un bloc després de la intro."""
    if not 0 <= OBERTURA < len(llista):
        raise SystemExit(f"NO_OBERTURA={OBERTURA} no és vàlid: ha d'anar de 0 a {len(llista) - 1}")
