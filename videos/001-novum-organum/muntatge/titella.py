"""Bacon de paper (cap retallat del gravat de Bannerman, 1784, Wellcome Collection, CC BY 4.0) amb cos dibuixat.
Al vídeo 001 no parla (no hi ha línies de personatge): boca tancada."""
import math, sys
sys.path.insert(0, __import__("os").path.dirname(__file__))
import bacon_diagonal as BD
from comu import INK, spring


def bacon(ctx, cx, cy, s, t, braç=0.0, entrada=1.0, inclina=0.0):
    """cx, cy: centre del pit; s: escala; entrada: 0-1 (salta des de baix amb rebot)."""
    k = spring(entrada)
    ctx.save()
    ctx.translate(cx, cy + (1 - k) * 700); ctx.scale(s, s); ctx.translate(-cx, -cy)
    sq = 1 + 0.02 * math.sin(t * 5.2)
    ctx.save(); ctx.translate(cx, cy + 270); ctx.scale(1 / sq, sq); ctx.translate(-cx, -cy - 270)
    BD.cos(ctx, cx, cy, t, braç)
    ctx.restore()
    tilt = 0.05 * math.sin(t * 2.3) + 0.02 * math.sin(t * 5.1) + inclina
    ctx.save(); ctx.translate(cx, cy + 15 - 4 * math.sin(t * 5.2)); ctx.rotate(tilt)
    ctx.translate(-BD.coll[0], -BD.coll[1])
    ctx.save(); ctx.translate(8, 10); ctx.set_source_rgba(*INK, 0.25); ctx.mask_surface(BD.sencer, 0, 0); ctx.restore()
    ctx.set_source_surface(BD.sencer, 0, 0); ctx.paint()
    ctx.restore()
    ctx.restore()
