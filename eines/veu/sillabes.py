"""Síl·labes aproximades per bloc de la narració, per encaixar les traduccions al temps del català (vídeo 005).
Ús: python3 eines/veu/sillabes.py videos/NNN/guio-ca.md videos/NNN/guio-es.md videos/NNN/guio-en.md
Límits que han funcionat amb la veu real (004): es <= 100 % del català; en <= 85 % (el comptador anglès infravalora).
No compta les xifres: en castellà els anys dits en lletres són més llargs."""
import sys, re, importlib.util
spec = importlib.util.spec_from_file_location("g", str(__import__("pathlib").Path(__file__).with_name("generar_veu.py")))
g = importlib.util.module_from_spec(spec); spec.loader.exec_module(g)
from pathlib import Path
def sil(t, en=False):
    t = t.lower()
    if en:
        n = 0
        for w in re.findall(r"[a-zà-ÿ']+", t):
            w2 = re.sub(r"(?:[^laeiouy]es|ed|[^laeiouy]e)$", "", w)
            w2 = re.sub(r"^y", "", w2)
            n += max(1, len(re.findall(r"[aeiouy]+", w2)))
        return n
    return len(re.findall(r"[aeiouáéíóúàèòïüy]+", re.sub(r"[qg]u(?=[eiéíè])", "q", t)))
res = {}
for f in sys.argv[1:]:
    en = "-en" in f
    for num, tit, tr in g.extreure_blocs(Path(f)):
        txt = g.netejar("\n".join(x[1] for x in tr))
        res.setdefault(num, {})[f] = (sil(txt, en), len(txt.split()))
names = sys.argv[1:]
print("bloc " + " ".join(f"{Path(n).name:>18}" for n in names))
tot = [0]*len(names)
for b in sorted(res):
    row = []
    for i, n in enumerate(names):
        s, w = res[b].get(n, (0, 0)); tot[i] += s
        base = res[b].get(names[0], (1,1))[0]
        row.append(f"{s:5d} síl {w:4d} p ({s/base*100:4.0f}%)")
    print(f"{b:4d} " + " ".join(row))
print("tot  " + " ".join(f"{x:18d}" for x in tot))
