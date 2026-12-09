# La bandera · diagramas SVG exactos (se insertan en la página, con textos en el idioma que se construye)
# José M. Fernández, ABE/ASE Math Master Teacher, Harry S. Truman College — City Colleges of Chicago · CC BY-NC-SA 4.0
# Proporciones oficiales: Orden Ejecutiva 10834 (1959). Colores: Old Glory Red y Old Glory Blue.
import math, os
from base import T, esc

ROJO, AZUL, BLANCO, TINTA, GRIS = "#B22234", "#3C3B6E", "#FFFFFF", "#1d2b33", "#4a5563"
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def estrella(cx, cy, r, color=BLANCO):
    pts = []
    for k in range(10):
        ang = -math.pi / 2 + k * math.pi / 5
        rr = r if k % 2 == 0 else r * 0.382
        pts.append(f"{cx + rr * math.cos(ang):.2f},{cy + rr * math.sin(ang):.2f}")
    return f'<polygon points="{" ".join(pts)}" fill="{color}"/>'


def estrellas_50(w, h):
    """Posiciones de la OE 10834 dentro de la unión (w × h)."""
    out = []
    for r in range(9):
        cols = range(0, 11, 2) if r % 2 == 0 else range(1, 11, 2)
        for c in cols:
            out.append(((c + 1) / 12 * w, (r + 1) / 10 * h))
    return out


def estrellas_48(w, h):
    return [((c + 0.5) / 8 * w, (r + 0.5) / 6 * h) for r in range(6) for c in range(8)]


def estrellas_15(w, h):
    out = []
    for r in range(5):
        cols = (0, 2, 4) if r % 2 == 0 else (1, 3, 5)
        for c in cols:
            out.append(((c + 0.75) / 6.5 * w, (r + 0.5) / 5 * h))
    return out


def estrellas_13(w, h):
    cx, cy, R = w / 2, h / 2, min(w, h) * 0.36
    return [(cx + R * math.cos(-math.pi / 2 + k * 2 * math.pi / 13), cy + R * math.sin(-math.pi / 2 + k * 2 * math.pi / 13)) for k in range(13)]


def bandera(x, y, ancho, franjas=13, tipo=50, alto=None):
    """Dibuja una bandera con la esquina superior izquierda en (x, y). Proporción 1.9 : 1."""
    alto = alto or ancho / 1.9
    s = alto / franjas
    g = [f'<rect x="{x:.2f}" y="{y:.2f}" width="{ancho:.2f}" height="{alto:.2f}" fill="{BLANCO}"/>']
    for k in range(0, franjas, 2):
        g.append(f'<rect x="{x:.2f}" y="{y + k * s:.2f}" width="{ancho:.2f}" height="{s:.2f}" fill="{ROJO}"/>')
    uh = s * (7 if franjas == 13 else 8)
    uw = ancho * 0.76 / 1.9
    g.append(f'<rect x="{x:.2f}" y="{y:.2f}" width="{uw:.2f}" height="{uh:.2f}" fill="{AZUL}"/>')
    pos = {50: estrellas_50, 48: estrellas_48, 15: estrellas_15, 13: estrellas_13}[tipo](uw, uh)
    r = {50: uh * 0.0616 / 0.5385 / 2 * 1.05, 48: uh / 6 * 0.36, 15: uh / 5 * 0.36, 13: uh * 0.075}[tipo]
    g += [estrella(x + px, y + py, r) for px, py in pos]
    g.append(f'<rect x="{x:.2f}" y="{y:.2f}" width="{ancho:.2f}" height="{alto:.2f}" fill="none" stroke="#9aa3ad" stroke-width="0.8"/>')
    return "".join(g)


def texto(x, y, t, size=15, anchor="start", peso="400", color=TINTA):
    return f'<text x="{x}" y="{y}" font-size="{size}" text-anchor="{anchor}" font-weight="{peso}" fill="{color}">{t}</text>'


def svg_fig(ancho, alto, cuerpo, alt, pie, extra=""):
    """Figura con SVG en línea. alt describe la imagen para lectores de pantalla."""
    return (f'<figure class="diagrama{extra}"><svg viewBox="0 0 {ancho} {alto}" role="img" aria-label="{esc(alt)}" '
            f'font-family="Atkinson Hyperlegible, Arial, sans-serif" xmlns="http://www.w3.org/2000/svg">{cuerpo}</svg>'
            f'<figcaption>{pie}</figcaption></figure>')


def foto(img, alt, pie):
    """Escena generada por el autor. Solo se inserta si el archivo ya está en comun/img."""
    if not os.path.exists(os.path.join(RAIZ, "comun", "img", img)):
        return ""
    return (f'<figure><img src="../../comun/img/{img}" alt="{esc(alt)}" loading="lazy" decoding="async">'
            f'<figcaption>{pie}</figcaption></figure>')


# ---------------------------------------------------------------- Diagramas
def partes():
    W, H = 760, 400
    x, y, a = 170, 70, 420
    h = a / 1.9
    s = h / 13
    uw, uh = a * 0.76 / 1.9, s * 7
    c = [bandera(x, y, a)]
    # asta
    c.append(f'<rect x="{x - 12}" y="{y - 30}" width="8" height="{h + 80}" rx="3" fill="#8a6d3b"/>')
    c.append(f'<circle cx="{x - 8}" cy="{y - 34}" r="8" fill="#c9a227"/>')
    L = 'stroke="#1d2b33" stroke-width="1.5" fill="none"'
    # unión
    c.append(f'<path d="M{x + uw * 0.75} {y} L{x + uw * 0.75} {y - 14}" {L}/>')
    c.append(texto(x + 50, y - 38, T("Union or canton: 50 white stars on blue", "Unión o cantón: 50 estrellas blancas sobre azul"), 15, peso="700"))
    c.append(texto(x + 50, y - 20, T("One star for each state", "Una estrella por cada estado"), 14, color=GRIS))
    # franjas
    c.append(f'<path d="M{x + a - 30} {y + s * 9.5} L{x + a + 30} {y + s * 9.5}" {L}/>')
    c.append(texto(x + a + 36, y + s * 9.5 - 6, T("13 stripes:", "13 franjas:"), 15, peso="700"))
    c.append(texto(x + a + 36, y + s * 9.5 + 12, T("7 red and 6 white", "7 rojas y 6 blancas"), 14))
    c.append(texto(x + a + 36, y + s * 9.5 + 30, T("= the 13 colonies", "= las 13 colonias"), 14, color=GRIS))
    # lados
    c.append(f'<path d="M{x - 16} {y + h / 2} L{x - 40} {y + h / 2}" {L}/>')
    c.append(texto(x - 46, y + h / 2 - 4, T("Hoist", "Lado"), 15, "end", "700"))
    c.append(texto(x - 46, y + h / 2 + 14, T("(by the staff)", "del asta"), 15, "end", "700"))
    c.append(f'<path d="M{x + a} {y + h + 6} L{x + a} {y + h + 46}" {L}/>')
    c.append(texto(x + a, y + h + 64, T("Fly (the free end)", "Batiente (el extremo libre)"), 15, "middle", "700"))
    c.append(f'<path d="M{x} {y + h + 14} L{x + a} {y + h + 14}" stroke="{GRIS}" stroke-width="1" stroke-dasharray="4 4"/>')
    c.append(texto(x + a / 2, y + h + 30, T("Length = 1.9 × width", "Largo = 1.9 × ancho"), 14, "middle", color=GRIS))
    return svg_fig(W, H, "".join(c),
                   T("Diagram of the flag: the blue union with 50 stars in the upper corner by the staff, 13 red and white stripes, the hoist side by the staff and the free end, the fly. The flag is 1.9 times longer than it is wide.",
                     "Diagrama de la bandera: la unión azul con 50 estrellas en la esquina de arriba junto al asta, 13 franjas rojas y blancas, el lado del asta y el extremo libre, llamado batiente. La bandera es 1.9 veces más larga que ancha."),
                   T("The parts of the flag. Proportions from Executive Order 10834 (1959).", "Las partes de la bandera. Proporciones de la Orden Ejecutiva 10834 (1959)."))


def evolucion():
    W, H = 780, 250
    datos = [(1777, 13, 13, T("13 stars · 13 stripes<br>(one of several designs)", "13 estrellas · 13 franjas<br>(uno de varios diseños)")),
             (1795, 15, 15, T("15 stars · 15 stripes", "15 estrellas · 15 franjas")),
             (1912, 13, 48, T("48 stars · 13 stripes", "48 estrellas · 13 franjas")),
             (1960, 13, 50, T("50 stars · 13 stripes", "50 estrellas · 13 franjas"))]
    c = []
    for i, (anio, fr, est, lab) in enumerate(datos):
        x = 20 + i * 190
        c.append(texto(x + 80, 30, str(anio), 22, "middle", "700"))
        c.append(bandera(x, 46, 160, fr, est))
        for j, linea in enumerate(lab.split("<br>")):
            c.append(texto(x + 80, 160 + j * 18, linea, 14, "middle", color=TINTA if j == 0 else GRIS))
        if i < 3:
            c.append(f'<path d="M{x + 166} 88 L{x + 184} 88" stroke="{GRIS}" stroke-width="2"/><polygon points="{x + 184},83 {x + 190},88 {x + 184},93" fill="{GRIS}"/>')
    c.append(texto(W / 2, 230, T("In all, the flag has had 27 official versions.", "En total, la bandera ha tenido 27 versiones oficiales."), 15, "middle", "700"))
    return svg_fig(W, H, "".join(c),
                   T("Four flags in a row: 1777 with 13 stars in a circle and 13 stripes; 1795 with 15 stars and 15 stripes; 1912 with 48 stars in six rows of eight; 1960 with 50 stars. In all, 27 official versions.",
                     "Cuatro banderas en fila: 1777 con 13 estrellas en círculo y 13 franjas; 1795 con 15 estrellas y 15 franjas; 1912 con 48 estrellas en seis filas de ocho; 1960 con 50 estrellas. En total, 27 versiones oficiales."),
                   T("Four moments in the history of the flag. The 1777 resolution did not say how to arrange the stars; the circle is one of the designs of the time.", "Cuatro momentos de la historia de la bandera. La resolución de 1777 no decía cómo colocar las estrellas; el círculo es uno de los diseños de la época."))


def mastil(x, alto_flag_y, etiqueta, sub=None, flecha=None):
    c = [f'<rect x="{x}" y="40" width="7" height="250" rx="3" fill="#8a6d3b"/>', f'<circle cx="{x + 3.5}" cy="36" r="7" fill="#c9a227"/>',
         f'<rect x="{x - 30}" y="288" width="67" height="10" rx="3" fill="#9aa3ad"/>',
         bandera(x + 7, alto_flag_y, 130)]
    c.append(texto(x + 60, 322, etiqueta, 16, "middle", "700"))
    if sub:
        c.append(texto(x + 60, 342, sub, 14, "middle", color=GRIS))
    return "".join(c)


def media_asta():
    W, H = 760, 360
    c = [mastil(70, 44, T("Full staff", "A tope"), T("At the top of the staff", "En lo más alto del asta")),
         mastil(320, 44, T("Step 1", "Paso 1"), T("Hoist it to the peak for an instant", "Se iza hasta arriba un instante")),
         mastil(570, 133, T("Step 2", "Paso 2"), T("Lower it to the middle of the staff", "Se baja hasta la mitad del asta"))]
    c.append(f'<path d="M530 60 L530 130" stroke="{ROJO}" stroke-width="3"/><polygon points="524,130 530,142 536,130" fill="{ROJO}"/>')
    c.append(f'<path d="M556 165 L568 165" stroke="{TINTA}" stroke-width="2"/>')
    c.append(texto(552, 170, "½", 16, "end", "700", TINTA))
    return svg_fig(W, H, "".join(c),
                   T("Three flagpoles. In the first, the flag is at the top: full staff. In the second, step 1, it is hoisted to the peak for an instant. In the third, step 2, it is lowered to the middle of the staff: half-staff.",
                     "Tres mástiles. En el primero, la bandera está arriba: a tope. En el segundo, paso 1, se iza hasta arriba un instante. En el tercero, paso 2, se baja hasta la mitad del asta: a media asta."),
                   T("How to fly the flag at half-staff. At the end of the day, it is raised to the peak again before it is lowered (Flag Code, 4 U.S.C. § 7(m)).", "Cómo poner la bandera a media asta. Al final del día, se sube otra vez hasta arriba antes de arriarla (Código de la Bandera, 4 U.S.C. § 7(m))."))


def pared():
    W, H = 760, 330
    c = [f'<rect x="10" y="20" width="740" height="260" rx="10" fill="#f3efe6"/>',
         bandera(60, 70, 300)]
    # vertical: la unión arriba y a la izquierda del observador
    vx, vy, va = 520, 45, 195  # alto de la bandera vertical = va (largo), ancho = va/1.9
    vw = va / 1.9
    s = vw / 13
    g = [f'<rect x="{vx}" y="{vy}" width="{vw:.2f}" height="{va}" fill="{BLANCO}"/>']
    for k in range(0, 13, 2):
        g.append(f'<rect x="{vx + vw - (k + 1) * s:.2f}" y="{vy}" width="{s:.2f}" height="{va}" fill="{ROJO}"/>')
    uw, uh = s * 7, va * 0.76 / 1.9
    g.append(f'<rect x="{vx}" y="{vy}" width="{uw:.2f}" height="{uh:.2f}" fill="{AZUL}"/>')
    for px, py in estrellas_50(uh, uw):
        g.append(estrella(vx + py, vy + px, uw * 0.04))
    g.append(f'<rect x="{vx}" y="{vy}" width="{vw:.2f}" height="{va}" fill="none" stroke="#9aa3ad" stroke-width="0.8"/>')
    c = c + g
    c.append(texto(210, 255, T("Horizontal", "Horizontal"), 16, "middle", "700"))
    c.append(texto(vx + vw / 2, 264, T("Vertical", "Vertical"), 16, "middle", "700"))
    c.append(f'<path d="M{60 + 30} 68 L{60 + 30} 50" stroke="{ROJO}" stroke-width="2"/>')
    c.append(texto(60, 44, T("Union: top left", "Unión: arriba a la izquierda"), 14, peso="700", color=ROJO))
    c.append(f'<path d="M{vx} {vy + 4} L{vx - 40} {vy + 4}" stroke="{ROJO}" stroke-width="2"/>')
    c.append(texto(vx - 46, vy + 9, T("Union: top left", "Unión: arriba a la izquierda"), 14, "end", "700", ROJO))
    c.append(texto(380, 312, T("“Left” means the left of the person looking at the flag.", "«Izquierda» es la izquierda de quien mira la bandera."), 15, "middle", color=GRIS))
    return svg_fig(W, H, "".join(c),
                   T("A flag hung horizontally and another hung vertically on a wall. In both, the blue union is at the top and on the left of the person looking at it.",
                     "Una bandera colgada en horizontal y otra en vertical sobre una pared. En las dos, la unión azul queda arriba y a la izquierda de quien la mira."),
                   T("On a wall or in a window, the union always goes at the top and to the observer’s left (4 U.S.C. § 7(i)).", "En una pared o en una ventana, la unión va siempre arriba y a la izquierda del observador (4 U.S.C. § 7(i))."))


def tribuna():
    W, H = 760, 330
    c = [f'<rect x="60" y="210" width="640" height="26" rx="4" fill="#c9b48a"/>',
         f'<rect x="330" y="140" width="100" height="72" rx="6" fill="#7a5a32"/>',
         f'<circle cx="380" cy="108" r="22" fill="#d9b38c"/><rect x="356" y="128" width="48" height="16" rx="8" fill="#2f4858"/>']
    # bandera de EE. UU.: a la derecha del orador = izquierda del público
    c.append(f'<rect x="150" y="40" width="5" height="172" fill="#8a6d3b"/>')
    c.append(bandera(155, 46, 120))
    c.append(f'<rect x="600" y="40" width="5" height="172" fill="#8a6d3b"/>')
    c.append(f'<rect x="605" y="46" width="120" height="{120 / 1.9:.1f}" fill="#2e7d5b"/>')
    c.append(texto(665, 85, T("Other flag", "Otra bandera"), 13, "middle", "700", BLANCO))
    c.append(texto(215, 262, T("U.S. flag:", "Bandera de EE. UU.:"), 15, "middle", "700"))
    c.append(texto(215, 280, T("on the speaker’s right", "a la derecha del orador"), 15, "middle", "700"))
    c.append(texto(215, 298, T("(the audience sees it on its left)", "(el público la ve a su izquierda)"), 14, "middle", color=GRIS))
    c.append(texto(640, 262, T("Other flags:", "Otras banderas:"), 15, "middle", "700"))
    c.append(texto(640, 280, T("on the speaker’s left", "a la izquierda del orador"), 15, "middle", "700"))
    c.append(texto(420, 318, T("Seen from the audience", "Visto desde el público"), 14, "middle", color=GRIS))
    return svg_fig(W, H, "".join(c),
                   T("A speaker at a lectern seen from the audience. The U.S. flag is on the speaker’s right, which the audience sees on its left. Another flag is on the other side.",
                     "Un orador en un atril visto desde el público. La bandera de EE. UU. está a la derecha del orador, que el público ve a su izquierda. Otra bandera está al otro lado."),
                   T("On a stage, the place of honor is the speaker’s right (4 U.S.C. § 7(k)).", "En un escenario, el lugar de honor es la derecha del orador (4 U.S.C. § 7(k))."))


def doblado():
    W, H = 780, 270
    c = []
    # 1: bandera completa
    c.append(bandera(10, 50, 150))
    c.append(texto(85, 160, T("1. Two people hold", "1. Dos personas la"), 14, "middle", "700"))
    c.append(texto(85, 178, T("it flat, at waist height", "sostienen plana"), 14, "middle"))
    # 2: doblada a lo largo dos veces
    c.append(f'<rect x="200" y="75" width="150" height="20" fill="{ROJO}"/><rect x="200" y="80" width="150" height="5" fill="{BLANCO}"/>'
             f'<rect x="200" y="75" width="60" height="20" fill="{AZUL}"/>' + estrella(215, 85, 5) + estrella(235, 85, 5))
    c.append(texto(275, 160, T("2. Folded in half,", "2. Se dobla a lo largo"), 14, "middle", "700"))
    c.append(texto(275, 178, T("then in half again", "dos veces"), 14, "middle"))
    # 3: tira con la unión a la izquierda y el primer triángulo en el extremo de las franjas
    c.append(f'<rect x="395" y="75" width="40" height="20" fill="{AZUL}"/>' + estrella(405, 85, 5) + estrella(422, 85, 5))
    c.append(f'<rect x="435" y="75" width="70" height="20" fill="{ROJO}"/><rect x="435" y="80" width="70" height="5" fill="{BLANCO}"/>')
    c.append(f'<polygon points="505,75 525,95 505,95" fill="{ROJO}" stroke="{BLANCO}" stroke-width="1.5"/>')
    c.append(f'<path d="M530 70 C545 70 545 100 527 100" stroke="{GRIS}" stroke-width="1.5" fill="none"/><polygon points="527,96 520,100 527,104" fill="{GRIS}"/>')
    c.append(texto(465, 160, T("3. Triangular folds,", "3. Dobleces en triángulo"), 14, "middle", "700"))
    c.append(texto(465, 178, T("starting at the stripes", "desde las franjas"), 14, "middle"))
    # 4: triángulo final con estrellas
    c.append(f'<polygon points="600,110 720,110 660,50" fill="{AZUL}"/>' + estrella(640, 95, 6) + estrella(660, 78, 6) + estrella(680, 95, 6) + estrella(660, 100, 6))
    c.append(texto(660, 160, T("4. Only the blue", "4. Solo queda a la vista"), 14, "middle", "700"))
    c.append(texto(660, 178, T("with stars shows", "el azul con estrellas"), 14, "middle"))
    for xa in (168, 360, 560):
        c.append(f'<path d="M{xa} 85 L{xa + 22} 85" stroke="{GRIS}" stroke-width="2"/><polygon points="{xa + 22},80 {xa + 28},85 {xa + 22},90" fill="{GRIS}"/>')
    c.append(texto(W / 2, 230, T("In all, 13 folds. It is a tradition, not a rule of the Flag Code.", "En total, 13 dobleces. Es una tradición, no una regla del Código de la Bandera."), 15, "middle", "700"))
    return svg_fig(W, H, "".join(c),
                   T("Four steps to fold the flag: hold it flat; fold it lengthwise twice; make triangular folds starting at the stripes; at the end only the blue triangle with stars shows. 13 folds in all.",
                     "Cuatro pasos para doblar la bandera: sostenerla plana; doblarla a lo largo dos veces; hacer dobleces en triángulo desde las franjas; al final solo se ve el triángulo azul con estrellas. En total, 13 dobleces."),
                   T("The triangular fold, used in military and civil ceremonies.", "El doblado en triángulo, que se usa en ceremonias militares y civiles."))
