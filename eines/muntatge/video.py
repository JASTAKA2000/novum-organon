"""On és cada cosa d'un vídeo. Tot el motor de muntatge llegeix les rutes d'aquí.

Variables d'entorn:
  NO_VIDEO    carpeta del vídeo (per exemple 003-metre-montjuic). Obligatòria.
  NO_ARREL    arrel del repositori novum-organon (per defecte, dues carpetes amunt d'aquest fitxer).
  NO_VEU      carpeta de la veu (per defecte ~/veu/<vídeo>, amb subcarpetes ca, es, en).
  NO_TREBALL  carpeta on es desen els blocs, l'àudio i el vídeo final (per defecte ~/treball/<vídeo>).
"""
import os
from pathlib import Path

MOTOR = Path(__file__).resolve().parent
ARREL = Path(os.environ.get("NO_ARREL", MOTOR.parents[1]))
VIDEO = os.environ.get("NO_VIDEO", "")
if not VIDEO or "/" in VIDEO or VIDEO.startswith("."):
    raise SystemExit("Cal NO_VIDEO=<carpeta del vídeo>, per exemple 003-metre-montjuic")
CARPETA = ARREL / "videos" / VIDEO
ESCENES = CARPETA / "muntatge"
ARXIU = str(CARPETA / "arxiu") + "/"
VEU = os.environ.get("NO_VEU", str(Path.home() / "veu" / VIDEO))
R = Path(os.environ.get("NO_TREBALL", Path.home() / "treball" / VIDEO))
RETALLS = str(MOTOR / "retalls")
NUM = VIDEO.split("-")[0] if VIDEO else ""


def blocs():
    """Números dels blocs del vídeo: un fitxer bNN.py per bloc a videos/<vídeo>/muntatge/."""
    return sorted(int(p.stem[1:]) for p in ESCENES.glob("b[0-9][0-9].py"))
