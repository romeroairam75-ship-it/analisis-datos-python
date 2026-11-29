# -*- coding: utf-8 -*-
# APOCALIPSIS 3D - Supervivencia Zombie (version con graficos mejorados)
# Requiere: pip install ursina   (Pillow se instala junto con ursina)

from ursina import *
from ursina.prefabs.first_person_controller import FirstPersonController
import random
import math

try:
    from PIL import Image as PILImage, ImageDraw
except Exception:
    PILImage = None
    ImageDraw = None

# Suavizado de bordes (si la tarjeta grafica no lo soporta, se ignora)
try:
    from panda3d.core import loadPrcFileData
    loadPrcFileData("", "framebuffer-multisample 1\nmultisamples 4")
except Exception:
    pass

app = Ursina()

try:
    from panda3d.core import AntialiasAttrib
    base.render.setAntialias(AntialiasAttrib.MAuto)
except Exception:
    pass


# ==========================================
# UTILIDADES DE COLOR
# ==========================================

def rgb(r, g, b):
    return color.rgb32(min(255, max(0, int(r))), min(255, max(0, int(g))), min(255, max(0, int(b))))


def rgba(r, g, b, a):
    # valores entre 0 y 1
    return color.Color(r, g, b, a)


COLOR_NIEBLA = rgb(28, 34, 46)
COLOR_CIELO = rgb(62, 70, 90)

window.title = "APOCALIPSIS 3D - Supervivencia Zombie"
window.borderless = False
window.fullscreen = False
window.color = COLOR_NIEBLA

for _n in ("fps_counter", "entity_counter", "collider_counter"):
    _o = getattr(window, _n, None)
    if _o is not None:
        _o.enabled = False
if getattr(window, "exit_button", None) is not None:
    window.exit_button.visible = False

camera.fov = 85
try:
    camera.clip_plane_far = 260
except Exception:
    pass

# Ambiente: niebla y cielo de tormenta
try:
    scene.fog_color = COLOR_NIEBLA
    scene.fog_density = (12, 90)
except Exception:
    pass

cielo = Sky(color=COLOR_CIELO)


# ==========================================
# TEXTURAS PROCEDURALES (sin archivos externos)
# ==========================================

def textura_asfalto():
    if PILImage is None:
        return None
    try:
        img = PILImage.new("RGB", (256, 256), (36, 38, 43))
        d = ImageDraw.Draw(img)
        for _ in range(6000):
            x = random.randrange(256)
            y = random.randrange(256)
            v = random.randint(25, 62)
            d.point((x, y), (v, v, v + 5))
        for _ in range(12):
            x = random.randrange(256)
            y = random.randrange(256)
            pts = [(x, y)]
            for _ in range(6):
                x += random.randint(-25, 25)
                y += random.randint(-25, 25)
                pts.append((x, y))
            d.line(pts, fill=(14, 14, 16), width=1)
        for _ in range(4):
            x = random.randrange(230)
            y = random.randrange(230)
            d.ellipse((x, y, x + random.randint(20, 50), y + random.randint(10, 30)), fill=(46, 54, 68))
        return Texture(img)
    except Exception:
        return None


def textura_edificio():
    if PILImage is None:
        return None
    try:
        img = PILImage.new("RGB", (256, 256), (62, 64, 70))
        d = ImageDraw.Draw(img)
        for _ in range(3500):
            x = random.randrange(256)
            y = random.randrange(256)
            v = random.randint(40, 80)
            d.point((x, y), (v, v, v + 4))
        n = 8
        cell = 256 // n
        for fila in range(n):
            for col in range(n):
                x0 = col * cell + 6
                y0 = fila * cell + 6
                x1 = x0 + cell - 12
                y1 = y0 + cell - 10
                r = random.random()
                if r < 0.10:
                    relleno = (240, 175, 85)      # ventana con luz
                elif r < 0.16:
                    relleno = (70, 95, 120)       # reflejo azulado
                elif r < 0.40:
                    relleno = (8, 10, 12)         # ventana rota
                else:
                    relleno = (24, 30, 40)        # vidrio oscuro
                d.rectangle((x0, y0, x1, y1), fill=relleno)
                if 0.16 <= r < 0.40:
                    d.line((x0, y0, x1, y1), fill=(52, 54, 60))
        return Texture(img)
    except Exception:
        return None


tex_asfalto = textura_asfalto()
tex_edificios = [t for t in (textura_edificio() for _ in range(3)) if t is not None]

# ==========================================
# ESCENARIO
# ==========================================

obstaculos = []   # (x, z, medio_ancho_x, medio_ancho_z) para que los zombies no atraviesen
fuegos = []
humos = []
farolas = []
lluvia = []

suelo = Entity(
    model="plane",
    scale=(300, 1, 300),
    texture=tex_asfalto,
    texture_scale=(70, 70),
    color=rgb(200, 200, 205) if tex_asfalto is not None else rgb(55, 57, 62),
    collider="box"
)

# Lineas de la calle
for i in range(-9, 10):
    Entity(model="cube", position=(0, 0.04, i * 5), scale=(0.2, 0.02, 2.2), color=rgb(150, 125, 40))
    Entity(model="cube", position=(i * 5, 0.04, 0), scale=(2.2, 0.02, 0.2), color=rgb(150, 125, 40))

# Muros perimetrales
for pos, esc in (((0, 5, 112), (230, 10, 3)), ((0, 5, -112), (230, 10, 3)),
                 ((112, 5, 0), (3, 10, 230)), ((-112, 5, 0), (3, 10, 230))):
    Entity(model="cube", position=pos, scale=esc, color=rgb(30, 32, 36), collider="box")

# Edificios en ruinas alrededor de la plaza central
for gx in range(-96, 97, 16):
    for gz in range(-96, 97, 16):
        dist = math.hypot(gx, gz)
        if dist < 42 or dist > 104:
            continue
        if random.random() < 0.15:
            continue
        ancho = random.randint(9, 13)
        fondo = random.randint(9, 13)
        alto = random.randint(12, 44)
        x = gx + random.uniform(-2, 2)
        z = gz + random.uniform(-2, 2)
        tono = random.randint(140, 215)
        tex = random.choice(tex_edificios) if tex_edificios else None
        if tex is not None:
            col = rgb(tono, tono, tono + 10)
        else:
            col = rgb(tono * 0.4, tono * 0.4, tono * 0.45)
        Entity(
            model="cube",
            position=(x, alto / 2, z),
            scale=(ancho, alto, fondo),
            texture=tex,
            texture_scale=(ancho / 12, alto / 12),
            color=col,
            collider="box"
        )
        # Parte superior derrumbada
        if random.random() < 0.45:
            Entity(
                model="cube",
                position=(x + random.uniform(-2, 2), alto + 1.2, z + random.uniform(-2, 2)),
                scale=(ancho * 0.5, 2.4, fondo * 0.5),
                rotation=(0, random.randint(0, 90), random.choice([-1, 1]) * random.randint(6, 18)),
                color=rgb(30, 32, 36)
            )
        obstaculos.append((x, z, ancho / 2, fondo / 2))


def empujar_fuera(ent, margen=0.5):
    # Evita que un personaje atraviese edificios y autos
    for (ox, oz, hx, hz) in obstaculos:
        dx = ent.x - ox
        dz = ent.z - oz
        if abs(dx) < hx + margen and abs(dz) < hz + margen:
            px = hx + margen - abs(dx)
            pz = hz + margen - abs(dz)
            if px < pz:
                ent.x += px if dx >= 0 else -px
            else:
                ent.z += pz if dz >= 0 else -pz


# Autos abandonados, volcados y en llamas
COLORES_AUTO = [rgb(110, 40, 35), rgb(80, 85, 90), rgb(40, 60, 90), rgb(25, 25, 28), rgb(95, 90, 70)]


def crear_auto(x, z, volcado=False, en_llamas=False):
    raiz = Entity(position=(x, 0, z), rotation_y=random.randint(0, 360))
    Entity(parent=raiz, model="cube", position=(0, 0.75, 0), scale=(2, 0.7, 4.2), color=random.choice(COLORES_AUTO))
    Entity(parent=raiz, model="cube", position=(0, 1.4, -0.2), scale=(1.8, 0.6, 2.0), color=rgb(18, 22, 28))
    for sx in (-1, 1):
        for sz in (-1.4, 1.4):
            Entity(parent=raiz, model="cube", position=(sx * 1.02, 0.35, sz), scale=(0.25, 0.7, 0.7), color=rgb(12, 12, 14))
    Entity(parent=raiz, model="cube", position=(0, 0.85, 0), scale=(2.1, 1.7, 4.3), collider="box", visible=False)
    if volcado:
        raiz.rotation_z = 180
        raiz.y = 1.7
    elif en_llamas:
        for _ in range(3):
            f = Entity(
                parent=raiz, model="cube",
                position=(random.uniform(-0.5, 0.5), 1.8, random.uniform(-0.8, 0.8)),
                scale=(0.45, 0.6, 0.45), color=rgb(255, 140, 20)
            )
            fuegos.append((f, 0.7, random.uniform(0, 6.28), 1.8))
        for k in range(3):
            h = Entity(
                model="cube", position=(x, 2.5 + k * 2.5, z), scale=1,
                rotation=(random.randint(0, 90), random.randint(0, 90), 0),
                color=rgba(0.1, 0.1, 0.11, 0.3)
            )
            humos.append(h)
    obstaculos.append((x, z, 2.3, 2.3))


for i in range(14):
    ang = random.uniform(0, 2 * math.pi)
    rad = random.uniform(12, 36)
    crear_auto(
        math.cos(ang) * rad, math.sin(ang) * rad,
        volcado=random.random() < 0.2,
        en_llamas=i < 4
    )

# Escombros
for _ in range(90):
    ang = random.uniform(0, 2 * math.pi)
    rad = random.uniform(6, 40)
    t = random.uniform(0.3, 1.4)
    g = random.randint(55, 100)
    Entity(
        model="cube",
        position=(math.cos(ang) * rad, t * 0.25, math.sin(ang) * rad),
        scale=(t, t * random.uniform(0.4, 0.9), t * random.uniform(0.6, 1.2)),
        rotation=(random.randint(-15, 15), random.randint(0, 360), random.randint(-15, 15)),
        color=rgb(g, g, g + 4)
    )

# Manchas de sangre en el piso
for _ in range(30):
    ang = random.uniform(0, 2 * math.pi)
    rad = random.uniform(4, 38)
    Entity(
        model="plane",
        position=(math.cos(ang) * rad, 0.03, math.sin(ang) * rad),
        scale=(random.uniform(0.8, 2.2), 1, random.uniform(0.8, 2.2)),
        rotation_y=random.randint(0, 360),
        color=rgb(random.randint(60, 90), 4, 4)
    )

# Farolas (algunas parpadean)
for i in range(8):
    ang = i * math.pi / 4 + 0.3
    px = math.cos(ang) * 27
    pz = math.sin(ang) * 27
    Entity(model="cube", position=(px, 3.5, pz), scale=(0.18, 7, 0.18), color=rgb(30, 30, 34))
    Entity(model="cube", position=(px + 0.5, 7.0, pz), scale=(1.2, 0.12, 0.12), color=rgb(30, 30, 34))
    lampara = Entity(model="cube", position=(px + 1.0, 6.85, pz), scale=(0.5, 0.15, 0.35), color=rgb(255, 220, 150))
    farolas.append((lampara, random.uniform(0, 10), random.random() < 0.4))

# Lluvia
for _ in range(140):
    lluvia.append(Entity(
        model="cube",
        scale=(0.012, 0.7, 0.012),
        color=rgba(0.75, 0.8, 0.9, 0.35),
        position=(random.uniform(-18, 18), random.uniform(0, 16), random.uniform(-18, 18))
    ))

# ==========================================
# JUGADOR
# ==========================================

player = FirstPersonController(
    position=(0, 2, 0),
    speed=5,
    jump_height=1.5
)
player.gravity = 0.8
player.health = 100

# ==========================================
# ARMA EN PRIMERA PERSONA: ametralladora con brazos
# ==========================================

arma_base = Vec3(0.32, -0.28, 0.75)
arma = Entity(parent=camera, position=arma_base)

Entity(parent=arma, model="cube", position=(0, 0, 0), scale=(0.09, 0.13, 0.62), color=rgb(28, 30, 34))
Entity(parent=arma, model="cube", position=(0, 0.02, 0.55), scale=(0.035, 0.035, 0.5), color=rgb(15, 15, 18))
Entity(parent=arma, model="cube", position=(0, 0.09, 0.1), scale=(0.04, 0.04, 0.35), color=rgb(20, 20, 22))
Entity(parent=arma, model="cube", position=(0, -0.14, 0.08), scale=(0.06, 0.2, 0.1), rotation=(10, 0, 0), color=rgb(40, 42, 46))
Entity(parent=arma, model="cube", position=(0, -0.02, -0.4), scale=(0.06, 0.1, 0.26), color=rgb(35, 37, 40))
Entity(parent=arma, model="cube", position=(0, -0.12, -0.12), scale=(0.05, 0.14, 0.06), rotation=(-15, 0, 0), color=rgb(25, 26, 30))
# Brazos y manos
Entity(parent=arma, model="cube", position=(0.1, -0.2, -0.28), scale=(0.1, 0.1, 0.55), rotation=(-20, 0, 10), color=rgb(78, 92, 62))
Entity(parent=arma, model="cube", position=(0.03, -0.11, -0.04), scale=(0.075, 0.075, 0.1), color=rgb(228, 190, 166))
Entity(parent=arma, model="cube", position=(-0.1, -0.2, 0.05), scale=(0.1, 0.1, 0.55), rotation=(-12, -15, -10), color=rgb(78, 92, 62))
Entity(parent=arma, model="cube", position=(0, -0.04, 0.38), scale=(0.075, 0.075, 0.12), color=rgb(228, 190, 166))
destello_arma = Entity(parent=arma, model="cube", position=(0, 0.02, 0.85), scale=(0.12, 0.12, 0.18), color=rgb(255, 220, 120), enabled=False)

# ==========================================
# INTERFAZ
# ==========================================

CARGADOR = 30
municion = CARGADOR
reserva = 120
recargando = False
juego_terminado = False
esperando_oleada = False
oleada = 0
bajas = 0
cooldown = 0.0
t_juego = 0.0
estado = {"rayo": 8.0}

# Capas de efectos (relampago y dano)
destello_ui = Entity(parent=camera.ui, model="quad", scale=(3, 2), color=rgba(0.8, 0.85, 1, 0))
destello_ui.z = 1
dano_ui = Entity(parent=camera.ui, model="quad", scale=(3, 2), color=rgba(0.8, 0, 0, 0))
dano_ui.z = 1

salud_texto = Text(text="SALUD: 100", position=window.top_left + Vec2(0.03, -0.03), scale=1.4, color=color.lime)
barra_fondo = Entity(parent=camera.ui, model="quad", origin=(-0.5, 0), color=rgb(40, 10, 10),
                     position=window.top_left + Vec2(0.03, -0.085), scale=(0.3, 0.022))
barra_vida = Entity(parent=camera.ui, model="quad", origin=(-0.5, 0), color=rgb(60, 200, 70),
                    position=window.top_left + Vec2(0.03, -0.085), scale=(0.3, 0.022))
barra_vida.z = -0.01

municion_texto = Text(text="MUNICION: 30 / 120", position=(window.right.x - 0.4, window.bottom.y + 0.07), scale=1.3)
oleada_texto = Text(text="OLEADA 1", origin=(0, 0), position=(0, window.top.y - 0.04), scale=1.4)
bajas_texto = Text(text="BAJAS: 0", position=(window.right.x - 0.25, window.top.y - 0.03), scale=1.2)
recarga_texto = Text(text="", origin=(0, 0), position=(0, -0.25), scale=1.3, color=color.yellow)
mensaje = Text(text="", origin=(0, 0), scale=2)

# ==========================================
# EFECTOS
# ==========================================

def sangre(punto, n=5):
    for _ in range(n):
        p = Entity(model="cube", position=punto, scale=random.uniform(0.04, 0.09), color=rgb(random.randint(90, 150), 5, 5))
        p.animate_position(punto + Vec3(random.uniform(-0.5, 0.5), random.uniform(-0.2, 0.5), random.uniform(-0.5, 0.5)), duration=0.3)
        destroy(p, delay=0.35)


def chispa(punto):
    e = Entity(model="sphere", position=punto, scale=0.12, color=rgb(255, 210, 90))
    destroy(e, delay=0.08)


def traza(a, b):
    medio = (a + b) / 2
    e = Entity(model="cube", position=medio, scale=(0.03, 0.03, max(0.1, distance(a, b))), color=rgb(255, 230, 140))
    e.look_at(b)
    destroy(e, delay=0.06)


def rayo():
    destello_ui.color = rgba(0.8, 0.85, 1, 0.45)
    destello_ui.animate_color(rgba(0.8, 0.85, 1, 0), duration=0.7)
    try:
        scene.fog_color = rgb(110, 120, 150)
        cielo.color = rgb(220, 228, 245)
    except Exception:
        pass
    invoke(fin_rayo, delay=0.25)


def fin_rayo():
    try:
        scene.fog_color = COLOR_NIEBLA
        cielo.color = COLOR_CIELO
    except Exception:
        pass


def efectos(t):
    dt = time.dt
    # Lluvia
    for g in lluvia:
        g.y -= 28 * dt
        if g.y < 0:
            g.position = (player.x + random.uniform(-18, 18), random.uniform(12, 18), player.z + random.uniform(-18, 18))
    # Fuego
    for (f, base, fase, y0) in fuegos:
        s = base * (0.6 + 0.7 * abs(math.sin(t * 8 + fase)))
        f.scale_y = s
        f.y = y0 + s / 2
        f.color = rgb(255, 110 + int(110 * abs(math.sin(t * 6 + fase))), 20)
    # Humo
    for h in humos:
        h.y += 1.4 * dt
        k = (h.y - 2.2) / 8
        if k > 1:
            h.y = 2.2
            k = 0
        h.scale = 0.8 + max(0, k) * 2.2
        h.color = rgba(0.1, 0.1, 0.11, max(0.0, 0.35 * (1 - max(0, k))))
    # Farolas
    for (lampara, fase, parpadea) in farolas:
        if parpadea:
            inten = 0.15 + 0.85 * max(0.0, math.sin(t * 13 + fase) * math.sin(t * 3.1 + fase))
        else:
            inten = 1.0
        lampara.color = rgb(255 * inten, 220 * inten, 150 * inten)
    # Relampagos
    estado["rayo"] -= dt
    if estado["rayo"] <= 0:
        rayo()
        estado["rayo"] = random.uniform(7, 15)


# ==========================================
# ZOMBIES (modelo con partes, animacion y cabeza con dano extra)
# ==========================================

zombies = []
mapa_hit = {}

PIELES_Z = [(122, 140, 108), (138, 152, 122), (112, 128, 104), (150, 150, 132)]
CAMISAS_Z = [(70, 58, 50), (44, 58, 74), (82, 44, 44), (60, 64, 52), (90, 88, 80)]
PANTALONES_Z = [(40, 44, 54), (52, 48, 42), (34, 36, 40)]


def miembro(padre, pos, tam, col, rot=(0, 0, 0)):
    # Extremidad con pivote arriba (para poder balancearla al caminar)
    pivote = Entity(parent=padre, position=pos, rotation=rot)
    Entity(parent=pivote, model="cube", position=(0, -tam[1] / 2, 0), scale=tam, color=col)
    return pivote


class Zombie:

    def __init__(self, x, z):
        self.vida = 100 + min(80, oleada * 8)
        self.velocidad = min(3.0, random.uniform(1.1, 1.8) + oleada * 0.06)
        self.vivo = True
        self.ultimo_ataque = 0.0
        self.fase = random.uniform(0, 6.28)

        piel = rgb(*random.choice(PIELES_Z))
        camisa = rgb(*random.choice(CAMISAS_Z))
        pantalon = rgb(*random.choice(PANTALONES_Z))

        self.raiz = Entity(position=(x, 0, z))

        # Piernas
        self.pierna_i = miembro(self.raiz, (-0.13, 0.85, 0), (0.18, 0.85, 0.2), pantalon)
        self.pierna_d = miembro(self.raiz, (0.13, 0.85, 0), (0.18, 0.85, 0.2), pantalon)
        for p in (self.pierna_i, self.pierna_d):
            Entity(parent=p, model="cube", position=(0, -0.8, 0.04), scale=(0.2, 0.12, 0.3), color=rgb(25, 22, 20))

        # Torso inclinado hacia adelante
        self.cuerpo = Entity(parent=self.raiz, position=(0, 0.85, 0), rotation=(-12, 0, 0))
        Entity(parent=self.cuerpo, model="cube", position=(0, 0.35, 0), scale=(0.52, 0.72, 0.3), color=camisa)
        Entity(parent=self.cuerpo, model="cube", position=(0.1, 0.28, 0.155), scale=(0.2, 0.24, 0.02), color=piel)
        Entity(parent=self.cuerpo, model="cube", position=(-0.08, 0.5, 0.155), scale=(0.22, 0.18, 0.02), color=rgb(95, 10, 10))
        Entity(parent=self.cuerpo, model="cube", position=(0.18, 0.62, 0.155), scale=(0.12, 0.1, 0.02), color=rgb(80, 8, 8))

        # Cabeza
        self.cabeza = Entity(parent=self.cuerpo, position=(0, 0.93, 0.06))
        Entity(parent=self.cabeza, model="sphere", scale=(0.3, 0.34, 0.32), color=piel)
        Entity(parent=self.cabeza, model="cube", position=(-0.07, 0.03, 0.15), scale=0.05, color=rgb(240, 225, 70))
        Entity(parent=self.cabeza, model="cube", position=(0.07, 0.03, 0.15), scale=0.05, color=rgb(240, 225, 70))
        Entity(parent=self.cabeza, model="cube", position=(0, -0.1, 0.15), scale=(0.13, 0.06, 0.03), color=rgb(70, 5, 5))
        Entity(parent=self.cabeza, model="cube", position=(0, -0.16, 0.14), scale=(0.1, 0.08, 0.03), color=rgb(110, 10, 10))
        if random.random() < 0.6:
            Entity(parent=self.cabeza, model="sphere", position=(0, 0.1, -0.03), scale=(0.33, 0.22, 0.34), color=rgb(30, 25, 20))
        hit_cabeza = Entity(parent=self.cabeza, model="cube", scale=(0.28, 0.3, 0.28), collider="box", visible=False)

        # Brazos extendidos hacia adelante (uno puede ir colgando)
        self.brazos = []
        for lado in (-1, 1):
            rotx = -80 + random.randint(-12, 12)
            if random.random() < 0.2:
                rotx = -25
            b = miembro(self.cuerpo, (lado * 0.33, 0.66, 0.0), (0.12, 0.62, 0.12), piel, rot=(rotx, 0, 0))
            Entity(parent=b, model="cube", position=(0, -0.1, 0), scale=(0.15, 0.2, 0.15), color=camisa)
            self.brazos.append((b, rotx))

        # Zonas de impacto (cuerpo y cabeza)
        self.hitbox = Entity(parent=self.raiz, model="cube", position=(0, 0.75, 0), scale=(0.8, 1.5, 0.6), collider="box", visible=False)
        self.hit_cabeza = hit_cabeza
        mapa_hit[self.hitbox] = (self, 1.0)
        mapa_hit[hit_cabeza] = (self, 3.0)

    def actualizar(self, t):
        if not self.vivo:
            return

        dx = player.x - self.raiz.x
        dz = player.z - self.raiz.z
        dist = math.sqrt(dx * dx + dz * dz)
        self.raiz.rotation_y = math.degrees(math.atan2(dx, dz))

        ciclo = t * self.velocidad * 3.2 + self.fase
        self.cabeza.rotation_z = math.sin(t * 0.9 + self.fase) * 9

        if dist > 1.4:
            paso = self.velocidad * time.dt
            self.raiz.x += dx / dist * paso
            self.raiz.z += dz / dist * paso
            empujar_fuera(self.raiz)
            self.ultimo_ataque = 0.0
            self.pierna_i.rotation_x = math.sin(ciclo) * 35
            self.pierna_d.rotation_x = -math.sin(ciclo) * 35
            self.cuerpo.y = 0.85 + abs(math.sin(ciclo)) * 0.04
            for i, (b, base) in enumerate(self.brazos):
                b.rotation_x = base + math.sin(ciclo * 0.5 + i * 2) * 7
        else:
            self.pierna_i.rotation_x = 0
            self.pierna_d.rotation_x = 0
            for b, base in self.brazos:
                b.rotation_x = base + math.sin(t * 14) * 15
            self.ultimo_ataque += time.dt
            if self.ultimo_ataque >= 1:
                self.ultimo_ataque = 0.0
                player.health -= 8
                dano_ui.color = rgba(0.8, 0, 0, 0.45)
                dano_ui.animate_color(rgba(0.8, 0, 0, 0), duration=0.5)

    def recibir_dano(self, cantidad, punto):
        if not self.vivo:
            return
        self.vida -= cantidad
        sangre(punto)
        self.raiz.position += self.raiz.back * 0.15
        if self.vida <= 0:
            self.morir()

    def morir(self):
        global bajas
        self.vivo = False
        bajas += 1
        mapa_hit.pop(self.hitbox, None)
        mapa_hit.pop(self.hit_cabeza, None)
        destroy(self.hitbox)
        destroy(self.hit_cabeza)
        if self in zombies:
            zombies.remove(self)
        self.raiz.animate("rotation_x", -88, duration=0.45)
        charco = Entity(model="plane", position=(self.raiz.x, 0.03, self.raiz.z), scale=(1.4, 1, 1.4), color=rgb(70, 5, 5))
        destroy(charco, delay=25)
        destroy(self.raiz, delay=8)


def crear_zombie():
    ang = random.uniform(0, 2 * math.pi)
    rad = random.uniform(24, 32)
    zombies.append(Zombie(math.cos(ang) * rad, math.sin(ang) * rad))


# ==========================================
# ALIADAS: soldados con ametralladora
# ==========================================

UNIFORME = (78, 92, 62)
CHALECO = (58, 66, 48)
PANTALON_A = (60, 68, 52)
BOTAS = (28, 26, 24)
PIEL_A = (228, 190, 166)
BOINA = (110, 30, 38)


class Aliada:

    def __init__(self, x, z, color_pelo, offset):
        self.offset = offset
        self.cd = random.uniform(0, 0.3)
        self.raiz = Entity(position=(x, 0, z))
        piel = rgb(*PIEL_A)
        uniforme = rgb(*UNIFORME)
        chaleco = rgb(*CHALECO)
        pantalon = rgb(*PANTALON_A)
        pelo = color_pelo

        # Piernas y botas
        self.pierna_i = miembro(self.raiz, (-0.1, 0.9, 0), (0.15, 0.9, 0.17), pantalon)
        self.pierna_d = miembro(self.raiz, (0.1, 0.9, 0), (0.15, 0.9, 0.17), pantalon)
        for p in (self.pierna_i, self.pierna_d):
            Entity(parent=p, model="cube", position=(0, -0.84, 0.03), scale=(0.17, 0.14, 0.27), color=rgb(*BOTAS))

        # Cadera, cintura y torso (figura atletica estilizada)
        Entity(parent=self.raiz, model="cube", position=(0, 0.97, 0), scale=(0.4, 0.2, 0.25), color=pantalon)
        Entity(parent=self.raiz, model="cube", position=(0, 1.13, 0), scale=(0.29, 0.16, 0.2), color=rgb(40, 40, 36))
        Entity(parent=self.raiz, model="cube", position=(0, 1.38, 0), scale=(0.37, 0.32, 0.23), color=chaleco)
        Entity(parent=self.raiz, model="cube", position=(-0.09, 1.34, 0.12), scale=(0.1, 0.1, 0.04), color=rgb(45, 50, 38))
        Entity(parent=self.raiz, model="cube", position=(0.09, 1.34, 0.12), scale=(0.1, 0.1, 0.04), color=rgb(45, 50, 38))
        Entity(parent=self.raiz, model="cube", position=(0, 1.54, 0), scale=(0.46, 0.09, 0.2), color=uniforme)

        # Cuello y cabeza
        Entity(parent=self.raiz, model="cube", position=(0, 1.62, 0), scale=(0.08, 0.1, 0.08), color=piel)
        cabeza = Entity(parent=self.raiz, position=(0, 1.75, 0))
        Entity(parent=cabeza, model="sphere", scale=(0.24, 0.27, 0.24), color=piel)
        Entity(parent=cabeza, model="sphere", position=(0, 0.03, -0.03), scale=(0.27, 0.27, 0.27), color=pelo)
        Entity(parent=cabeza, model="cube", position=(0, -0.14, -0.15), scale=(0.07, 0.34, 0.07), rotation=(20, 0, 0), color=pelo)
        Entity(parent=cabeza, model="sphere", position=(0.02, 0.13, 0.0), scale=(0.3, 0.1, 0.3), color=rgb(*BOINA))
        Entity(parent=cabeza, model="cube", position=(-0.055, 0.01, 0.115), scale=0.03, color=rgb(25, 20, 18))
        Entity(parent=cabeza, model="cube", position=(0.055, 0.01, 0.115), scale=0.03, color=rgb(25, 20, 18))
        Entity(parent=cabeza, model="cube", position=(0, -0.06, 0.118), scale=(0.05, 0.015, 0.01), color=rgb(170, 60, 70))

        # Brazos sosteniendo el arma
        self.brazo_d = miembro(self.raiz, (0.25, 1.5, 0), (0.09, 0.5, 0.09), uniforme, rot=(-62, 0, 0))
        self.brazo_i = miembro(self.raiz, (-0.25, 1.5, 0), (0.09, 0.5, 0.09), uniforme, rot=(-75, 0, 0))
        for b in (self.brazo_d, self.brazo_i):
            Entity(parent=b, model="cube", position=(0, -0.52, 0), scale=0.08, color=piel)

        # Ametralladora
        arma_a = Entity(parent=self.raiz, position=(0.05, 1.28, 0.42))
        Entity(parent=arma_a, model="cube", scale=(0.07, 0.12, 0.6), color=rgb(28, 30, 34))
        Entity(parent=arma_a, model="cube", position=(0, 0.02, 0.45), scale=(0.035, 0.035, 0.35), color=rgb(15, 15, 18))
        Entity(parent=arma_a, model="cube", position=(0, -0.13, 0.05), scale=(0.05, 0.2, 0.08), rotation=(10, 0, 0), color=rgb(40, 42, 46))
        Entity(parent=arma_a, model="cube", position=(0, -0.02, -0.4), scale=(0.06, 0.1, 0.25), color=rgb(35, 37, 40))
        self.destello = Entity(parent=arma_a, model="cube", position=(0, 0.02, 0.7), scale=(0.1, 0.1, 0.16), color=rgb(255, 220, 120), enabled=False)
        self.punta = Entity(parent=arma_a, position=(0, 0.02, 0.65))

    def actualizar(self, t):
        dt = time.dt
        tx = player.x + self.offset[0]
        tz = player.z + self.offset[1]
        dx = tx - self.raiz.x
        dz = tz - self.raiz.z
        dist = math.hypot(dx, dz)
        moviendo = dist > 1.5
        if moviendo:
            v = min(5.0, 1.5 + dist) * dt
            self.raiz.x += dx / dist * v
            self.raiz.z += dz / dist * v
            empujar_fuera(self.raiz)

        objetivo = None
        mejor = 35
        for zb in zombies:
            d = math.hypot(zb.raiz.x - self.raiz.x, zb.raiz.z - self.raiz.z)
            if d < mejor:
                mejor = d
                objetivo = zb

        if objetivo is not None:
            ax = objetivo.raiz.x - self.raiz.x
            az = objetivo.raiz.z - self.raiz.z
            self.raiz.rotation_y = math.degrees(math.atan2(ax, az))
        elif moviendo:
            self.raiz.rotation_y = math.degrees(math.atan2(dx, dz))

        if moviendo:
            ciclo = t * 8
            self.pierna_i.rotation_x = math.sin(ciclo) * 30
            self.pierna_d.rotation_x = -math.sin(ciclo) * 30
        else:
            self.pierna_i.rotation_x = 0
            self.pierna_d.rotation_x = 0

        self.cd -= dt
        if objetivo is not None and self.cd <= 0:
            self.cd = random.uniform(0.25, 0.4)
            self.disparar(objetivo)

    def disparar(self, objetivo):
        origen = self.punta.world_position
        destino = Vec3(objetivo.raiz.x, 1.1, objetivo.raiz.z)
        if random.random() < 0.7:
            objetivo.recibir_dano(9, destino)
        else:
            destino = destino + Vec3(random.uniform(-1, 1), random.uniform(-0.5, 0.5), random.uniform(-1, 1))
        traza(origen, destino)
        self.destello.enabled = True
        invoke(setattr, self.destello, "enabled", False, delay=0.05)


# ==========================================
# DISPARAR / RECARGAR
# ==========================================

def disparar():
    global municion
    municion -= 1

    arma.position = arma_base + Vec3(0, 0.01, -0.05)
    arma.animate_position(arma_base, duration=0.07)
    destello_arma.enabled = True
    invoke(setattr, destello_arma, "enabled", False, delay=0.04)
    if hasattr(player, "camera_pivot"):
        player.camera_pivot.rotation_x -= random.uniform(0.1, 0.3)

    resultado = raycast(camera.world_position, camera.forward, distance=90, ignore=[player])

    if resultado.hit:
        punto = resultado.world_point
        info = mapa_hit.get(resultado.entity)
        if info is not None:
            zombie, mult = info
            zombie.recibir_dano(26 * mult, punto)
        else:
            chispa(punto)


def recargar():
    global recargando
    if recargando or municion >= CARGADOR or reserva <= 0 or juego_terminado:
        return
    recargando = True
    recarga_texto.text = "RECARGANDO..."
    arma.animate_position(arma_base + Vec3(0, -0.25, 0), duration=0.25)
    invoke(terminar_recarga, delay=1.4)


def terminar_recarga():
    global municion, reserva, recargando
    cantidad = min(CARGADOR - municion, reserva)
    municion += cantidad
    reserva -= cantidad
    recargando = False
    recarga_texto.text = ""
    arma.animate_position(arma_base, duration=0.2)


# ==========================================
# OLEADAS
# ==========================================

def limpiar_mensaje():
    if not juego_terminado:
        mensaje.text = ""


def nueva_oleada():
    global oleada, reserva, esperando_oleada
    esperando_oleada = False
    if juego_terminado:
        return
    oleada += 1
    oleada_texto.text = f"OLEADA {oleada}"
    reserva += 30
    player.health = min(100, player.health + 20)
    for _ in range(4 + oleada * 2):
        crear_zombie()
    mensaje.text = f"OLEADA {oleada}"
    invoke(limpiar_mensaje, delay=2.5)


# ==========================================
# CONTROLES
# ==========================================

def input(key):
    if key == "r":
        recargar()
    if key == "escape":
        application.quit()


# ==========================================
# ACTUALIZACION
# ==========================================

def update():
    global t_juego, cooldown, juego_terminado, esperando_oleada

    t_juego += time.dt
    t = t_juego
    efectos(t)

    if juego_terminado:
        return

    # Disparo automatico mientras se mantiene el clic
    cooldown -= time.dt
    if held_keys["left mouse"] and cooldown <= 0 and not recargando:
        if municion > 0:
            disparar()
            cooldown = 0.09
        else:
            recargar()

    for zombie in zombies[:]:
        zombie.actualizar(t)

    for aliada in aliadas:
        aliada.actualizar(t)

    # Separacion entre zombies
    for i in range(len(zombies)):
        a = zombies[i]
        for j in range(i + 1, len(zombies)):
            b = zombies[j]
            dx = a.raiz.x - b.raiz.x
            dz = a.raiz.z - b.raiz.z
            d2 = dx * dx + dz * dz
            if 0 < d2 < 0.49:
                d = math.sqrt(d2)
                empuje = (0.7 - d) / 2
                a.raiz.x += dx / d * empuje
                a.raiz.z += dz / d * empuje
                b.raiz.x -= dx / d * empuje
                b.raiz.z -= dz / d * empuje

    # Siguiente oleada
    if not zombies and not esperando_oleada:
        esperando_oleada = True
        invoke(nueva_oleada, delay=4)

    # Interfaz
    vida = max(0, int(player.health))
    salud_texto.text = f"SALUD: {vida}"
    barra_vida.scale_x = 0.3 * vida / 100
    municion_texto.text = f"MUNICION: {municion} / {reserva}"
    bajas_texto.text = f"BAJAS: {bajas}"

    # Derrota
    if player.health <= 0:
        player.health = 0
        juego_terminado = True
        mensaje.text = f"HAS MUERTO\nOleada {oleada}  |  Bajas {bajas}\n(ESC para salir)"
        player.enabled = False
        mouse.locked = False


# ==========================================
# INICIO
# ==========================================

aliadas = [
    Aliada(-2.5, -3.0, rgb(92, 56, 36), (-2.5, -2.5)),
    Aliada(2.5, -3.5, rgb(215, 170, 90), (2.5, -3.0)),
]

nueva_oleada()

app.run()
