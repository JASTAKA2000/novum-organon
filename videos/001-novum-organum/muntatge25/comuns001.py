"""Peces comunes dels blocs del 001 refet en 2,5D (eines/muntatge/v25.py). Colors: crema i sèpia; el vaixell i les
columnes del canal; blau per al Novum Organum (Bacon), taronja per a Aristòtil, com al 001. Text en pantalla, en anglès."""
import math
from v25 import *
from comu import W, H, clamp, ease, spring, inout, text
import temps
from escenes import executa

BACON = (0.30, 0.55, 1.0)
ARIST = (1.0, 0.55, 0.22)
