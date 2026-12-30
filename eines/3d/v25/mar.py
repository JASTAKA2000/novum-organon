def node_mat(nom):
    m = bpy.data.materials.new(nom)
    m.use_nodes = True
    return m, m.node_tree.nodes, m.node_tree.links


# ---------- cel: dispersió atmosfèrica (Nishita) ----------
world = bpy.data.worlds.new("cel")
sc.world = world
world.use_nodes = True
wn, wl = world.node_tree.nodes, world.node_tree.links
wn.clear()
sky = wn.new("ShaderNodeTexSky")
sky.sky_type = "MULTIPLE_SCATTERING"
sky.sun_elevation = math.radians(4.0)
sky.sun_rotation = math.radians(0)
sky.altitude = 50
sky.air_density = 1.2
sky.aerosol_density = 2.5
bg = wn.new("ShaderNodeBackground"); bg.inputs["Strength"].default_value = 0.16
out = wn.new("ShaderNodeOutputWorld")
wl.new(sky.outputs["Color"], bg.inputs["Color"]); wl.new(bg.outputs["Background"], out.inputs["Surface"])
# boira: perspectiva atmosfèrica i raigs de sol (un volum limitat; al món sencer s'empassaria el cel)
bpy.ops.mesh.primitive_cube_add(size=1, location=(0, 130, 15))
boira = bpy.context.object
boira.scale = (420, 300, 40)
mb, nb, lb = node_mat("boira")
nb.remove(nb["Principled BSDF"])
vol = nb.new("ShaderNodeVolumePrincipled")
vol.inputs["Density"].default_value = 0.0007
vol.inputs["Color"].default_value = (1.0, 0.82, 0.66, 1)
vol.inputs["Anisotropy"].default_value = 0.55
lb.new(vol.outputs["Volume"], nb["Material Output"].inputs["Volume"])
boira.data.materials.append(mb)

# sol (llum directa que fa els raigs a la boira)
bpy.ops.object.light_add(type="SUN", rotation=(math.radians(-86), 0, 0))   # contrallum: el sol, entre les columnes
sol = bpy.context.object
sol.data.energy = 2.8
sol.data.color = (1.0, 0.72, 0.45)
sol.data.angle = math.radians(1.2)

# ---------- mar: simulació d'onades ----------
bpy.ops.mesh.primitive_plane_add(size=2)
mar = bpy.context.object
oc = mar.modifiers.new("onades", "OCEAN")
oc.size = 1.0
oc.spatial_size = 120
oc.resolution = 14
oc.wave_scale = 2.2
oc.choppiness = 1.5
oc.wind_velocity = 12
oc.repeat_x = oc.repeat_y = 3
oc.use_foam = True
oc.foam_layer_name = "escuma"
oc.time = 1.0
mar.location = (-120, 30, 0)   # el modificador Ocean no es centra a l'origen
m, n, l = node_mat("aigua")
p = n["Principled BSDF"]
p.inputs["Base Color"].default_value = (0.01, 0.03, 0.045, 1)
p.inputs["Roughness"].default_value = 0.04
p.inputs["IOR"].default_value = 1.333
p.inputs["Transmission Weight"].default_value = 0.0
p.inputs["Specular IOR Level"].default_value = 0.6
attr = n.new("ShaderNodeAttribute"); attr.attribute_name = "escuma"
ramp = n.new("ShaderNodeValToRGB"); ramp.color_ramp.elements[0].position = 0.55; ramp.color_ramp.elements[1].position = 0.9
mix = n.new("ShaderNodeMix"); mix.data_type = "RGBA"
mix.inputs[6].default_value = (0.01, 0.03, 0.045, 1); mix.inputs[7].default_value = (0.85, 0.8, 0.72, 1)
l.new(attr.outputs["Fac"], ramp.inputs["Fac"]); l.new(ramp.outputs["Color"], mix.inputs["Factor"])
l.new(mix.outputs[2], p.inputs["Base Color"])
mar.data.materials.append(m)
bpy.ops.object.shade_smooth()


# ---------- columnes: superfícies de revolució + PBR + desgast ----------
def perfil_columna():
    """Perfil (radi, alçada) d'una columna dòrica simplificada: base, fust amb èntasi, capitell."""
    pts = [(0.0, 0), (1.55, 0), (1.55, 0.35), (1.35, 0.45), (1.3, 0.7)]
    for i in range(13):
        z = 0.7 + i * (8.6 / 12)
        pts.append((1.12 - 0.18 * (i / 12) ** 1.6 + 0.04 * math.sin(math.pi * i / 12), z))
    pts += [(1.05, 9.4), (1.45, 9.75), (1.7, 10.0), (1.7, 10.45), (0.0, 10.45)]
    return pts


def columna(x):
    me = bpy.data.meshes.new("perfil")
    pts = perfil_columna()
    me.from_pydata([(r, 0, z) for r, z in pts], [(i, i + 1) for i in range(len(pts) - 1)], [])
    ob = bpy.data.objects.new("columna", me)
    bpy.context.collection.objects.link(ob)
    s = ob.modifiers.new("revolucio", "SCREW")
    s.axis = "Z"; s.steps = 64; s.render_steps = 96
    ob.modifiers.new("sub", "SUBSURF").levels = 1
    ob.location = (x, 46, -0.6)
    ob.scale = (1.5, 1.5, 1.5)
    return ob


m, n, l = node_mat("pedra")
p = n["Principled BSDF"]
tc = n.new("ShaderNodeTexCoord")
noise = n.new("ShaderNodeTexNoise"); noise.inputs["Scale"].default_value = 1.2; noise.inputs["Detail"].default_value = 12
mus = n.new("ShaderNodeTexVoronoi"); mus.inputs["Scale"].default_value = 9.0
crack = n.new("ShaderNodeValToRGB"); crack.color_ramp.elements[0].position = 0.0; crack.color_ramp.elements[1].position = 0.06
# desgast: la pedra es fa més fosca i rugosa avall (humitat, sal) i a les esquerdes
sep = n.new("ShaderNodeSeparateXYZ")
wear = n.new("ShaderNodeMapRange"); wear.inputs["From Min"].default_value = -0.6; wear.inputs["From Max"].default_value = 4.0
col = n.new("ShaderNodeMix"); col.data_type = "RGBA"
col.inputs[6].default_value = (0.08, 0.075, 0.06, 1); col.inputs[7].default_value = (0.62, 0.58, 0.5, 1)
mixn = n.new("ShaderNodeMath"); mixn.operation = "MULTIPLY"
l.new(tc.outputs["Object"], noise.inputs["Vector"]); l.new(tc.outputs["Object"], mus.inputs["Vector"])
l.new(tc.outputs["Object"], sep.inputs["Vector"]); l.new(sep.outputs["Z"], wear.inputs["Value"])
l.new(wear.outputs["Result"], mixn.inputs[0]); l.new(noise.outputs["Fac"], mixn.inputs[1])
l.new(mixn.outputs["Value"], col.inputs["Factor"]); l.new(col.outputs[2], p.inputs["Base Color"])
rough = n.new("ShaderNodeMapRange"); rough.inputs["To Min"].default_value = 0.95; rough.inputs["To Max"].default_value = 0.6
l.new(wear.outputs["Result"], rough.inputs["Value"]); l.new(rough.outputs["Result"], p.inputs["Roughness"])
bump = n.new("ShaderNodeBump"); bump.inputs["Strength"].default_value = 1.0; bump.inputs["Distance"].default_value = 0.15
l.new(mus.outputs["Distance"], crack.inputs["Fac"])
addh = n.new("ShaderNodeMath"); addh.operation = "ADD"
l.new(noise.outputs["Fac"], addh.inputs[0]); l.new(crack.outputs["Color"], addh.inputs[1])
l.new(addh.outputs["Value"], bump.inputs["Height"]); l.new(bump.outputs["Normal"], p.inputs["Normal"])
for x in (-9.0, 9.0):
    c = columna(x)
    c.data.materials.append(m)

# ---------- núvols volumètrics ----------
m, n, l = node_mat("nuvol")
n.remove(n["Principled BSDF"])
pv = n.new("ShaderNodeVolumePrincipled")
tc = n.new("ShaderNodeTexCoord")
nz = n.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = 1.6; nz.inputs["Detail"].default_value = 6
rp = n.new("ShaderNodeValToRGB"); rp.color_ramp.elements[0].position = 0.5; rp.color_ramp.elements[1].position = 0.75
grad = n.new("ShaderNodeTexGradient"); grad.gradient_type = "SPHERICAL"
mul = n.new("ShaderNodeMath"); mul.operation = "MULTIPLY"
mul2 = n.new("ShaderNodeMath"); mul2.operation = "MULTIPLY"; mul2.inputs[1].default_value = 1.4
l.new(tc.outputs["Object"], nz.inputs["Vector"]); l.new(tc.outputs["Object"], grad.inputs["Vector"])
l.new(nz.outputs["Fac"], rp.inputs["Fac"]); l.new(rp.outputs["Color"], mul.inputs[0]); l.new(grad.outputs["Fac"], mul.inputs[1])
l.new(mul.outputs["Value"], mul2.inputs[0]); l.new(mul2.outputs["Value"], pv.inputs["Density"])
pv.inputs["Color"].default_value = (1.0, 0.86, 0.75, 1)
l.new(pv.outputs["Volume"], n["Material Output"].inputs["Volume"])
for (x, y, z, s) in [(-40, 220, 22, 26), (25, 260, 30, 34), (70, 200, 18, 20), (-85, 240, 26, 28)]:
    bpy.ops.mesh.primitive_uv_sphere_add(radius=1, location=(x, y, z))
    o = bpy.context.object
    o.scale = (s * 1.8, s, s * 0.45)
    o.data.materials.append(m)


# càmera fixa (el moviment el fa el 2,5D)
bpy.ops.object.camera_add(location=(0, -2, 2.4), rotation=(math.radians(88.5), 0, 0))
cam = bpy.context.object; cam.data.lens = 32; sc.camera = cam
if ESCENA == "mar_fons":
    for o in bpy.data.objects:
        if o.name.startswith("columna"):
            o.hide_render = True
else:
    sc.render.film_transparent = True
    for o in bpy.data.objects:
        if o.name.startswith("columna") or o.type != "MESH":
            continue
        if o.data.materials and o.data.materials[0].name.startswith(("nuvol", "boira")):
            o.hide_render = True
        else:
            o.is_holdout = True
sc.view_settings.look = "AgX - High Contrast"
sc.view_settings.exposure = -0.8
