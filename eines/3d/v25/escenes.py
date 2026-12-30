"""Escenes 3D fixes per als vídeos en 2,5D (des del 005). Ampliació de mostra-25d/escenes.py. Ús: python escenes.py <escena> <sortida.png> [amplada] [mostres]
Escenes: taula_a, taula_b (pota estirada / contreta), balanca_fons, balanca_brac, mar_fons, mar_columnes, pila,
medalla_NN (gir de la medalla, NN = 0..23).
"""
import math
import sys

import bpy
from mathutils import Vector

ESCENA, SORTIDA = sys.argv[1], sys.argv[2]
AMPLE = int(sys.argv[3]) if len(sys.argv) > 3 else 1600
MOSTRES = int(sys.argv[4]) if len(sys.argv) > 4 else 16

bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
sc.render.engine = "CYCLES"
sc.cycles.device = "CPU"
sc.cycles.samples = MOSTRES
sc.cycles.use_denoising = True
sc.cycles.max_bounces = 6
sc.cycles.volume_step_rate = 3.0
sc.render.resolution_x, sc.render.resolution_y = AMPLE, AMPLE * 9 // 16
sc.view_settings.view_transform = "AgX"
sc.view_settings.look = "AgX - Medium High Contrast"
sc.render.image_settings.file_format = "PNG"
sc.render.image_settings.color_mode = "RGBA"


# ---------------------------------------------------------------- utilitats
def mat(nom):
    m = bpy.data.materials.new(nom)
    m.use_nodes = True
    return m, m.node_tree.nodes, m.node_tree.links, m.node_tree.nodes["Principled BSDF"]


def assigna(ob, m):
    ob.data.materials.clear()
    ob.data.materials.append(m)


def revolucio(nom, perfil, loc=(0, 0, 0), passos=96):
    me = bpy.data.meshes.new(nom)
    me.from_pydata([(r, 0, z) for r, z in perfil], [(i, i + 1) for i in range(len(perfil) - 1)], [])
    ob = bpy.data.objects.new(nom, me)
    bpy.context.collection.objects.link(ob)
    s = ob.modifiers.new("revolucio", "SCREW")
    s.axis = "Z"; s.steps = passos; s.render_steps = passos
    ob.modifiers.new("sub", "SUBSURF").levels = 1
    ob.location = loc
    return ob


def caixa(nom, mida, loc, rot=(0, 0, 0)):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc, rotation=rot)
    ob = bpy.context.object
    ob.name = nom
    ob.scale = mida
    bev = ob.modifiers.new("bisell", "BEVEL"); bev.width = 0.01; bev.segments = 3
    return ob


def camera(loc, mira, lens=50, f=5.6, focus=None):
    bpy.ops.object.camera_add(location=loc)
    cam = bpy.context.object
    d = Vector(mira) - Vector(loc)
    cam.rotation_euler = d.to_track_quat("-Z", "Y").to_euler()
    cam.data.lens = lens
    cam.data.dof.use_dof = True
    cam.data.dof.aperture_fstop = f
    cam.data.dof.focus_distance = focus or d.length
    sc.camera = cam
    return cam


def mon_fosc(color=(0.02, 0.018, 0.016), forca=1.0):
    w = bpy.data.worlds.new("mon"); sc.world = w
    w.use_nodes = True
    bg = w.node_tree.nodes["Background"]
    bg.inputs["Color"].default_value = (*color, 1); bg.inputs["Strength"].default_value = forca


# ---------------------------------------------------------------- materials
def fusta():
    m, n, l, p = mat("fusta")
    tc = n.new("ShaderNodeTexCoord")
    mp = n.new("ShaderNodeMapping"); mp.inputs["Scale"].default_value = (1.0, 7.0, 1.0)
    w = n.new("ShaderNodeTexWave"); w.inputs["Scale"].default_value = 2.2; w.inputs["Distortion"].default_value = 6
    w.inputs["Detail"].default_value = 6
    nz = n.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = 18; nz.inputs["Detail"].default_value = 8
    rp = n.new("ShaderNodeValToRGB")
    rp.color_ramp.elements[0].color = (0.045, 0.02, 0.008, 1); rp.color_ramp.elements[1].color = (0.2, 0.1, 0.045, 1)
    l.new(tc.outputs["Object"], mp.inputs["Vector"]); l.new(mp.outputs["Vector"], w.inputs["Vector"])
    l.new(tc.outputs["Object"], nz.inputs["Vector"])
    mx = n.new("ShaderNodeMath"); mx.operation = "MULTIPLY"
    l.new(w.outputs["Fac"], mx.inputs[0]); l.new(nz.outputs["Fac"], mx.inputs[1])
    l.new(w.outputs["Fac"], rp.inputs["Fac"]); l.new(rp.outputs["Color"], p.inputs["Base Color"])
    # desgast: rugositat que varia (zones gastades més brillants)
    rr = n.new("ShaderNodeMapRange"); rr.inputs["To Min"].default_value = 0.25; rr.inputs["To Max"].default_value = 0.75
    l.new(nz.outputs["Fac"], rr.inputs["Value"]); l.new(rr.outputs["Result"], p.inputs["Roughness"])
    b = n.new("ShaderNodeBump"); b.inputs["Strength"].default_value = 0.25
    l.new(mx.outputs["Value"], b.inputs["Height"]); l.new(b.outputs["Normal"], p.inputs["Normal"])
    return m


def guix():
    m, n, l, p = mat("guix")
    nz = n.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = 6; nz.inputs["Detail"].default_value = 12
    rp = n.new("ShaderNodeValToRGB")
    rp.color_ramp.elements[0].color = (0.33, 0.27, 0.2, 1); rp.color_ramp.elements[1].color = (0.6, 0.52, 0.4, 1)
    l.new(nz.outputs["Fac"], rp.inputs["Fac"]); l.new(rp.outputs["Color"], p.inputs["Base Color"])
    p.inputs["Roughness"].default_value = 0.92
    b = n.new("ShaderNodeBump"); b.inputs["Strength"].default_value = 0.35
    l.new(nz.outputs["Fac"], b.inputs["Height"]); l.new(b.outputs["Normal"], p.inputs["Normal"])
    return m


def metall(nom, color, rug=0.25, desgast=0.25):
    m, n, l, p = mat(nom)
    p.inputs["Metallic"].default_value = 1.0
    p.inputs["Base Color"].default_value = (*color, 1)
    nz = n.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = 25; nz.inputs["Detail"].default_value = 10
    ao = n.new("ShaderNodeAmbientOcclusion"); ao.inputs["Distance"].default_value = 0.05
    rr = n.new("ShaderNodeMapRange"); rr.inputs["To Min"].default_value = rug; rr.inputs["To Max"].default_value = rug + desgast
    l.new(nz.outputs["Fac"], rr.inputs["Value"]); l.new(rr.outputs["Result"], p.inputs["Roughness"])
    # pàtina fosca als racons (oclusió) i ratllades fines (relleu)
    mix = n.new("ShaderNodeMix"); mix.data_type = "RGBA"
    mix.inputs[6].default_value = (color[0] * 0.25, color[1] * 0.22, color[2] * 0.18, 1)
    mix.inputs[7].default_value = (*color, 1)
    l.new(ao.outputs["AO"], mix.inputs["Factor"]); l.new(mix.outputs[2], p.inputs["Base Color"])
    b = n.new("ShaderNodeBump"); b.inputs["Strength"].default_value = 0.08
    l.new(nz.outputs["Fac"], b.inputs["Height"]); l.new(b.outputs["Normal"], p.inputs["Normal"])
    return m


def pell_granota():
    m, n, l, p = mat("pell")
    nz = n.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = 22; nz.inputs["Detail"].default_value = 4
    vo = n.new("ShaderNodeTexVoronoi"); vo.inputs["Scale"].default_value = 30
    tco = n.new("ShaderNodeTexCoord")
    l.new(tco.outputs["Object"], vo.inputs["Vector"]); l.new(tco.outputs["Object"], nz.inputs["Vector"])
    rp = n.new("ShaderNodeValToRGB")
    rp.color_ramp.elements[0].position = 0.42
    rp.color_ramp.elements[1].position = 0.6
    rp.color_ramp.elements[0].color = (0.05, 0.12, 0.02, 1); rp.color_ramp.elements[1].color = (0.25, 0.42, 0.07, 1)
    l.new(nz.outputs["Fac"], rp.inputs["Fac"]); l.new(rp.outputs["Color"], p.inputs["Base Color"])
    p.inputs["Subsurface Weight"].default_value = 0.08
    p.inputs["Subsurface Radius"].default_value = (0.9, 0.5, 0.25)
    p.inputs["Subsurface Scale"].default_value = 0.02
    p.inputs["Roughness"].default_value = 0.28
    p.inputs["Coat Weight"].default_value = 0.6   # pell humida
    p.inputs["Coat Roughness"].default_value = 0.08
    b = n.new("ShaderNodeBump"); b.inputs["Strength"].default_value = 0.2; b.inputs["Distance"].default_value = 0.004
    l.new(nz.outputs["Fac"], b.inputs["Height"]); l.new(b.outputs["Normal"], p.inputs["Normal"])
    return m


def emissio(nom, color, forca):
    m, n, l, p = mat(nom)
    p.inputs["Base Color"].default_value = (*color, 1)
    p.inputs["Emission Color"].default_value = (*color, 1)
    p.inputs["Emission Strength"].default_value = forca
    return m


# ---------------------------------------------------------------- objectes
def pota(contreta=False, escala=1.0, loc=(0, 0, 0), rotz=0.0):
    """Pota de granota amb el modificador Skin: maluc, genoll, turmell, peu i cinc dits palmats."""
    if not contreta:
        espina = [(0.0, 0, 0.022), (0.16, 0.0, 0.03), (0.30, 0.02, 0.024), (0.42, 0.0, 0.016), (0.47, 0.0, 0.012)]
    else:
        espina = [(0.0, 0, 0.022), (0.14, 0.05, 0.045), (0.21, -0.07, 0.04), (0.33, -0.05, 0.02), (0.38, -0.06, 0.014)]
    radis = [0.05, 0.04, 0.022, 0.012, 0.011]
    verts = list(espina)
    edges = [(i, i + 1) for i in range(len(espina) - 1)]
    peu = len(verts) - 1
    angle0 = -0.6
    for k in range(5):
        a = angle0 - 0.25 + k * 0.42
        base = Vector(espina[-1])
        dirv = (Vector(espina[-1]) - Vector(espina[-2])).normalized()
        rot = Vector((dirv.x * math.cos(a) - dirv.y * math.sin(a), dirv.x * math.sin(a) + dirv.y * math.cos(a), 0))
        llarg = 0.075 + 0.025 * (2 - abs(k - 2.0) * 0.8)
        mid = base + rot * llarg * 0.55
        tip = base + rot * llarg
        verts += [tuple(mid), tuple(tip)]
        edges += [(peu, len(verts) - 2), (len(verts) - 2, len(verts) - 1)]
        radis += [0.0055, 0.004]
    me = bpy.data.meshes.new("pota")
    me.from_pydata(verts, edges, [])
    ob = bpy.data.objects.new("pota", me)
    bpy.context.collection.objects.link(ob)
    sk = ob.modifiers.new("pell", "SKIN")
    for i, r in enumerate(radis):
        ob.data.skin_vertices[0].data[i].radius = (r, r * 0.85)
    ob.data.skin_vertices[0].data[0].use_root = True
    ss = ob.modifiers.new("suau", "SUBSURF"); ss.levels = 2; ss.render_levels = 3
    # membrana entre els dits: un pla prim
    ob.location = loc
    ob.rotation_euler = (0, 0, rotz)
    ob.scale = (escala, escala, escala)
    assigna(ob, pell_granota())
    for pol in ob.data.polygons:
        pol.use_smooth = True
    return ob


def arc_metall(toc=True):
    """Arc de dos metalls (coure i zinc) que toca nervi i múscul; puntes amb un punt de llum blava."""
    objs = []
    for nom, color, punts in (
        ("coure", (0.95, 0.5, 0.3), [(0.06, 0.0, 0.035), (0.08, -0.03, 0.12), (0.17, -0.05, 0.15)]),
        ("zinc", (0.68, 0.72, 0.76), [(0.17, -0.05, 0.15), (0.26, -0.03, 0.12), (0.28, 0.01, 0.033)]),
    ):
        cu = bpy.data.curves.new(nom, "CURVE"); cu.dimensions = "3D"
        sp = cu.splines.new("BEZIER"); sp.bezier_points.add(len(punts) - 1)
        for bp, p in zip(sp.bezier_points, punts):
            bp.co = p if toc else (p[0], p[1], p[2] + 0.05)
            bp.handle_left_type = bp.handle_right_type = "AUTO"
        cu.bevel_depth = 0.006; cu.bevel_resolution = 6
        ob = bpy.data.objects.new(nom, cu); bpy.context.collection.objects.link(ob)
        ob.data.materials.append(metall(nom, color, 0.18, 0.2))
        objs.append(ob)
    return objs


def balanca(nomes=None):
    """Balança de llautó: peu i columna de revolució, braç i dos plats. nomes='fons'|'brac'."""
    llauto = metall("llauto", (0.85, 0.62, 0.3), 0.22, 0.25)
    objs_fons, objs_brac = [], []
    peu = revolucio("peu", [(0, 0), (0.16, 0), (0.16, 0.02), (0.12, 0.035), (0.05, 0.05), (0.03, 0.08), (0.025, 0.5),
                            (0.04, 0.52), (0.04, 0.55), (0.0, 0.56)])
    assigna(peu, llauto); objs_fons.append(peu)
    brac = caixa("brac", (0.7, 0.018, 0.022), (0, 0, 0.56))
    assigna(brac, llauto); objs_brac.append(brac)
    for x in (-0.33, 0.33):
        plat = revolucio("plat", [(0, 0), (0.12, 0.0), (0.13, 0.02), (0.135, 0.035)], loc=(x, 0, 0.25))
        assigna(plat, llauto); objs_brac.append(plat)
        for a in range(3):
            ang = a * 2 * math.pi / 3
            p0 = Vector((x + 0.12 * math.cos(ang), 0.12 * math.sin(ang), 0.28)); p1 = Vector((x, 0, 0.55))
            d = p1 - p0
            bpy.ops.mesh.primitive_cylinder_add(radius=0.0025, depth=d.length, location=(p0 + p1) / 2)
            c = bpy.context.object; c.rotation_euler = d.to_track_quat("Z", "Y").to_euler()
            assigna(c, llauto); objs_brac.append(c)
    # al plat esquerre, una pota petita (la lectura de Galvani); al dret, una pila de discs (la de Volta)
    pp = pota(False, 0.32, (-0.38, -0.02, 0.27), 0.3); objs_brac.append(pp)
    for i in range(8):
        d = revolucio("disc", [(0, 0), (0.035, 0), (0.035, 0.006), (0, 0.006)], loc=(0.33, 0, 0.272 + i * 0.0065), passos=48)
        assigna(d, metall("plata" if i % 2 == 0 else "zinc", (0.9, 0.9, 0.88) if i % 2 == 0 else (0.55, 0.6, 0.66), 0.2, 0.2))
        objs_brac.append(d)
    if nomes == "fons":
        for o in objs_brac:
            o.hide_render = True
    if nomes == "brac":
        for o in objs_fons:
            o.is_holdout = True
    return objs_fons, objs_brac


def sala(llum_finestra=True, boira=True):
    """Taula de fusta, paret de guix, finestra a l'esquerra amb raigs de llum en la pols."""
    mon_fosc()
    t = caixa("taula", (3.0, 1.6, 0.06), (0, 0.2, -0.03)); assigna(t, fusta())
    p = caixa("paret", (6, 0.1, 3), (0, 1.0, 1.2)); assigna(p, guix())
    if llum_finestra:
        bpy.ops.object.light_add(type="AREA", location=(-2.2, -0.3, 1.5))
        a = bpy.context.object; a.data.shape = "RECTANGLE"; a.data.size = 0.8; a.data.size_y = 1.2
        a.data.energy = 650; a.data.color = (1.0, 0.82, 0.6)
        a.rotation_euler = (0, math.radians(-62), math.radians(-10))
        bpy.ops.object.light_add(type="POINT", location=(1.2, -1.2, 0.8))
        r = bpy.context.object; r.data.energy = 25; r.data.color = (0.6, 0.7, 1.0); r.data.shadow_soft_size = 0.5
    if boira:
        bpy.ops.mesh.primitive_cube_add(size=1, location=(-0.6, 0.0, 0.9))
        b = bpy.context.object; b.scale = (3.5, 2.2, 2.0)
        m, n, l, _ = mat("pols")
        n.remove(n["Principled BSDF"])
        v = n.new("ShaderNodeVolumePrincipled"); v.inputs["Density"].default_value = 0.09
        v.inputs["Anisotropy"].default_value = 0.5
        l.new(v.outputs["Volume"], n["Material Output"].inputs["Volume"])
        assigna(b, m)



# ---------------------------------------------------------------- ampliació v25: gravats dins l'escena i objectes nous
import os
ARXIU = os.environ.get("NO_ARXIU", "")


def paper_imatge(nom_img, groc=0.25):
    """Material de full vell amb el gravat imprès: el gravat multiplica un paper groguenc amb taques i relleu."""
    m, n, l, p = mat("full_" + os.path.basename(nom_img))
    im = bpy.data.images.load(nom_img)
    t = n.new("ShaderNodeTexImage"); t.image = im; t.extension = "CLIP"
    nz = n.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = 6; nz.inputs["Detail"].default_value = 8
    ramp = n.new("ShaderNodeValToRGB")
    ramp.color_ramp.elements[0].color = (0.62, 0.5, 0.33, 1); ramp.color_ramp.elements[1].color = (0.93, 0.86, 0.7, 1)
    l.new(nz.outputs["Fac"], ramp.inputs["Fac"])
    mx = n.new("ShaderNodeMixRGB"); mx.blend_type = "MULTIPLY"; mx.inputs["Fac"].default_value = 1.0
    l.new(ramp.outputs["Color"], mx.inputs[1]); l.new(t.outputs["Color"], mx.inputs[2])
    l.new(mx.outputs["Color"], p.inputs["Base Color"])
    p.inputs["Roughness"].default_value = 0.85
    b = n.new("ShaderNodeBump"); b.inputs["Strength"].default_value = 0.15
    nz2 = n.new("ShaderNodeTexNoise"); nz2.inputs["Scale"].default_value = 140
    l.new(nz2.outputs["Fac"], b.inputs["Height"]); l.new(b.outputs["Normal"], p.inputs["Normal"])
    return m, im.size[0] / max(1, im.size[1])


def full(nom_img, ample=0.62, loc=(0, 0, 0.003), rotz=0.0):
    """Un full de paper amb el gravat, sobre la taula, una mica ondulat."""
    m, asp = paper_imatge(nom_img)
    w, h = (ample, ample / asp) if asp >= 1 else (ample * asp, ample)
    bpy.ops.mesh.primitive_grid_add(x_subdivisions=40, y_subdivisions=40, size=1, location=loc)
    ob = bpy.context.object; ob.scale = (w, h, 1); ob.rotation_euler = (0, 0, rotz)
    for v in ob.data.vertices:
        v.co.z = 0.004 * math.sin(v.co.x * 9) * math.cos(v.co.y * 7) + 0.006 * (abs(v.co.x) * 2) ** 3
    assigna(ob, m)
    return ob, w, h


def quadre(nom_img, alt=0.9, loc=(0, 0.94, 1.15)):
    """Un retrat o un gravat dins d'un marc daurat, penjat a la paret."""
    m, asp = paper_imatge(nom_img, 0.1)
    h = alt; w = alt * asp
    bpy.ops.mesh.primitive_plane_add(size=1, location=loc, rotation=(math.radians(90), 0, 0))
    ob = bpy.context.object; ob.scale = (w, h, 1); assigna(ob, m)
    or_ = metall("or_marc", (0.8, 0.52, 0.18), 0.28, 0.35)
    g = 0.07
    for (cx, cz, sx, sz) in ((0, h / 2 + g / 2, w + 2 * g, g), (0, -h / 2 - g / 2, w + 2 * g, g),
                             (w / 2 + g / 2, 0, g, h), (-w / 2 - g / 2, 0, g, h)):
        c = caixa("marc", (sx, 0.05, sz), (loc[0] + cx, loc[1] - 0.02, loc[2] + cz)); assigna(c, or_)
        c.modifiers["bisell"].width = 0.015
    return ob, w, h


def ampolla():
    """Ampolla de Leiden: vidre de revolució, làmina metàl·lica a baix, tap verd granota, vareta i bola."""
    vidre = bpy.data.materials.new("vidre"); vidre.use_nodes = True
    nn = vidre.node_tree.nodes; nn.remove(nn["Principled BSDF"])
    g = nn.new("ShaderNodeBsdfGlass"); g.inputs["Roughness"].default_value = 0.05; g.inputs["Color"].default_value = (0.95, 0.93, 0.85, 1)
    vidre.node_tree.links.new(g.outputs[0], nn["Material Output"].inputs[0])
    a = revolucio("ampolla", [(0, 0), (0.075, 0), (0.08, 0.01), (0.08, 0.22), (0.06, 0.25), (0.035, 0.27), (0.035, 0.29)])
    assigna(a, vidre)
    f = revolucio("lamina", [(0, 0.002), (0.082, 0.002), (0.082, 0.12)]); assigna(f, metall("estany", (0.75, 0.76, 0.78), 0.35, 0.3))
    t = revolucio("tap", [(0, 0.28), (0.04, 0.28), (0.04, 0.31), (0, 0.31)]); assigna(t, pell_granota())
    bpy.ops.mesh.primitive_cylinder_add(radius=0.004, depth=0.16, location=(0, 0, 0.37)); assigna(bpy.context.object, metall("llauto", (0.85, 0.62, 0.3), 0.2, 0.2))
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.018, location=(0, 0, 0.46)); assigna(bpy.context.object, metall("llauto", (0.85, 0.62, 0.3), 0.2, 0.2))


def olla():
    fang = bpy.data.materials.new("fang"); fang.use_nodes = True
    p = fang.node_tree.nodes["Principled BSDF"]; p.inputs["Base Color"].default_value = (0.45, 0.22, 0.12, 1); p.inputs["Roughness"].default_value = 0.8
    o = revolucio("olla", [(0, 0), (0.11, 0), (0.15, 0.06), (0.16, 0.14), (0.13, 0.22), (0.12, 0.24), (0.135, 0.255)])
    assigna(o, fang)


def tub():
    vidre = bpy.data.materials.new("vidre2"); vidre.use_nodes = True
    nn = vidre.node_tree.nodes; nn.remove(nn["Principled BSDF"])
    g = nn.new("ShaderNodeBsdfGlass"); g.inputs["Roughness"].default_value = 0.03
    vidre.node_tree.links.new(g.outputs[0], nn["Material Output"].inputs[0])
    t = revolucio("tub", [(0, 0), (0.03, 0), (0.03, 0.3), (0.027, 0.3), (0.027, 0.005), (0, 0.005)], loc=(0.22, 0, 0.0)); assigna(t, vidre)
    aigua = bpy.data.materials.new("aigua"); aigua.use_nodes = True
    nn = aigua.node_tree.nodes; nn.remove(nn["Principled BSDF"])
    g2 = nn.new("ShaderNodeBsdfGlass"); g2.inputs["Color"].default_value = (0.55, 0.75, 1.0, 1); g2.inputs["IOR"].default_value = 1.33
    aigua.node_tree.links.new(g2.outputs[0], nn["Material Output"].inputs[0])
    w = revolucio("aigua", [(0, 0.006), (0.026, 0.006), (0.026, 0.22), (0, 0.22)], loc=(0.22, 0, 0)); assigna(w, aigua)


def pila_objecte(loc=(0, 0, 0), n=30):
    base = caixa("base", (0.3, 0.2, 0.03), (loc[0], loc[1], 0.015)); assigna(base, fusta())
    for i in range(n):
        d = revolucio("disc", [(0, 0), (0.05, 0), (0.05, 0.008), (0, 0.008)], loc=(loc[0], loc[1], 0.03 + i * 0.0085), passos=64)
        assigna(d, metall("plata" if i % 2 == 0 else "zinc", (0.92, 0.92, 0.9) if i % 2 == 0 else (0.5, 0.56, 0.64), 0.18, 0.25))
    for x in (-0.09, 0.09):
        bpy.ops.mesh.primitive_cylinder_add(radius=0.006, depth=0.32, location=(loc[0] + x, loc[1], 0.18))
        assigna(bpy.context.object, fusta())


if ESCENA.startswith("full:"):
    # full:<fitxer>  gravat sobre la taula, vist des de dalt i una mica de biaix
    nom = ESCENA.split(":", 1)[1]
    sala()
    ob, w, h = full(os.path.join(ARXIU, nom), 0.62, (0, 0.05, 0.004), math.radians(-3))
    r = max(w, h)
    camera((0.02, -0.55 * r / 0.62, 1.0 * r / 0.62), (0.0, 0.05, 0.0), lens=50, f=8.0)
    sc.view_settings.exposure = -0.9
elif ESCENA.startswith("quadre:"):
    nom = ESCENA.split(":", 1)[1]
    sala(boira=True)
    ob, w, h = quadre(os.path.join(ARXIU, nom), 0.9, (0, 0.94, 1.15))
    camera((0.3, -1.9, 1.1), (0.0, 0.94, 1.15), lens=45, f=5.6)
    sc.view_settings.exposure = -1.6
    bpy.ops.object.light_add(type="AREA", location=(-0.9, 0.2, 1.9)); a = bpy.context.object
    a.data.energy = 70; a.data.size = 0.5; a.data.color = (1.0, 0.82, 0.6)
    d = Vector((0, 0.94, 1.15)) - a.location; a.rotation_euler = d.to_track_quat("-Z", "Y").to_euler()
elif ESCENA == "buit":
    sala()
    sc.view_settings.exposure = -0.6
    camera((0.0, -1.6, 0.55), (0.0, 0.6, 0.45), lens=40, f=2.0)
elif ESCENA == "taula_c":
    sala()
    pota(True, 1.0, (0.0, 0.0, 0.0), 0.15)
    camera((0.22, -1.05, 0.26), (0.24, 0.0, 0.06), lens=55, f=2.8)
    sc.view_settings.exposure = -0.5
elif ESCENA == "granotes":
    sala()
    sc.view_settings.exposure = -0.6
    pota(True, 0.9, (-0.12, 0.02, 0.0), 0.25); pota(False, 0.9, (0.18, -0.02, 0.0), -0.2)
    camera((0.15, -1.1, 0.32), (0.18, 0.0, 0.05), lens=50, f=3.2)
    sc.view_settings.exposure = -0.4
elif ESCENA == "ampolla":
    sala()
    ampolla()
    camera((0.45, -1.35, 0.45), (0.0, 0.0, 0.24), lens=50, f=4.0)
    sc.view_settings.exposure = -0.7
elif ESCENA == "pila_tub":
    sala()
    sc.view_settings.exposure = -0.6
    pila_objecte((-0.08, 0, 0), 24); tub()
    camera((0.25, -1.1, 0.35), (0.07, 0.0, 0.15), lens=50, f=4.0)
elif ESCENA == "olla":
    sala()
    sc.view_settings.exposure = -0.6
    olla()
    camera((0.2, -0.9, 0.45), (0.0, 0.0, 0.14), lens=50, f=3.5)
elif ESCENA == "pila_peix":
    sala()
    sc.view_settings.exposure = -0.6
    pila_objecte((0.18, 0, 0), 30)
    ob, w, h = full(os.path.join(ARXIU, "I10.jpg"), 0.42, (-0.22, 0.05, 0.004), math.radians(4))
    camera((0.0, -1.05, 0.5), (-0.02, 0.05, 0.1), lens=45, f=5.6)

elif ESCENA in ("taula_a", "taula_b"):
    sala()
    pota(ESCENA == "taula_b", 1.0, (0.0, 0.0, 0.0), 0.15)
    arc_metall(True)
    bpy.ops.object.light_add(type="AREA", location=(0.5, 0.7, 0.35)); rim = bpy.context.object
    rim.data.energy = 22; rim.data.size = 0.6; rim.data.color = (0.65, 0.75, 1.0)
    d = Vector((0.24, 0, 0.03)) - rim.location; rim.rotation_euler = d.to_track_quat("-Z", "Y").to_euler()
    camera((0.22, -1.05, 0.26), (0.24, 0.0, 0.06), lens=55, f=2.8)
    sc.view_settings.exposure = -0.5
elif ESCENA == "balanca":
    sala()
    balanca(None)
    camera((0.0, -2.1, 0.75), (0.0, 0.0, 0.36), lens=50, f=5.6)
    sc.view_settings.exposure = -0.6
elif ESCENA in ("balanca_fons", "balanca_brac"):
    sala(boira=(ESCENA == "balanca_fons"))
    balanca("fons" if ESCENA == "balanca_fons" else "brac")
    if ESCENA == "balanca_brac":
        sc.render.film_transparent = True
        for o in bpy.data.objects:
            if o.name.startswith(("taula", "paret")):
                o.is_holdout = True
    camera((0.0, -2.1, 0.75), (0.0, 0.0, 0.36), lens=50, f=5.6)
elif ESCENA in ("pila", "orbita"):
    sala(boira=(ESCENA == "pila"))
    base = caixa("base", (0.3, 0.2, 0.03), (0, 0, 0.015)); assigna(base, fusta())
    for i in range(30):
        d = revolucio("disc", [(0, 0), (0.05, 0), (0.05, 0.008), (0, 0.008)], loc=(0, 0, 0.03 + i * 0.0085), passos=64)
        assigna(d, metall("plata" if i % 2 == 0 else "zinc", (0.92, 0.92, 0.9) if i % 2 == 0 else (0.5, 0.56, 0.64), 0.18, 0.25))
    for x in (-0.09, 0.09):
        bpy.ops.mesh.primitive_cylinder_add(radius=0.006, depth=0.32, location=(x, 0, 0.18))
        assigna(bpy.context.object, fusta())
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.006, location=(0.0, -0.052, 0.29))
    assigna(bpy.context.object, emissio("espurna", (0.25, 0.55, 1.0), 12))
    bpy.ops.object.light_add(type="POINT", location=(0.0, -0.06, 0.3)); bl = bpy.context.object
    bl.data.energy = 3; bl.data.color = (0.3, 0.55, 1.0); bl.data.shadow_soft_size = 0.01
    if ESCENA == "pila":
        camera((0.32, -1.05, 0.36), (0.0, 0.0, 0.15), lens=50, f=4.0)
    else:
        # gir de càmera de 10 s al voltant de la pila (3D de debò: perspectiva, reflexos i ombres canvien)
        f0, f1 = int(sys.argv[5]), int(sys.argv[6])
        cam = camera((0.0, -1.0, 0.3), (0.0, 0.0, 0.15), lens=45, f=3.5)
        sc.render.use_motion_blur = True
        sc.render.fps = 24
        for f in range(f0, f1 + 1):
            u = f / 240.0
            s = u * u * (3 - 2 * u)
            ang = math.radians(-115 + 120 * s)
            r = 0.95 - 0.25 * s
            for ff, uu in ((f, ang), (f + 1, ang + math.radians(0.6))):
                pass
            cam.location = (r * math.cos(ang), r * math.sin(ang), 0.34 - 0.1 * s)
            d = Vector((0, 0, 0.16)) - cam.location
            cam.rotation_euler = d.to_track_quat("-Z", "Y").to_euler()
            cam.data.dof.focus_distance = d.length
            cam.keyframe_insert("location", frame=f); cam.keyframe_insert("rotation_euler", frame=f)
        for f in range(f0, f1 + 1):
            sc.frame_set(f)
            sc.render.filepath = f"{SORTIDA}_{f:03d}.png"
            bpy.ops.render.render(write_still=True)
            print("fet", f, flush=True)
        sys.exit(0)
elif ESCENA in ("mar_fons", "mar_columnes"):
    exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "mar.py")).read())
elif ESCENA.startswith("medalla_"):
    k = int(ESCENA.split("_")[1])
    mon_fosc((0, 0, 0), 0.0)
    sc.render.film_transparent = True
    perfil = [(0, 0.004), (0.025, 0.0045), (0.03, 0.006), (0.032, 0.006), (0.034, 0.004), (0.034, -0.004), (0.032, -0.006),
              (0.03, -0.006), (0.025, -0.0045), (0, -0.004)]
    md = revolucio("medalla", perfil, passos=96)
    m, n, l, p = mat("or")
    p.inputs["Metallic"].default_value = 1.0; p.inputs["Base Color"].default_value = (1.0, 0.72, 0.28, 1)
    p.inputs["Roughness"].default_value = 0.18
    tc = n.new("ShaderNodeTexCoord")
    gr = n.new("ShaderNodeTexGradient"); gr.gradient_type = "SPHERICAL"
    wv = n.new("ShaderNodeTexWave"); wv.wave_type = "RINGS"; wv.inputs["Scale"].default_value = 18
    nz = n.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = 60
    ad = n.new("ShaderNodeMath"); ad.operation = "ADD"
    l.new(tc.outputs["Object"], wv.inputs["Vector"]); l.new(tc.outputs["Object"], nz.inputs["Vector"])
    l.new(wv.outputs["Fac"], ad.inputs[0]); l.new(nz.outputs["Fac"], ad.inputs[1])
    b = n.new("ShaderNodeBump"); b.inputs["Strength"].default_value = 0.4; b.inputs["Distance"].default_value = 0.0006
    l.new(ad.outputs["Value"], b.inputs["Height"]); l.new(b.outputs["Normal"], p.inputs["Normal"])
    assigna(md, m)
    md.rotation_euler = (math.radians(90), 0, 2 * math.pi * k / 24)
    bpy.ops.object.light_add(type="AREA", location=(-0.15, -0.2, 0.15)); a = bpy.context.object
    a.data.energy = 22; a.data.size = 0.15; a.rotation_euler = (math.radians(50), 0, math.radians(-35))
    bpy.ops.object.light_add(type="AREA", location=(0.2, -0.1, -0.05)); a = bpy.context.object
    a.data.energy = 10; a.data.size = 0.2; a.data.color = (0.7, 0.8, 1.0); a.rotation_euler = (math.radians(100), 0, math.radians(60))
    camera((0, -0.32, 0), (0, 0, 0), lens=85, f=8)
    sc.render.resolution_y = sc.render.resolution_x
else:
    raise SystemExit("escena desconeguda")

sc.render.filepath = SORTIDA
bpy.ops.render.render(write_still=True)
print("FET", ESCENA, flush=True)
