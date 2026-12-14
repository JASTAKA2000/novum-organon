"""Bacon: medalló retallat del gravat de Bannerman (1784, Wellcome Collection, CC BY 4.0). Al vídeo 001 no parla."""
import math
from comu import spring
from retalls import dibuixa


def bacon(ctx, cx, cy, s, t, braç=0.0, entrada=1.0, inclina=0.0):
    """cx, cy: centre aproximat del pit (com abans); s: escala; entrada: 0-1 (apareix amb rebot)."""
    dibuixa(ctx, "bacon-bust", cx, cy - 20 * s, 760 * s, t, entrada, gir=inclina, balanceig=0.025)
