"""Genera le figure SVG degli appunti (ridisegno pulito dei disegni a mano).

Uso:  python3 strumenti/figure.py
Scrive i file .svg nelle cartelle "allegati" accanto alle note in
sito/content. I colori sono scelti per leggersi bene sia sul tema chiaro
sia su quello scuro del sito (le figure sono immagini, quindi non
seguono le variabili CSS del tema).
"""

import math
import os

RADICE = os.path.join(os.path.dirname(__file__), "..", "sito", "content")
DIR_MATE = os.path.join(RADICE, "Appunti", "Matematica", "allegati")
DIR_FIS = os.path.join(RADICE, "Appunti", "Fisica", "allegati")

GRIGIO = "#8b93a1"
BLU = "#3b82f6"
ROSSO = "#ef4444"
VERDE = "#22c55e"
ARANCIO = "#f59e0b"
VIOLA = "#a855f7"
ROSA = "#ec4899"
TEAL = "#14b8a6"

FONT = "ui-sans-serif, system-ui, -apple-system, 'Segoe UI', sans-serif"
FONT_MATH = "'Times New Roman', 'STIX Two Math', Georgia, serif"

PI = math.pi


# ---------------------------------------------------------------- base svg

def svg(larghezza, altezza, corpo):
    colori = [GRIGIO, BLU, ROSSO, VERDE, ARANCIO, VIOLA, ROSA, TEAL, "#c4c9d4"]
    marker = "".join(
        f'<marker id="f{c[1:]}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" '
        f'markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="{c}"/></marker>'
        for c in colori
    )
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {larghezza} {altezza}" '
        f'width="{larghezza}" height="{altezza}" font-family="{FONT}">'
        f"<defs>{marker}</defs>{corpo}</svg>\n"
    )


def linea(x1, y1, x2, y2, colore=GRIGIO, spessore=2, tratteggio=None, freccia=False):
    extra = f' stroke-dasharray="{tratteggio}"' if tratteggio else ""
    if freccia:
        extra += f' marker-end="url(#f{colore[1:]})"'
    return (f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{colore}" '
            f'stroke-width="{spessore}" stroke-linecap="round"{extra}/>')


def testo(x, y, t, colore=GRIGIO, dim=16, ancora="middle", math_=False, grassetto=False):
    font = f' font-family="{FONT_MATH}" font-style="italic"' if math_ else ""
    peso = ' font-weight="600"' if grassetto else ""
    return (f'<text x="{x:.1f}" y="{y:.1f}" fill="{colore}" font-size="{dim}" '
            f'text-anchor="{ancora}" dominant-baseline="middle"{font}{peso}>{t}</text>')


def pedice(base, ped):
    """Testo con pedice, da usare dentro testo(...)."""
    return f'{base}<tspan baseline-shift="sub" font-size="70%">{ped}</tspan>'


def punto(x, y, colore=GRIGIO, r=4):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{colore}"/>'


def arco_angolo(cx, cy, raggio, da, a, colore=ARANCIO, spessore=2):
    """Arco di angolo (in radianti, verso antiorario matematico)."""
    x1, y1 = cx + raggio * math.cos(da), cy - raggio * math.sin(da)
    x2, y2 = cx + raggio * math.cos(a), cy - raggio * math.sin(a)
    grande = 1 if (a - da) % (2 * PI) > PI else 0
    return (f'<path d="M{x1:.1f},{y1:.1f} A{raggio},{raggio} 0 {grande} 0 {x2:.1f},{y2:.1f}" '
            f'fill="none" stroke="{colore}" stroke-width="{spessore}"/>')


def angolo_retto(x, y, dx, dy, lato=10, colore=GRIGIO):
    """Quadratino d'angolo retto nel vertice (x,y); dx, dy = versi dei cateti."""
    return (f'<path d="M{x + dx * lato:.1f},{y:.1f} L{x + dx * lato:.1f},{y + dy * lato:.1f} '
            f'L{x:.1f},{y + dy * lato:.1f}" fill="none" stroke="{colore}" stroke-width="1.5"/>')


# ------------------------------------------------------- piano e cerchio

class Piano:
    """Cerchio goniometrico: coordinate matematiche -> pixel."""

    def __init__(self, cx, cy, r):
        self.cx, self.cy, self.r = cx, cy, r

    def p(self, x, y):
        return self.cx + x * self.r, self.cy - y * self.r

    def assi(self, margine=0.35, etichette=True):
        cx, cy, r = self.cx, self.cy, self.r
        s = linea(cx - r * (1 + margine), cy, cx + r * (1 + margine), cy, freccia=True)
        s += linea(cx, cy + r * (1 + margine), cx, cy - r * (1 + margine), freccia=True)
        if etichette:
            s += testo(cx + r * (1 + margine) + 4, cy + 14, "x", math_=True, dim=18)
            s += testo(cx + 14, cy - r * (1 + margine) - 2, "y", math_=True, dim=18)
        return s

    def cerchio(self, colore=GRIGIO):
        return (f'<circle cx="{self.cx}" cy="{self.cy}" r="{self.r}" fill="none" '
                f'stroke="{colore}" stroke-width="2"/>')


# ------------------------------------------------------------ grafici

ETICHETTE_PI = {
    -1: "−π/6", 1: "π/6",  # usate solo nell'esempio, in sesti
}


def etichetta_multiplo_pi_mezzi(k):
    return {1: "π/2", 2: "π", 3: "3π/2", 4: "2π", 5: "5π/2", 6: "3π", 7: "7π/2", 8: "4π"}[k]


def grafico(f, xmin, xmax, ymin, ymax, larghezza=640, altezza=260, solido=(0, 2 * PI),
            colore=ROSSO, tick_x=None, tick_y=None, nome=None, nome_pos=None,
            asintoti=(), linee_y=(), etichetta_x="x", etichetta_y="y", altre=(),
            evidenzia=(), verticali=(), etichette=()):
    """Grafico di f: tratto pieno nell'intervallo `solido`, tratteggiato fuori.
    `altre`: altre curve (funzione, colore) da disegnare sugli stessi assi.
    `evidenzia`: intervalli (a, b) in cui ripassare f con un tratto largo
    (le soluzioni di una disequazione); `verticali`: (x, colore) linee
    tratteggiate da f(x) all'asse x; `etichette`: (x, y, testo, colore)
    in coordinate del grafico."""
    mx, my = 40, 24
    sx = (larghezza - 2 * mx) / (xmax - xmin)
    sy = (altezza - 2 * my) / (ymax - ymin)

    def P(x, y):
        return mx + (x - xmin) * sx, altezza - my - (y - ymin) * sy

    x0, y0 = P(0, 0)
    corpo = ""
    for yy, col in linee_y:
        a, b = P(xmin, yy), P(xmax, yy)
        corpo += linea(a[0], a[1], b[0], b[1], colore=col, spessore=1.2, tratteggio="5 4")
    corpo += linea(mx - 10, y0, larghezza - mx + 18, y0, freccia=True)
    corpo += linea(x0, altezza - 4, x0, 6, freccia=True)
    corpo += testo(larghezza - mx + 26, y0 + 14, etichetta_x, math_=True, dim=18)
    corpo += testo(x0 + 14, 12, etichetta_y, math_=True, dim=18)
    for valore, etichetta, col in (tick_x or []):
        px, py = P(valore, 0)
        corpo += linea(px, y0 - 5, px, y0 + 5)
        corpo += testo(px, y0 + 20, etichetta, colore=col or GRIGIO, dim=15)
    for valore, etichetta in (tick_y or []):
        px, py = P(0, valore)
        corpo += linea(x0 - 5, py, x0 + 5, py)
        corpo += testo(x0 - 12, py, etichetta, dim=15, ancora="end")

    clip = f'<clipPath id="area"><rect x="0" y="{my - 14}" width="{larghezza}" height="{altezza - 2 * my + 28}"/></clipPath>'
    curve = ""
    for fun, col in [(f, colore)] + list(altre):
        # campionamento della curva, spezzata vicino agli asintoti
        n = 900
        tratti = []
        corrente = []
        stato = None
        for i in range(n + 1):
            x = xmin + (xmax - xmin) * i / n
            vicino_asintoto = any(abs(x - a) < 0.03 for a in asintoti)
            y = None if vicino_asintoto else fun(x)
            if y is None or y < ymin - 0.5 or y > ymax + 0.5:
                if corrente:
                    tratti.append((stato, corrente))
                corrente, stato = [], None
                continue
            y = max(ymin - 0.4, min(ymax + 0.4, y))
            dentro = solido[0] - 1e-9 <= x <= solido[1] + 1e-9
            if stato is not None and dentro != stato:
                corrente.append(P(x, y))
                tratti.append((stato, corrente))
                corrente = []
            stato = dentro
            corrente.append(P(x, y))
        if corrente:
            tratti.append((stato, corrente))
        for pieno, punti in tratti:
            if len(punti) < 2:
                continue
            d = "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in punti)
            tr = "" if pieno else ' stroke-dasharray="5 5"'
            curve += (f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{2.6 if pieno else 1.6}"'
                      f'{tr} stroke-linejoin="round"/>')
    for a, b in evidenzia:
        punti = [P(a + (b - a) * i / 200, f(a + (b - a) * i / 200)) for i in range(201)]
        d = "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in punti)
        curve = (f'<path d="{d}" fill="none" stroke="{ARANCIO}" stroke-width="13" stroke-opacity="0.35" '
                 f'stroke-linecap="round" stroke-linejoin="round"/>') + curve
    for xv, col in verticali:
        a, b = P(xv, f(xv)), P(xv, 0)
        corpo += linea(a[0], a[1], b[0], b[1], colore=col, spessore=1.8, tratteggio="5 4")
    corpo += f'<defs>{clip}</defs><g clip-path="url(#area)">{curve}</g>'
    for ex, ey, t, col in etichette:
        px, py = P(ex, ey)
        corpo += testo(px, py, t, colore=col, dim=15)
    if nome:
        nx, ny = nome_pos or (larghezza - 150, 30)
        corpo += testo(nx, ny, nome, colore=colore, dim=18, math_=True)
    return svg(larghezza, altezza, corpo)


def tick_pi_mezzi(fino_a, colore=None):
    return [(k * PI / 2, etichetta_multiplo_pi_mezzi(k), colore) for k in range(1, fino_a + 1)]


# ======================================================== GONIOMETRIA

def gonio_circonferenza():
    pl = Piano(250, 210, 150)
    a = math.atan2(0.6, 0.8)
    px, py = pl.p(0.8, 0.6)
    s = pl.assi() + pl.cerchio()
    s += linea(pl.cx, py, px, py, BLU, 3)
    s += linea(px, py, px, pl.cy, ROSSO, 3)
    s += linea(pl.cx, pl.cy, px, py, GRIGIO, 2.5)
    s += arco_angolo(pl.cx, pl.cy, 36, 0, a)
    s += testo(pl.cx + 50, pl.cy - 13, "α", ARANCIO, 18, math_=True)
    s += testo((pl.cx + px) / 2, py - 14, pedice("x", "P"), BLU, 18, math_=True)
    s += testo(px + 20, (py + pl.cy) / 2, pedice("y", "P"), ROSSO, 18, math_=True)
    s += punto(px, py)
    s += testo(px + 12, py - 16, "P (0,8 ; 0,6)", dim=16, ancora="start")
    s += punto(*pl.p(0, 1)) + testo(pl.cx + 12, pl.cy - pl.r - 14, "(0, 1)", dim=15, ancora="start")
    s += punto(*pl.p(1, 0)) + testo(pl.cx + pl.r + 8, pl.cy + 18, "(1, 0)", dim=15, ancora="start")
    return svg(520, 420, s)


def gonio_triangolo():
    x0, y0, x1, y1 = 40, 180, 300, 40
    s = linea(x0, y0, x1, y0, BLU, 3) + linea(x1, y0, x1, y1, ROSSO, 3) + linea(x0, y0, x1, y1, GRIGIO, 2.5)
    s += angolo_retto(x1, y0, -1, -1)
    s += arco_angolo(x0, y0, 38, 0, math.atan2(y0 - y1, x1 - x0))
    s += testo(x0 + 52, y0 - 12, "α", ARANCIO, 18, math_=True)
    s += testo((x0 + x1) / 2, y0 + 22, pedice("x", "P"), BLU, 18, math_=True)
    s += testo(x1 + 24, (y0 + y1) / 2, pedice("y", "P"), ROSSO, 18, math_=True)
    s += testo((x0 + x1) / 2 - 16, (y0 + y1) / 2 - 16, "1", dim=18, math_=True)
    s += punto(x1, y1) + testo(x1 + 4, y1 - 14, "P", dim=16)
    return svg(360, 220, s)


def gonio_tangente():
    pl = Piano(200, 200, 130)
    a = math.radians(32)
    px, py = pl.p(math.cos(a), math.sin(a))
    tx, ty = pl.p(1, math.tan(a))
    s = pl.assi() + pl.cerchio()
    s += linea(pl.cx + pl.r, pl.cy + pl.r * 0.9, pl.cx + pl.r, pl.cy - pl.r * 1.05, GRIGIO, 1.5)
    s += linea(pl.cx, pl.cy, *pl.p(1.45 * math.cos(a), 1.45 * math.sin(a)), GRIGIO, 1.5)
    s += linea(pl.cx, pl.cy, px, py, GRIGIO, 2.5)
    s += linea(pl.cx, pl.cy, px, pl.cy, BLU, 3)
    s += linea(px, py, px, pl.cy, ROSSO, 3)
    s += linea(tx, pl.cy, tx, ty, VERDE, 3.5)
    s += arco_angolo(pl.cx, pl.cy, 30, 0, a)
    s += testo(pl.cx + 42, pl.cy - 10, "α", ARANCIO, 17, math_=True)
    s += testo((pl.cx + px) / 2, pl.cy + 18, "cos(α)", BLU, 15)
    s += testo(px - 30, py + 4, "sin α", ROSSO, 15)
    s += testo(tx + 40, (pl.cy + ty) / 2, "tan(α)", VERDE, 15)
    s += punto(px, py) + testo(px - 8, py - 14, "P", dim=15)
    s += testo(pl.cx + 12, pl.cy - pl.r - 14, "(0, 1)", dim=14, ancora="start")
    s += testo(pl.cx + pl.r + 8, pl.cy + 18, "(1, 0)", dim=14, ancora="start")
    return svg(420, 400, s)


def gonio_limiti():
    pl = Piano(210, 200, 130)
    s = pl.assi() + pl.cerchio()
    s += linea(*pl.p(0, -1), *pl.p(0, 1), ARANCIO, 3.5)
    s += linea(*pl.p(-1, 0), *pl.p(1, 0), VERDE, 3.5)
    for (x, y), col, t, dx, dy in [((0, 1), BLU, "(0, 1)", 34, -14), ((0, -1), ROSSO, "(0, −1)", 36, 16),
                                   ((1, 0), VERDE, "(1, 0)", 34, -14), ((-1, 0), VIOLA, "(−1, 0)", -36, -14)]:
        X, Y = pl.p(x, y)
        s += punto(X, Y, col, 5) + testo(X + dx, Y + dy, t, col, 15)
    return svg(420, 400, s)


def gonio_angolo_valore(gradi):
    pl = Piano(140, 130, 90)
    s = pl.assi(0.3) + pl.cerchio()
    if gradi == 0:
        s += linea(pl.cx, pl.cy, pl.cx + pl.r, pl.cy, BLU, 3.5)
        s += testo(pl.cx + pl.r / 2, pl.cy + 16, "1", BLU, 16)
        s += testo(pl.cx - 14, pl.cy - 16, "0", ROSSO, 16)
        s += testo(pl.cx + pl.r + 16, pl.cy - 16, "0", VERDE, 16)
    else:
        a = math.radians(gradi)
        px, py = pl.p(math.cos(a), math.sin(a))
        tx, ty = pl.p(1, math.tan(a))
        s += linea(pl.cx, pl.cy, tx, ty, ARANCIO, 2.5)
        s += linea(pl.cx, pl.cy, px, pl.cy, BLU, 3.5)
        s += linea(px, py, px, pl.cy, ROSSO, 3.5)
        s += linea(tx, pl.cy, tx, ty, VERDE, 3.5)
        s += arco_angolo(pl.cx, pl.cy, 26, 0, a)
        s += testo(pl.cx + 38, pl.cy - 9, f"{gradi}°", ARANCIO, 13)
        s += testo((pl.cx + px) / 2, pl.cy + 18, "√3/2", BLU, 15)
        s += testo(px + 14, pl.cy - 12, "1/2", ROSSO, 14, ancora="start")
        s += testo(tx + 8, ty - 8, "√3/3", VERDE, 15, ancora="start")
    return svg(300, 260, s)


def gonio_archi_associati():
    pl = Piano(230, 210, 150)
    a = math.radians(30)
    s = pl.assi() + pl.cerchio()
    raggi = [(a, ARANCIO, None, "α"), (PI - a, VERDE, "6 5", "π − α"),
             (PI + a, BLU, "6 5", "π + α"), (2 * PI - a, ROSSO, "6 5", "2π − α")]
    for ang, col, tr, etichetta in raggi:
        s += linea(pl.cx, pl.cy, *pl.p(1.0 * math.cos(ang), 1.0 * math.sin(ang)), col, 2.5, tr)
        lx, ly = pl.p(1.22 * math.cos(ang), 1.22 * math.sin(ang))
        s += testo(lx, ly, etichetta, col, 17, math_=True)
    # piccoli archi che mostrano l'angolo α rispetto all'asse x
    s += arco_angolo(pl.cx, pl.cy, 40, 0, a, ARANCIO)
    s += arco_angolo(pl.cx, pl.cy, 40, PI - a, PI, VERDE)
    s += arco_angolo(pl.cx, pl.cy, 40, PI, PI + a, BLU)
    s += arco_angolo(pl.cx, pl.cy, 40, 2 * PI - a, 2 * PI, ROSSO)
    return svg(470, 420, s)


def gonio_supplementari():
    pl = Piano(230, 190, 150)
    a = math.radians(32)
    px, py = pl.p(math.cos(a), math.sin(a))
    qx, qy = pl.p(-math.cos(a), math.sin(a))
    s = pl.assi() + pl.cerchio()
    s += linea(pl.cx, pl.cy, px, py, ARANCIO, 2.5)
    s += linea(pl.cx, pl.cy, qx, qy, VERDE, 2.5, "6 5")
    s += linea(px, py, px, pl.cy, ROSSO, 3) + linea(qx, qy, qx, pl.cy, ROSSO, 3)
    s += linea(pl.cx, pl.cy, px, pl.cy, BLU, 3) + linea(pl.cx, pl.cy, qx, pl.cy, BLU, 3)
    s += arco_angolo(pl.cx, pl.cy, 34, 0, a)
    s += arco_angolo(pl.cx, pl.cy, 34, PI - a, PI, VERDE)
    s += arco_angolo(pl.cx, pl.cy, 22, 0, PI - a, GRIGIO, 1.5)
    s += testo(pl.cx + 46, pl.cy - 10, "α", ARANCIO, 17, math_=True)
    s += testo(pl.cx - 46, pl.cy - 10, "α", VERDE, 17, math_=True)
    s += testo(pl.cx - 6, pl.cy - 48, "π − α", GRIGIO, 15, math_=True)
    s += testo(px + 34, (py + pl.cy) / 2, "sin α", ROSSO, 15)
    s += testo(qx - 34, (qy + pl.cy) / 2, "sin α", ROSSO, 15)
    s += testo((pl.cx + px) / 2, pl.cy + 18, "cos α", BLU, 15)
    s += testo((pl.cx + qx) / 2, pl.cy + 18, "−cos α", BLU, 15)
    return svg(470, 390, s)


def gonio_angolo_giro():
    pl = Piano(210, 190, 140)
    a = math.radians(30)
    px, py = pl.p(math.cos(a), math.sin(a))
    s = pl.assi() + pl.cerchio()
    s += linea(pl.cx, pl.cy, px, py, ARANCIO, 2.5)
    s += linea(pl.cx, pl.cy, px, pl.cy, BLU, 3) + linea(px, py, px, pl.cy, ROSSO, 3)
    # spirale: un giro completo più l'angolo α
    punti = []
    for i in range(121):
        t = (2 * PI + a) * i / 120
        rr = 16 + 9 * t / (2 * PI + a)
        punti.append((pl.cx + rr * math.cos(t), pl.cy - rr * math.sin(t)))
    d = "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in punti)
    s += f'<path d="{d}" fill="none" stroke="{GRIGIO}" stroke-width="1.8" marker-end="url(#f{GRIGIO[1:]})"/>'
    s += testo(pl.cx + 38, pl.cy - 8, "α", ARANCIO, 16, math_=True)
    s += testo(pl.cx - 4, pl.cy + 46, "2π + α", GRIGIO, 15, math_=True)
    s += testo(px + 32, (py + pl.cy) / 2, "sin α", ROSSO, 15)
    s += testo((pl.cx + px) / 2 + 10, pl.cy + 18, "cos α", BLU, 14)
    return svg(430, 380, s)


def genera_goniometria():
    figure = {
        "goniometria-circonferenza.svg": gonio_circonferenza(),
        "goniometria-triangolo.svg": gonio_triangolo(),
        "goniometria-tangente.svg": gonio_tangente(),
        "goniometria-limiti.svg": gonio_limiti(),
        "goniometria-angolo-0.svg": gonio_angolo_valore(0),
        "goniometria-angolo-30.svg": gonio_angolo_valore(30),
        "goniometria-archi-associati.svg": gonio_archi_associati(),
        "goniometria-supplementari.svg": gonio_supplementari(),
        "goniometria-angolo-giro.svg": gonio_angolo_giro(),
    }
    t3 = tick_pi_mezzi(6)
    yt = [(1, "1"), (-1, "−1")]
    figure["goniometria-grafico-sin.svg"] = grafico(
        math.sin, -0.9, 3 * PI + 1.2, -1.3, 1.4, solido=(0, 3 * PI), colore=ROSSO,
        tick_x=t3, tick_y=yt, nome="sin(x)", nome_pos=(140, 26))
    figure["goniometria-grafico-cos.svg"] = grafico(
        math.cos, -0.9, 3 * PI + 1.2, -1.3, 1.4, solido=(0, 3 * PI), colore=BLU,
        tick_x=t3, tick_y=yt, nome="cos(x)", nome_pos=(120, 26))
    figure["goniometria-grafico-tan.svg"] = grafico(
        math.tan, -0.9, 3 * PI + 0.6, -3.2, 3.2, solido=(0, 3 * PI), colore=VERDE,
        tick_x=t3, tick_y=[(1, "1"), (-1, "−1")], nome="tan(x)", nome_pos=(150, 26),
        asintoti=(PI / 2, 3 * PI / 2, 5 * PI / 2), altezza=300)

    t2 = tick_pi_mezzi(4)
    base = dict(xmin=-1.0, xmax=2 * PI + 1.6, solido=(0, 2 * PI), colore=ROSSO, tick_x=t2, larghezza=560)
    figure["goniometria-sin-base.svg"] = grafico(
        math.sin, ymin=-1.4, ymax=1.4, tick_y=yt, nome="y = sin x", nome_pos=(470, 30), **base)
    figure["goniometria-sin-meno-1.svg"] = grafico(
        lambda x: math.sin(x) - 1, ymin=-2.3, ymax=0.6, tick_y=[(-1, "−1"), (-2, "−2")],
        nome="y = sin x − 1", nome_pos=(460, 30), **base)
    figure["goniometria-sin-piu-1.svg"] = grafico(
        lambda x: math.sin(x) + 1, ymin=-0.6, ymax=2.3, tick_y=[(1, "1"), (2, "2")],
        nome="y = sin x + 1", nome_pos=(460, 30), **base)
    figure["goniometria-2sin.svg"] = grafico(
        lambda x: 2 * math.sin(x), ymin=-2.4, ymax=2.4, tick_y=[(2, "2"), (1, "1"), (-1, "−1"), (-2, "−2")],
        nome="y = 2 sin x", nome_pos=(470, 30), altezza=300, **base)
    figure["goniometria-sin-x-meno-pi2.svg"] = grafico(
        lambda x: math.sin(x - PI / 2), ymin=-1.4, ymax=1.4, tick_y=yt,
        nome="y = sin(x − π/2)", nome_pos=(450, 30), **base)
    figure["goniometria-sin-x-piu-pi2.svg"] = grafico(
        lambda x: math.sin(x + PI / 2), ymin=-1.4, ymax=1.4, tick_y=yt,
        nome="y = sin(x + π/2)", nome_pos=(450, 30), **base)
    figure["goniometria-sin-2x.svg"] = grafico(
        lambda x: math.sin(2 * x), ymin=-1.4, ymax=1.4, tick_y=yt, nome="y = sin(2x)",
        nome_pos=(470, 30), **{**base, "solido": (0, PI)})
    figure["goniometria-sin-x-mezzi.svg"] = grafico(
        lambda x: math.sin(x / 2), -1.0, 4 * PI + 1.2, -1.4, 1.4, solido=(0, 4 * PI), colore=ROSSO,
        tick_x=tick_pi_mezzi(8), tick_y=yt, nome="y = sin(x/2)", nome_pos=(560, 30), larghezza=680)
    tick_es = [(-PI / 6, "−π/6", ROSSO), (PI / 6, "π/6", ROSSO)] + [
        (k * PI / 2, etichetta_multiplo_pi_mezzi(k), None) for k in range(1, 5)]
    figure["goniometria-esempio-2sin.svg"] = grafico(
        lambda x: 2 * math.sin(x + PI / 6) - 1, -1.2, 2 * PI + 1.4, -3.4, 1.6, solido=(-PI / 6, 11 * PI / 6),
        colore=ROSSO, tick_x=tick_es, tick_y=[(1, "1"), (-1, "−1"), (-2, "−2"), (-3, "−3")],
        nome="y = 2 sin(x + π/6) − 1", nome_pos=(560, 30), larghezza=760, altezza=300)
    return figure


# ============================================================== ONDE

def onde_proiezione():
    pl = Piano(210, 200, 130)
    a = math.radians(40)
    px, py = pl.p(math.cos(a), math.sin(a))
    s = pl.assi() + pl.cerchio()
    s += linea(pl.cx, pl.cy, px, py, ARANCIO, 2.8, freccia=True)
    s += linea(px, py, px, pl.cy, GRIGIO, 1.5, "4 4")
    s += linea(pl.cx, pl.cy, px, pl.cy, BLU, 3.5)
    s += arco_angolo(pl.cx, pl.cy, 30, 0, a, VERDE)
    s += testo(pl.cx + 44, pl.cy - 12, "φ", VERDE, 18, math_=True)
    s += testo((pl.cx + px) / 2 - 18, (pl.cy + py) / 2 - 8, "r⃗", ARANCIO, 19, math_=True)
    # freccia curva dalla proiezione all'etichetta r cos φ
    s += (f'<path d="M{pl.cx + 50},{pl.cy + 16} C{pl.cx + 110},{pl.cy + 90} {pl.cx + 270},{pl.cy + 10} '
          f'{pl.cx + 330},{pl.cy - 120}" fill="none" stroke="{BLU}" stroke-width="2" '
          f'marker-end="url(#f{BLU[1:]})"/>')
    s += testo(pl.cx + 360, pl.cy - 140, "r cos φ", GRIGIO, 18, math_=True)
    return svg(640, 400, s)


def onde_vettori(tipo):
    pl = Piano(200, 200, 130)
    a = math.radians(40)
    px, py = pl.p(math.cos(a), math.sin(a))
    s = pl.assi() + pl.cerchio()
    s += linea(px, py, px, pl.cy, GRIGIO, 1.5, "4 4")
    s += linea(pl.cx, pl.cy, px, pl.cy, BLU, 3.5)
    s += arco_angolo(pl.cx, pl.cy, 30, 0, a, VERDE)
    s += testo(pl.cx + 44, pl.cy - 12, "φ", VERDE, 18, math_=True)
    L = 110
    if tipo == "velocita":
        s += linea(pl.cx, pl.cy, px, py, ARANCIO, 2.5)
        tx, ty = -math.sin(a), -math.cos(a)  # verso tangente (antiorario), y schermo invertita
        ex, ey = px + tx * L, py + ty * L
        s += linea(px, py, ex, ey, ROSSO, 3, freccia=True)
        s += linea(px, py, ex, py, ROSA, 2.5, freccia=True)
        s += linea(ex, py, ex, ey, ROSA, 1.8, "4 4")
        s += testo(ex + 30, ey - 4, pedice("v⃗", "t"), ROSSO, 19, math_=True)
        s += testo((px + ex) / 2, py + 16, "v", ROSA, 17, math_=True)
        s += testo(pl.cx + 40, (pl.cy + py) / 2 - 18, "r⃗", ARANCIO, 18, math_=True)
        return svg(420, 400, s)
    s += linea(pl.cx, pl.cy, px, py, ARANCIO, 2.5)
    ex, ey = px - math.cos(a) * L * 0.8, py + math.sin(a) * L * 0.8
    s += linea(px, py, ex, ey, ROSSO, 3, freccia=True)
    s += linea(px, py, ex, py, ROSA, 2.5, freccia=True)
    s += linea(ex, py, ex, ey, ROSA, 1.8, "4 4")
    s += testo(px + 22, py - 10, pedice("a⃗", "c"), ROSSO, 19, math_=True)
    s += testo((px + ex) / 2, py - 14, "a", ROSA, 17, math_=True)
    return svg(420, 400, s)


def onde_somma(opposizione):
    """Due onde in fase (o in opposizione di fase) e la loro somma, in un punto, nel tempo."""
    w, h = 480, 350
    x0, x1 = 84, w - 20
    A1, A2 = 1.0, 0.7
    fase2 = PI if opposizione else 0.0
    periodi = 3.5

    def curva(f, y0, scala, colore, spessore=2.2):
        punti = []
        for i in range(301):
            u = i / 300
            punti.append((x0 + (x1 - x0) * u, y0 - scala * f(2 * PI * periodi * u)))
        return percorso("M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in punti), colore, spessore)

    def assi(y0, ytop, ybot):
        return (linea(x0, y0, x1 + 8, y0, freccia=True) + linea(x0, ybot, x0, ytop, freccia=True)
                + testo(x1 + 10, y0 + 16, "t", dim=17, math_=True))

    sc = 44
    s = assi(80, 22, 140)
    s += curva(lambda t: A1 * math.sin(t), 80, sc, BLU)
    s += curva(lambda t: A2 * math.sin(t + fase2), 80, sc, ARANCIO)
    s += testo(x0 - 10, 80 - sc * A1 - 4, pedice("A", "1"), BLU, 16, ancora="end", math_=True)
    y_a2 = 80 + sc * A2 if opposizione else 80 - sc * A2 + 8
    s += testo(x0 - 10, y_a2, pedice("A", "2"), ARANCIO, 16, ancora="end", math_=True)
    somma = (A1 - A2) if opposizione else (A1 + A2)
    s += assi(250, 166, 336)
    s += curva(lambda t: A1 * math.sin(t) + A2 * math.sin(t + fase2), 250, sc, ROSSO, 2.6)
    for yy in (250 - sc * somma, 250 + sc * somma):
        s += linea(x0, yy, x1, yy, GRIGIO, 1, "4 4")
    etichetta = "|A₁ − A₂|" if opposizione else "A₁ + A₂"
    s += testo(x0 - 10, 250 - sc * somma, etichetta, ROSSO, 15, ancora="end", math_=True)
    s += testo(x1, 166, "somma", ROSSO, 14, ancora="end")
    return svg(w, h, s)


def onde_cammini(d2_lambda, nome, colore_esito):
    """Due sorgenti in fase e un punto a distanza 4λ da S1 e d2·λ da S2."""
    lam = 56
    P = (230, 46)
    alto = 0.85 * 3 * lam
    d1, d2 = 4 * lam, d2_lambda * lam
    a1 = math.acos(alto / d1)
    a2 = math.acos(alto / d2)
    S1 = (P[0] - d1 * math.sin(a1), P[1] + alto)
    S2 = (P[0] + d2 * math.sin(a2), P[1] + alto)
    s = ""
    for S, d, col in ((S1, d1, BLU), (S2, d2, VIOLA)):
        ux, uy = (P[0] - S[0]) / d, (P[1] - S[1]) / d
        nx, ny = -uy, ux
        punti = []
        for i in range(241):
            q = d * i / 240
            hh = 7 * math.sin(2 * PI * q / lam)
            punti.append((S[0] + ux * q + nx * hh, S[1] + uy * q + ny * hh))
        s += percorso("M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in punti), col, 2.4)
        n = 1
        while n * lam < d - 1:                       # una tacca per ogni λ
            q = n * lam
            s += punto(S[0] + ux * q, S[1] + uy * q, col, 2.6)
            n += 1
        s += punto(S[0], S[1], ROSSO, 5)
    s += testo(S1[0] - 4, S1[1] + 18, pedice("S", "1"), dim=17, math_=True)
    s += testo(S2[0] + 4, S2[1] + 18, pedice("S", "2"), dim=17, math_=True)
    s += punto(P[0], P[1], colore_esito, 5) + testo(P[0], P[1] - 18, nome, colore_esito, 18, math_=True)
    m1 = ((S1[0] + P[0]) / 2 - 26, (S1[1] + P[1]) / 2 - 6)
    m2 = ((S2[0] + P[0]) / 2 + 28, (S2[1] + P[1]) / 2 - 6)
    s += testo(*m1, "4λ", BLU, 17, ancora="end")
    t2 = "3λ" if d2_lambda == 3 else "7λ/2"
    s += testo(*m2, t2, VIOLA, 17, ancora="start")
    return svg(400, 250, s)


def genera_onde():
    return {
        "onde-proiezione.svg": onde_proiezione(),
        "onde-velocita.svg": onde_vettori("velocita"),
        "onde-accelerazione.svg": onde_vettori("accelerazione"),
        "onde-onda-armonica.svg": grafico(
            math.sin, -1.6, 4 * PI + 1.2, -1.45, 1.45, solido=(0, 4 * PI), colore=ROSSO,
            tick_y=[(1, "A"), (-1, "−A")], linee_y=((1, GRIGIO), (-1, GRIGIO)),
            etichetta_x="t", larghezza=640),
        "interferenza-in-fase.svg": onde_somma(False),
        "interferenza-opposizione.svg": onde_somma(True),
        "interferenza-cammini-costruttiva.svg": onde_cammini(3, "P", VERDE),
        "interferenza-cammini-distruttiva.svg": onde_cammini(3.5, "Q", ROSSO),
    }


# ================================================== PROBABILITÀ

def prob_disintegrazione():
    x0, y0, w, h = 30, 40, 400, 240
    mx, my = x0 + w / 2, y0 + h / 2
    s = ""
    for (x, y, col, nome, lx, ly) in [
        (x0, y0, ROSSO, "H₁", x0 + 22, y0 + 26), (mx, y0, BLU, "H₂", x0 + w - 24, y0 + 26),
        (x0, my, VIOLA, "H₃", x0 + 22, y0 + h - 20), (mx, my, ARANCIO, "H₄", x0 + w - 24, y0 + h - 20)]:
        s += (f'<rect x="{x}" y="{y}" width="{w / 2}" height="{h / 2}" fill="{col}" fill-opacity="0.28" '
              f'stroke="{GRIGIO}" stroke-width="2"/>')
        s += testo(lx, ly, nome, col, 18, math_=True, grassetto=True)
    s += (f'<ellipse cx="{mx}" cy="{my}" rx="150" ry="62" transform="rotate(-18 {mx} {my})" '
          f'fill="{VERDE}" fill-opacity="0.35" stroke="{GRIGIO}" stroke-width="2.5"/>')
    s += testo(mx + 60, my - 78, "A", GRIGIO, 18, math_=True, grassetto=True)
    for dx, dy, t in [(-62, -14, "A ∩ H₁"), (58, -40, "A ∩ H₂"), (-72, 30, "A ∩ H₃"), (52, 16, "A ∩ H₄")]:
        s += testo(mx + dx, my + dy, t, VERDE, 15, math_=True)
    s += testo(x0 + w + 14, y0 - 14, "Ω", GRIGIO, 20, math_=True)
    return svg(470, 300, s)


def prob_bersagli():
    def bersaglio(cx, cy, colpi):
        anelli = [(150, "#e5e7eb"), (120, "#111827"), (92, "#0ea5e9"), (62, "#ef4444"), (34, "#f59e0b")]
        b = ""
        for r, col in anelli:
            b += f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{col}" stroke="{GRIGIO}" stroke-width="1"/>'
        for x, y in colpi:
            X, Y, d = cx + x, cy + y, 7
            b += linea(X - d, Y - d, X + d, Y + d, "#6b7280", 3) + linea(X - d, Y + d, X + d, Y - d, "#6b7280", 3)
        return b
    s = bersaglio(170, 170, [(-48, -28), (-42, 0), (8, 30), (36, -50), (52, 20)])
    s += bersaglio(520, 170, [(-90, -132), (0, -78), (-104, 0), (104, 0), (128, 48), (0, 136)])
    return svg(690, 340, s)


def prob_albero():
    xs = [70, 150, 290, 450, 590]
    s = ""
    for i, t in enumerate(["1° lancio", "2° lancio", "3° lancio", "4° lancio"]):
        s += linea(xs[i], 40, xs[i], 760, ROSSO, 1, "4 4")
        s += testo(xs[i], 22, t, ROSSO, 14)
    # nodi: livello -> lista di (y, percorso)
    livelli = [[(400, "")]]
    passo = [180, 100, 52, 28]
    for l in range(4):
        nuovi = []
        for y, p in livelli[-1]:
            nuovi.append((y - passo[l], p + "T"))
            nuovi.append((y + passo[l], p + "C"))
        livelli.append(nuovi)
    evidenziati = {"TTTC": VIOLA, "TTCT": ROSA, "TCTT": "#a3a30b", "CTTT": BLU}
    # tratti evidenziati sotto, rami sopra
    for percorso, col in evidenziati.items():
        punti = [(xs[0], 400)]
        y = 400
        for l, c in enumerate(percorso):
            y = y - passo[l] if c == "T" else y + passo[l]
            punti.append((xs[l + 1], y))
        d = "M" + " L".join(f"{x},{y}" for x, y in punti)
        s += f'<path d="{d}" fill="none" stroke="{col}" stroke-width="11" stroke-opacity="0.55" stroke-linejoin="round"/>'
        s += testo(xs[4] + 14, punti[-1][1], "p · p · p · q", GRIGIO, 17, ancora="start", math_=True)
    for l in range(4):
        for y, p in livelli[l]:
            for yy, pp in livelli[l + 1]:
                if pp[:-1] == p:
                    s += linea(xs[l], y, xs[l + 1], yy, GRIGIO, 1.6)
                    col = VERDE if pp[-1] == "T" else ARANCIO
                    s += testo((xs[l] + xs[l + 1]) / 2 + 6, (y + yy) / 2 + (-10 if pp[-1] == "T" else 12),
                               pp[-1], col, 13)
    return svg(740, 780, s)


def gauss(z):
    return math.exp(-z * z / 2) / math.sqrt(2 * PI)


def prob_normale(da, a, tick, larghezza=300, altezza=170, nome=None):
    """Curva normale standard con area ombreggiata tra da e a (±4 = infinito)."""
    mx, my = 16, 26
    xmin, xmax, ymax = -3.6, 3.6, 0.45
    sx = (larghezza - 2 * mx) / (xmax - xmin)
    sy = (altezza - my - 14) / ymax

    def P(x, y):
        return mx + (x - xmin) * sx, altezza - my - y * sy

    x0, y0 = P(0, 0)
    s = linea(mx - 6, y0, larghezza - mx + 6, y0, freccia=True)
    s += linea(x0, y0 + 4, x0, 10, freccia=True)
    a1, a2 = max(da, xmin), min(a, xmax)
    punti = [P(a1, 0)] + [P(a1 + (a2 - a1) * i / 120, gauss(a1 + (a2 - a1) * i / 120)) for i in range(121)] + [P(a2, 0)]
    s += '<path d="M' + " L".join(f"{x:.1f},{y:.1f}" for x, y in punti) + f' Z" fill="{BLU}" fill-opacity="0.35"/>'
    curva = [P(xmin + (xmax - xmin) * i / 200, gauss(xmin + (xmax - xmin) * i / 200)) for i in range(201)]
    s += '<path d="M' + " L".join(f"{x:.1f},{y:.1f}" for x, y in curva) + f'" fill="none" stroke="{ARANCIO}" stroke-width="2.4"/>'
    for v, t in tick:
        px, _ = P(v, 0)
        s += linea(px, y0 - 4, px, y0 + 4)
        s += linea(px, y0, px, P(v, gauss(v))[1], GRIGIO, 1.2, "3 3")
        s += testo(px, y0 + 15, t, dim=13)
    if nome:
        nome = nome.replace("<", "&lt;")
        s += testo(6, 12, nome, BLU, 14, ancora="start", math_=True)
    return svg(larghezza, altezza, s)


def genera_probabilita():
    inf = 4.5
    return {
        "probabilita-disintegrazione.svg": prob_disintegrazione(),
        "probabilita-bersagli.svg": prob_bersagli(),
        "probabilita-albero.svg": prob_albero(),
        "probabilita-phi.svg": prob_normale(-inf, 0.8, [(0.8, "x = z")], larghezza=460, altezza=230,
                                            nome="Area = Probabilità = Φ(z)"),
        "probabilita-normale-a.svg": prob_normale(-inf, 1, [(1, "1")], nome="p(Z < 1)"),
        "probabilita-normale-b.svg": prob_normale(0, 1.5, [(0, "0"), (1.5, "1,5")], nome="p(0 < Z < 1,5)"),
        "probabilita-normale-c.svg": prob_normale(0.75, inf, [(0.75, "0,75")], nome="p(Z > 0,75)"),
        "probabilita-normale-d.svg": prob_normale(-inf, -0.75, [(-0.75, "−0,75")], nome="p(Z < −0,75)"),
        "probabilita-normale-e.svg": prob_normale(-1, inf, [(-1, "−1")], nome="p(Z > −1)"),
        "probabilita-normale-f.svg": prob_normale(-1.75, -0.5, [(-1.75, "−1,75"), (-0.5, "−0,5")],
                                                  nome="p(−1,75 < Z < −0,5)"),
    }


# ============================================= FISICA 5SCI

BIANCO = "#c4c9d4"


def rett(x, y, w, h, bordo=GRIGIO, riemp="none", opacita=1, spessore=2):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{riemp}" fill-opacity="{opacita}" '
            f'stroke="{bordo}" stroke-width="{spessore}"/>')


def ellisse(cx, cy, rx, ry, colore=GRIGIO, spessore=2, tratteggio=None, riemp="none", opacita=1):
    tr = f' stroke-dasharray="{tratteggio}"' if tratteggio else ""
    return (f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="{riemp}" fill-opacity="{opacita}" '
            f'stroke="{colore}" stroke-width="{spessore}"{tr}/>')


def percorso(d, colore=GRIGIO, spessore=2, tratteggio=None, freccia=False):
    tr = f' stroke-dasharray="{tratteggio}"' if tratteggio else ""
    fr = f' marker-end="url(#f{colore[1:]})"' if freccia else ""
    return f'<path d="{d}" fill="none" stroke="{colore}" stroke-width="{spessore}"{tr}{fr}/>'


def punta(x, y, angolo_gradi, colore, lato=8):
    """Punta di freccia isolata in (x,y), orientata di angolo_gradi (0 = verso destra)."""
    a = math.radians(angolo_gradi)
    p1 = (x - lato * math.cos(a - 0.45), y - lato * math.sin(a - 0.45))
    p2 = (x - lato * math.cos(a + 0.45), y - lato * math.sin(a + 0.45))
    return (f'<path d="M{x:.1f},{y:.1f} L{p1[0]:.1f},{p1[1]:.1f} L{p2[0]:.1f},{p2[1]:.1f} Z" '
            f'fill="{colore}"/>')


def uscente(x, y, colore=VERDE, r=9):
    """Simbolo ⊙ (vettore uscente dal foglio)."""
    return (f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="{colore}" stroke-width="2"/>'
            + punto(x, y, colore, 2.5))


def ondina(x1, y1, x2, y2, colore=ROSSO, ampiezza=6, onde=6, freccia=True):
    """Linea ondulata (un fotone / un'onda) da (x1,y1) a (x2,y2)."""
    lung = math.hypot(x2 - x1, y2 - y1)
    ux, uy = (x2 - x1) / lung, (y2 - y1) / lung
    nx, ny = -uy, ux
    punti = []
    for i in range(121):
        t = i / 120
        o = ampiezza * math.sin(2 * PI * onde * t) * (1 if t < 0.9 else (1 - t) / 0.1)
        punti.append((x1 + ux * lung * t + nx * o, y1 + uy * lung * t + ny * o))
    d = "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in punti)
    return percorso(d, colore, 2.2, freccia=freccia)


def carica(x, y, segno, colore):
    return (f'<circle cx="{x}" cy="{y}" r="8" fill="none" stroke="{colore}" stroke-width="2"/>'
            + testo(x, y + 1, segno, colore, 13, grassetto=True))


# ---------------------------------------- 0: ripasso campo magnetico

def f5_magnete_taglio():
    def magnete(x, w, y=30, h=46):
        return (rett(x, y, w, h, ROSSO, ROSSO, 0.85) + rett(x + w, y, w, h, BLU, BLU, 0.85)
                + testo(x + w / 2, y + h / 2, "N", "#fff", 18, grassetto=True)
                + testo(x + 1.5 * w, y + h / 2, "S", "#fff", 18, grassetto=True))
    s = magnete(30, 110) + linea(140, 16, 140, 92, BIANCO, 2, "5 4")
    s += linea(270, 53, 330, 53, GRIGIO, 2.5, freccia=True)
    s += magnete(350, 55) + magnete(480, 55)
    return svg(610, 106, s)


def f5_filo_campo():
    s = ellisse(160, 200, 120, 34, BIANCO, 1.6, "5 5")
    s += linea(160, 300, 160, 20, ARANCIO, 3, freccia=True) + testo(176, 50, "i", ARANCIO, 18, math_=True)
    px, py = 160 + 120 * math.cos(math.radians(60)), 200 + 34 * math.sin(math.radians(60))
    s += linea(160, 200, px, py, BIANCO, 1.5, "4 4") + testo((160 + px) / 2 + 6, (200 + py) / 2 - 12, "d", dim=17, math_=True)
    s += linea(px, py, px + 80, py - 14, VERDE, 3, freccia=True) + testo(px + 64, py + 16, "B⃗", VERDE, 18, math_=True)
    return svg(330, 320, s)


def f5_spira():
    s = linea(30, 170, 430, 170, BIANCO, 1.5, "5 5")
    s += ellisse(140, 170, 46, 125, ARANCIO, 3)
    s += linea(140, 170, 140, 45, BIANCO, 1.5, "4 4") + testo(154, 108, "R", dim=17, math_=True)
    s += punto(330, 170, BIANCO) + linea(330, 170, 400, 170, VERDE, 3, freccia=True)
    s += testo(372, 194, "B⃗", VERDE, 18, math_=True) + testo(236, 188, "r", dim=17, math_=True)
    s += punta(108, 78, 125, ARANCIO, 11) + testo(84, 60, "i", ARANCIO, 18, math_=True)
    return svg(450, 320, s)


def f5_solenoide():
    s = ""
    for k, h in [(1, 70), (2, 120)]:
        s += percorso(f"M330,{170 - 22 - 4 * k} C300,{170 - h} 200,{170 - h} 170,{170 - 22 - 4 * k}", VERDE, 1.6)
        s += percorso(f"M330,{170 + 22 + 4 * k} C300,{170 + h} 200,{170 + h} 170,{170 + 22 + 4 * k}", VERDE, 1.6)
        s += punta(250, 170 - 0.75 * h - 2.2 * k + 4, 0, VERDE, 9) + punta(250, 170 + 0.75 * h + 2.2 * k - 4, 0, VERDE, 9)
    for y in (152, 170, 188):
        s += linea(30, y, 470, y, VERDE, 1.6)
        for x in (80, 250, 420):
            s += punta(x, y, 180, VERDE, 9)
    s += rett(180, 136, 140, 68, BIANCO, "none", 1, 1.8)
    s += ellisse(180, 170, 12, 34, BIANCO, 1.8) + ellisse(320, 170, 12, 34, BIANCO, 1.8)
    return svg(500, 340, s)


def f5_due_fili():
    s = ellisse(160, 210, 130, 34, BIANCO, 1.5, "5 5")
    s += linea(160, 320, 160, 30, ARANCIO, 3, freccia=True) + testo(176, 60, pedice("i", "1"), ARANCIO, 17, math_=True)
    s += linea(290, 320, 290, 30, ARANCIO, 3, freccia=True) + testo(306, 60, pedice("i", "2"), ARANCIO, 17, math_=True)
    s += testo(160, 18, "filo 1", ARANCIO, 14) + testo(290, 18, "filo 2", ARANCIO, 14)
    s += linea(160, 210, 290, 222, BIANCO, 1.4, "4 4") + testo(222, 204, "d", dim=16, math_=True)
    s += linea(290, 222, 360, 212, VERDE, 3, freccia=True) + testo(352, 236, "B⃗", VERDE, 17, math_=True)
    s += linea(290, 170, 220, 170, ROSSO, 3, freccia=True) + testo(250, 152, "F⃗", ROSSO, 17, math_=True)
    return svg(420, 330, s)


def f5_circuitazione():
    s = ""
    for y in range(40, 221, 30):
        s += linea(20, y, 330, y, VERDE, 1.6) + punta(300, y, 0, VERDE, 9)
    s += (f'<ellipse cx="150" cy="130" rx="55" ry="95" transform="rotate(25 150 130)" fill="none" '
          f'stroke="{ARANCIO}" stroke-width="3"/>')
    s += testo(70, 40, "𝓛", ARANCIO, 22, math_=True)
    s += linea(196, 170, 176, 200, ROSSO, 3, freccia=True) + testo(206, 206, "Δℓ⃗", ROSSO, 16, math_=True)
    s += arco_angolo(196, 170, 18, -0.98, 0, BLU) + testo(226, 176, "θ", BLU, 16, math_=True)
    # destra: correnti concatenate e non
    s += ellisse(500, 200, 80, 26, BIANCO, 2) + ellisse(600, 110, 60, 22, BIANCO, 2)
    s += linea(500, 290, 500, 30, ARANCIO, 3, freccia=True) + testo(514, 52, "i", ARANCIO, 17, math_=True)
    s += testo(410, 200, pedice("𝓛", "1"), dim=18, math_=True) + testo(600, 74, pedice("𝓛", "2"), dim=18, math_=True)
    return svg(700, 300, s)


def f5_moto_circolare():
    s = f'<circle cx="150" cy="190" r="110" fill="none" stroke="{ROSSO}" stroke-width="2" stroke-dasharray="6 5"/>'
    s += linea(150, 190, 150, 80, BIANCO, 1.4, "4 4") + testo(164, 140, "R", dim=17, math_=True)
    s += punto(150, 190, BIANCO, 3)
    s += f'<circle cx="150" cy="80" r="11" fill="{BIANCO}" fill-opacity="0.35" stroke="{BIANCO}" stroke-width="2"/>'
    s += testo(126, 66, "q, m", dim=15)
    s += linea(161, 80, 240, 80, BIANCO, 3, freccia=True) + testo(232, 62, "v⃗", dim=17, math_=True)
    s += linea(150, 92, 150, 140, BLU, 3, freccia=True) + testo(172, 120, pedice("F⃗", "L"), BLU, 16, math_=True)
    s += uscente(300, 60) + testo(326, 60, "B⃗", VERDE, 18, math_=True)
    return svg(360, 320, s)


def f5_selettore():
    s = rett(60, 40, 340, 22, BIANCO) + testo(74, 51, "−", dim=18) + rett(60, 238, 340, 22, BIANCO) + testo(74, 249, "+", dim=18)
    s += linea(370, 236, 370, 66, ROSSO, 3, freccia=True) + testo(388, 150, "E⃗", ROSSO, 18, math_=True)
    s += carica(180, 150, "−", BIANCO)
    s += linea(190, 150, 260, 150, BIANCO, 2.5, freccia=True) + testo(250, 134, "v⃗", dim=16, math_=True)
    s += linea(180, 140, 180, 92, BLU, 3, freccia=True) + testo(156, 104, pedice("F", "L"), BLU, 16, math_=True)
    s += linea(180, 160, 180, 208, ARANCIO, 3, freccia=True) + testo(204, 200, pedice("F", "e"), ARANCIO, 16, math_=True)
    s += uscente(250, 96) + testo(272, 88, "B⃗", VERDE, 17, math_=True)
    return svg(440, 290, s)


# ------------------------------------------ 1: elettromagnetismo

def f5_barretta():
    s = rett(180, 60, 340, 140, ARANCIO, ARANCIO, 0.22, 0)
    s += linea(150, 60, 520, 60, ARANCIO, 3) + linea(150, 200, 520, 200, ARANCIO, 3) + linea(520, 60, 520, 200, ARANCIO, 3)
    s += rett(130, 40, 50, 180, BIANCO, "#1b1e26", 1, 2)
    for x, y in [(145, 56), (165, 56), (145, 74), (165, 74)]:
        s += carica(x, y, "−", BLU)
    for x, y in [(145, 186), (165, 186), (145, 204), (165, 204)]:
        s += carica(x, y, "+", ROSSO)
    s += linea(180, 130, 260, 130, BIANCO, 2.5, freccia=True) + testo(248, 114, "v⃗", dim=17, math_=True)
    s += uscente(70, 70) + testo(70, 42, "B⃗", VERDE, 17, math_=True)
    s += linea(555, 60, 555, 200, BIANCO, 1.5) + linea(548, 60, 562, 60, BIANCO, 1.5) + linea(548, 200, 562, 200, BIANCO, 1.5)
    s += testo(572, 130, "ℓ", dim=18, math_=True)
    s += punta(360, 60, 180, ARANCIO, 11) + punta(520, 130, -90, ARANCIO, 11) + punta(360, 200, 0, ARANCIO, 11)
    s += testo(360, 40, "i", ARANCIO, 16, math_=True)
    s += testo(360, 160, "superficie S che diminuisce", ARANCIO, 14)
    return svg(600, 240, s)


def f5_lenz():
    def pannello(dx, giusto):
        s = rett(dx + 125, 20, 50, 40, BLU, BLU, 0.85) + testo(dx + 150, 40, "S", "#fff", 16, grassetto=True)
        s += rett(dx + 125, 60, 50, 40, ROSSO, ROSSO, 0.85) + testo(dx + 150, 80, "N", "#fff", 16, grassetto=True)
        s += linea(dx + 200, 30, dx + 200, 92, ARANCIO, 2.5, freccia=True)
        s += testo(dx + 232, 40, "si avvicina", ARANCIO, 13, ancora="start")
        for x in (dx + 132, dx + 150, dx + 168):
            s += linea(x, 102, x, 290, VERDE, 2) + punta(x, 240, 90, VERDE, 9)
        s += ellisse(dx + 150, 205, 120, 30, BIANCO, 2.5)
        col = VIOLA if not giusto else ARANCIO
        for x in (dx + 60, dx + 240):
            if giusto:
                s += linea(x, 270, x, 140, col, 2.2, freccia=True)
            else:
                s += linea(x, 140, x, 270, col, 2.2, freccia=True)
        verso = 0 if giusto else 180
        s += punta(dx + 150, 235, verso, col, 12)
        s += testo(dx + 186, 254, pedice("i", "ind"), col, 15, math_=True)
        s += testo(dx + 280, 140, pedice("B⃗", "indotto"), col, 15, ancora="end", math_=True)
        s += testo(dx + 150, 312, "✗ rinforza la variazione" if not giusto else "✓ si oppone alla variazione", col, 14)
        return s
    return svg(640, 330, pannello(0, False) + pannello(330, True))


def f5_alternatore():
    return grafico(math.cos, -0.6, 4 * PI + 0.8, -1.35, 1.45, solido=(0, 4 * PI), colore=BLU,
                   tick_x=[(k * PI / 2, etichetta_multiplo_pi_mezzi(k), None) for k in range(1, 9)],
                   etichetta_x="t", etichetta_y="", altre=[(math.sin, ROSSO)],
                   nome="Φ (blu)   i (rosso)", nome_pos=(560, 24), larghezza=700)


def f5_rl(carica_):
    f = (lambda t: 1 - math.exp(-t)) if carica_ else (lambda t: math.exp(-t))
    return grafico(f, -0.5, 6, -0.2, 1.3, solido=(0, 6), colore=ROSSO, larghezza=420, altezza=220,
                   tick_y=[(1, "fem°/R" if carica_ else "I")], linee_y=((1, GRIGIO),) if carica_ else (),
                   etichetta_x="t", etichetta_y="i")


def f5_maxwell_condensatore():
    s = linea(60, 90, 160, 90, BIANCO, 2.5) + linea(300, 90, 400, 90, BIANCO, 2.5)
    s += linea(60, 90, 60, 270, BIANCO, 2.5) + linea(400, 90, 400, 270, BIANCO, 2.5)
    s += linea(60, 270, 222, 270, BIANCO, 2.5) + linea(238, 270, 400, 270, BIANCO, 2.5)
    s += linea(222, 250, 222, 290, BIANCO, 3) + linea(238, 258, 238, 282, BIANCO, 3)
    s += ellisse(170, 90, 14, 44, BLU, 2, riemp=BLU, opacita=0.6) + testo(170, 90, "− −", "#fff", 13)
    s += ellisse(230, 90, 14, 44, ROSSO, 2, riemp=ROSSO, opacita=0.6) + testo(230, 90, "+ +", "#fff", 13)
    s += ellisse(200, 90, 12, 40, BIANCO, 1.5, "4 4") + testo(200, 152, pedice("𝓛", "2"), dim=17, math_=True)
    s += ellisse(300, 90, 14, 44, ARANCIO, 2.5, riemp=ARANCIO, opacita=0.25) + testo(318, 36, pedice("𝓛", "1"), ARANCIO, 17, math_=True)
    return svg(460, 310, s)


def f5_onda_em():
    x0, y0 = 50, 150
    def P(x, y, z):
        return x0 + x + z * 0.55, y0 - y - z * 0.32
    s = linea(*P(0, 0, 0), *P(540, 0, 0), BIANCO, 1.6, freccia=True)
    s += linea(*P(0, 0, 0), *P(0, 110, 0), BIANCO, 1.2, freccia=True) + linea(*P(0, 0, 0), *P(0, 0, 160), BIANCO, 1.2, freccia=True)
    s += testo(*P(556, -10, 0), "x", dim=17, math_=True)
    pe, pb = [], []
    for i in range(301):
        x = 480 * i / 300
        v = math.sin(2 * PI * x / 240)
        pe.append(P(x, 80 * v, 0))
        pb.append(P(x, 0, 110 * v))
        if i % 12 == 0:
            s += linea(*P(x, 0, 0), *P(x, 80 * v, 0), BLU, 1, None) + linea(*P(x, 0, 0), *P(x, 0, 110 * v), ROSSO, 1, None)
    s += percorso("M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in pe), BLU, 2.6)
    s += percorso("M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in pb), ROSSO, 2.6)
    s += testo(*P(70, 100, 0), "E⃗", BLU, 18, math_=True) + testo(*P(30, 0, 140), "B⃗", ROSSO, 18, math_=True)
    return svg(680, 280, s)


def f5_malus():
    ox, oy = 150, 160
    a = math.radians(35)
    L = 150
    ex, ey = ox + L * math.cos(a), oy - L * math.sin(a)
    s = linea(30, oy, 480, oy, BIANCO, 1.5, "5 5") + testo(480, oy + 22, "asse di trasmissione del filtro", dim=13, ancora="end")
    s += linea(ox, oy, ex, oy, VERDE, 3, freccia=True) + testo((ox + ex) / 2, oy + 22, "E∥", VERDE, 17, math_=True)
    s += linea(ox, oy, ox, ey, BLU, 3, freccia=True) + testo(ox - 22, ey + 6, "E⊥", BLU, 17, math_=True)
    s += linea(ox, oy, ex, ey, ARANCIO, 3, freccia=True) + testo(ex + 14, ey - 6, "E⃗", ARANCIO, 18, math_=True)
    s += linea(ex, ey, ex, oy, BIANCO, 1.2, "3 3")
    s += arco_angolo(ox, oy, 40, 0, a) + testo(ox + 54, oy - 14, "α", ARANCIO, 17, math_=True)
    return svg(500, 200, s)


# ---------------------------------------------- 2: relatività

def f5_treno():
    s = linea(40, 210, 540, 210, BIANCO, 2, freccia=True) + linea(40, 210, 40, 20, BIANCO, 2, freccia=True)
    s += testo(552, 224, "x", dim=17, math_=True) + testo(56, 24, "y", dim=17, math_=True) + testo(22, 40, "S", dim=17, math_=True)
    s += rett(140, 80, 300, 100, BIANCO) + linea(140, 165, 440, 165, BIANCO, 1.5)
    for cx in (160, 182, 398, 420):
        s += f'<circle cx="{cx}" cy="190" r="11" fill="none" stroke="{BIANCO}" stroke-width="2"/>'
    s += linea(270, 210, 270, 110, ARANCIO, 2, freccia=True) + linea(270, 210, 360, 210, ARANCIO, 2.5, freccia=True)
    s += testo(250, 104, "S′", ARANCIO, 16, math_=True) + testo(366, 196, "x′", ARANCIO, 15, math_=True)
    s += f'<circle cx="390" cy="120" r="13" fill="{ROSSO}" fill-opacity="0.85"/>'
    s += linea(440, 110, 520, 110, VERDE, 2.5, freccia=True) + testo(504, 92, "v⃗", VERDE, 17, math_=True)
    return svg(580, 240, s)


def f5_dilatazione():
    def carrello(x, y=200, w=120):
        s = linea(x, y, x + w, y, ARANCIO, 3) + linea(x, y, x, y - 14, ARANCIO, 3) + linea(x + w, y, x + w, y - 14, ARANCIO, 3)
        s += (f'<circle cx="{x + 22}" cy="{y + 12}" r="11" fill="none" stroke="{ARANCIO}" stroke-width="2"/>'
              f'<circle cx="{x + w - 22}" cy="{y + 12}" r="11" fill="none" stroke="{ARANCIO}" stroke-width="2"/>')
        return s
    s = carrello(40) + rett(30, 40, 140, 16, BIANCO) + testo(100, 30, "specchio", dim=13)
    s += linea(96, 196, 96, 60, ROSSO, 2.5, freccia=True) + linea(108, 60, 108, 196, ROSSO, 2.5, freccia=True)
    s += testo(132, 130, "luce", ROSSO, 14) + testo(100, 250, "visto dal carrello", dim=14)
    s += linea(220, 20, 220, 260, BIANCO, 1, "3 5")
    xs = [260, 440, 620]
    for i, x in enumerate(xs):
        s += carrello(x, w=110) + rett(x - 5, 40, 120, 16, BIANCO)
        s += testo(x + 55, 236, ["A", "A′", "A″"][i], dim=15, math_=True) + testo(x + 55, 30, ["B", "B′", "B″"][i], dim=15, math_=True)
    s += linea(xs[0] + 55, 196, xs[1] + 55, 60, ROSSO, 2.5, freccia=True)
    s += linea(xs[1] + 55, 60, xs[2] + 55, 196, ROSSO, 2.5, freccia=True)
    s += testo(500, 268, "visto da fuori", dim=14)
    return svg(760, 280, s)


def f5_cono():
    cx, cy, L = 260, 220, 190
    s = (f'<path d="M{cx},{cy} L{cx - L},{cy - L} L{cx + L},{cy - L} Z" fill="{ARANCIO}" fill-opacity="0.25"/>'
         f'<path d="M{cx},{cy} L{cx - L},{cy + L} L{cx + L},{cy + L} Z" fill="{ARANCIO}" fill-opacity="0.25"/>'
         f'<path d="M{cx},{cy} L{cx - L},{cy - L} L{cx - L},{cy + L} Z" fill="{ROSSO}" fill-opacity="0.18"/>'
         f'<path d="M{cx},{cy} L{cx + L},{cy - L} L{cx + L},{cy + L} Z" fill="{ROSSO}" fill-opacity="0.18"/>')
    s += linea(cx - L - 10, cy, cx + L + 20, cy, BIANCO, 2, freccia=True) + linea(cx, cy + L, cx, cy - L - 20, BIANCO, 2, freccia=True)
    s += testo(cx + L + 30, cy + 16, "x", dim=17, math_=True) + testo(cx + 22, cy - L - 16, "ct", dim=17, math_=True)
    s += linea(cx - L, cy + L, cx + L, cy - L, ARANCIO, 2.5) + linea(cx - L, cy - L, cx + L, cy + L, ARANCIO, 2.5)
    s += testo(cx + L - 6, cy - L - 12, "ct = x", ARANCIO, 15, math_=True) + testo(cx - L + 6, cy - L - 12, "ct = −x", ARANCIO, 15, math_=True)
    s += testo(cx, cy - L + 30, "cono del futuro", ROSSO, 15) + testo(cx, cy + L - 20, "cono del passato", ROSSO, 15)
    s += testo(cx - 130, cy + 50, "impossibile", ROSSO, 15) + testo(cx + 130, cy + 50, "impossibile", ROSSO, 15)
    s += linea(cx, cy, cx + 50, cy - 110, VERDE, 2.5, freccia=True) + testo(cx + 68, cy - 120, "connesso", VERDE, 14, ancora="start")
    s += linea(cx, cy, cx + 110, cy - 30, VIOLA, 2.5, freccia=True) + testo(cx + 116, cy - 44, "non connesso", VIOLA, 14, ancora="start")
    s += punto(cx, cy, VERDE, 5) + testo(cx - 14, cy + 18, "presente", VERDE, 14, ancora="end")
    return svg(540, 440, s)


def f5_minkowski_assi():
    ox, oy, L, b = 50, 320, 300, 0.35
    s = linea(ox, oy, ox + L, oy, BIANCO, 2, freccia=True) + linea(ox, oy, ox, oy - L, BIANCO, 2, freccia=True)
    s += testo(ox + L + 12, oy + 14, "x", dim=17, math_=True) + testo(ox + 22, oy - L, "ct", dim=17, math_=True)
    s += linea(ox, oy, ox + L * 0.9, oy - L * 0.9, ARANCIO, 1.8, "6 5") + testo(ox + L * 0.9 + 4, oy - L * 0.9 - 10, "luce", ARANCIO, 14, ancora="start")
    s += linea(ox, oy, ox + L * b * 0.95, oy - L * 0.95, VERDE, 2.6, freccia=True)
    s += linea(ox, oy, ox + L * 0.95, oy - L * b * 0.95, VERDE, 2.6, freccia=True)
    s += testo(ox + L * b + 10, oy - L * 0.95, "ct′  (ct = x/β)", VERDE, 15, ancora="start", math_=True)
    s += testo(ox + L * 0.95, oy - L * b - 18, "x′  (ct = βx)", VERDE, 15, ancora="end", math_=True)
    s += testo(ox - 12, oy + 14, "O", dim=15, math_=True)
    return svg(400, 350, s)


# --------------------------------------- 3: crisi della fisica classica

def f5_spettro():
    regioni = [("raggi γ", 0, 130, "#6b7280"), ("raggi X", 130, 230, "#7c8594"), ("UV", 230, 290, "#8b93a1"),
               ("", 290, 330, None), ("IR", 330, 440, "#8b93a1"), ("onde radio", 440, 700, "#9aa3b2")]
    s = '<defs><linearGradient id="vis"><stop offset="0" stop-color="#7c3aed"/><stop offset=".25" stop-color="#2563eb"/><stop offset=".45" stop-color="#16a34a"/><stop offset=".62" stop-color="#eab308"/><stop offset=".8" stop-color="#f97316"/><stop offset="1" stop-color="#dc2626"/></linearGradient></defs>'
    for nome, a, b, col in regioni:
        x = 30 + a
        s += rett(x, 60, b - a, 44, GRIGIO, col or "url(#vis)", 0.75 if col else 1, 1.5)
        if nome:
            s += testo(x + (b - a) / 2, 82, nome, "#fff", 14, grassetto=True)
    s += testo(30 + 310, 120, "visibile", dim=13)
    s += linea(40, 30, 720, 30, BIANCO, 1.8, freccia=True) + testo(380, 18, "lunghezza d'onda λ crescente", dim=13)
    s += linea(720, 140, 40, 140, ARANCIO, 1.8, freccia=True) + testo(380, 156, "frequenza f crescente", ARANCIO, 13)
    return svg(760, 168, s)


def f5_cavita():
    def pannello(dx, emette):
        s = (f'<path d="M{dx + 245},{110} A100,100 0 1,0 {dx + 245},{190}" fill="none" stroke="{BIANCO}" '
             f'stroke-width="24"/>')
        pts = [(dx + 90, 80), (dx + 220, 120), (dx + 110, 210), (dx + 180, 70), (dx + 210, 200), (dx + 80, 150), (dx + 200, 100), (dx + 120, 90), (dx + 160, 220)]
        d = "M" + " L".join(f"{x},{y}" for x, y in pts)
        s += percorso(d, ROSSO, 1.4) + percorso("M" + " L".join(f"{x},{y + 10}" for x, y in reversed(pts)), ARANCIO, 1.4)
        if emette:
            s += linea(dx + 100, 145, dx + 330, 120, VERDE, 2.2, freccia=True) + linea(dx + 90, 160, dx + 330, 165, BLU, 2.2, freccia=True)
            s += testo(dx + 170, 270, "scaldato, emette radiazione non a caso", dim=13)
        else:
            s += linea(dx + 330, 120, dx + 130, 145, ROSSO, 2.2, freccia=True) + linea(dx + 330, 165, dx + 120, 150, ARANCIO, 2.2, freccia=True)
            s += testo(dx + 170, 270, "le onde entrano e restano intrappolate", dim=13)
        return s
    return svg(720, 290, pannello(0, False) + pannello(370, True))


def f5_fotoelettrico():
    s = rett(40, 170, 320, 30, ARANCIO, ARANCIO, 0.9) + testo(200, 216, "metallo", dim=13)
    s += ondina(70, 40, 190, 168, ROSSO, 5, 7) + testo(70, 28, "onda EM / fotone", ROSSO, 13, ancora="start")
    s += linea(192, 168, 320, 50, VERDE, 2.6, freccia=True) + testo(326, 40, "e⁻", VERDE, 17, ancora="start")
    return svg(400, 230, s)


def f5_compton():
    cx, cy = 200, 140
    s = linea(cx, cy, 420, cy, BIANCO, 1.4, "5 5")
    s += ondina(30, cy, cx - 12, cy, ROSSO, 5, 7) + testo(90, cy - 22, "f, λ", ROSSO, 16, math_=True)
    s += f'<circle cx="{cx}" cy="{cy}" r="11" fill="{VERDE}"/>' + testo(cx - 22, cy - 22, "e⁻", VERDE, 16)
    s += linea(cx, cy, cx + 110, cy - 90, VERDE, 2.6, freccia=True) + testo(cx + 122, cy - 98, "p⃗", VERDE, 17, math_=True, ancora="start")
    s += ondina(cx, cy + 12, cx + 70, cy + 140, ROSSO, 5, 6) + testo(cx + 90, cy + 140, "f′, λ′", ROSSO, 16, math_=True, ancora="start")
    s += arco_angolo(cx, cy, 36, -1.1, 0, ROSSO) + testo(cx + 52, cy + 26, "θ", ROSSO, 16, math_=True)
    return svg(440, 300, s)


# ------------------------------------- disegni aggiuntivi (circuiti, ecc.)

def solenoide_spire(x, y, w, h, n=9, colore=BIANCO):
    """Solenoide orizzontale: n spire (ellissi strette) tra x e x+w, centrato in y."""
    s = ""
    for k in range(n):
        cx = x + (k + 0.5) * w / n
        s += ellisse(cx, y, w / n * 0.75, h / 2, colore, 2)
    return s


def batteria(x, y, verticale=False, colore=BIANCO):
    """Simbolo del generatore: lineetta lunga (+) e corta (−) centrate in (x,y)."""
    if verticale:
        return (linea(x - 16, y - 4, x + 16, y - 4, colore, 2.5) + linea(x - 8, y + 4, x + 8, y + 4, colore, 4)
                + testo(x + 24, y - 8, "+", colore, 14) + testo(x + 24, y + 10, "−", colore, 14))
    return (linea(x - 4, y - 16, x - 4, y + 16, colore, 2.5) + linea(x + 4, y - 8, x + 4, y + 8, colore, 4)
            + testo(x - 12, y - 22, "+", colore, 14) + testo(x + 12, y - 22, "−", colore, 14))


def resistenza(x1, x2, y, colore=BIANCO, picchi=6):
    """Resistenza a zig-zag orizzontale tra x1 e x2."""
    passo = (x2 - x1) / (2 * picchi)
    d = f"M{x1},{y}"
    for k in range(2 * picchi):
        d += f" L{x1 + (k + 0.5) * passo:.1f},{y + (-7 if k % 2 == 0 else 7)}"
    d += f" L{x2},{y}"
    return percorso(d, colore, 2)


def resistenza_v(x, y1, y2, colore=BIANCO, picchi=6):
    passo = (y2 - y1) / (2 * picchi)
    d = f"M{x},{y1}"
    for k in range(2 * picchi):
        d += f" L{x + (-7 if k % 2 == 0 else 7)},{y1 + (k + 0.5) * passo:.1f}"
    d += f" L{x},{y2}"
    return percorso(d, colore, 2)


def amperometro(x, y, etichetta, colore=BIANCO, w=96, h=34):
    return rett(x - w / 2, y - h / 2, w, h, colore, "#1b1e26", 1, 2) + testo(x, y, etichetta, colore, 15, math_=True)


def circuito_rivelatore(x, y, etichetta="i = 0 A", colore=BIANCO, col_lab=BIANCO, frecce=False):
    """Primo circuito degli esperimenti di Faraday: amperometro in alto, solenoide in basso."""
    s = amperometro(x + 115, y, etichetta, colore)
    s += linea(x + 20, y, x + 67, y, colore, 2) + linea(x + 163, y, x + 210, y, colore, 2)
    s += linea(x + 20, y, x + 20, y + 110, colore, 2) + linea(x + 210, y, x + 210, y + 110, colore, 2)
    s += linea(x + 20, y + 110, x + 50, y + 110, colore, 2) + linea(x + 180, y + 110, x + 210, y + 110, colore, 2)
    s += solenoide_spire(x + 50, y + 110, 130, 54)
    if frecce:
        s += punta(x + 20, y + 60, 90, ARANCIO, 10) + punta(x + 210, y + 60, -90, ARANCIO, 10)
    return s


def magnete_orizzontale(x, y, w=110, h=30):
    return (rett(x, y - h / 2, w / 2, h, BLU, BLU, 0.85) + testo(x + w / 4, y, "N", "#fff", 14, grassetto=True)
            + rett(x + w / 2, y - h / 2, w / 2, h, ROSSO, ROSSO, 0.85) + testo(x + 3 * w / 4, y, "S", "#fff", 14, grassetto=True))


def linee_magnete(x, y, w=110):
    s = ""
    for h in (28, 52):
        s += percorso(f"M{x + w},{y} C{x + w + 10},{y - h} {x - 10},{y - h} {x},{y}", VERDE, 1.6)
        s += percorso(f"M{x + w},{y} C{x + w + 10},{y + h} {x - 10},{y + h} {x},{y}", VERDE, 1.6)
    return s


def omino(x, y, colore=BIANCO, opacita=1):
    """Omino stilizzato con i piedi in (x, y)."""
    return (f'<g opacity="{opacita}">'
            f'<circle cx="{x}" cy="{y - 58}" r="11" fill="none" stroke="{colore}" stroke-width="2"/>'
            + linea(x, y - 47, x, y - 22, colore, 2) + linea(x - 14, y - 38, x + 14, y - 38, colore, 2)
            + linea(x, y - 22, x - 10, y, colore, 2) + linea(x, y - 22, x + 10, y, colore, 2) + '</g>')


def specchio(cx, cy, lung, angolo, colore=BIANCO, spessore=12):
    return (f'<rect x="{cx - lung / 2}" y="{cy - spessore / 2}" width="{lung}" height="{spessore}" fill="none" '
            f'stroke="{colore}" stroke-width="2" transform="rotate({angolo} {cx} {cy})"/>')


def assi_piccoli(x, y, lx, ly, colore=BIANCO, ex="", ey="", spessore=2):
    s = linea(x, y, x + lx, y, colore, spessore, freccia=True) + linea(x, y, x, y - ly, colore, spessore, freccia=True)
    if ex:
        s += testo(x + lx + 12, y + 12, ex, colore, 15, math_=True)
    if ey:
        s += testo(x - 14, y - ly + 4, ey, colore, 15, math_=True)
    return s


def carrello(x, y, w=110, colore=ARANCIO):
    return (linea(x, y, x + w, y, colore, 3) + linea(x, y, x, y - 14, colore, 3) + linea(x + w, y, x + w, y - 14, colore, 3)
            + f'<circle cx="{x + 22}" cy="{y + 12}" r="11" fill="none" stroke="{colore}" stroke-width="2"/>'
            + f'<circle cx="{x + w - 22}" cy="{y + 12}" r="11" fill="none" stroke="{colore}" stroke-width="2"/>')


def vagone(x, y, w=210, h=100, colore=BIANCO, opacita=1):
    s = f'<g opacity="{opacita}">' + rett(x, y, w, h, colore)
    for cx in (x + 22, x + 46, x + w - 46, x + w - 22):
        s += f'<circle cx="{cx}" cy="{y + h + 12}" r="11" fill="none" stroke="{colore}" stroke-width="2"/>'
    return s + "</g>"


# ripasso

def f5_forza_filo():
    s = (f'<path d="M180,50 A110,110 0 0,0 180,270" fill="none" stroke="{BIANCO}" stroke-width="2.5"/>'
         f'<path d="M180,80 A80,80 0 0,0 180,240" fill="none" stroke="{BIANCO}" stroke-width="2.5"/>')
    s += rett(180, 50, 200, 30, ROSSO) + testo(280, 65, "N", BIANCO, 15) + rett(180, 240, 200, 30, BLU) + testo(280, 255, "S", BIANCO, 15)
    for x in range(200, 380, 28):
        s += linea(x, 84, x, 234, VERDE, 2, freccia=True)
    s += testo(398, 100, "B⃗", VERDE, 18, math_=True)
    s += percorso("M130,200 C130,160 140,160 160,160 L420,160 C440,160 450,160 450,200", ARANCIO, 2.5, "6 5")
    s += linea(160, 160, 420, 160, ARANCIO, 3) + linea(380, 140, 420, 140, ARANCIO, 2.5, freccia=True) + testo(432, 132, "i", ARANCIO, 17, math_=True)
    return svg(480, 300, s)


# elettromagnetismo: esperimenti di Faraday

def f5_faraday(n):
    if n == 1:
        s = circuito_rivelatore(10, 40) + magnete_orizzontale(280, 120) + linee_magnete(280, 120)
        s += testo(335, 190, "fermo", BIANCO, 14)
        s += circuito_rivelatore(440, 40, "i ≠ 0 A", ARANCIO, frecce=True) + magnete_orizzontale(710, 120) + linee_magnete(710, 120)
        s += linea(700, 100, 680, 100, ARANCIO, 2.5, freccia=True) + linea(822, 100, 842, 100, ARANCIO, 2.5, freccia=True)
        s += testo(765, 190, "in movimento", ARANCIO, 14)
        return svg(870, 210, s)

    def secondo(x, y, extra):
        t = batteria(x + 115, y) + linea(x + 20, y, x + 105, y, BIANCO, 2) + linea(x + 125, y, x + 210, y, BIANCO, 2)
        t += linea(x + 20, y, x + 20, y + 110, BIANCO, 2) + linea(x + 20, y + 110, x + 50, y + 110, BIANCO, 2)
        t += solenoide_spire(x + 50, y + 110, 130, 54) + linea(x + 180, y + 110, x + 210, y + 110, BIANCO, 2)
        if extra == "interruttore":
            t += linea(x + 210, y, x + 210, y + 40, BIANCO, 2) + linea(x + 210, y + 78, x + 210, y + 110, BIANCO, 2)
            t += linea(x + 210, y + 78, x + 230, y + 44, ROSSO, 2.5)
        elif extra == "resistenza":
            t += linea(x + 210, y, x + 210, y + 25, BIANCO, 2) + resistenza_v(x + 210, y + 25, y + 85) + linea(x + 210, y + 85, x + 210, y + 110, BIANCO, 2)
            t += linea(x + 190, y + 80, x + 232, y + 32, ROSSO, 1.8, freccia=True) + testo(x + 236, y + 56, pedice("R", "v"), BIANCO, 15, ancora="start", math_=True)
        else:
            t += linea(x + 210, y, x + 210, y + 110, BIANCO, 2)
        t += linea(x + 30, y + 110, x + 200, y + 110, VERDE, 1.8, freccia=True) + testo(x + 196, y + 132, "B⃗", VERDE, 15, math_=True)
        return t

    if n == 2:
        s = circuito_rivelatore(10, 40) + secondo(270, 40, "") + testo(385, 200, "fermo: i = 0 A nel primo", BIANCO, 13)
        s += circuito_rivelatore(560, 40, "i ≠ 0 A", ARANCIO, frecce=True) + secondo(820, 40, "")
        s += linea(808, 110, 788, 110, ARANCIO, 2.5, freccia=True) + linea(1042, 110, 1062, 110, ARANCIO, 2.5, freccia=True)
        s += testo(935, 200, "lo muovo: i ≠ 0 A nel primo", ARANCIO, 13)
        return svg(1080, 215, s)
    if n == 3:
        return svg(540, 200, circuito_rivelatore(10, 40) + secondo(280, 40, "interruttore"))
    return svg(560, 200, circuito_rivelatore(10, 40) + secondo(280, 40, "resistenza"))


def f5_conduttore():
    s = uscente(30, 70) + testo(30, 44, "B⃗", VERDE, 16, math_=True)
    s += rett(70, 40, 50, 180, BIANCO)
    for i, (dx, dy) in enumerate([(84, 60), (104, 82), (84, 104), (104, 126), (84, 150), (104, 172), (90, 200)]):
        s += carica(dx, dy, "+" if i % 2 == 0 else "−", ROSSO if i % 2 == 0 else BLU)
    s += testo(95, 244, "conduttore neutro", BIANCO, 13)
    s += uscente(250, 70) + testo(250, 44, "B⃗", VERDE, 16, math_=True)
    s += rett(290, 40, 50, 180, BIANCO)
    for x, y in [(305, 56), (325, 56), (305, 74), (325, 74)]:
        s += carica(x, y, "−", BLU)
    for x, y in [(305, 186), (325, 186), (305, 204), (325, 204)]:
        s += carica(x, y, "+", ROSSO)
    s += linea(340, 130, 410, 130, BIANCO, 2.5, freccia=True) + testo(398, 114, "v⃗", BIANCO, 16, math_=True)
    s += percorso("M440,50 C470,100 470,160 440,210", ARANCIO, 2.5, freccia=True) + testo(478, 130, "fem", ARANCIO, 15, ancora="start")
    s += testo(315, 244, "conduttore in moto", BIANCO, 13)
    return svg(530, 260, s)


def f5_barretta_stato(xr, etichetta):
    s = rett(xr + 50, 60, 520 - xr - 50, 140, ARANCIO, ARANCIO, 0.22, 0)
    s += linea(100, 60, 520, 60, ARANCIO, 3) + linea(100, 200, 520, 200, ARANCIO, 3) + linea(520, 60, 520, 200, ARANCIO, 3)
    s += rett(xr, 40, 50, 180, BIANCO, "#1b1e26", 1, 2)
    for x, y in [(xr + 15, 56), (xr + 35, 56), (xr + 15, 74), (xr + 35, 74)]:
        s += carica(x, y, "−", BLU)
    for x, y in [(xr + 15, 186), (xr + 35, 186), (xr + 15, 204), (xr + 35, 204)]:
        s += carica(x, y, "+", ROSSO)
    s += linea(xr + 50, 130, xr + 120, 130, BIANCO, 2.5, freccia=True) + testo(xr + 110, 114, "v⃗", BIANCO, 16, math_=True)
    s += uscente(40, 70) + testo(40, 42, "B⃗", VERDE, 16, math_=True)
    s += linea(555, 60, 555, 200, BIANCO, 1.5) + testo(572, 130, "ℓ", BIANCO, 17, math_=True)
    s += testo((xr + 50 + 520) / 2, 170, etichetta, ARANCIO, 15, math_=True)
    return svg(600, 240, s)


def f5_cariche_ritorno():
    s = uscente(40, 60) + testo(40, 34, "B⃗", VERDE, 16, math_=True)
    s += rett(90, 30, 50, 190, BIANCO)
    for x, y in [(105, 46), (125, 46), (105, 64), (125, 64)]:
        s += carica(x, y, "−", BLU)
    for x, y in [(105, 188), (125, 188), (105, 206), (125, 206)]:
        s += carica(x, y, "+", ROSSO)
    s += linea(140, 55, 360, 55, ARANCIO, 2.5) + linea(140, 196, 360, 196, ARANCIO, 2.5)
    s += carica(260, 55, "+", ROSSO) + linea(240, 40, 200, 40, ARANCIO, 2, freccia=True)
    s += carica(160, 120, "+", ROSSO) + linea(115, 90, 115, 150, ARANCIO, 2.5, freccia=True)
    s += carica(260, 196, "+", ROSSO) + linea(276, 212, 316, 212, ARANCIO, 2, freccia=True)
    return svg(380, 240, s)


def f5_piano_induzione():
    s = ""
    for k in range(9, 0, -1):
        s += ellisse(220, 250, 22 * k, 7 * k, "#c2410c", 2)
    s += ellisse(220, 250, 200, 62, BIANCO, 1.5)
    s += f'<path d="M120,70 L120,220 Q220,262 320,220 L320,70 Z" fill="#6b7280" fill-opacity="0.6" stroke="{BIANCO}" stroke-width="2"/>'
    s += ellisse(220, 70, 100, 26, BIANCO, 2, riemp="#2563eb", opacita=0.7)
    for x in (150, 185, 220, 255, 290):
        s += linea(x, 300, x, 150, VERDE, 2, freccia=True)
    s += testo(330, 170, "B⃗", VERDE, 17, math_=True, ancora="start")
    for x in (160, 220, 280):
        s += ellisse(x, 200, 18, 7, ROSSO, 2)
    s += testo(112, 192, "correnti indotte", ROSSO, 13, ancora="end")
    s += linea(400, 236, 470, 210, ARANCIO, 2.5, freccia=True) + linea(470, 250, 400, 270, ARANCIO, 2.5, freccia=True)
    s += testo(478, 210, "i", ARANCIO, 16, math_=True, ancora="start")
    return svg(520, 330, s)


def f5_alternatore_spira():
    def pannello(dx, alfa, etichetta):
        s = rett(dx + 10, 40, 22, 100, ROSSO, ROSSO, 0.85) + testo(dx + 21, 90, "N", "#fff", 13, grassetto=True)
        s += rett(dx + 168, 40, 22, 100, BLU, BLU, 0.85) + testo(dx + 179, 90, "S", "#fff", 13, grassetto=True)
        for y in (52, 72, 92, 112, 132):
            s += linea(dx + 36, y, dx + 164, y, VERDE, 1.6) + punta(dx + 120, y, 0, VERDE, 8)
        if alfa in (90, 270):
            s += rett(dx + 70, 48, 60, 84, BIANCO, "none", 1, 2.2)
        else:
            s += f'<path d="M{dx + 80},{132} L{dx + 80},{88} L{dx + 120},{48} L{dx + 120},{92} Z" fill="none" stroke="{BIANCO}" stroke-width="2.2"/>'
        s += linea(dx + 100, 132, dx + 100, 160, BIANCO, 2) + rett(dx + 40, 160, 120, 34, BIANCO)
        s += resistenza(dx + 75, dx + 125, 194)
        s += testo(dx + 100, 22, etichetta, ARANCIO, 15, math_=True)
        return s
    s = "".join(pannello(i * 210, a, f"α = {a}°") for i, a in enumerate([0, 90, 180, 270]))
    return svg(840, 215, s)


def f5_autoinduzione_circuiti():
    s = ""
    for dx, chiuso in [(20, False), (300, True)]:
        s += batteria(dx + 120, 40) + linea(dx + 20, 40, dx + 110, 40, BIANCO, 2) + linea(dx + 130, 40, dx + 220, 40, BIANCO, 2)
        s += linea(dx + 20, 40, dx + 20, 180, BIANCO, 2) + linea(dx + 220, 40, dx + 220, 180, BIANCO, 2)
        s += linea(dx + 20, 180, dx + 80, 180, BIANCO, 2) + linea(dx + 160, 180, dx + 220, 180, BIANCO, 2)
        if chiuso:
            s += linea(dx + 80, 180, dx + 160, 180, ROSSO, 2.5)
            s += punta(dx + 220, 110, 90, ROSSO, 11) + punta(dx + 20, 110, -90, ROSSO, 11) + testo(dx + 236, 100, "i", ROSSO, 16, math_=True)
            s += testo(dx + 120, 210, "chiuso: i circola", BIANCO, 13)
        else:
            s += linea(dx + 80, 180, dx + 150, 156, ROSSO, 2.5) + testo(dx + 120, 210, "aperto", BIANCO, 13)
    return svg(560, 225, s)


def f5_solenoide_generatore():
    s = ""
    for k in range(18):
        s += ellisse(90, 60 + k * 13, 40, 7, BIANCO, 1.8)
    s += linea(70, 300, 70, 30, VERDE, 2, freccia=True) + linea(110, 300, 110, 30, VERDE, 2, freccia=True)
    s += testo(56, 316, "B⃗", VERDE, 17, math_=True)
    s += linea(130, 50, 260, 50, BIANCO, 2) + linea(260, 50, 260, 150, BIANCO, 2) + batteria(260, 160, verticale=True)
    s += linea(260, 168, 260, 290, BIANCO, 2) + linea(130, 290, 260, 290, BIANCO, 2)
    s += punta(200, 50, 180, ARANCIO, 11) + punta(200, 290, 0, ARANCIO, 11)
    s += testo(200, 32, "i", ARANCIO, 16, math_=True) + testo(200, 312, "i", ARANCIO, 16, math_=True)
    return svg(320, 330, s)


def f5_circuito_rl():
    s = linea(60, 40, 120, 40, BIANCO, 2) + resistenza(120, 200, 40) + linea(200, 40, 260, 40, BIANCO, 2) + testo(160, 18, "R", BIANCO, 17, math_=True)
    s += linea(260, 40, 260, 70, BIANCO, 2)
    for k in range(8):
        s += ellisse(260, 78 + k * 12, 16, 6, BIANCO, 1.8)
    s += linea(260, 170, 260, 200, BIANCO, 2) + testo(290, 130, "L", BIANCO, 17, math_=True)
    s += linea(60, 200, 260, 200, BIANCO, 2) + linea(60, 40, 60, 110, BIANCO, 2) + batteria(60, 120, verticale=True)
    s += linea(60, 128, 60, 200, BIANCO, 2) + testo(30, 150, "fem°", BIANCO, 14)
    return svg(330, 225, s)


def f5_mutua():
    s = linea(40, 40, 90, 40, BIANCO, 2) + resistenza(90, 170, 40) + linea(170, 40, 220, 40, BIANCO, 2)
    s += linea(40, 40, 40, 110, BIANCO, 2) + batteria(40, 120, verticale=True) + linea(40, 128, 40, 180, BIANCO, 2)
    s += linea(40, 180, 220, 180, BIANCO, 2) + linea(220, 40, 220, 180, BIANCO, 2)
    s += punta(40, 160, 90, ARANCIO, 10) + testo(60, 205, pedice("i", "1"), ARANCIO, 15, math_=True)
    s += linea(280, 40, 330, 40, BIANCO, 2) + resistenza(330, 410, 40) + linea(410, 40, 460, 40, BIANCO, 2)
    s += linea(280, 40, 280, 180, BIANCO, 2) + linea(460, 40, 460, 180, BIANCO, 2)
    s += linea(280, 180, 322, 180, BIANCO, 2) + amperometro(370, 180, "AMP.") + linea(418, 180, 460, 180, BIANCO, 2)
    s += punta(460, 100, 90, ARANCIO, 10) + testo(478, 96, pedice("i", "2"), ARANCIO, 15, math_=True, ancora="start")
    return svg(520, 215, s)


def f5_e_indotto():
    def pannello(dx, aumenta):
        s = linea(dx + 160, 230, dx + 160, 20, VERDE, 2.5, freccia=True) + testo(dx + 176, 24, "B⃗", VERDE, 17, math_=True)
        s += ellisse(dx + 160, 110, 140, 46, ARANCIO, 2.5) + ellisse(dx + 160, 110, 80, 24, ARANCIO, 2.5)
        s += punta(dx + 160, 64, 0 if aumenta else 180, ARANCIO, 12) + testo(dx + 196, 52, "E⃗", ARANCIO, 16, math_=True)
        s += testo(dx + 110, 110, "ΔB⃗ ↑" if aumenta else "ΔB⃗ ↓", VERDE, 15, math_=True)
        if aumenta:
            s += linea(dx + 210, 70, dx + 210, 160, VIOLA, 2.5, freccia=True)
        else:
            s += linea(dx + 210, 160, dx + 210, 70, VIOLA, 2.5, freccia=True)
        s += testo(dx + 222, 180, "B generato da E,", VIOLA, 13, ancora="start")
        s += testo(dx + 222, 198, "si oppone a ΔB", VIOLA, 13, ancora="start")
        s += testo(dx + 110, 250, "B aumenta" if aumenta else "B diminuisce", VERDE, 15)
        return s
    return svg(720, 270, pannello(0, True) + pannello(370, False))


def f5_carica_oscillante():
    s = (f'<circle cx="80" cy="60" r="14" fill="none" stroke="{BIANCO}" stroke-width="2"/>'
         f'<circle cx="300" cy="60" r="14" fill="none" stroke="{BIANCO}" stroke-width="2" stroke-dasharray="4 3"/>')
    s += linea(100, 54, 280, 54, ARANCIO, 2.2, freccia=True) + linea(280, 66, 100, 66, ARANCIO, 2.2, freccia=True)
    s += testo(80, 96, "q", BIANCO, 16, math_=True)
    s += linea(80, 60, 420, 190, VERDE, 1.6, "5 4") + linea(300, 60, 420, 190, VERDE, 1.6, "5 4")
    s += linea(412, 182, 428, 198, VERDE, 2.5) + linea(412, 198, 428, 182, VERDE, 2.5)
    return svg(460, 220, s)


def f5_irradiamento():
    s = percorso("M40,90 L120,40 L250,40 L170,90 Z", BIANCO, 1.4, "4 4") + percorso("M40,210 L40,90 M170,90 L170,210 L40,210 M250,40 L250,160 L170,210", BIANCO, 1.4, "4 4")
    s += f'<path d="M100,90 L180,40 L180,160 L100,210 Z" fill="none" stroke="{BIANCO}" stroke-width="2.2"/>'
    s += testo(196, 40, "A", BIANCO, 16, math_=True)
    s += linea(140, 125, 140, 85, ROSSO, 2.5, freccia=True) + testo(152, 82, "E⃗", ROSSO, 15, math_=True, ancora="start")
    s += linea(140, 125, 108, 140, VERDE, 2.5, freccia=True) + testo(104, 158, "B⃗", VERDE, 15, math_=True)
    s += linea(440, 210, 150, 128, ARANCIO, 2.2, freccia=True) + punto(440, 210, ARANCIO, 5)
    return svg(470, 240, s)


# relatività

def f5_proiettile():
    s = rett(20, 60, 160, 20, BIANCO) + rett(20, 80, 160, 20, BIANCO) + rett(160, 50, 18, 12, BIANCO)
    s += percorso("M182,70 L236,52 L214,70 L256,78 L214,88 L236,104 L190,92", ROSSO, 2.2)
    s += percorso("M188,72 L222,60 L208,74 L236,78 L208,84 L222,96 L192,88", ARANCIO, 2)
    s += rett(380, 70, 16, 24, ARANCIO, "none", 1, 2.2) + percorso("M396,70 L440,70 Q470,82 440,94 L396,94", ARANCIO, 2.2)
    s += linea(390, 40, 470, 40, VERDE, 2.5, freccia=True) + testo(458, 24, "v⃗", VERDE, 16, math_=True)
    return svg(500, 120, s)


def f5_interferometro(perpendicolare):
    s = f'<circle cx="80" cy="260" r="46" fill="{ARANCIO}"/>' + testo(80, 262, "Sole", ROSSO, 14)
    s += linea(80, 214, 80, 30, BIANCO, 1.8, freccia=True) + linea(126, 260, 460, 260, BIANCO, 1.8, freccia=True)
    s += f'<circle cx="230" cy="150" r="18" fill="#2563eb"/><circle cx="226" cy="146" r="7" fill="#22c55e"/>' + testo(230, 184, "Terra", BIANCO, 12)
    s += linea(230, 132, 230, 50, BIANCO, 1.6, freccia=True) + linea(248, 150, 500, 150, BIANCO, 1.6, freccia=True)
    s += linea(330, 158, 330, 190, BIANCO, 2.2, freccia=True) + testo(346, 186, "v⃗", BIANCO, 15, math_=True, ancora="start")
    if not perpendicolare:
        s += specchio(380, 60, 110, 40) + testo(420, 46, "H", VERDE, 15)
        s += rett(330, 128, 90, 12, BIANCO) + testo(430, 134, "A", VERDE, 15, ancora="start")
        s += linea(368, 70, 368, 126, VERDE, 2.2, freccia=True)
        s += testo(470, 60, "AH = ℓ", BIANCO, 15, ancora="start", math_=True)
    else:
        s += specchio(310, 82, 110, 40) + testo(286, 100, "H", BIANCO, 15)
        s += rett(440, 30, 12, 110, BIANCO) + testo(466, 50, "B", BIANCO, 15, ancora="start")
        s += linea(320, 72, 436, 72, VERDE, 2.2, freccia=True) + testo(378, 58, "u⃗", VERDE, 15, math_=True)
        s += linea(320, 76, 436, 116, BLU, 2.2, freccia=True) + testo(374, 112, "c⃗", BLU, 15, math_=True)
        s += linea(446, 72, 446, 114, ROSSO, 2.2, freccia=True) + testo(462, 132, "v⃗", ROSSO, 15, math_=True, ancora="start")
        s += testo(500, 40, "HB = ℓ", BIANCO, 15, ancora="start", math_=True)
    return svg(580, 310, s)


def f5_simultaneita_laser():
    s = linea(60, 120, 520, 120, BIANCO, 2) + linea(60, 120, 60, 90, BIANCO, 2) + linea(520, 120, 520, 90, BIANCO, 2)
    s += rett(80, 82, 30, 12, BIANCO) + rett(470, 82, 30, 12, BIANCO)
    s += testo(95, 66, "laser", BIANCO, 12) + testo(485, 66, "laser", BIANCO, 12)
    s += linea(110, 88, 280, 88, ROSSO, 1.6, "4 3") + linea(470, 88, 300, 88, ROSSO, 1.6, "4 3")
    s += omino(290, 120)
    s += linea(95, 150, 290, 150, BIANCO, 1.4) + linea(290, 150, 485, 150, BIANCO, 1.4)
    for x in (95, 290, 485):
        s += linea(x, 144, x, 156, BIANCO, 1.4)
    s += testo(192, 168, "8 m", BIANCO, 14) + testo(388, 168, "8 m", BIANCO, 14)
    return svg(580, 180, s)


def f5_simultaneita_treno(moto):
    s = f'<circle cx="60" cy="200" r="26" fill="{ARANCIO}"/><circle cx="520" cy="200" r="26" fill="{ARANCIO}"/>'
    s += linea(40, 260, 540, 260, BIANCO, 1.4) + testo(170, 278, "10 m", BIANCO, 13) + testo(410, 278, "10 m", BIANCO, 13)
    s += omino(290, 250)
    s += ondina(86, 200, 270, 200, ARANCIO, 4, 9, False) + ondina(494, 200, 310, 200, ARANCIO, 4, 9, False)
    if not moto:
        s += vagone(185, 40) + omino(290, 140)
        s += ondina(80, 182, 270, 96, ARANCIO, 4, 9, False) + ondina(500, 182, 310, 96, ARANCIO, 4, 9, False)
    else:
        s += vagone(185, 40, opacita=0.35) + omino(290, 140, opacita=0.35)
        s += vagone(255, 40) + omino(360, 140)
        s += ondina(80, 182, 340, 96, ROSSO, 4, 10, False) + ondina(500, 182, 382, 96, ROSSO, 4, 6, False)
        s += linea(300, 20, 400, 20, VERDE, 2.5, freccia=True) + testo(352, 12, "v⃗", VERDE, 15, math_=True)
    return svg(580, 290, s)


def f5_contrazione_strada():
    s = linea(30, 100, 560, 100, BIANCO, 2) + carrello(60, 76, 90)
    s += linea(150, 70, 220, 70, VERDE, 2.5, freccia=True) + testo(206, 54, "v⃗", VERDE, 15, math_=True)
    s += linea(110, 94, 110, 106, BIANCO, 2) + linea(480, 94, 480, 106, BIANCO, 2)
    s += testo(110, 124, pedice("x", "1"), BIANCO, 15, math_=True) + testo(480, 124, pedice("x", "2"), BIANCO, 15, math_=True)
    s += percorso("M110,138 Q110,152 160,152 L280,152 Q295,152 295,166 Q295,152 310,152 L430,152 Q480,152 480,138", BIANCO, 1.8)
    s += testo(295, 186, "Δx", BIANCO, 16, math_=True)
    return svg(590, 200, s)


def f5_sistemi_v():
    s = assi_piccoli(30, 200, 170, 170, BIANCO) + testo(30, 18, "S", BIANCO, 15, math_=True)
    s += assi_piccoli(120, 130, 130, 110, BIANCO) + testo(120, 12, "S′", BIANCO, 15, math_=True)
    s += linea(120, 80, 200, 80, VERDE, 2.5, freccia=True) + testo(190, 64, "v⃗", VERDE, 15, math_=True)
    s += testo(290, 120, "=", BIANCO, 30)
    s += assi_piccoli(400, 160, 150, 150, BIANCO) + testo(384, 22, "S", BIANCO, 15, math_=True)
    s += assi_piccoli(510, 220, 150, 110, BIANCO) + testo(510, 104, "S′", BIANCO, 15, math_=True)
    s += linea(400, 150, 340, 150, VERDE, 2.5, freccia=True) + testo(348, 134, "−v⃗", VERDE, 15, math_=True)
    return svg(690, 240, s)


def f5_composizione(esempio):
    if not esempio:
        s = assi_piccoli(30, 200, 240, 180, BIANCO) + testo(30, 16, "S", BIANCO, 15, math_=True)
        s += assi_piccoli(70, 170, 170, 150, ARANCIO) + testo(78, 16, "S′", ARANCIO, 15, math_=True)
        s += linea(70, 60, 180, 60, VERDE, 2.5, freccia=True) + testo(170, 44, "v⃗", VERDE, 15, math_=True)
        s += punto(150, 110, BLU) + testo(142, 96, "P", BIANCO, 14, math_=True)
        s += linea(150, 110, 210, 110, BLU, 2.5, freccia=True) + testo(214, 96, "w⃗′", BLU, 15, math_=True)
        return svg(300, 230, s)
    s = assi_piccoli(30, 200, 200, 170, BIANCO) + assi_piccoli(110, 150, 150, 120, BIANCO)
    s += linea(110, 90, 50, 90, VERDE, 2.5, freccia=True) + testo(60, 74, "−v⃗", VERDE, 15, math_=True)
    s += punto(190, 60, BLU) + linea(190, 60, 260, 60, BLU, 2.5, freccia=True) + testo(250, 44, "w⃗", BLU, 15, math_=True)
    return svg(300, 230, s)


def f5_invariante():
    s = assi_piccoli(30, 230, 220, 200, BIANCO)
    k = 40
    s += linea(30, 230, 30 + 3 * k, 230 - 4 * k, ROSSO, 3, freccia=True) + testo(30 + 1.2 * k, 230 - 2.6 * k, "s⃗", ROSSO, 17, math_=True)
    s += linea(30 + 3 * k, 226, 30 + 3 * k, 234, BIANCO, 1.5) + linea(26, 230 - 4 * k, 34, 230 - 4 * k, BIANCO, 1.5)
    # sistema ruotato: asse x lungo la direzione (2,1)/√5
    ox, oy = 380, 230
    ux, uy = 2 / math.sqrt(5), 1 / math.sqrt(5)
    s += linea(ox, oy, ox + 230 * ux, oy - 230 * uy, BIANCO, 2, freccia=True)
    s += linea(ox, oy, ox - 200 * uy, oy - 200 * ux, BIANCO, 2, freccia=True)
    px, py = ox + 3 * k, oy - 4 * k
    s += linea(ox, oy, px, py, ROSSO, 3, freccia=True) + testo(ox + 0.9 * k - 16, oy - 2.2 * k, "s⃗", ROSSO, 17, math_=True)
    a = 3 * ux + 4 * uy
    fx, fy = ox + a * k * ux, oy - a * k * uy
    s += linea(px, py, fx, fy, BIANCO, 1.4, "4 3") + testo((px + fx) / 2 + 10, (py + fy) / 2, "a", BIANCO, 15, math_=True)
    b = -3 * uy + 4 * ux
    gx, gy = ox - b * k * uy, oy - b * k * ux
    s += linea(px, py, gx, gy, BIANCO, 1.4, "4 3") + testo((px + gx) / 2, (py + gy) / 2 - 12, "b", BIANCO, 15, math_=True)
    return svg(640, 250, s)


def f5_minkowski_base(ox=50, oy=290, L=260, b=0.35):
    s = assi_piccoli(ox, oy, L, L, BIANCO, "x", "ct")
    s += linea(ox, oy, ox + L * b * 0.95, oy - L * 0.95, VERDE, 2.4, freccia=True) + testo(ox + L * b + 6, oy - L * 0.95, "ct′", VERDE, 15, math_=True, ancora="start")
    s += linea(ox, oy, ox + L * 0.95, oy - L * b * 0.95, VERDE, 2.4, freccia=True) + testo(ox + L * 0.95, oy - L * b - 16, "x′", VERDE, 15, math_=True, ancora="end")
    s += testo(ox - 12, oy + 14, "O", BIANCO, 14, math_=True)
    return s


def f5_minkowski_eventi():
    ox, oy = 50, 230
    s = assi_piccoli(ox, oy, 280, 200, BIANCO, "x", "ct") + testo(ox - 12, oy + 14, "O", BIANCO, 14, math_=True)
    A, B, C = (110, 90), (240, 90), (240, 150)
    s += linea(ox, 90, 240, 90, ARANCIO, 1.4, "4 3") + linea(110, 90, 110, oy, ROSSO, 1.4, "4 3")
    s += linea(240, 90, 240, oy, ROSSO, 1.4, "4 3") + linea(ox, 150, 240, 150, VERDE, 1.4, "4 3")
    for (x, y), n in zip((A, B, C), "ABC"):
        s += punto(x, y, BIANCO, 4) + testo(x + 12, y - 12, n, BIANCO, 15, math_=True)
    return svg(360, 250, s)


def f5_minkowski_effetto(tipo):
    ox, oy, L, b = 50, 290, 260, 0.35
    s = f5_minkowski_base(ox, oy, L, b)
    P = (ox + 110, oy - 160)
    if tipo == "simultaneita":
        Q = (ox + 230, oy - 160)
        s += linea(ox, P[1], Q[0], Q[1], ROSSO, 1.4, "4 3")
        for (x, y), n, col in [(P, "P", ROSSO), (Q, "Q", VIOLA)]:
            s += linea(x, y, x, oy, col, 1.4, "4 3")
            # proiezione parallela all'asse x′ sull'asse ct′
            # intersezione della retta per (x,y) di pendenza b con l'asse ct′ (x = ox + b·(oy−y'))
            yy = (oy - y - b * (x - ox)) / (1 - b * b)
            ix, iy = ox + b * yy, oy - yy
            s += linea(x, y, ix, iy, BIANCO, 1.4, "4 3")
            s += punto(x, y, col, 4) + testo(x + 12, y - 12, n, col, 15, math_=True)
        return svg(360, 310, s)
    x, y = P
    s += linea(ox, y, x, y, ROSSO, 1.4, "4 3") + linea(x, y, x, oy, ROSSO, 1.4, "4 3") + punto(x, y, ROSSO, 4) + testo(x + 12, y - 12, "P", ROSSO, 15, math_=True)
    if tipo == "dilatazione":
        yy = (oy - y - b * (x - ox)) / (1 - b * b)
        ix, iy = ox + b * yy, oy - yy
        s += linea(x, y, ix, iy, VIOLA, 1.4, "4 3")
        s += linea(ox, oy, ox, y, ARANCIO, 4) + testo(ox - 14, (oy + y) / 2, pedice("Δt", "1"), ARANCIO, 14, math_=True, ancora="end")
        s += linea(ox, oy, ix, iy, BLU, 4) + testo(ix + 10, (oy + iy) / 2 + 30, pedice("Δt", "2"), BLU, 14, math_=True, ancora="start")
        s += testo(ox - 14, y, pedice("ct", "P"), ROSSO, 13, math_=True, ancora="end")
    else:
        # proiezione parallela all'asse ct′ sull'asse x′
        xx = ((x - ox) - b * (oy - y)) / (1 - b * b)
        jx, jy = ox + xx, oy - b * xx
        s += linea(x, y, jx, jy, VIOLA, 1.4, "4 3")
        s += linea(ox, oy, x, oy, ARANCIO, 4) + testo((ox + x) / 2, oy + 18, pedice("Δx", "1"), ARANCIO, 14, math_=True)
        s += linea(ox, oy, jx, jy, BLU, 4) + testo((ox + jx) / 2, (oy + jy) / 2 - 14, pedice("Δx", "2"), BLU, 14, math_=True)
    return svg(360, 310, s)


def f5_massa_energia(moto):
    if not moto:
        s = assi_piccoli(30, 60, 60, 50, BIANCO) + testo(20, 6, "S′", BIANCO, 14, math_=True, ancora="start")
        s += rett(140, 110, 110, 54, BIANCO) + testo(195, 137, "m", BIANCO, 17, math_=True)
        s += linea(195, 30, 195, 108, ROSSO, 2.2, freccia=True) + linea(195, 250, 195, 166, ROSSO, 2.2, freccia=True)
        s += testo(212, 30, "laser", ROSSO, 13, ancora="start") + testo(212, 250, "laser", ROSSO, 13, ancora="start")
        return svg(300, 270, s)
    s = linea(40, 30, 40, 250, BIANCO, 1.4, "4 3")
    s += rett(160, 112, 110, 54, BIANCO) + testo(215, 139, "m", BIANCO, 17, math_=True)
    s += linea(270, 139, 340, 139, BIANCO, 2.5, freccia=True) + testo(330, 122, "v⃗", BIANCO, 15, math_=True)
    s += linea(40, 30, 210, 110, ROSSO, 2.4, freccia=True) + linea(40, 250, 210, 168, ROSSO, 2.4, freccia=True)
    s += testo(100, 50, pedice("p⃗", "1"), ROSSO, 15, math_=True) + testo(100, 236, pedice("p⃗", "2"), ROSSO, 15, math_=True)
    # triangolo delle velocità
    s += linea(420, 60, 420, 200, BIANCO, 1.6) + linea(420, 200, 560, 200, BIANCO, 1.6) + linea(420, 60, 560, 200, BIANCO, 1.6)
    s += linea(420, 60, 500, 140, ROSSO, 2.5) + linea(420, 140, 500, 140, ROSSO, 1.4, "4 3")
    s += testo(470, 92, pedice("p", "1"), ROSSO, 14, math_=True) + testo(446, 154, pedice("p", "x"), ROSSO, 14, math_=True)
    s += testo(500, 222, "v", BIANCO, 15, math_=True) + testo(522, 120, "c", BIANCO, 15, math_=True)
    return svg(600, 270, s)


# crisi della fisica classica

def f5_particelle():
    s = ""
    for x, y in [(60, 90), (120, 50), (180, 90), (110, 120), (60, 170), (130, 190), (190, 160), (210, 220), (70, 230)]:
        s += f'<circle cx="{x}" cy="{y}" r="15" fill="none" stroke="{BIANCO}" stroke-width="2"/>'
        s += linea(x - 26, y - 4, x - 20, y + 4, BIANCO, 1.5) + linea(x - 22, y - 6, x - 16, y + 2, BIANCO, 1.5)
        s += linea(x + 20, y - 18, x + 24, y - 10, BIANCO, 1.5)
    return svg(250, 260, s)


def f5_compton_schemi():
    def pannello(dx, reale):
        s = rett(dx + 170, 30, 26, 130, ARANCIO, ARANCIO, 0.9)
        s += ondina(dx + 20, 95, dx + 168, 95, ROSSO, 5, 8) + testo(dx + 80, 74, "λ", ROSSO, 16, math_=True)
        s += testo(dx + 60, 120, "raggi X", ROSSO, 12)
        s += linea(dx + 196, 95, dx + 360, 95, BIANCO, 1.4, "5 4")
        if reale:
            s += linea(dx + 198, 95, dx + 300, 30, VERDE, 2.4, freccia=True) + testo(dx + 312, 26, "e⁻", VERDE, 15, ancora="start")
            s += ondina(dx + 198, 100, dx + 270, 170, ROSSO, 4, 5) + testo(dx + 262, 186, "?", ROSSO, 16)
            s += arco_angolo(dx + 198, 95, 34, -0.78, 0, ROSSO) + testo(dx + 246, 116, "θ", ROSSO, 15, math_=True)
            s += testo(dx + 190, 210, "cosa si osserva in realtà", BIANCO, 13)
        else:
            s += ondina(dx + 198, 100, dx + 270, 170, ROSSO, 4, 5) + testo(dx + 282, 170, "λ", ROSSO, 16, math_=True, ancora="start")
            s += testo(dx + 190, 210, "teoria classica", BIANCO, 13)
        return s
    return svg(760, 225, pannello(0, False) + pannello(390, True))


def f5_compton_picchi():
    s = ""
    for i, (ang, sep) in enumerate([(0, 0), (45, 14), (90, 34), (135, 52)]):
        dx = 20 + i * 180
        s += linea(dx, 140, dx + 160, 140, BIANCO, 1.6)
        x1 = dx + 50
        x2 = x1 + sep
        pts = []
        for k in range(161):
            x = dx + k
            y = 0
            if sep == 0:
                y = 95 * math.exp(-((x - x1) / 9) ** 2)
            else:
                h1 = 95 - i * 18
                y = h1 * math.exp(-((x - x1) / 9) ** 2) + (40 + i * 22) * math.exp(-((x - x2) / 11) ** 2)
            pts.append((x, 140 - y))
        s += percorso("M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in pts), ARANCIO, 2.2)
        s += linea(x1, 30, x1, 140, BIANCO, 1.2, "3 3") + testo(x1, 156, "λ", BIANCO, 14, math_=True)
        if sep:
            s += linea(x2, 30, x2, 140, BIANCO, 1.2, "3 3") + testo(x2 + 4, 156, "λ′", BIANCO, 14, math_=True)
        s += testo(dx + 80, 18, f"θ = {ang}°", BIANCO, 14, math_=True)
    return svg(740, 170, s)


def genera_fisica5_aggiunte():
    return {
        "forza-filo.svg": f5_forza_filo(),
        "faraday-1.svg": f5_faraday(1), "faraday-2.svg": f5_faraday(2),
        "faraday-3.svg": f5_faraday(3), "faraday-4.svg": f5_faraday(4),
        "conduttore-moto.svg": f5_conduttore(),
        "barretta-iniziale.svg": f5_barretta_stato(110, pedice("Φ", "in") + "(B⃗) = B " + pedice("S", "in")),
        "barretta-finale.svg": f5_barretta_stato(300, pedice("Φ", "fin") + "(B⃗) = B " + pedice("S", "fin")),
        "cariche-ritorno.svg": f5_cariche_ritorno(),
        "piano-induzione.svg": f5_piano_induzione(),
        "alternatore-spira.svg": f5_alternatore_spira(),
        "autoinduzione-circuiti.svg": f5_autoinduzione_circuiti(),
        "solenoide-generatore.svg": f5_solenoide_generatore(),
        "circuito-rl.svg": f5_circuito_rl(),
        "mutua-induzione.svg": f5_mutua(),
        "e-indotto.svg": f5_e_indotto(),
        "carica-oscillante.svg": f5_carica_oscillante(),
        "irradiamento.svg": f5_irradiamento(),
        "proiettile.svg": f5_proiettile(),
        "interferometro-parallelo.svg": f5_interferometro(False),
        "interferometro-perpendicolare.svg": f5_interferometro(True),
        "simultaneita-laser.svg": f5_simultaneita_laser(),
        "simultaneita-fermo.svg": f5_simultaneita_treno(False),
        "simultaneita-moto.svg": f5_simultaneita_treno(True),
        "contrazione-strada.svg": f5_contrazione_strada(),
        "sistemi-v.svg": f5_sistemi_v(),
        "composizione-velocita.svg": f5_composizione(False),
        "composizione-esempio.svg": f5_composizione(True),
        "invariante-2d.svg": f5_invariante(),
        "minkowski-eventi.svg": f5_minkowski_eventi(),
        "minkowski-dilatazione.svg": f5_minkowski_effetto("dilatazione"),
        "minkowski-contrazione.svg": f5_minkowski_effetto("contrazione"),
        "minkowski-simultaneita.svg": f5_minkowski_effetto("simultaneita"),
        "massa-energia-riposo.svg": f5_massa_energia(False),
        "massa-energia-moto.svg": f5_massa_energia(True),
        "particelle-vibranti.svg": f5_particelle(),
        "compton-schemi.svg": f5_compton_schemi(),
        "compton-picchi.svg": f5_compton_picchi(),
    }


def genera_fisica5():
    return {
        "magnete-taglio.svg": f5_magnete_taglio(),
        "filo-campo.svg": f5_filo_campo(),
        "spira-campo.svg": f5_spira(),
        "solenoide-campo.svg": f5_solenoide(),
        "due-fili.svg": f5_due_fili(),
        "circuitazione.svg": f5_circuitazione(),
        "moto-circolare.svg": f5_moto_circolare(),
        "selettore-velocita.svg": f5_selettore(),
        "barretta-binari.svg": f5_barretta(),
        "lenz.svg": f5_lenz(),
        "alternatore-grafico.svg": f5_alternatore(),
        "rl-carica.svg": f5_rl(True),
        "rl-scarica.svg": f5_rl(False),
        "maxwell-condensatore.svg": f5_maxwell_condensatore(),
        "onda-em.svg": f5_onda_em(),
        "malus.svg": f5_malus(),
        "treno-galileo.svg": f5_treno(),
        "dilatazione-tempi.svg": f5_dilatazione(),
        "cono-di-luce.svg": f5_cono(),
        "minkowski-assi.svg": f5_minkowski_assi(),
        "spettro-em.svg": f5_spettro(),
        "corpo-nero-cavita.svg": f5_cavita(),
        "effetto-fotoelettrico.svg": f5_fotoelettrico(),
        "effetto-compton.svg": f5_compton(),
    }

# ============================================ EQUAZIONI E DISEQUAZIONI

def arco_cerchio(pl, da, a, colore=ARANCIO, spessore=13, opacita=0.35):
    """Arco della circonferenza goniometrica da `da` ad `a` (verso antiorario),
    ripassato largo e trasparente: le soluzioni sulla circonferenza."""
    if a - da >= 2 * PI - 1e-6:
        return arco_cerchio(pl, da, da + PI, colore, spessore, opacita) + \
            arco_cerchio(pl, da + PI, a, colore, spessore, opacita)
    x1, y1 = pl.p(math.cos(da), math.sin(da))
    x2, y2 = pl.p(math.cos(a), math.sin(a))
    grande = 1 if (a - da) > PI else 0
    return (f'<path d="M{x1:.1f},{y1:.1f} A{pl.r},{pl.r} 0 {grande} 0 {x2:.1f},{y2:.1f}" fill="none" '
            f'stroke="{colore}" stroke-width="{spessore}" stroke-opacity="{opacita}" stroke-linecap="round"/>')


def raggio(pl, ang, colore, spessore=2.5, tratteggio=None, lung=1.0):
    return linea(pl.cx, pl.cy, *pl.p(lung * math.cos(ang), lung * math.sin(ang)), colore, spessore, tratteggio)


def sul_cerchio(pl, ang, k=1.0):
    return pl.p(k * math.cos(ang), k * math.sin(ang))


def orizzontale(pl, y, etichetta, colore=ARANCIO, da=-1.45, a=1.55, tratteggio=None):
    x1, yy = pl.p(da, y)
    x2, _ = pl.p(a, y)
    return linea(x1, yy, x2, yy, colore, 2.5, tratteggio) + testo(x2 + 8, yy, etichetta, colore, 16, ancora="start")


def verticale(pl, x, etichetta, colore=ARANCIO, da=-1.45, a=1.45, sopra=True):
    xx, y1 = pl.p(x, da)
    _, y2 = pl.p(x, a)
    lab = testo(xx + 6, y2 - 12, etichetta, colore, 16, ancora="start") if sopra else \
        testo(xx + 6, y1 + 14, etichetta, colore, 16, ancora="start")
    return linea(xx, y1, xx, y2, colore, 2.5) + lab


def eq_sin_punto(due_punti):
    pl = Piano(200, 210, 140)
    a = math.radians(40)
    px, py = sul_cerchio(pl, a)
    s = pl.assi() + pl.cerchio() + orizzontale(pl, math.sin(a), "y = m")
    s += raggio(pl, a, GRIGIO, 2, "5 4")
    s += linea(px, py, px, pl.cy, ROSSO, 3.5)
    s += arco_angolo(pl.cx, pl.cy, 34, 0, a, ROSSO)
    s += testo(pl.cx + 48, pl.cy - 13, "α", ROSSO, 17, math_=True)
    s += testo(px + 12, (py + pl.cy) / 2 + 8, "sin α", ROSSO, 16, ancora="start")
    s += punto(px, py, ARANCIO, 5) + testo(px + 4, py - 18, "P", ARANCIO, 17)
    if due_punti:
        q = PI - a
        qx, qy = sul_cerchio(pl, q)
        s += raggio(pl, q, VIOLA, 2.5, "5 4")
        s += arco_angolo(pl.cx, pl.cy, 22, 0, q, VIOLA, 1.8)
        s += testo(pl.cx - 22, pl.cy - 52, "π − α", VIOLA, 16, math_=True)
        s += punto(qx, qy, VIOLA, 5) + testo(qx - 6, qy - 18, "Q", VIOLA, 17)
    return svg(470, 420, s)


def eq_caso(funzione, caso):
    """I tre casi di sin x = m (retta orizzontale) e cos x = m (retta verticale)."""
    pl = Piano(160, 175, 90)
    s = pl.assi(0.25, etichette=False) + pl.cerchio()
    if caso == "sopra":
        s += orizzontale(pl, 1.5, "y = m", da=-1.5, a=1.5) if funzione == "sin" else \
            verticale(pl, 1.5, "x = m", da=-1.6, a=1.6)
    elif caso == "sotto":
        s += orizzontale(pl, -1.5, "y = m", da=-1.5, a=1.5) if funzione == "sin" else \
            verticale(pl, -1.5, "x = m", da=-1.6, a=1.6)
    else:
        a = math.radians(35)
        if funzione == "sin":
            s += orizzontale(pl, math.sin(a), "y = m", da=-1.4, a=1.4)
            s += raggio(pl, a, ROSSO) + raggio(pl, PI - a, VIOLA)
            s += arco_angolo(pl.cx, pl.cy, 24, 0, a, ROSSO)
            s += testo(pl.cx + 36, pl.cy - 10, "α", ROSSO, 15, math_=True)
            s += arco_angolo(pl.cx, pl.cy, 16, 0, PI - a, VIOLA, 1.6)
            s += testo(pl.cx - 50, pl.cy - 12, "π − α", VIOLA, 14, math_=True)
        else:
            s += verticale(pl, math.cos(a), "x = m", da=-1.4, a=1.4)
            s += raggio(pl, a, BLU) + raggio(pl, -a, VIOLA)
            s += arco_angolo(pl.cx, pl.cy, 26, 0, a, BLU)
            s += testo(pl.cx + 38, pl.cy - 10, "α", BLU, 15, math_=True)
            s += arco_angolo(pl.cx, pl.cy, 26, -a, 0, VIOLA)
            s += testo(pl.cx + 40, pl.cy + 13, "−α", VIOLA, 15, math_=True)
    return svg(370, 350, s)


def eq_sin_esempio(segno):
    pl = Piano(170, 150, 100)
    a = segno * PI / 6
    s = pl.assi(0.3, etichette=False) + pl.cerchio()
    s += orizzontale(pl, math.sin(a), "m = 1/2" if segno > 0 else "m = −1/2", da=-1.4, a=1.45)
    s += raggio(pl, a, ROSSO, 3)
    s += arco_angolo(pl.cx, pl.cy, 30, min(0, a), max(0, a), ROSSO)
    s += testo(pl.cx + 52, pl.cy - 10 * segno, "30°", ROSSO, 14)
    s += punto(*sul_cerchio(pl, a), ROSSO, 4)
    return svg(420, 300, s)


def eq_sin_arcsin():
    pl = Piano(170, 160, 110)
    a = math.asin(2 / 3)
    s = pl.assi(0.3, etichette=False) + pl.cerchio()
    s += orizzontale(pl, 2 / 3, "m = 2/3", da=-1.4, a=1.45)
    s += raggio(pl, a, ARANCIO, 3) + raggio(pl, PI - a, VIOLA, 3)
    s += arco_angolo(pl.cx, pl.cy, 34, 0, a, ARANCIO)
    s += testo(pl.cx + 58, pl.cy - 14, "41,8°", ARANCIO, 14)
    s += arco_angolo(pl.cx, pl.cy, 22, 0, PI - a, VIOLA, 1.8)
    s += testo(pl.cx + pl.r + 30, pl.cy - 44, "180° − 41,8°", VIOLA, 15, ancora="start")
    s += punto(*sul_cerchio(pl, a), ARANCIO, 4) + punto(*sul_cerchio(pl, PI - a), VIOLA, 4)
    return svg(430, 320, s)


def eq_cos_punto(due_punti):
    pl = Piano(200, 210, 140)
    a = math.radians(52)
    px, py = sul_cerchio(pl, a)
    s = pl.assi() + pl.cerchio()
    if due_punti:
        s += verticale(pl, math.cos(a), "x = m", sopra=False)
    s += raggio(pl, a, GRIGIO, 2, "5 4")
    s += linea(pl.cx, pl.cy, px, pl.cy, BLU, 3.5)
    s += arco_angolo(pl.cx, pl.cy, 34, 0, a, BLU)
    s += testo(pl.cx + 44, pl.cy - 18, "α", BLU, 17, math_=True)
    s += testo((pl.cx + px) / 2, pl.cy + 20, "cos α", BLU, 16)
    s += punto(px, py, ARANCIO, 5) + testo(px + 10, py - 18, "P", ARANCIO, 17)
    if due_punti:
        qx, qy = sul_cerchio(pl, -a)
        s += raggio(pl, -a, VIOLA, 2.5)
        s += arco_angolo(pl.cx, pl.cy, 24, -a, 0, VIOLA)
        s += testo(px + 26, pl.cy + 40, "−α", VIOLA, 17, math_=True)
        s += punto(qx, qy, VIOLA, 5) + testo(qx + 16, qy + 6, "Q", VIOLA, 17, ancora="start")
    return svg(470, 440, s)


def eq_tan_punto(due_punti):
    pl = Piano(210, 220, 130)
    a = math.radians(42)
    px, py = sul_cerchio(pl, a)
    tx, ty = pl.p(1, math.tan(a))
    s = pl.assi() + pl.cerchio()
    s += linea(pl.cx + pl.r, pl.cy + pl.r * 1.35, pl.cx + pl.r, pl.cy - pl.r * 1.35, VERDE, 2)
    da = PI + a if due_punti else 0
    if due_punti:
        s += linea(*sul_cerchio(pl, PI + a, 1.15), *pl.p(1.25, 1.25 * math.tan(a)), ARANCIO, 2.5)
    else:
        s += linea(pl.cx, pl.cy, tx, ty, ARANCIO, 2.5)
    s += linea(tx, pl.cy, tx, ty, VERDE, 4)
    s += arco_angolo(pl.cx, pl.cy, 30, 0, a, ARANCIO)
    s += testo(pl.cx + 42, pl.cy - 12, "α", ARANCIO, 17, math_=True)
    s += testo(tx + 14, (pl.cy + ty) / 2, "m = tan α" if due_punti else "tan α", VERDE, 16, ancora="start")
    s += punto(px, py, ARANCIO, 5) + testo(px - 20, py - 22, "P", ARANCIO, 17)
    if due_punti:
        qx, qy = sul_cerchio(pl, PI + a)
        s += arco_angolo(pl.cx, pl.cy, 20, 0, PI + a, VIOLA, 1.8)
        s += testo(pl.cx - 54, pl.cy - 26, "π + α", VIOLA, 16, math_=True)
        s += punto(qx, qy, VIOLA, 5) + testo(qx + 18, qy + 20, "Q", VIOLA, 17)
    return svg(470, 440, s)


def eq_lineare():
    pl = Piano(210, 200, 130)
    a, b = math.radians(55), math.radians(155)
    A, B = (math.cos(a), math.sin(a)), (math.cos(b), math.sin(b))
    dx, dy = A[0] - B[0], A[1] - B[1]
    s = pl.assi() + pl.cerchio()
    s += linea(*pl.p(B[0] - 0.45 * dx, B[1] - 0.45 * dy), *pl.p(A[0] + 0.4 * dx, A[1] + 0.4 * dy), ARANCIO, 2.5)
    s += raggio(pl, a, GRIGIO) + raggio(pl, b, GRIGIO)
    s += arco_angolo(pl.cx, pl.cy, 28, 0, a, ARANCIO)
    s += testo(pl.cx + 40, pl.cy - 16, "α", ARANCIO, 17, math_=True)
    s += arco_angolo(pl.cx, pl.cy, 16, 0, b, VIOLA, 1.6)
    s += testo(pl.cx - 32, pl.cy - 32, "β", VIOLA, 17, math_=True)
    s += punto(*pl.p(*A), ARANCIO, 5) + punto(*pl.p(*B), VIOLA, 5)
    x2, y2 = pl.p(A[0] + 0.4 * dx, A[1] + 0.4 * dy)
    s += testo(x2 - 6, y2 - 16, "a y + b x + c = 0", ARANCIO, 15, ancora="end", math_=True)
    return svg(440, 400, s)


def genera_equazioni():
    f = {
        "eqgonio-sin-punto.svg": eq_sin_punto(False),
        "eqgonio-sin-due-punti.svg": eq_sin_punto(True),
        "eqgonio-sin-m-maggiore.svg": eq_caso("sin", "sopra"),
        "eqgonio-sin-m-intermedio.svg": eq_caso("sin", "mezzo"),
        "eqgonio-sin-m-minore.svg": eq_caso("sin", "sotto"),
        "eqgonio-sin-30.svg": eq_sin_esempio(1),
        "eqgonio-sin-meno-30.svg": eq_sin_esempio(-1),
        "eqgonio-sin-arcsin.svg": eq_sin_arcsin(),
        "eqgonio-cos-punto.svg": eq_cos_punto(False),
        "eqgonio-cos-due-punti.svg": eq_cos_punto(True),
        "eqgonio-cos-m-maggiore.svg": eq_caso("cos", "sopra"),
        "eqgonio-cos-m-intermedio.svg": eq_caso("cos", "mezzo"),
        "eqgonio-cos-m-minore.svg": eq_caso("cos", "sotto"),
        "eqgonio-tan-punto.svg": eq_tan_punto(False),
        "eqgonio-tan-due-punti.svg": eq_tan_punto(True),
        "eqgonio-lineare.svg": eq_lineare(),
    }
    f["eqgonio-tan-grafico.svg"] = grafico(
        math.tan, -0.9, 3 * PI + 0.6, -3.2, 3.2, solido=(0, 3 * PI), colore=VERDE,
        tick_x=tick_pi_mezzi(6), nome="tan(x)", nome_pos=(210, 30),
        asintoti=(PI / 2, 3 * PI / 2, 5 * PI / 2), altezza=300)
    return f


# ------------------------------------------------------- disequazioni

def dis_sin_circonferenza():
    pl = Piano(190, 190, 130)
    s = pl.assi() + pl.cerchio()
    s += arco_cerchio(pl, PI / 6, 5 * PI / 6)
    s += orizzontale(pl, 0.5, "y = 1/2", da=-1.4, a=1.45, tratteggio="6 5")
    s += raggio(pl, PI / 6, VERDE) + raggio(pl, 5 * PI / 6, VIOLA)
    s += arco_angolo(pl.cx, pl.cy, 40, 0, PI / 6, VERDE)
    s += testo(pl.cx + 62, pl.cy - 12, "π/6", VERDE, 15)
    s += arco_angolo(pl.cx, pl.cy, 22, 0, 5 * PI / 6, VIOLA, 1.8)
    s += testo(pl.cx - 50, pl.cy - 44, "5π/6", VIOLA, 15)
    s += punto(*sul_cerchio(pl, PI / 6), VERDE, 5) + punto(*sul_cerchio(pl, 5 * PI / 6), VIOLA, 5)
    return svg(470, 380, s)


def dis_esempio_circonferenza(soluzione):
    pl = Piano(190, 180, 120)
    y = -math.sqrt(3) / 2
    s = pl.assi(0.3) + pl.cerchio()
    if soluzione:
        s += arco_cerchio(pl, -PI / 3, 4 * PI / 3)
        s += arco_angolo(pl.cx, pl.cy, 22, 0, 4 * PI / 3, VIOLA, 1.8)
        s += testo(pl.cx - 44, pl.cy - 34, "π + π/3", VIOLA, 14)
        s += arco_angolo(pl.cx, pl.cy, 34, -PI / 3, 0, VERDE)
        s += testo(pl.cx + 50, pl.cy + 22, "π/3", VERDE, 14)
    s += orizzontale(pl, y, "−√3/2", da=-1.3, a=1.35)
    s += raggio(pl, 4 * PI / 3, VIOLA) + raggio(pl, 5 * PI / 3, VERDE)
    s += punto(*sul_cerchio(pl, 4 * PI / 3), VIOLA, 5) + punto(*sul_cerchio(pl, 5 * PI / 3), VERDE, 5)
    s += testo(pl.cx + 14, pl.cy + pl.r + 14, "−1", dim=14, ancora="start")
    return svg(440, 360, s)


def dis_cos_circonferenza():
    pl = Piano(190, 215, 130)
    c = math.sqrt(2) / 2
    s = pl.assi() + pl.cerchio()
    s += arco_cerchio(pl, -PI / 4, PI / 4)
    s += verticale(pl, c, "x = √2/2", da=-1.35, a=1.35)
    s += raggio(pl, PI / 4, VERDE) + raggio(pl, -PI / 4, VIOLA)
    s += arco_angolo(pl.cx, pl.cy, 34, 0, PI / 4, VERDE)
    s += testo(pl.cx + 50, pl.cy - 16, "π/4", VERDE, 15)
    px, py = sul_cerchio(pl, PI / 4, 1.12)
    s += punto(*sul_cerchio(pl, PI / 4), VERDE, 5) + punto(*sul_cerchio(pl, -PI / 4), VIOLA, 5)
    qx, qy = sul_cerchio(pl, -PI / 4, 1.2)
    s += testo(qx + 4, qy, "7π/4", VIOLA, 15, ancora="start")
    return svg(460, 430, s)


def dis_cos_4x():
    pl = Piano(190, 180, 120)
    s = pl.assi() + pl.cerchio()
    s += arco_cerchio(pl, PI / 3, 5 * PI / 3)
    s += verticale(pl, 0.5, "t = 1/2", da=-1.3, a=1.3)
    s += raggio(pl, PI / 3, ARANCIO) + raggio(pl, 5 * PI / 3, ARANCIO)
    s += arco_angolo(pl.cx, pl.cy, 26, 0, PI / 3, ARANCIO)
    s += testo(pl.cx + 30, pl.cy - 40, "π/3", ARANCIO, 15, ancora="start")
    s += arco_angolo(pl.cx, pl.cy, 16, 0, 5 * PI / 3, ARANCIO, 1.6)
    qx, qy = sul_cerchio(pl, 1.15 * PI, 0.62)
    s += testo(qx, qy + 20, "5π/3", ARANCIO, 15)
    s += punto(*sul_cerchio(pl, PI / 3), ARANCIO, 5) + punto(*sul_cerchio(pl, 5 * PI / 3), ARANCIO, 5)
    return svg(440, 360, s)


def dis_lineare():
    pl = Piano(220, 200, 120)
    s = ""
    # semipiano X + Y ≥ −1 (sopra la retta), limitato alla figura
    pts = [pl.p(-1.75, 0.75), pl.p(-1.75, 1.45), pl.p(1.6, 1.45), pl.p(1.6, -1.45), pl.p(0.45, -1.45)]
    s += '<polygon points="' + " ".join(f"{x:.1f},{y:.1f}" for x, y in pts) + \
        f'" fill="{ARANCIO}" fill-opacity="0.13"/>'
    s += pl.assi(0.3, etichette=False) + pl.cerchio()
    s += testo(pl.cx + pl.r * 1.3 + 8, pl.cy + 14, "X", dim=17, math_=True)
    s += testo(pl.cx + 14, pl.cy - pl.r * 1.3 - 4, "Y", dim=17, math_=True)
    s += arco_cerchio(pl, -PI / 2, PI)
    s += linea(*pl.p(-1.75, 0.75), *pl.p(0.45, -1.45), ARANCIO, 2.5)
    s += testo(*pl.p(-1.55, 0.98), "X + Y = −1", ARANCIO, 15)
    for ang, t, dx, dy in [(0, "0", 14, -12), (PI / 2, "π/2", 22, -14), (PI, "π", -18, 16), (3 * PI / 2, "3π/2", -34, 16)]:
        x, y = sul_cerchio(pl, ang)
        s += testo(x + dx, y + dy, t, dim=15)
    s += punto(*pl.p(-1, 0), ARANCIO, 5) + punto(*pl.p(0, -1), ARANCIO, 5)
    return svg(460, 400, s)


def asse_intervalli(valori, larghezza=640, x0=150):
    """Posizioni (in pixel) di valori multipli di π su un asse da 0 a 2π."""
    scala = (larghezza - x0 - 40) / (2 * PI)
    return {v: x0 + v * scala for v in valori}


def dis_sistema():
    valori = [(0, "0"), (PI / 3, "π/3"), (PI / 2, "π/2"), (3 * PI / 2, "3π/2"), (5 * PI / 3, "5π/3"), (2 * PI, "2π")]
    X = asse_intervalli([v for v, _ in valori])
    s = ""
    for v, t in valori:
        s += linea(X[v], 34, X[v], 196, GRIGIO, 1.5) + testo(X[v], 20, t, dim=15)
    righe = [(70, ROSSO, "cos x ≥ 0", [(0, PI / 2), (3 * PI / 2, 2 * PI)]),
             (115, VERDE, "cos x ≤ 1/2", [(PI / 3, 5 * PI / 3)]),
             (170, GRIGIO, "soluzione", [(PI / 3, PI / 2), (3 * PI / 2, 5 * PI / 3)])]
    for y, col, t, tratti in righe:
        s += testo(16, y, t, col, 15, ancora="start")
        for a, b in tratti:
            s += linea(X[a], y, X[b], y, col, 3.5) + punto(X[a], y, col, 5) + punto(X[b], y, col, 5)
    return svg(640, 210, s)


def dis_raddoppio():
    valori = [(0, "0"), (PI / 2, "π/2"), (PI, "π"), (3 * PI / 2, "3π/2"), (2 * PI, "2π")]
    X = asse_intervalli([v for v, _ in valori], 600, 40)
    s = linea(X[0] - 10, 60, X[2 * PI] + 20, 60, GRIGIO, 1.5, freccia=True)
    for v, t in valori:
        s += linea(X[v], 52, X[v], 68, GRIGIO, 1.5) + testo(X[v], 30, t, dim=15)
    for a, b, ok in [(0, PI / 2, True), (PI / 2, PI, False), (PI, 3 * PI / 2, True), (3 * PI / 2, 2 * PI, False)]:
        if ok:
            s += linea(X[a], 60, X[b], 60, ARANCIO, 5)
        s += testo((X[a] + X[b]) / 2, 90, "SÌ" if ok else "NO", ARANCIO if ok else GRIGIO, 15, grassetto=True)
    return svg(600, 110, s)


def dis_segno():
    valori = [(0, "0"), (PI / 6, "π/6"), (PI / 2, "π/2"), (PI, "π"), (3 * PI / 2, "3π/2"), (11 * PI / 6, "11π/6"), (2 * PI, "2π")]
    X = asse_intervalli([v for v, _ in valori], 680, 80)
    s = ""
    for v, t in valori:
        s += linea(X[v], 36, X[v], 170, GRIGIO, 1.5) + testo(X[v], 20, t, dim=15)
    num = ["+", "+", "−", "+", "−", "−"]
    den = ["+", "−", "−", "−", "−", "+"]
    s += testo(20, 60, "N", ROSSO, 17, ancora="start", grassetto=True)
    s += testo(20, 110, "D", VERDE, 17, ancora="start", grassetto=True)
    for i in range(6):
        a, b = valori[i][0], valori[i + 1][0]
        xm = (X[a] + X[b]) / 2
        s += testo(xm, 60, num[i], ROSSO, 20) + testo(xm, 110, den[i], VERDE, 20)
        segno = "+" if num[i] == den[i] else "−"
        s += testo(xm, 196, segno, GRIGIO, 20)
        if segno == "−":
            s += f'<circle cx="{xm:.1f}" cy="196" r="15" fill="none" stroke="{ARANCIO}" stroke-width="2.5"/>'
    for v in (0, PI / 2, PI, 3 * PI / 2, 2 * PI):           # N = 0: valori accettati
        s += punto(X[v], 60, ROSSO, 5)
    for v in (PI / 6, 11 * PI / 6):                          # D = 0: valori esclusi
        s += f'<circle cx="{X[v]:.1f}" cy="110" r="5" fill="none" stroke="{VERDE}" stroke-width="2"/>'
    return svg(680, 220, s)


def genera_disequazioni():
    s3 = math.sqrt(3) / 2
    c2 = math.sqrt(2) / 2
    base = dict(xmin=-0.7, xmax=2 * PI + 1.0, solido=(0, 2 * PI), larghezza=560, altezza=260)
    f = {
        "disgonio-sin-circonferenza.svg": dis_sin_circonferenza(),
        "disgonio-esempio-circonferenza.svg": dis_esempio_circonferenza(False),
        "disgonio-esempio-circonferenza-sol.svg": dis_esempio_circonferenza(True),
        "disgonio-cos-circonferenza.svg": dis_cos_circonferenza(),
        "disgonio-cos-4x.svg": dis_cos_4x(),
        "disgonio-lineare.svg": dis_lineare(),
        "disgonio-sistema.svg": dis_sistema(),
        "disgonio-raddoppio.svg": dis_raddoppio(),
        "disgonio-segno.svg": dis_segno(),
    }
    f["disgonio-sin-grafico.svg"] = grafico(
        math.sin, ymin=-1.35, ymax=1.45, colore=ROSSO,
        tick_x=[(PI / 6, "π/6", VERDE), (5 * PI / 6, "5π/6", VIOLA),
                (3 * PI / 2, "3π/2", None), (2 * PI, "2π", None)],
        tick_y=[(1, "1"), (0.5, "1/2")], linee_y=[(0.5, ARANCIO)], evidenzia=[(PI / 6, 5 * PI / 6)],
        etichette=[(5.6, 0.68, "y = 1/2", ARANCIO)], **base)
    tick_es = [(PI / 2, "π/2", None), (PI, "π", None), (3 * PI / 2, "3π/2", None), (2 * PI, "2π", None)]
    et_es = [(4 * PI / 3, 0.35, "4π/3", VIOLA), (5 * PI / 3, 0.35, "5π/3", VERDE)]
    for nome, ev in [("disgonio-esempio-grafico.svg", ()),
                     ("disgonio-esempio-grafico-sol.svg", [(0, 4 * PI / 3), (5 * PI / 3, 2 * PI)])]:
        f[nome] = grafico(
            math.sin, ymin=-1.35, ymax=1.45, colore=ROSSO, tick_x=tick_es,
            tick_y=[(1, "1"), (-s3, "−√3/2")], linee_y=[(-s3, ARANCIO)],
            verticali=[(4 * PI / 3, VIOLA), (5 * PI / 3, VERDE)], evidenzia=ev, etichette=et_es, **base)
    f["disgonio-cos-grafico.svg"] = grafico(
        math.cos, ymin=-1.35, ymax=1.45, colore=BLU,
        tick_x=[(PI / 4, "π/4", VERDE), (PI, "π", None), (3 * PI / 2, "3π/2", None), (2 * PI, "2π", None)],
        tick_y=[(1, "1"), (c2, "√2/2")], linee_y=[(c2, ARANCIO)],
        verticali=[(PI / 4, VERDE), (7 * PI / 4, VIOLA)], evidenzia=[(0, PI / 4), (7 * PI / 4, 2 * PI)],
        etichette=[(7 * PI / 4, -0.3, "7π/4", VIOLA)], **base)
    f["disgonio-tan.svg"] = grafico(
        math.tan, -0.5, PI + 0.6, -3.0, 3.6, solido=(0, PI), colore=VERDE,
        tick_x=[(PI / 3, "π/3", None), (PI / 2, "π/2", None), (PI, "π", None)],
        tick_y=[(math.sqrt(3), "√3")], linee_y=[(math.sqrt(3), ARANCIO)], asintoti=(PI / 2,),
        evidenzia=[(PI / 3, PI / 2 - 0.12)], verticali=[(PI / 3, GRIGIO)],
        etichette=[(2.6, 2.05, "y = √3", ARANCIO)], larghezza=420, altezza=300)
    return f


# ================================================================ SUONO

def polilinea(punti, colore, spessore=2.2, tratteggio=None):
    return percorso("M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in punti), colore, spessore, tratteggio)


def suono_compressioni():
    """Strato d'aria con compressioni e rarefazioni, pressione e spostamento."""
    w, h = 620, 430
    x0, x1 = 110, 600
    lam = (x1 - x0) / 2.5
    k = 2 * PI / lam
    s = ""
    # particelle: posizione di riposo + spostamento s(x) = −s0 sin(kx) → compressioni dove cos(kx) = 1
    import random
    rnd = random.Random(3)
    for riga in range(9):
        y = 22 + riga * 8
        xr = x0
        while xr < x1:
            spost = -9 * math.sin(k * (xr - x0))
            xp = xr + spost
            if x0 <= xp <= x1:
                s += punto(xp, y + rnd.uniform(-2.5, 2.5), BLU, 1.8)
            xr += 7
    s += linea(x0, 98, x1, 98, GRIGIO, 1.5, freccia=True)
    s += testo(x1, 112, "direzione di propagazione", dim=13, ancora="end")
    # pressione: massima nelle compressioni (cos), spostamento sfasato di π/2 (sin)
    ass = [(185, "variazione", "di pressione", ROSSO, lambda x: math.cos(k * (x - x0))),
           (330, "spostamento", "dell'aria", VERDE, lambda x: -math.sin(k * (x - x0)))]
    for y0, t1, t2, col, f in ass:
        s += linea(x0, y0, x1 + 6, y0, freccia=True) + linea(x0, y0 + 52, x0, y0 - 54, freccia=True)
        s += testo(x0 - 10, y0 - 10, t1, dim=13, ancora="end") + testo(x0 - 10, y0 + 6, t2, dim=13, ancora="end")
        s += polilinea([(x, y0 - 38 * f(x)) for x in range(int(x0), int(x1) + 1, 3)], col, 2.4)
        s += testo(x1 + 4, y0 + 16, "x", dim=16, math_=True)
    for n in range(3):                                    # compressioni
        xc = x0 + n * lam
        s += linea(xc, 14, xc, 380, GRIGIO, 1, "4 4")
        s += testo(xc, 398, "compressione", ROSSO, 12)
    for n in range(2):                                    # rarefazioni
        xr = x0 + (n + 0.5) * lam
        s += linea(xr, 14, xr, 380, GRIGIO, 1, "2 5")
        s += testo(xr, 414, "rarefazione", BLU, 12)
    return svg(w, h, s)


def suono_velocita():
    dati = [("aria", 340, BLU), ("elio", 965, BLU), ("acqua", 1482, BLU), ("gomma vulc.", 60, ARANCIO),
            ("piombo", 1230, GRIGIO), ("bronzo", 3150, ARANCIO), ("nichel", 4970, VIOLA), ("ferro", 5130, GRIGIO)]
    w, x0, x1 = 560, 120, 520
    sc = (x1 - x0) / 5500
    s = ""
    for i, (nome, v, col) in enumerate(dati):
        y = 20 + i * 30
        s += testo(x0 - 8, y + 9, nome, dim=14, ancora="end")
        s += rett(x0, y, v * sc, 18, col, col, 0.75, 1)
        s += testo(x0 + v * sc + 6, y + 9, str(v), col, 13, ancora="start")
    yb = 20 + len(dati) * 30 + 6
    s += linea(x0, 12, x0, yb) + linea(x0, yb, x1 + 10, yb, freccia=True)
    for v in range(0, 5001, 1000):
        s += linea(x0 + v * sc, yb, x0 + v * sc, yb + 5) + testo(x0 + v * sc, yb + 17, str(v), dim=12)
    s += testo(x1 + 10, yb + 34, "v (m/s)", dim=13, ancora="end")
    return svg(w, yb + 44, s)


def suono_eco():
    w, h = 560, 200
    xp, xm, yb = 70, 500, 170
    s = omino(xp, yb, GRIGIO)
    s += rett(xm, 30, 14, yb - 30, GRIGIO, GRIGIO, 0.5, 1.5)
    for i in range(6):                                    # onda emessa (archi verso destra)
        x = xp + 50 + i * 62
        s += percorso(f"M{x:.0f},{yb - 120} Q{x + 18:.0f},{yb - 95} {x:.0f},{yb - 70}", ROSSO, 2)
    for i in range(5):                                    # onda riflessa (archi verso sinistra)
        x = xm - 30 - i * 66
        s += percorso(f"M{x:.0f},{yb - 62} Q{x - 18:.0f},{yb - 40} {x:.0f},{yb - 18}", BLU, 2)
    s += linea(xp + 60, yb - 128, xm - 20, yb - 128, ROSSO, 1.5, freccia=True)
    s += testo((xp + xm) / 2, yb - 140, "onda emessa", ROSSO, 13)
    s += linea(xm - 20, yb - 8, xp + 60, yb - 8, BLU, 1.5, freccia=True)
    s += testo((xp + xm) / 2 + 60, yb + 8, "onda riflessa", BLU, 13)
    s += testo(xm + 7, 20, "parete", dim=13)
    s += linea(xp, yb + 20, xm, yb + 20, GRIGIO, 1.2) + linea(xp, yb + 14, xp, yb + 26) + linea(xm, yb + 14, xm, yb + 26)
    s += testo((xp + xm) / 2, yb + 36, "d", dim=16, math_=True)
    return svg(w, h + 50, s)


def suono_rumore_suono():
    import random
    rnd = random.Random(7)
    w, h = 560, 150
    s = ""
    for dx, titolo, col in ((0, "rumore: onda non periodica", ARANCIO), (290, "suono: onda periodica", ROSSO)):
        x0, y0 = dx + 20, 85
        s += linea(x0, y0, x0 + 250, y0, freccia=True) + linea(x0, y0 + 55, x0, y0 - 60, freccia=True)
        s += testo(x0 + 252, y0 + 14, "t", dim=15, math_=True) + testo(x0 + 125, 12, titolo, col, 13)
        if dx == 0:
            pts = [(x0 + i * 3, y0 - rnd.uniform(-40, 40) * (0.5 + 0.5 * rnd.random())) for i in range(80)]
        else:
            per = 55
            f = lambda u: 0.8 * math.sin(2 * PI * u / per) + 0.45 * math.sin(4 * PI * u / per + 1)
            pts = [(x0 + u, y0 - 32 * f(u)) for u in range(0, 240, 2)]
        s += polilinea(pts, col, 2)
    return svg(w, h, s)


def suono_caratteristica(tipo):
    """Due onde a confronto: altezza (frequenza), intensità (ampiezza), timbro (forma)."""
    w, h = 300, 150
    s = ""
    righe = {
        "altezza": [("grave", lambda u: math.sin(2 * PI * u / 90), 30, BLU), ("acuto", lambda u: math.sin(2 * PI * u / 30), 30, ROSSO)],
        "intensita": [("debole", lambda u: math.sin(2 * PI * u / 55), 12, BLU), ("forte", lambda u: math.sin(2 * PI * u / 55), 30, ROSSO)],
        "timbro": [("diapason", lambda u: math.sin(2 * PI * u / 55), 26, BLU),
                   ("strumento", lambda u: 0.6 * math.sin(2 * PI * u / 55) + 0.35 * math.sin(6 * PI * u / 55 + 0.7)
                    + 0.25 * math.sin(4 * PI * u / 55), 30, ROSSO)],
    }[tipo]
    for i, (nome, f, amp, col) in enumerate(righe):
        y0 = 38 + i * 74
        s += linea(70, y0, w - 8, y0, GRIGIO, 1)
        s += testo(62, y0, nome, col, 13, ancora="end")
        s += polilinea([(70 + u, y0 - amp * f(u)) for u in range(0, w - 80, 2)], col, 2.2)
    return svg(w, h, s)


def suono_udibilita():
    w = 600
    x0, x1 = 110, 580
    lg = lambda f: x0 + (math.log10(f) - 0) / 6 * (x1 - x0)   # da 1 Hz a 10^6 Hz
    s = rett(x0, 10, lg(20) - x0, 130, GRIGIO, GRIGIO, 0.12, 0)
    s += rett(lg(20000), 10, x1 - lg(20000), 130, GRIGIO, GRIGIO, 0.12, 0)
    s += testo((x0 + lg(20)) / 2, 22, "infrasuoni", dim=13) + testo((lg(20000) + x1) / 2, 22, "ultrasuoni", dim=13)
    dati = [("uomo", 20, 20000, ROSSO), ("cane", 65, 45000, TEAL), ("pipistrello", 11, 120000, VIOLA)]
    for i, (nome, a, b, col) in enumerate(dati):
        y = 42 + i * 32
        s += rett(lg(a), y, lg(b) - lg(a), 16, col, col, 0.8, 1)
        s += testo(x0 - 8, y + 8, nome, col, 14, ancora="end")
        s += testo(lg(a) - 4, y + 8, f"{a}", col, 12, ancora="end") + testo(lg(b) + 4, y + 8, f"{b:,}".replace(",", "."), col, 12, ancora="start")
    yb = 150
    s += linea(x0, yb, x1 + 8, yb, freccia=True)
    for e in range(0, 7):
        s += linea(lg(10 ** e), yb - 4, lg(10 ** e), yb + 4) + testo(lg(10 ** e), yb + 18, "1" if e == 0 else f"10{'⁰¹²³⁴⁵⁶'[e]}", dim=13)
    s += testo(x1 + 8, yb + 36, "f (Hz)", dim=13, ancora="end")
    return svg(w, yb + 46, s)


def suono_pianoforte():
    note = ["do", "re", "mi", "fa", "sol", "la", "si", "do"]
    freq = [264, 297, 330, 352, 396, 440, 495, 528]
    rapporti = ["9/8", "10/9", "16/15", "9/8", "10/9", "9/8", "16/15"]
    w = 600
    x0, lt, yt, ht = 30, 67, 70, 170
    s = ""
    for i, nome in enumerate(note):
        x = x0 + i * lt
        s += rett(x, yt, lt, ht, GRIGIO, "#ffffff", 1, 1.5)
        s += testo(x + lt / 2, yt + ht - 34, nome, "#334155", 15, grassetto=True)
        s += testo(x + lt / 2, yt + ht - 14, f"{freq[i]} Hz", "#64748b", 12)
    for i in (0, 1, 3, 4, 5):                              # tasti neri
        x = x0 + (i + 1) * lt - 20
        s += rett(x, yt, 40, ht * 0.6, "#1e293b", "#1e293b", 1, 1)
    for i, r in enumerate(rapporti):                       # rapporti tra note vicine
        xa, xb = x0 + i * lt + lt / 2, x0 + (i + 1) * lt + lt / 2
        s += percorso(f"M{xa:.0f},{yt - 6} Q{(xa + xb) / 2:.0f},{yt - 30} {xb:.0f},{yt - 6}", ARANCIO, 1.6)
        s += testo((xa + xb) / 2, yt - 34, r, ARANCIO, 14, grassetto=True)
    yo = yt + ht + 22
    xa, xb = x0 + lt / 2, x0 + 7 * lt + lt / 2
    s += linea(xa, yo, xb, yo, VIOLA, 2) + linea(xa, yo - 6, xa, yo + 6, VIOLA, 2) + linea(xb, yo - 6, xb, yo + 6, VIOLA, 2)
    s += testo((xa + xb) / 2, yo + 18, "ottava: 528 Hz / 264 Hz = 2", VIOLA, 14, grassetto=True)
    return svg(w, yo + 34, s)


def suono_percezione(scala_log):
    """Sensazione sonora in funzione dell'intensità: asse I lineare (curva) o logaritmico (retta)."""
    w, h = 420, 270
    x0, y0, x1, y1 = 60, 220, 390, 25
    s = linea(x0, y0, x1 + 8, y0, freccia=True) + linea(x0, y0, x0, y1 - 8, freccia=True)
    s += testo(x0 + 10, y1 - 6, "sensazione", dim=13, ancora="start")
    if scala_log:
        s += polilinea([(x0, y0), (x1, y1 + 10)], ROSSO, 2.6)
        for e in range(0, 13, 2):
            x = x0 + e / 12 * (x1 - x0)
            s += linea(x, y0 - 4, x, y0 + 4) + testo(x, y0 + 18, f"10^{e - 12}" if False else ["10⁻¹²", "10⁻¹⁰", "10⁻⁸", "10⁻⁶", "10⁻⁴", "10⁻²", "1"][e // 2], dim=12)
        s += testo(x1 + 8, y0 + 34, "I (W/m²) — scala logaritmica", dim=12, ancora="end")
        s += testo(300, 160, "ogni fattore 10 di I", ROSSO, 13) + testo(300, 176, "aggiunge lo stesso «gradino»", ROSSO, 13)
    else:
        pts = [(x0 + u, y0 - (y0 - y1 - 10) * math.log10(1 + 999 * u / (x1 - x0)) / 3) for u in range(0, int(x1 - x0) + 1, 2)]
        s += polilinea(pts, ROSSO, 2.6)
        s += testo(x1 + 8, y0 + 20, "I (W/m²) — scala lineare", dim=12, ancora="end")
        s += testo(x0 + 70, 120, "piccoli aumenti di I", VERDE, 13, ancora="start") + testo(x0 + 70, 136, "si sentono molto", VERDE, 13, ancora="start")
        s += testo(x1 - 4, 76, "grandi aumenti di I", ARANCIO, 13, ancora="end") + testo(x1 - 4, 92, "si sentono poco", ARANCIO, 13, ancora="end")
    return svg(w, h, s)


def suono_decibel():
    w = 640
    x0, x1 = 50, 590
    X = lambda db: x0 + db / 180 * (x1 - x0)
    s = "<defs><linearGradient id='gdb' x1='0' x2='1'><stop offset='0' stop-color='#22c55e'/><stop offset='0.45' stop-color='#f59e0b'/><stop offset='0.75' stop-color='#ef4444'/><stop offset='1' stop-color='#991b1b'/></linearGradient></defs>"
    yb = 120
    s += f'<rect x="{x0}" y="{yb}" width="{x1 - x0}" height="16" rx="8" fill="url(#gdb)"/>'
    for db in range(0, 181, 20):
        s += linea(X(db), yb + 16, X(db), yb + 22) + testo(X(db), yb + 34, f"{db}", dim=12)
        s += testo(X(db), yb + 52, ["10⁻¹²", "10⁻¹⁰", "10⁻⁸", "10⁻⁶", "10⁻⁴", "10⁻²", "1", "10²", "10⁴", "10⁶"][db // 20], "#64748b", 11)
    s += testo(x1 + 12, yb + 34, "dB", dim=12, ancora="start")
    s += testo(x0 - 4, yb + 70, "I (W/m²)", "#64748b", 11, ancora="start")
    esempi = [(0, "soglia di udibilità", 1), (30, "bisbiglio", 0), (60, "conversazione", 1), (75, "traffico", 0),
              (85, "rischio se prolungato", 2), (100, "discoteca", 1), (130, "soglia del dolore", 0), (140, "aereo in decollo", 2)]
    alt = [92, 66, 40]
    for db, t, livello in esempi:
        col = ROSSO if db >= 85 else GRIGIO
        s += linea(X(db), yb, X(db), alt[livello] + 6, col, 1.2)
        s += testo(X(db), alt[livello], t, col, 12, ancora="start" if db == 0 else "middle")
    return svg(w, yb + 80, s)


def suono_battimenti():
    w, h = 600, 300
    x0, x1 = 64, 590
    f1, f2 = 1 / 26, 1 / 29
    s = ""
    for i, (f, col, nome) in enumerate(((lambda u: math.sin(2 * PI * f1 * u), BLU, "f₁"), (lambda u: math.sin(2 * PI * f2 * u), VIOLA, "f₂"))):
        y0 = 40 + i * 60
        s += linea(x0, y0, x1, y0, GRIGIO, 1) + testo(x0 - 6, y0, nome, col, 14, ancora="end")
        s += polilinea([(x0 + u, y0 - 18 * f(u)) for u in range(0, x1 - x0, 2)], col, 1.8)
    y0 = 220
    s += linea(x0, y0, x1, y0, GRIGIO, 1) + testo(x0 - 6, y0, "somma", ROSSO, 12, ancora="end")
    s += polilinea([(x0 + u, y0 - 30 * (math.sin(2 * PI * f1 * u) + math.sin(2 * PI * f2 * u))) for u in range(0, x1 - x0, 2)], ROSSO, 2)
    inv = lambda u: 60 * abs(math.cos(PI * (f1 - f2) * u))
    s += polilinea([(x0 + u, y0 - inv(u)) for u in range(0, x1 - x0, 3)], GRIGIO, 1.2, "4 4")
    s += polilinea([(x0 + u, y0 + inv(u)) for u in range(0, x1 - x0, 3)], GRIGIO, 1.2, "4 4")
    s += testo((x0 + x1) / 2, h - 8, "il volume cresce e cala con frequenza |f₁ − f₂|", GRIGIO, 13)
    return svg(w + 20, h, s)


def suono_doppler():
    w, h = 600, 330
    cy = 190
    v, vs = 1.0, 0.45
    s = ""
    xs_now = 360
    for n in range(1, 6):                                 # fronti emessi n periodi fa
        t = n * 34
        cx = xs_now - vs * t
        s += f'<circle cx="{cx:.1f}" cy="{cy}" r="{v * t:.1f}" fill="none" stroke="{BLU}" stroke-width="1.8"/>'
    s += rett(xs_now - 22, cy - 13, 44, 26, ROSSO, ROSSO, 0.85, 1)
    s += linea(xs_now + 26, cy, xs_now + 70, cy, ROSSO, 2.5, freccia=True)
    s += testo(xs_now + 52, cy - 14, pedice("v", "s"), ROSSO, 15, math_=True)
    s += omino(585, cy + 70, GRIGIO) + omino(28, cy + 70, GRIGIO)
    s += testo(596, cy + 92, "suono più acuto", ROSSO, 13, ancora="end") + testo(10, cy + 92, "suono più grave", BLU, 13, ancora="start")
    s += testo(500, 14, "davanti: fronti ravvicinati, λ minore", ROSSO, 13) + testo(110, 14, "dietro: fronti distanziati, λ maggiore", BLU, 13)
    return svg(w + 10, h + 10, s)


def suono_onda_urto():
    w, h = 600, 260
    cy = 130
    xs = 540
    vs, v = 2.0, 1.0
    s = ""
    for n in range(1, 6):
        t = n * 45
        cx = xs - vs * t
        r = v * t
        s += f'<circle cx="{cx:.1f}" cy="{cy}" r="{r:.1f}" fill="none" stroke="{BLU}" stroke-width="1.6" stroke-dasharray="5 4"/>'
        s += punto(cx, cy, BLU, 3)
    seno = v / vs
    lung = 520
    dx = lung * math.sqrt(1 - seno ** 2)
    s += polilinea([(xs - dx, cy - lung * seno), (xs, cy), (xs - dx, cy + lung * seno)], ARANCIO, 2.6)
    s += rett(xs - 18, cy - 8, 36, 16, ROSSO, ROSSO, 0.85, 1)
    s += linea(xs + 22, cy, xs + 52, cy, ROSSO, 2.5, freccia=True)
    s += testo(xs + 4, cy - 22, pedice("v", "s") + " &gt; v", ROSSO, 15, math_=True)
    s += testo(150, 24, "onda d'urto (cono)", ARANCIO, 14)
    return svg(w, h, s)


def genera_suono():
    return {
        "suono-compressioni.svg": suono_compressioni(),
        "suono-velocita.svg": suono_velocita(),
        "suono-eco.svg": suono_eco(),
        "suono-rumore-suono.svg": suono_rumore_suono(),
        "suono-altezza.svg": suono_caratteristica("altezza"),
        "suono-intensita.svg": suono_caratteristica("intensita"),
        "suono-timbro.svg": suono_caratteristica("timbro"),
        "suono-udibilita.svg": suono_udibilita(),
        "suono-pianoforte.svg": suono_pianoforte(),
        "suono-percezione-lineare.svg": suono_percezione(False),
        "suono-percezione-log.svg": suono_percezione(True),
        "suono-decibel.svg": suono_decibel(),
        "suono-battimenti.svg": suono_battimenti(),
        "suono-doppler.svg": suono_doppler(),
        "suono-onda-urto.svg": suono_onda_urto(),
    }


# ============================================================== DERIVATE

def piano_xy(xmin, xmax, ymin, ymax, w=340, h=270, ey="f(x)", mx=34, my=24):
    """Assi cartesiani: restituisce la funzione P(x, y) -> pixel e il disegno degli assi."""
    sx = (w - 2 * mx) / (xmax - xmin)
    sy = (h - 2 * my) / (ymax - ymin)
    P = lambda x, y: (mx + (x - xmin) * sx, h - my - (y - ymin) * sy)
    x0, y0 = P(0, 0)
    s = linea(mx - 14, y0, w - mx + 14, y0, freccia=True) + linea(x0, h - 6, x0, 8, freccia=True)
    s += testo(w - mx + 16, y0 + 15, "x", dim=17, math_=True)
    s += testo(x0 + 8, 14, ey, dim=16, ancora="start", math_=True)
    return P, s


def curva_xy(P, f, a, b, colore, ymin=-1e9, ymax=1e9, n=300, spessore=2.6):
    pts = []
    for i in range(n + 1):
        x = a + (b - a) * i / n
        y = f(x)
        if ymin <= y <= ymax:
            pts.append(P(x, y))
    return polilinea(pts, colore, spessore)


def der_tangente_seno():
    w, h = 560, 300
    a = 2.2
    P, s = piano_xy(-7.2, 7.4, -2.1, 2.5, w, h, "y")
    s += curva_xy(P, math.sin, -7.2, 7.4, ROSSO)
    m, q = math.cos(a), math.sin(a) - math.cos(a) * a
    s += curva_xy(P, lambda x: m * x + q, 0.1, 5.1, BLU, n=2)
    s += punto(*P(a, math.sin(a)), BLU, 5)
    s += testo(*P(-4.7, 1.4), "y = sin(x)", ROSSO, 15, math_=True)
    s += testo(*P(3.35, 2.1), "y = mx + q", BLU, 15, math_=True)
    return svg(w, h, s)


def der_secante():
    w, h = 600, 420
    f = lambda x: 3 * math.sin(0.62 * (x - 1))
    df = lambda x: 3 * 0.62 * math.cos(0.62 * (x - 1))
    x0, xq = 2.2, 3.25
    P, s = piano_xy(-1.7, 6.5, -3.6, 4.4, w, h, "y", mx=32, my=20)
    p, q = P(x0, f(x0)), P(xq, f(xq))
    ax0, ay0 = P(0, 0)
    # linee tratteggiate verso gli assi
    for xx in (x0, xq):
        px, py = P(xx, f(xx))
        s += linea(px, py, px, ay0, GRIGIO, 1.4, "5 4") + linea(px, py, ax0, py, GRIGIO, 1.4, "5 4")
    s += curva_xy(P, f, -1.7, 6.2, ROSSO)
    # tangente in P (blu) e secante PQ (arancione)
    s += curva_xy(P, lambda x: f(x0) + df(x0) * (x - x0), 0.2, 3.65, BLU, n=2)
    mq = (f(xq) - f(x0)) / (xq - x0)
    s += curva_xy(P, lambda x: f(x0) + mq * (x - x0), 0.6, 4.5, ARANCIO, n=2)
    # cateti h e f(x0+h) − f(x0)
    s += linea(p[0], p[1], q[0], p[1], VERDE, 5) + linea(q[0], p[1], q[0], q[1], VERDE, 5)
    s += punto(*p, BLU, 5) + punto(*q, ARANCIO, 5)
    s += testo(p[0] - 14, p[1] - 14, "P", BLU, 17) + testo(q[0] + 15, q[1] + 15, "Q", ARANCIO, 17)
    s += testo(ax0 - 8, p[1], "f(x₀)", dim=15, ancora="end", math_=True)
    s += testo(ax0 - 8, q[1], "f(x₀ + h)", dim=15, ancora="end", math_=True)
    s += testo(p[0], ay0 + 18, "x₀", dim=15, math_=True) + testo(q[0], ay0 + 18, "x₀ + h", dim=15, math_=True)
    s += testo(*P(3.2, 4.1), "retta tangente", BLU, 15, ancora="end")
    s += testo(*P(4.55, 3.9), "retta PQ", ARANCIO, 15, ancora="start")
    s += testo(*P(6.5, 3.2), "f(x₀ + h) − f(x₀)", VERDE, 15, ancora="end", math_=True)
    s += linea(*P(5.3, 3.0), q[0] + 8, (p[1] + q[1]) / 2, VERDE, 1.4, freccia=True)
    s += testo((p[0] + q[0]) / 2, p[1] + 16, "h", VERDE, 16, math_=True)
    return svg(w, h, s)


def cerchietto(x, y, colore, r=5):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="none" stroke="{colore}" stroke-width="2.2"/>'


def der_angoloso(derivata):
    if derivata:
        P, s = piano_xy(-1.4, 5.2, -0.6, 3, ey="f ′(x)")
        s += linea(*P(-1.4, 2), *P(2, 2), ROSSO, 2.6) + linea(*P(2, 1), *P(5.2, 1), ROSSO, 2.6)
        s += linea(*P(2, 1), *P(2, 0), GRIGIO, 1.4, "5 4") + linea(*P(2, 1), *P(0, 1), GRIGIO, 1.4, "5 4")
        s += cerchietto(*P(2, 2), ROSSO) + cerchietto(*P(2, 1), ROSSO)
        for y, t in ((2, "2"), (1, "1")):
            x, yy = P(0, y)
            s += testo(x - 8, yy - (14 if y == 2 else 0), t, dim=15, ancora="end")
    else:
        f = lambda x: 1.5 + (2 * (x - 2) if x < 2 else x - 2)
        P, s = piano_xy(-1, 5.2, -1.3, 4.6)
        s += linea(*P(2, 1.5), *P(2, 0), GRIGIO, 1.4, "5 4") + linea(*P(2, 1.5), *P(0, 1.5), GRIGIO, 1.4, "5 4")
        s += curva_xy(P, f, 0.3, 4.8, ARANCIO)
        s += punto(*P(2, 1.5), ARANCIO, 4.5)
        x, yy = P(0, 1.5)
        s += testo(x - 8, yy, "3/2", dim=15, ancora="end")
    x, yy = P(2, 0)
    s += testo(x, yy + 17, "2", dim=15)
    return svg(340, 270, s)


# forme d'esempio con tangente verticale in x = 0
_f_cuspide = lambda x: 0.6 + 1.4 * math.exp(-1.3 * math.sqrt(abs(x)))
_df_cuspide = lambda x: -math.copysign(1, x) * 1.4 * 1.3 * math.exp(-1.3 * math.sqrt(abs(x))) / (2 * math.sqrt(abs(x)))
_f_flesso = lambda x: 2 + math.copysign(1, x) * 1.3 * (1 - math.exp(-1.3 * math.sqrt(abs(x))))
_df_flesso = lambda x: 1.3 * 1.3 * math.exp(-1.3 * math.sqrt(abs(x))) / (2 * math.sqrt(abs(x)))


def der_verticale(f, df, derivata, ymin_f=-0.5, ymax_f=3.6):
    if derivata:
        y_min = -4 if df(0.5) < 0 else -0.8
        P, s = piano_xy(-5, 5, y_min, 4, ey="f ′(x)")
        s += curva_xy(P, df, -5, -0.003, ROSSO, y_min, 4, n=800)
        s += curva_xy(P, df, 0.003, 5, ROSSO, y_min, 4, n=800)
    else:
        P, s = piano_xy(-5, 5, ymin_f, ymax_f)
        s += curva_xy(P, f, -5, 5, ARANCIO, n=800)
        s += punto(*P(0, f(0)), ARANCIO, 4.5)
        x, yy = P(0, f(0))
        s += testo(x - 10, yy - 2, "2", dim=15, ancora="end")
    return svg(340, 270, s)


def genera_derivate():
    return {
        "derivate-tangente-seno.svg": der_tangente_seno(),
        "derivate-secante.svg": der_secante(),
        "derivate-angoloso-derivata.svg": der_angoloso(True),
        "derivate-angoloso-funzione.svg": der_angoloso(False),
        "derivate-cuspide-derivata.svg": der_verticale(_f_cuspide, _df_cuspide, True),
        "derivate-cuspide-funzione.svg": der_verticale(_f_cuspide, _df_cuspide, False),
        "derivate-flesso-derivata.svg": der_verticale(_f_flesso, _df_flesso, True),
        "derivate-flesso-funzione.svg": der_verticale(_f_flesso, _df_flesso, False),
    }


# ================================================================== LUCE

AZZURRO_MEZZO = "#3b82f6"


def quadratino(px, py, u, v, lato=11, colore=GRIGIO):
    """Segno di angolo retto in (px, py) tra le direzioni u e v (vettori unitari, coordinate schermo)."""
    a = (px + lato * u[0], py + lato * u[1])
    b = (px + lato * (u[0] + v[0]), py + lato * (u[1] + v[1]))
    c = (px + lato * v[0], py + lato * v[1])
    return polilinea([a, b, c], colore, 1.5)


def raggio_freccia(x1, y1, x2, y2, colore, spessore=2.6, frazione=0.55):
    """Raggio luminoso da (x1,y1) a (x2,y2) con la punta di freccia a metà."""
    xm, ym = x1 + (x2 - x1) * frazione, y1 + (y2 - y1) * frazione
    return linea(x1, y1, xm, ym, colore, spessore, freccia=True) + linea(xm, ym, x2, y2, colore, spessore)


def mezzo(x, y, w, h, colore=AZZURRO_MEZZO, opacita=0.13):
    return rett(x, y, w, h, colore, colore, opacita, 0)


def luce_riflessione():
    w, h = 440, 270
    ix, iy = 220, 210
    a = math.radians(40)
    L = 165
    s = rett(40, iy, 360, 22, GRIGIO, GRIGIO, 0.25, 0) + linea(40, iy, 400, iy, GRIGIO, 2.5)
    s += linea(ix, iy, ix, iy - 175, GRIGIO, 1.4, "6 5")
    s += raggio_freccia(ix - L * math.sin(a), iy - L * math.cos(a), ix, iy, ARANCIO)
    s += linea(ix, iy, ix + L * math.sin(a), iy - L * math.cos(a), ARANCIO, 2.6, freccia=True)
    s += arco_angolo(ix, iy, 46, PI / 2, PI / 2 + a, ROSSO) + arco_angolo(ix, iy, 46, PI / 2 - a, PI / 2, BLU)
    s += testo(ix - 24, iy - 64, "î", ROSSO, 18, math_=True) + testo(ix + 24, iy - 64, "r̂", BLU, 18, math_=True)
    s += testo(ix - L * math.sin(a) - 6, iy - L * math.cos(a) - 14, "raggio incidente", ARANCIO, 14)
    s += testo(ix + L * math.sin(a) + 6, iy - L * math.cos(a) - 14, "raggio riflesso", ARANCIO, 14)
    s += testo(ix, iy - 186, "perpendicolare", GRIGIO, 13)
    s += testo(395, iy + 13, "specchio", GRIGIO, 13, ancora="end")
    return svg(w, h, s)


def luce_rifrazione():
    w, h = 460, 330
    ix, iy = 230, 160
    n1, n2 = 1.0, 1.5
    a = math.radians(45)
    r = math.asin(n1 / n2 * math.sin(a))
    L = 150
    s = mezzo(30, iy, 400, 150) + linea(30, iy, 430, iy, GRIGIO, 2)
    s += linea(ix, iy - 145, ix, iy + 145, GRIGIO, 1.4, "6 5")
    s += raggio_freccia(ix - L * math.sin(a), iy - L * math.cos(a), ix, iy, ARANCIO)
    s += linea(ix, iy, ix + L * 0.8 * math.sin(a), iy - L * 0.8 * math.cos(a), ARANCIO, 1.6, freccia=True)
    s += linea(ix, iy, ix + L * math.sin(r), iy + L * math.cos(r), ARANCIO, 2.6, freccia=True)
    s += arco_angolo(ix, iy, 46, PI / 2, PI / 2 + a, ROSSO)
    s += arco_angolo(ix, iy, 52, -PI / 2, -PI / 2 + r, BLU)
    s += testo(ix - 24, iy - 64, "î", ROSSO, 18, math_=True) + testo(ix + 22, iy + 72, "r̂", BLU, 18, math_=True)
    s += testo(46, iy - 20, pedice("n", "1"), dim=17, ancora="start", math_=True)
    s += testo(46, iy + 26, pedice("n", "2") + " &gt; " + pedice("n", "1"), dim=17, ancora="start", math_=True)
    s += testo(ix - L * math.sin(a) - 4, iy - L * math.cos(a) - 14, "raggio incidente", ARANCIO, 14)
    s += testo(ix + L * 0.8 * math.sin(a) + 8, iy - L * 0.8 * math.cos(a) - 14, "raggio riflesso", ARANCIO, 14)
    s += testo(ix + L * math.sin(r) + 8, iy + L * math.cos(r) + 4, "raggio rifratto", ARANCIO, 14, ancora="start")
    return svg(w, h, s)


def luce_snell_huygens():
    w, h = 520, 360
    yi = 170
    A, D = (120.0, yi), (380.0, yi)
    AD = D[0] - A[0]
    i = math.radians(50)
    dvec = (math.sin(i), math.cos(i))                 # direzione dei raggi incidenti (schermo)
    BD = AD * math.sin(i)
    B = (D[0] - BD * dvec[0], D[1] - BD * dvec[1])
    AE = BD / 1.5
    r = math.asin(AE / AD)
    E = (A[0] + AE * math.sin(r), A[1] + AE * math.cos(r))
    s = mezzo(20, yi, 480, 170) + linea(20, yi, 500, yi, GRIGIO, 2)
    s += testo(30, yi - 16, pedice("n", "1") + ", " + pedice("v", "1"), dim=16, ancora="start", math_=True)
    s += testo(30, yi + 22, pedice("n", "2") + ", " + pedice("v", "2"), dim=16, ancora="start", math_=True)
    # raggi incidenti (passano per A e per B → D)
    for P0, P1 in ((A, None), (B, D)):
        start = (P0[0] - 120 * dvec[0], P0[1] - 120 * dvec[1])
        s += raggio_freccia(start[0], start[1], P0[0], P0[1], ARANCIO, 2, 0.6)
    s += linea(B[0], B[1], D[0], D[1], ROSSO, 3.2)
    # fronte d'onda incidente AB e fronte rifratto ED
    s += linea(A[0], A[1], B[0], B[1], VIOLA, 2.6) + linea(E[0], E[1], D[0], D[1], VIOLA, 2.6)
    # onda secondaria emessa da A
    s += (f'<path d="M{A[0] + AE:.1f},{A[1]:.1f} A{AE:.1f},{AE:.1f} 0 0 1 {A[0] - AE * 0.2:.1f},{A[1] + AE * 0.98:.1f}" '
          f'fill="none" stroke="{GRIGIO}" stroke-width="1.5" stroke-dasharray="4 4"/>')
    s += linea(A[0], A[1], E[0], E[1], BLU, 3.2)
    # raggi rifratti
    rv = (math.sin(r), math.cos(r))
    s += linea(E[0], E[1], E[0] + 70 * rv[0], E[1] + 70 * rv[1], ARANCIO, 2, freccia=True)
    s += linea(D[0], D[1], D[0] + 110 * rv[0], D[1] + 110 * rv[1], ARANCIO, 2, freccia=True)
    # angoli: î tra AB e la superficie (in A), r̂ tra ED e la superficie (in D)
    ang_AB = math.atan2(-(B[1] - A[1]), B[0] - A[0])
    s += arco_angolo(A[0], A[1], 40, 0, ang_AB, ROSSO)
    ang_DE = math.atan2(-(E[1] - D[1]), E[0] - D[0]) % (2 * PI)
    s += arco_angolo(D[0], D[1], 46, PI, ang_DE, BLU)
    s += testo(A[0] + 52, A[1] - 16, "î", ROSSO, 17, math_=True)
    s += testo(D[0] - 60, D[1] + 18, "r̂", BLU, 17, math_=True)
    for P, t, dx, dy in ((A, "A", -14, -10), (B, "B", 16, -8), (D, "D", 14, -12), (E, "E", -12, 16)):
        s += punto(P[0], P[1], GRIGIO, 4) + testo(P[0] + dx, P[1] + dy, t, dim=16, math_=True)
    s += testo((B[0] + D[0]) / 2 + 30, (B[1] + D[1]) / 2 - 6, pedice("v", "1") + " Δt", ROSSO, 16, ancora="start", math_=True)
    s += testo((A[0] + E[0]) / 2 - 10, (A[1] + E[1]) / 2 + 4, pedice("v", "2") + " Δt", BLU, 16, ancora="end", math_=True)
    return svg(w, h, s)


def luce_angolo_limite():
    w, h = 600, 330
    yi = 150
    S = (110, 300)
    n = 1.33
    iL = math.asin(1 / n)
    s = mezzo(20, yi, 560, 170) + linea(20, yi, 580, yi, GRIGIO, 2)
    s += testo(30, yi - 14, "aria", dim=14, ancora="start") + testo(30, yi + 18, "acqua", dim=14, ancora="start")
    casi = [(0.0, "î = 0"), (math.radians(30), "î &lt; " + pedice("î", "L")), (iL, "î = " + pedice("î", "L")),
            (math.radians(62), "î &gt; " + pedice("î", "L"))]
    for k, (ang, etichetta) in enumerate(casi):
        px = S[0] + (S[1] - yi) * math.tan(ang)
        col = [ARANCIO, ARANCIO, ROSSO, VIOLA][k]
        s += raggio_freccia(S[0], S[1], px, yi, col, 2.2, 0.5)
        s += linea(px, yi - 40, px, yi + 40, GRIGIO, 1, "4 4")
        if ang < iL - 1e-6:
            rr = math.asin(n * math.sin(ang))
            s += linea(px, yi, px + 95 * math.sin(rr), yi - 95 * math.cos(rr), col, 2.2, freccia=True)
            s += linea(px, yi, px + 60 * math.sin(ang), yi + 60 * math.cos(ang), col, 1.1, freccia=True)
        elif abs(ang - iL) < 1e-6:
            s += linea(px, yi - 2, px + 110, yi - 2, col, 2.2, freccia=True)
            s += linea(px, yi, px + 70 * math.sin(ang), yi + 70 * math.cos(ang), col, 1.1, freccia=True)
            s += testo(px + 56, yi - 16, "r̂ = 90°", col, 14, math_=True)
        else:
            s += linea(px, yi, px + 120 * math.sin(ang), yi + 120 * math.cos(ang), col, 2.2, freccia=True)
        s += testo(px, 22 + (k % 2) * 22, etichetta, col, 15, math_=True)
    s += punto(S[0], S[1], ARANCIO, 6) + testo(S[0] - 12, S[1] + 2, "S", dim=15, ancora="end", math_=True)
    s += testo(560, yi + 150, "riflessione totale", VIOLA, 13, ancora="end")
    return svg(w, h, s)


def luce_sfasamento():
    w, h = 470, 340
    a = math.radians(24.2)
    xs = 330
    A = (xs, 80.0)
    dpx = 160
    B = (xs, A[1] + dpx)
    u = (-math.sin(a), math.cos(a))                   # direzione dei fronti d'onda
    p = (math.cos(a), math.sin(a))                    # direzione di propagazione
    C = (A[0] + dpx * math.cos(a) * u[0], A[1] + dpx * math.cos(a) * u[1])
    s = ""
    # fronti d'onda: quello per A (passa per C), uno più indietro e quello che arriva in B
    for off, col, sp in ((-75, ARANCIO, 1.6), (0, ARANCIO, 3), (dpx * math.sin(a), ARANCIO, 1.6)):
        P0 = (A[0] + off * p[0], A[1] + off * p[1]) if off <= 0 else B
        pts = [(P0[0] + t * u[0], P0[1] + t * u[1]) for t in (0, 230)]
        s += linea(pts[0][0], pts[0][1], pts[1][0], pts[1][1], col, sp, "7 5" if sp < 2 else None)
    # raggi
    for yy in (40, 120, 205, 300):
        s += raggio_freccia(xs - 200 * p[0], yy - 200 * p[1], xs - 4, yy, "#fbbf24", 1.6, 0.6)
    # triangolo ABC
    s += f'<polygon points="{A[0]},{A[1]} {B[0]},{B[1]} {C[0]:.1f},{C[1]:.1f}" fill="{BLU}" fill-opacity="0.15" stroke="none"/>'
    s += linea(A[0], A[1], C[0], C[1], VIOLA, 2.4) + linea(C[0], C[1], B[0], B[1], ROSSO, 4)
    s += quadratino(C[0], C[1], (-u[0], -u[1]), p, 11, GRIGIO)
    # schermo con le due aperture
    s += linea(xs, 20, xs, A[1] - 7, GRIGIO, 5) + linea(xs, A[1] + 7, xs, B[1] - 7, GRIGIO, 5) + linea(xs, B[1] + 7, xs, 320, GRIGIO, 5)
    s += linea(xs + 22, A[1], xs + 22, B[1], GRIGIO, 1.4) + linea(xs + 16, A[1], xs + 28, A[1], GRIGIO, 1.4) + linea(xs + 16, B[1], xs + 28, B[1], GRIGIO, 1.4)
    s += testo(xs + 34, (A[1] + B[1]) / 2, "d", dim=17, ancora="start", math_=True)
    # angolo α in A tra AB e AC
    s += arco_angolo(A[0], A[1], 46, 1.5 * PI - a, 1.5 * PI, VERDE, 2.4)
    s += testo(A[0] - 14, A[1] + 58, "α", VERDE, 18, math_=True)
    for P, t, dx, dy in ((A, "A", 16, -12), (B, "B", 16, 12), (C, "C", -16, 6)):
        s += punto(P[0], P[1], GRIGIO if t == "C" else BLU, 4.5) + testo(P[0] + dx, P[1] + dy, t, dim=17, math_=True)
    mx, my = (C[0] + B[0]) / 2, (C[1] + B[1]) / 2
    s += testo(mx - 6, my + 22, "CB", ROSSO, 16, math_=True)
    s += testo(C[0] - 70, C[1] + 92, "fronte d'onda per A", ARANCIO, 13, ancora="end")
    s += testo(xs, 334, "schermo", GRIGIO, 13)
    return svg(w, h, s)


def luce_young():
    w, h = 560, 320
    xf, xs = 70, 510
    S1, S2 = (xf, 100.0), (xf, 220.0)
    O = (xf, 160.0)
    C = (xs, 160.0)
    Bk = (xs, 280.0)
    s = linea(xf, 20, xf, S1[1] - 6, GRIGIO, 5) + linea(xf, S1[1] + 6, xf, S2[1] - 6, GRIGIO, 5) + linea(xf, S2[1] + 6, xf, 300, GRIGIO, 5)
    s += linea(xs, 30, xs, 300, GRIGIO, 5)
    s += linea(O[0], O[1], C[0], C[1], GRIGIO, 1.3, "6 5") + linea(O[0], O[1], Bk[0], Bk[1], GRIGIO, 1.3, "6 5")
    s += linea(S1[0], S1[1], Bk[0], Bk[1], BLU, 2.2) + linea(S2[0], S2[1], Bk[0], Bk[1], BLU, 2.2)
    # M: piede della perpendicolare da S2 su S1B
    ux, uy = Bk[0] - S1[0], Bk[1] - S1[1]
    L = math.hypot(ux, uy)
    ux, uy = ux / L, uy / L
    t = (S2[0] - S1[0]) * ux + (S2[1] - S1[1]) * uy
    M = (S1[0] + t * ux, S1[1] + t * uy)
    s += linea(S1[0], S1[1], M[0], M[1], ROSSO, 4) + linea(S2[0], S2[1], M[0], M[1], GRIGIO, 1.4)
    ang = math.atan2(-(Bk[1] - O[1]), Bk[0] - O[0])
    s += arco_angolo(O[0], O[1], 120, ang, 0, VERDE, 2)
    s += testo(O[0] + 140, O[1] + 18, pedice("α", "k"), VERDE, 16, math_=True)
    for P, tt, dx, dy in ((S1, "S₁", -18, -6), (S2, "S₂", -18, 8), (O, "O", -16, 2), (C, "C", 16, -4), (Bk, pedice("B", "k"), 18, 6), (M, pedice("M", "k"), 14, -14)):
        s += punto(P[0], P[1], GRIGIO, 4) + testo(P[0] + dx, P[1] + dy, tt, dim=16, math_=True)
    s += testo((S1[0] + M[0]) / 2 + 4, (S1[1] + M[1]) / 2 - 14, "kλ", ROSSO, 15, math_=True)
    s += linea(xs + 22, C[1], xs + 22, Bk[1], GRIGIO, 1.3) + testo(xs + 30, (C[1] + Bk[1]) / 2, pedice("y", "k"), dim=16, ancora="start", math_=True)
    s += linea(xf - 30, S1[1], xf - 30, S2[1], GRIGIO, 1.3) + testo(xf - 40, O[1], "d", dim=16, ancora="end", math_=True)
    s += linea(xf, 312, xs, 312, GRIGIO, 1.3) + testo((xf + xs) / 2, 304, "l", dim=16, math_=True)
    return svg(w, h + 6, s)


def luce_young_zoom():
    w, h = 470, 340
    a = math.radians(25)
    xf = 110
    S1, S2 = (xf, 70.0), (xf, 230.0)
    O = (xf, 150.0)
    r = (math.cos(a), math.sin(a))
    s = linea(xf, 15, xf, S1[1] - 6, GRIGIO, 5) + linea(xf, S1[1] + 6, xf, S2[1] - 6, GRIGIO, 5) + linea(xf, S2[1] + 6, xf, 330, GRIGIO, 5)
    for P, L in ((S1, 300), (S2, 210)):
        s += linea(P[0], P[1], P[0] + L * r[0], P[1] + L * r[1], BLU, 2.2, freccia=True)
    dpx = S2[1] - S1[1]
    M = (S1[0] + dpx * math.sin(a) * r[0], S1[1] + dpx * math.sin(a) * r[1])
    s += linea(S2[0], S2[1], M[0], M[1], GRIGIO, 1.6)
    s += linea(S1[0], S1[1], M[0], M[1], ROSSO, 4.5)
    s += quadratino(M[0], M[1], (-r[0], -r[1]), ((S2[0] - M[0]) / dpx / math.cos(a), (S2[1] - M[1]) / dpx / math.cos(a)), 10, GRIGIO)
    ang_SM = math.atan2(-(M[1] - S2[1]), M[0] - S2[0])
    s += arco_angolo(S2[0], S2[1], 44, ang_SM, PI / 2, VERDE, 2.2)
    s += testo(S2[0] + 11, S2[1] - 60, pedice("α", "k"), VERDE, 14, math_=True)
    s += linea(O[0], O[1], O[0] + 200, O[1], GRIGIO, 1.2, "6 5") + linea(O[0], O[1], O[0] + 200 * r[0], O[1] + 200 * r[1], GRIGIO, 1.2, "6 5")
    s += arco_angolo(O[0], O[1], 150, -a, 0, VERDE, 1.8) + testo(O[0] + 168, O[1] + 34, pedice("α", "k"), VERDE, 16, math_=True)
    for P, tt, dx, dy in ((S1, "S₁", -18, -2), (S2, "S₂", -18, 2), (O, "O", -16, 0), (M, pedice("M", "k"), 8, -16)):
        s += punto(P[0], P[1], GRIGIO, 4) + testo(P[0] + dx, P[1] + dy, tt, dim=16, math_=True)
    s += testo((S1[0] + M[0]) / 2 - 4, (S1[1] + M[1]) / 2 - 14, "kλ", ROSSO, 16, math_=True)
    s += linea(xf - 40, S1[1], xf - 40, S2[1], GRIGIO, 1.3) + testo(xf - 50, O[1], "d", dim=17, ancora="end", math_=True)
    s += testo(w - 10, 325, "verso " + pedice("B", "k") + " (molto lontano)", BLU, 13, ancora="end")
    return svg(w, h, s)


def luce_pellicola():
    w, h = 520, 300
    y1, y2 = 140, 200
    s = rett(20, y1, 480, y2 - y1, ROSA, ROSA, 0.18, 0) + linea(20, y1, 500, y1, GRIGIO, 1.5) + linea(20, y2, 500, y2, GRIGIO, 1.5)
    s += testo(30, y1 - 14, "aria", dim=14, ancora="start") + testo(30, (y1 + y2) / 2, "pellicola, n", dim=14, ancora="start")
    s += testo(30, y2 + 18, "aria", dim=14, ancora="start")
    a = math.radians(14)
    P1 = (210, y1)
    r = math.asin(math.sin(a) / 1.33)
    P2 = (P1[0] + (y2 - y1) * math.tan(r), y2)
    P3 = (P2[0] + (y2 - y1) * math.tan(r), y1)
    s += raggio_freccia(P1[0] - 120 * math.sin(a), P1[1] - 120 * math.cos(a), P1[0], P1[1], ARANCIO, 2.4)
    s += linea(P1[0], P1[1], P1[0] + 120 * math.sin(a), P1[1] - 120 * math.cos(a), BLU, 2.4, freccia=True)
    s += linea(P1[0], P1[1], P2[0], P2[1], ARANCIO, 2) + linea(P2[0], P2[1], P3[0], P3[1], ARANCIO, 2)
    s += linea(P3[0], P3[1], P3[0] + 120 * math.sin(a), P3[1] - 120 * math.cos(a), VIOLA, 2.4, freccia=True)
    s += linea(P2[0], P2[1], P2[0] + 50 * math.sin(a), P2[1] + 50 * math.cos(a), ARANCIO, 1.2, freccia=True)
    s += linea(470, y1, 470, y2, GRIGIO, 1.3) + linea(464, y1, 476, y1, GRIGIO, 1.3) + linea(464, y2, 476, y2, GRIGIO, 1.3)
    s += testo(480, (y1 + y2) / 2, "h", dim=17, ancora="start", math_=True)
    s += testo(P1[0] + 120 * math.sin(a) - 4, 10, "1", BLU, 16, grassetto=True)
    s += testo(P3[0] + 120 * math.sin(a) + 4, 10, "2", VIOLA, 16, grassetto=True)
    s += testo(290, 34, "1: riflessa su aria → pellicola", BLU, 13, ancora="start")
    s += testo(304, 52, "sfasata di π", BLU, 13, ancora="start")
    s += testo(290, 80, "2: riflessa su pellicola → aria", VIOLA, 13, ancora="start")
    s += testo(304, 98, "nessun salto, ma cammino 2h in più", VIOLA, 13, ancora="start")
    s += testo(P1[0] - 110 * math.sin(a), P1[1] - 112 * math.cos(a) - 12, "incidente", ARANCIO, 13)
    return svg(w, h, s)


def luce_diffrazione(n_parti):
    """Fenditura di larghezza w divisa in 2 o 3 parti, raggi all'angolo della prima frangia scura / laterale."""
    w, h = 560, 390
    xf = 150
    top, bot = 60.0, 270.0
    W = bot - top
    beta = math.radians(22 if n_parti == 2 else 27)
    r = (math.cos(beta), math.sin(beta))
    q = (math.sin(beta), -math.cos(beta))                # perpendicolare ai raggi, verso l'alto a destra
    s = linea(xf, 15, xf, top, GRIGIO, 6) + linea(xf, bot, xf, 315, GRIGIO, 6)
    for k in range(1, n_parti):
        y = top + W * k / n_parti
        s += linea(xf - 40, y, xf - 4, y, GRIGIO, 1.2, "3 3")
    for k in range(n_parti):
        ya, yb = top + W * k / n_parti, top + W * (k + 1) / n_parti
        s += linea(xf - 46, ya + 3, xf - 46, yb - 3, GRIGIO, 1.3)
        s += testo(xf - 54, (ya + yb) / 2, f"parte {k + 1}", dim=13, ancora="end")
    # raggi: per ogni parte due raggi (a, b) che si cancellano con quelli della parte vicina
    lett = "ab"
    for k in range(n_parti):
        for j in range(2):
            y = top + W * (k + j * 0.5) / n_parti
            debole = n_parti == 3 and k < 2
            col = "#f59e0b" if not debole else "#fcd34d"
            s += linea(xf, y, xf + 280 * r[0], y + 280 * r[1], col, 2.2 if not debole else 1.4, freccia=True)
            s += testo(xf + 288 * r[0] + 4, y + 288 * r[1] + 4, f"{k + 1}{lett[j]}", col, 13, ancora="start", math_=True)
    # piano perpendicolare ai raggi passante per il bordo inferiore
    Bb = (xf, bot)
    s += linea(Bb[0], Bb[1], Bb[0] + W * 1.05 * math.cos(beta) * q[0] / math.cos(beta) * math.cos(beta), Bb[1] + W * 1.05 * q[1] * math.cos(beta), GRIGIO, 1.4, "5 4")
    # differenze di cammino: raggio superiore e raggio della seconda parte
    for k, col, et in ((0, ROSSO, "λ" if n_parti == 2 else "3λ/2"), (1, BLU, "λ/2" if n_parti == 2 else "λ")):
        y0 = top + W * k / n_parti
        extra = (bot - y0) * math.sin(beta)
        s += linea(xf, y0, xf + extra * r[0], y0 + extra * r[1], col, 4.5)
        s += testo(xf + extra * r[0] / 2 + 6, y0 + extra * r[1] / 2 - 14, et, col, 15, math_=True)
    s += arco_angolo(xf, bot, 50, -beta, 0, VERDE, 2) + linea(xf, bot, xf + 70, bot, GRIGIO, 1.2, "4 4")
    s += testo(xf + 66, bot + 14, "β", VERDE, 16, math_=True)
    s += linea(xf - 100, top, xf - 100, bot, GRIGIO, 1.3) + testo(xf - 108, (top + bot) / 2, "w", dim=17, ancora="end", math_=True)
    return svg(w, h, s)


def luce_reticolo():
    w, h = 540, 350
    xf = 140
    ys = [300, 245, 190, 135, 80]
    a = math.radians(24)
    r = (math.cos(a), -math.sin(a))                      # raggi verso l'alto a destra
    s = ""
    for k in range(len(ys) - 1):
        s += linea(xf, ys[k] - 6, xf, ys[k + 1] + 6, GRIGIO, 5)
    s += linea(xf, ys[0] + 6, xf, 310, GRIGIO, 5) + linea(xf, 15, xf, ys[-1] - 6, GRIGIO, 5)
    cols = [ROSSO, BLU, VERDE, VIOLA]
    for k, y in enumerate(ys):
        s += linea(xf, y, xf + 340 * r[0], y + 340 * r[1], "#f59e0b", 2, freccia=True)
        s += punto(xf, y, GRIGIO, 3.5) + testo(xf - 14, y, pedice("A", str(k + 1)), dim=15, ancora="end", math_=True)
        if k < len(ys) - 1:
            # i raggi vanno verso l'alto a destra: quelli che partono più in basso percorrono di più
            extra = (y - ys[-1]) * math.sin(a)
            s += linea(xf, y, xf + extra * r[0], y + extra * r[1], cols[k], 4)
            s += testo(xf + extra * r[0] / 2 + 4, y + extra * r[1] / 2 - 14, ["4λ", "3λ", "2λ", "λ"][k], cols[k], 14, math_=True)
    # fronte perpendicolare passante per A5 (il più alto)
    top = (xf, ys[-1])
    q = (math.sin(a), math.cos(a))
    L = (ys[0] - ys[-1]) * math.cos(a)
    s += linea(top[0], top[1], top[0] + L * q[0], top[1] + L * q[1], GRIGIO, 1.4, "5 4")
    s += linea(xf - 52, ys[0], xf - 52, ys[1], GRIGIO, 1.3) + testo(xf - 60, (ys[0] + ys[1]) / 2, "d", dim=16, ancora="end", math_=True)
    s += linea(xf, ys[0], xf + 120, ys[0], GRIGIO, 1.2, "4 4") + arco_angolo(xf, ys[0], 100, 0, a, VERDE, 2)
    s += testo(xf + 112, ys[0] - 18, "α", VERDE, 16, math_=True)
    return svg(w, h, s)


def luce_angolo_solido():
    w, h = 380, 260
    V = (150, 135)
    R = 110
    a = math.radians(22)
    s = f'<circle cx="{V[0]}" cy="{V[1]}" r="{R}" fill="{BLU}" fill-opacity="0.08" stroke="{GRIGIO}" stroke-width="1.6"/>'
    P1 = (V[0] + R * math.cos(a), V[1] - R * math.sin(a))
    P2 = (V[0] + R * math.cos(a), V[1] + R * math.sin(a))
    s += f'<polygon points="{V[0]},{V[1]} {P1[0]:.1f},{P1[1]:.1f} {P2[0]:.1f},{P2[1]:.1f}" fill="#facc15" fill-opacity="0.35" stroke="none"/>'
    s += linea(V[0], V[1], P1[0] + 90 * math.cos(a), P1[1] - 90 * math.sin(a), ARANCIO, 1.6, "6 4")
    s += linea(V[0], V[1], P2[0] + 90 * math.cos(a), P2[1] + 90 * math.sin(a), ARANCIO, 1.6, "6 4")
    s += (f'<path d="M{P1[0]:.1f},{P1[1]:.1f} A{R},{R} 0 0 1 {P2[0]:.1f},{P2[1]:.1f}" fill="none" stroke="{ROSSO}" stroke-width="5"/>')
    s += punto(V[0], V[1], GRIGIO, 4.5) + testo(V[0] - 14, V[1], "V", dim=16, math_=True)
    s += testo(V[0] + 48, V[1] + 5, "Ω", ARANCIO, 18, math_=True)
    s += testo(P1[0] + 26, V[1] + 4, "S", ROSSO, 18, math_=True)
    s += linea(V[0], V[1], V[0] - R * 0.7, V[1] - R * 0.71, GRIGIO, 1.5) + testo(V[0] - 52, V[1] - 52, "r", dim=17, math_=True)
    return svg(w, h, s)


def genera_luce():
    f = {
        "luce-riflessione.svg": luce_riflessione(),
        "luce-rifrazione.svg": luce_rifrazione(),
        "luce-snell-huygens.svg": luce_snell_huygens(),
        "luce-angolo-limite.svg": luce_angolo_limite(),
        "luce-sfasamento.svg": luce_sfasamento(),
        "luce-young.svg": luce_young(),
        "luce-young-dettaglio.svg": luce_young_zoom(),
        "luce-pellicola.svg": luce_pellicola(),
        "luce-diffrazione-2-parti.svg": luce_diffrazione(2),
        "luce-diffrazione-3-parti.svg": luce_diffrazione(3),
        "luce-reticolo.svg": luce_reticolo(),
        "luce-angolo-solido.svg": luce_angolo_solido(),
    }

    def intensita(x):
        u = PI * 20 * math.sin(x)
        return 1.0 if abs(u) < 1e-9 else (math.sin(u) / u) ** 2

    f["luce-diffrazione-intensita.svg"] = grafico(
        intensita, -0.16, 0.16, -0.08, 1.15, solido=(-0.16, 0.16), colore=ROSSO,
        tick_x=[(-0.1, "−0,10", None), (-0.05, "−0,05", None), (0.05, "0,05", None), (0.1, "0,10", None)],
        tick_y=[(1, "1"), (0.5, "0,5")], etichetta_x="β", etichetta_y="I / I₀",
        etichette=[(0.095, 0.85, "w = 20λ", GRIGIO)], larghezza=560, altezza=280)
    return f


# ================================================================== I COLORI (dispersione, arcobaleno, sintesi)

SPETTRO = ["#ef4444", "#f97316", "#facc15", "#22c55e", "#38bdf8", "#3b82f6", "#8b5cf6"]   # dal rosso al violetto


def poligono(punti, riemp, opacita=1.0, bordo="none", spessore=0):
    p = " ".join(f"{x:.1f},{y:.1f}" for x, y in punti)
    return (f'<polygon points="{p}" fill="{riemp}" fill-opacity="{opacita}" stroke="{bordo}" '
            f'stroke-width="{spessore}" stroke-linejoin="round"/>')


def raggio_bianco(*punti):
    """Luce bianca: linea bianca con contorno grigio, leggibile su entrambi i temi."""
    d = "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in punti)
    return (f'<path d="{d}" fill="none" stroke="{GRIGIO}" stroke-width="6.5" stroke-linejoin="round"/>'
            f'<path d="{d}" fill="none" stroke="#ffffff" stroke-width="4" stroke-linejoin="round"/>')


def rifrangi(d, nrm, n1, n2):
    """Direzione rifratta (legge di Snell in forma vettoriale); d e nrm sono versori."""
    c = -(d[0] * nrm[0] + d[1] * nrm[1])
    if c < 0:
        nrm, c = (-nrm[0], -nrm[1]), -c
    k = n1 / n2
    t = 1 - k * k * (1 - c * c)
    return (k * d[0] + (k * c - math.sqrt(t)) * nrm[0], k * d[1] + (k * c - math.sqrt(t)) * nrm[1])


def prisma_traccia(V, I, d, n):
    """Raggio che entra in I dalla faccia sinistra del prisma V = (alto, sinistra, destra):
    restituisce il punto di uscita sulla faccia destra e la direzione di uscita."""
    def normale(P, Q):
        x, y = Q[1] - P[1], P[0] - Q[0]
        m = math.hypot(x, y)
        return (x / m, y / m)
    d1 = rifrangi(d, normale(V[0], V[1]), 1, n)
    A, B = V[0], V[2]
    ex, ey = B[0] - A[0], B[1] - A[1]
    t = ((A[0] - I[0]) * ey - (A[1] - I[1]) * ex) / (d1[0] * ey - d1[1] * ex)
    return (I[0] + t * d1[0], I[1] + t * d1[1]), rifrangi(d1, normale(A, B), n, 1)


def colori_prisma():
    w, h = 580, 320
    V = [(250, 40), (130, 248), (370, 248)]
    I = (194, 137)
    a = math.radians(-24)
    d = (math.cos(a), math.sin(a))
    s = poligono(V, AZZURRO_MEZZO, 0.14, GRIGIO, 2)
    uscite = [prisma_traccia(V, I, d, 1.44 + 0.028 * k) for k in range(7)]
    L = 215
    fine = [(p[0] + L * u[0], p[1] + L * u[1]) for p, u in uscite]
    for k in range(7):
        s += linea(*I, *uscite[k][0], SPETTRO[k], 2.4) + linea(*uscite[k][0], *fine[k], SPETTRO[k], 4)
    s += raggio_bianco((I[0] - 180 * d[0], I[1] - 180 * d[1]), I)
    # perpendicolari alle due facce
    nx, ny = math.cos(PI / 6), math.sin(PI / 6)
    s += linea(I[0] - 62 * nx, I[1] - 62 * ny, I[0] + 48 * nx, I[1] + 48 * ny, GRIGIO, 1.4, "5 4")
    U = uscite[3][0]
    s += linea(U[0] - 48 * nx, U[1] + 48 * ny, U[0] + 70 * nx, U[1] - 70 * ny, GRIGIO, 1.4, "5 4")
    s += testo(66, 232, "luce bianca", dim=15) + testo(118, 84, "prima", dim=14) + testo(118, 101, "rifrazione", dim=14)
    s += testo(376, 62, "seconda", dim=14) + testo(376, 79, "rifrazione", dim=14)
    s += testo(fine[0][0] + 10, fine[0][1] - 6, "rosso", SPETTRO[0], 15, "start", grassetto=True)
    s += testo(fine[6][0] + 10, fine[6][1] + 8, "violetto", SPETTRO[6], 15, "start", grassetto=True)
    s += testo(250, 282, "il violetto è deviato più del rosso", dim=15)
    return svg(w, h, s)


def lente(cx, cy, ry, rx=13):
    return (f'<path d="M{cx},{cy - ry} Q{cx + 2 * rx},{cy} {cx},{cy + ry} Q{cx - 2 * rx},{cy} {cx},{cy - ry} Z" '
            f'fill="{AZZURRO_MEZZO}" fill-opacity="0.22" stroke="{GRIGIO}" stroke-width="1.8"/>')


def ventaglio(x0, y0a, y0b, xl, yla, ylb, xs, ys, vivi=range(7)):
    """Sette fasce colorate da x0 alla lente (xl) e poi concentrate in (xs, ys)."""
    s = ""
    for k in vivi:
        f = lambda a, b, j: a + (b - a) * j / 7
        A, B = (x0, f(y0a, y0b, k)), (x0, f(y0a, y0b, k + 1))
        C, D = (xl, f(yla, ylb, k)), (xl, f(yla, ylb, k + 1))
        s += poligono([A, C, (xs, ys), D, B], SPETTRO[k], 0.85)
    return s


def colori_ricomposizione():
    w, h = 580, 250
    V = [(170, 45), (80, 200), (260, 200)]
    s = poligono(V, AZZURRO_MEZZO, 0.14, GRIGIO, 2)
    s += poligono([(130, 120), (212, 112), (212, 124)], "#facc15", 0.35)
    s += ventaglio(212, 112, 124, 390, 62, 178, 520, 120)
    s += lente(390, 120, 74)
    s += raggio_bianco((20, 156), (130, 120))
    s += linea(524, 60, 524, 180, GRIGIO, 6)
    s += f'<circle cx="518" cy="120" r="8" fill="#ffffff" stroke="{GRIGIO}" stroke-width="2"/>'
    s += testo(58, 118, "luce bianca", dim=15) + testo(170, 222, "prisma", dim=15) + testo(390, 214, "lente", dim=15)
    s += testo(524, 200, "schermo", dim=15) + testo(505, 40, "di nuovo bianco", dim=15, grassetto=True)
    return svg(w, h, s)


def colori_blocco():
    w, h = 580, 245
    s = ""
    for dx, vivi, titolo, colore, esito, yo in (
            (0, range(1, 7), "blocco il rosso", "#38bdf8", "tende al blu", 78),
            (300, range(0, 4), "blocco il blu-violetto", "#f97316", "tende al rosso", 152)):
        s += ventaglio(dx + 20, 105, 125, dx + 130, 62, 168, dx + 235, 115, vivi)
        # i colori bloccati si fermano all'ostacolo
        for k in range(7):
            if k in vivi:
                continue
            f = lambda a, b, j: a + (b - a) * j / 7
            t = 0.55
            A, B = (dx + 20, f(105, 125, k)), (dx + 20, f(105, 125, k + 1))
            C, D = (dx + 130, f(62, 168, k)), (dx + 130, f(62, 168, k + 1))
            m = lambda P, Q: (P[0] + t * (Q[0] - P[0]), P[1] + t * (Q[1] - P[1]))
            s += poligono([A, m(A, C), m(B, D), B], SPETTRO[k], 0.85)
        s += lente(dx + 130, 115, 66)
        s += linea(dx + 81, *((68, dx + 81, 89) if yo < 100 else (123, dx + 81, 158)), GRIGIO, 6)
        s += linea(dx + 239, 62, dx + 239, 168, GRIGIO, 6)
        s += f'<circle cx="{dx + 233}" cy="115" r="8" fill="{colore}" stroke="{GRIGIO}" stroke-width="2"/>'
        s += testo(dx + 130, 26, titolo, dim=15) + testo(dx + 200, 208, esito, colore, 15, grassetto=True)
    return svg(w, h, s)


def colori_spettro():
    w, h = 640, 205
    x0, x1 = 60, 580
    X = lambda lam: x0 + (750 - lam) / (750 - 380) * (x1 - x0)
    fermate = [(750, "#7f1d1d"), (700, "#c81e1e"), (640, "#ef2b1d"), (605, "#f97316"), (580, "#fde047"), (550, "#84cc16"),
               (520, "#22c55e"), (490, "#22d3ee"), (465, "#2563eb"), (435, "#4f46e5"), (405, "#7c3aed"), (380, "#4c1d95")]
    s = '<defs><linearGradient id="sv">' + "".join(
        f'<stop offset="{(750 - l) / 370:.3f}" stop-color="{c}"/>' for l, c in fermate) + "</linearGradient></defs>"
    s += rett(x0, 62, x1 - x0, 46, GRIGIO, "url(#sv)", 1, 1.5)
    for l, nome in ((685, "rosso"), (606, "arancio"), (578, "giallo"), (530, "verde"), (482, "azzurro"), (445, "indaco"), (402, "violetto")):
        alto = nome in ("giallo", "indaco")
        s += testo(X(l), 24 if alto else 46, nome, dim=14)
        if alto:
            s += linea(X(l), 33, X(l), 59, GRIGIO, 1.2)
    for l in (750, 700, 650, 600, 550, 500, 450, 400):
        s += linea(X(l), 108, X(l), 115, GRIGIO, 1.6) + testo(X(l), 126, str(l), dim=14)
    s += testo(320, 148, "lunghezza d'onda nel vuoto (nm)", dim=14)
    s += testo(30, 85, "IR", dim=15, grassetto=True) + testo(610, 85, "UV", dim=15, grassetto=True)
    s += linea(x0, 172, x1, 172, ARANCIO, 2, freccia=True)
    s += testo(320, 190, "frequenza crescente: da 4,0 · 10¹⁴ Hz a 7,9 · 10¹⁴ Hz", ARANCIO, 14)
    return svg(w, h, s)


def goccia_traccia(R, d, b, n):
    """Raggio che entra in una goccia (centro nell'origine) con parametro d'impatto b, si riflette una volta
    all'interno ed esce: restituisce i tre punti sulla circonferenza e la direzione di uscita."""
    perp = (d[1], -d[0])                                   # verso l'alto rispetto al raggio
    e = math.sqrt(R * R - b * b)
    P1 = (perp[0] * b - d[0] * e, perp[1] * b - d[1] * e)
    def corda(P, v):
        t = -2 * (P[0] * v[0] + P[1] * v[1])
        return (P[0] + t * v[0], P[1] + t * v[1])
    u = rifrangi(d, (P1[0] / R, P1[1] / R), 1, n)
    P2 = corda(P1, u)
    nn = (P2[0] / R, P2[1] / R)
    c = u[0] * nn[0] + u[1] * nn[1]
    v = (u[0] - 2 * c * nn[0], u[1] - 2 * c * nn[1])
    P3 = corda(P2, v)
    return P1, P2, P3, rifrangi(v, (P3[0] / R, P3[1] / R), n, 1)


def colori_arcobaleno():
    w, h = 700, 420
    R, E = 30, (70, 356)                                   # raggio delle gocce, occhio
    a = math.radians(20)
    d = (math.cos(a), math.sin(a))                         # raggi solari, verso il basso a destra
    tr = {"r": goccia_traccia(R, d, 0.86 * R, 1.331), "v": goccia_traccia(R, d, 0.86 * R, 1.46)}
    ros, vio = ROSSO, VIOLA
    s = ""
    for chiave, dist in (("r", 500), ("v", 455)):
        P1, P2, P3, u = tr[chiave]
        C = (E[0] - dist * u[0] - P3[0], E[1] - dist * u[1] - P3[1])
        s += f'<circle cx="{C[0]:.1f}" cy="{C[1]:.1f}" r="{R}" fill="{AZZURRO_MEZZO}" fill-opacity="0.18" stroke="{BLU}" stroke-width="1.8"/>'
        for k, col in (("r", ros), ("v", vio)):
            Q1, Q2, Q3, v = tr[k]
            Q1, Q2, Q3 = [(C[0] + q[0], C[1] + q[1]) for q in (Q1, Q2, Q3)]
            s += linea(*Q1, *Q2, col, 2) + linea(*Q2, *Q3, col, 2)
            L = dist - 12 if k == chiave else 190
            s += raggio_freccia(*Q3, Q3[0] + L * v[0], Q3[1] + L * v[1], col, 2.8 if k == chiave else 1.6, 0.6)
        A = (C[0] + P1[0], C[1] + P1[1])
        s += raggio_bianco((A[0] - 170 * d[0], A[1] - 170 * d[1]), A)
        if chiave == "r":
            s += testo(A[0] + 8, A[1] - 18, "1ª rifrazione", dim=14, ancora="start")
            s += testo(C[0] + R + 10, C[1] + 4, "riflessione", dim=14, ancora="start")
            s += testo(C[0] + 22, C[1] + R + 13, "2ª rifrazione", dim=14, ancora="start")
            s += testo(A[0] - 178 * d[0], A[1] - 178 * d[1], "luce solare", dim=15, ancora="end")
        else:
            s += testo(C[0] + R + 10, C[1] + 6, "goccia più bassa", dim=14, ancora="start")
    s += percorso(f"M{E[0] - 30},{E[1]} Q{E[0] - 12},{E[1] - 20} {E[0] + 6},{E[1]} Q{E[0] - 12},{E[1] + 16} {E[0] - 30},{E[1]} Z", GRIGIO, 2)
    s += punto(E[0] - 8, E[1] - 1, GRIGIO, 5)
    s += testo(E[0] - 12, E[1] + 32, "osservatore", dim=15)
    s += testo(400, 404, "il rosso arriva dalle gocce più alte, il violetto da quelle più basse", dim=14)
    return svg(w, h, s)


def tre_cerchi(cx, cy, r, dist, singoli, coppie, centro, pre):
    """Tre cerchi sovrapposti (sopra-sinistra, sopra-destra, sotto) con i colori delle intersezioni."""
    C = [(cx + dist * math.cos(t), cy - dist * math.sin(t)) for t in (math.radians(150), math.radians(30), math.radians(270))]
    cer = lambda k, col, clip="": f'<circle cx="{C[k][0]:.1f}" cy="{C[k][1]:.1f}" r="{r}" fill="{col}"{clip}/>'
    s = "<defs>" + "".join(f'<clipPath id="{pre}{k}">{cer(k, "#000")}</clipPath>' for k in range(3)) + "</defs>"
    s += "".join(cer(k, singoli[k]) for k in range(3))
    for (i, j), col in coppie.items():
        s += cer(j, col, f' clip-path="url(#{pre}{i})"')
    s += f'<g clip-path="url(#{pre}0)">{cer(2, centro, f""" clip-path="url(#{pre}1)" """)}</g>'
    return s


def colori_additiva():
    s = f'<rect x="10" y="10" width="440" height="330" rx="14" fill="#0b1020" stroke="{GRIGIO}" stroke-width="1.5"/>'
    s += tre_cerchi(230, 184, 92, 60, ("#f52222", "#16b53a", "#2233ee"),
                    {(0, 1): "#ffe81f", (0, 2): "#f02bd0", (1, 2): "#22d3ee"}, "#ffffff", "ad")
    for x, y, t, c in ((142, 146, "rosso", "#fff"), (318, 146, "verde", "#fff"), (230, 292, "blu", "#fff"),
                       (230, 124, "giallo", "#111827"), (171, 219, "magenta", "#111827"), (289, 219, "ciano", "#111827"),
                       (230, 184, "bianco", "#111827")):
        s += testo(x, y, t, c, 13 if y == 219 else 15, grassetto=True)
    return svg(460, 350, s)


def colori_sottrattiva():
    s = f'<rect x="10" y="10" width="440" height="330" rx="14" fill="#ffffff" stroke="{GRIGIO}" stroke-width="1.5"/>'
    s += tre_cerchi(230, 184, 92, 60, ("#ec1fa0", "#1fb5ea", "#ffe51f"),
                    {(0, 1): "#2b2f9e", (0, 2): "#e5261f", (1, 2): "#159a3c"}, "#111111", "so")
    for x, y, t, c in ((142, 146, "magenta", "#111827"), (318, 146, "ciano", "#111827"), (230, 292, "giallo", "#111827"),
                       (230, 124, "blu", "#fff"), (171, 219, "rosso", "#fff"), (289, 219, "verde", "#fff"),
                       (230, 184, "nero", "#fff")):
        s += testo(x, y, t, c, 13 if y == 219 else 15, grassetto=True)
    return svg(460, 350, s)


def colori_pigmento():
    w, h = 560, 260
    y0 = 200
    s = rett(130, y0, 300, 24, GRIGIO, "#ec1fa0", 1, 1.2) + testo(280, y0 + 42, "pigmento magenta", "#ec1fa0", 15, grassetto=True)
    a = math.radians(42)
    c, n = math.cos(a), math.sin(a)
    for k, col in enumerate((ROSSO, VERDE, BLU)):
        x = 250 + 30 * k
        s += raggio_freccia(x - 200 * c, y0 - 200 * n, x, y0, col, 3)
        if col != VERDE:
            s += linea(x, y0, x + 190 * c, y0 - 190 * n, col, 3, freccia=True)
        else:
            s += linea(x - 6, y0 + 6, x + 6, y0 + 18, "#ffffff", 3) + linea(x - 6, y0 + 18, x + 6, y0 + 6, "#ffffff", 3)
    s += testo(170, 34, "luce bianca", dim=15) + testo(170, 52, "= rosso + verde + blu", dim=14)
    s += testo(452, 34, "tornano indietro", dim=15) + testo(452, 52, "rosso + blu = magenta", dim=14)
    s += testo(440, y0 + 12, "il verde è assorbito", VERDE, 14, "start")
    return svg(w, h, s)


def colori_cielo():
    w, h = 600, 300
    cx, cy, rt, ra = 300, 560, 380, 440                    # Terra e atmosfera (spessore molto esagerato)
    O = (cx, cy - rt)
    s = f'<circle cx="{cx}" cy="{cy}" r="{ra}" fill="#38bdf8" fill-opacity="0.18" stroke="#38bdf8" stroke-width="1.5" stroke-dasharray="5 4"/>'
    s += f'<circle cx="{cx}" cy="{cy}" r="{rt}" fill="#475569" stroke="{GRIGIO}" stroke-width="2"/>'
    xin = cx - math.sqrt(ra ** 2 - rt ** 2)                # ingresso del raggio radente nell'atmosfera
    ya = cy - ra
    s += raggio_bianco((cx, 52), (cx, ya)) + linea(cx, ya, *O, "#facc15", 5)
    s += raggio_bianco((44, O[1]), (xin, O[1]))
    for k, col in enumerate(("#facc15", "#f59e0b", "#f97316", "#ef4444")):
        L = (cx - xin) / 4
        s += linea(xin + k * L, O[1], xin + (k + 1) * L, O[1], col, 5)
    for x, y in ((cx, 34), (28, O[1])):
        s += f'<circle cx="{x}" cy="{y}" r="17" fill="#facc15" stroke="{ARANCIO}" stroke-width="2"/>'
    s += punto(*O, "#fff", 5)
    s += testo(cx + 26, 34, "Sole a mezzogiorno", dim=15, ancora="start") + testo(12, O[1] - 32, "Sole al tramonto", dim=15, ancora="start")
    s += testo(cx + 14, (ya + O[1]) / 2, "cammino breve", dim=14, ancora="start")
    s += testo((xin + cx) / 2 + 4, O[1] - 16, "cammino lungo", dim=14) + testo(cx, O[1] + 24, "osservatore", "#fff", 14)
    s += testo(cx, 262, "Terra", "#fff", 16) + testo(548, 160, "atmosfera", "#38bdf8", 14)
    return svg(w, h, s)


def genera_colori():
    return {
        "colori-prisma.svg": colori_prisma(),
        "colori-ricomposizione.svg": colori_ricomposizione(),
        "colori-blocco.svg": colori_blocco(),
        "colori-spettro.svg": colori_spettro(),
        "colori-arcobaleno.svg": colori_arcobaleno(),
        "colori-cielo.svg": colori_cielo(),
        "colori-additiva.svg": colori_additiva(),
        "colori-pigmento.svg": colori_pigmento(),
        "colori-sottrattiva.svg": colori_sottrattiva(),
    }


# ================================================================== TEOREMI SULLE FUNZIONI DERIVABILI


def bisezione(g, a, b, n=80):
    """Zero di g in [a, b] (g(a) e g(b) di segno opposto)."""
    ga = g(a)
    for _ in range(n):
        m = (a + b) / 2
        if (g(m) > 0) == (ga > 0):
            a, ga = m, g(m)
        else:
            b = m
    return (a + b) / 2


def derivata_num(f, x, h=1e-5):
    return (f(x + h) - f(x - h)) / (2 * h)


def freccia_segno(x, y, su, colore=GRIGIO, lato=13):
    """Freccina obliqua che sale (su=True) o scende, centrata in (x, y)."""
    if su:
        return linea(x - lato, y + lato * 0.8, x + lato, y - lato * 0.8, colore, 2, freccia=True)
    return linea(x - lato, y - lato * 0.8, x + lato, y + lato * 0.8, colore, 2, freccia=True)


def coppa(x, y, su=True, colore=GRIGIO, r=9):
    """Simbolo ∪ (su=True, convessa) o ∩ (concava) disegnato con un arco."""
    if su:
        d = f"M{x - r:.1f},{y - r * 0.6:.1f} Q{x:.1f},{y + r * 1.4:.1f} {x + r:.1f},{y - r * 0.6:.1f}"
    else:
        d = f"M{x - r:.1f},{y + r * 0.6:.1f} Q{x:.1f},{y - r * 1.4:.1f} {x + r:.1f},{y + r * 0.6:.1f}"
    return f'<path d="{d}" fill="none" stroke="{colore}" stroke-width="2.4" stroke-linecap="round"/>'


def schema_segno(xa, xb, y, punti, segni, sotto=(), nome=None):
    """Schema del segno: retta da xa a xb all'altezza y, `punti` = [(x, etichetta)],
    `segni` = [(x, '+' o '−' o '0', colore)], `sotto` = elementi svg già pronti."""
    s = linea(xa, y, xb, y, GRIGIO, 1.8)
    for x, et in punti:
        s += punto(x, y, GRIGIO, 4) + testo(x, y - 18, et, dim=15, math_=True)
    for x, t, col in segni:
        s += testo(x, y + 20, t, col, 20 if t != "0" else 17, grassetto=True)
    if nome:
        s += testo(xa - 10, y, nome, dim=15, ancora="end", math_=True)
    return s + "".join(sotto)


_teo_estremi = lambda x: (0.3 + 1.5 * math.exp(-((x - 1.0) / 0.9) ** 2) - 1.9 * math.exp(-((x - 3.0) / 0.75) ** 2)
                          + 3.2 * math.exp(-((x - 5.1) / 0.8) ** 2) - 1.0 * math.exp(-((x - 6.9) / 0.5) ** 2))


def teo_estremi():
    w, h = 620, 330
    f = _teo_estremi
    P, s = piano_xy(-1.6, 9.6, -2.4, 3.9, w, h, "y")
    s += curva_xy(P, f, -1.6, 9.6, ROSSO, n=600)
    # estremi trovati numericamente dagli zeri di f'
    df = lambda x: derivata_num(f, x)
    zeri = [bisezione(df, a, b) for a, b in ((0.5, 1.8), (2.3, 3.6), (4.4, 5.8), (6.3, 7.6))]
    nomi = [("max locale", ARANCIO, -20), ("min globale", ARANCIO, 22), ("max globale", ARANCIO, -20), ("min locale", ARANCIO, 22)]
    for x, (t, col, dy) in zip(zeri, nomi):
        px, py = P(x, f(x))
        s += punto(px, py, ROSSO, 5) + testo(px, py + dy, t, col, 15, grassetto=True)
    return svg(w, h, s)


def teo_fermat_cubica():
    w, h = 460, 320
    P, s = piano_xy(-1.7, 1.9, -3.2, 3.6, w, h, "y")
    s += curva_xy(P, lambda x: x ** 3, -1.7, 1.9, ARANCIO, -3.2, 3.6)
    s += curva_xy(P, lambda x: 0, -1.2, 1.2, BLU, n=2, spessore=2)
    s += cerchietto(*P(0, 0), ROSSO, 11)
    s += testo(*P(-1.6, 2.7), "f(x) = x³", ARANCIO, 17, ancora="start", math_=True)
    s += testo(*P(1.9, -1.4), "f ′(0) = 0 ma x = 0", ROSSO, 15, ancora="end")
    s += testo(*P(1.9, -2.1), "non è né max né min", ROSSO, 15, ancora="end", grassetto=True)
    s += testo(*P(-1.25, 0.45), "tangente orizzontale", BLU, 13, ancora="start")
    return svg(w, h, s)


_teo_rl = lambda x: 4.2 * x * math.exp(-x / 2.0) - 0.2


def teo_rolle():
    w, h = 560, 330
    f = _teo_rl
    a = 0.75
    b = bisezione(lambda x: f(x) - f(a), 2.1, 7.5)
    c = bisezione(lambda x: derivata_num(f, x), a + 0.1, b - 0.1)
    P, s = piano_xy(-0.9, 8.4, -1.3, 3.8, w, h, "y")
    s += curva_xy(P, f, -0.25, 8.4, ROSSO, -1.3, 3.8)
    ax, ay = P(a, f(a))
    bx, by = P(b, f(b))
    _, y0 = P(0, 0)
    x0, _ = P(0, 0)
    s += linea(x0, ay, P(8.2, 0)[0], ay, GRIGIO, 1.4, "5 4")
    s += linea(ax, ay, ax, y0, GRIGIO, 1.4, "5 4") + linea(bx, by, bx, y0, GRIGIO, 1.4, "5 4")
    cx, cy = P(c, f(c))
    s += curva_xy(P, lambda x: f(c), c - 1.3, c + 1.3, VERDE, n=2, spessore=2)
    s += linea(cx, cy, cx, y0, VERDE, 1.4, "5 4")
    s += punto(ax, ay, ROSSO, 5) + punto(bx, by, ROSSO, 5) + punto(cx, cy, VERDE, 5.5)
    s += testo(ax - 6, ay - 16, "f(a)", dim=15, ancora="end", math_=True)
    s += testo(bx + 8, by - 16, "f(b)", dim=15, ancora="start", math_=True)
    s += testo(cx, cy - 20, "f ′(c) = 0", VERDE, 15, math_=True)
    for x, t, col in ((a, "a", GRIGIO), (b, "b", GRIGIO), (c, "c", VERDE)):
        s += testo(P(x, 0)[0], y0 + 18, t, col, 16, math_=True)
    return svg(w, h, s)


_teo_lg = lambda x: 5.0 * x * math.exp(-x / 1.9) - 0.6


def teo_lagrange(tangente):
    w, h = 620, 340
    f = _teo_lg
    a, b = 0.6, 2.45
    m = (f(b) - f(a)) / (b - a)
    c = bisezione(lambda x: derivata_num(f, x) - m, a + 0.01, b - 0.01)
    P, s = piano_xy(-0.6, 7.2, -1.2, 4.4, w, h, "y")
    s += curva_xy(P, f, 0.0, 7.2, ROSSO, -1.2, 4.4)
    ax, ay = P(a, f(a))
    bx, by = P(b, f(b))
    x0, y0 = P(0, 0)
    s += linea(x0, ay, ax, ay, GRIGIO, 1.4, "5 4") + linea(x0, by, bx, by, GRIGIO, 1.4, "5 4")
    s += linea(ax, ay, ax, y0, GRIGIO, 1.4, "5 4") + linea(bx, by, bx, y0, GRIGIO, 1.4, "5 4")
    s += curva_xy(P, lambda x: f(a) + m * (x - a), -0.3, 3.6, VERDE, n=2, spessore=2.2)
    if tangente:
        cx, cy = P(c, f(c))
        s += curva_xy(P, lambda x: f(c) + m * (x - c), 0.12, 3.4, BLU, n=2, spessore=2.2)
        s += linea(cx, cy, cx, y0, BLU, 1.4, "5 4") + punto(cx, cy, BLU, 5.5)
        s += testo(cx, y0 + 18, "c", BLU, 16, math_=True)
        s += testo(*P(3.45, f(c) + m * (3.45 - c) + 0.25), "tangente in c", BLU, 14, ancora="start")
        s += testo(*P(3.65, f(a) + m * (3.65 - a) - 0.1), "retta AB", VERDE, 14, ancora="start")
    else:
        # cateti b − a e f(b) − f(a)
        s += linea(ax, ay + 26, bx, ay + 26, ARANCIO, 3)
        s += testo((ax + bx) / 2, ay + 44, "b − a", ARANCIO, 16, math_=True)
        xs = P(5.0, 0)[0]
        s += linea(xs, ay, xs, by, BLU, 3) + linea(xs - 7, ay, xs + 7, ay, BLU, 3) + linea(xs - 7, by, xs + 7, by, BLU, 3)
        s += linea(bx, by, xs, by, GRIGIO, 1.4, "5 4") + linea(ax, ay, xs, ay, GRIGIO, 1.4, "5 4")
        s += testo(xs + 12, (ay + by) / 2, "f(b) − f(a)", BLU, 16, ancora="start", math_=True)
        s += testo(ax - 4, ay - 18, "A", dim=16, ancora="end") + testo(bx + 2, by - 20, "B", dim=16)
    s += punto(ax, ay, ROSSO, 5) + punto(bx, by, ROSSO, 5)
    s += testo(x0 - 8, ay, "f(a)", dim=15, ancora="end", math_=True)
    s += testo(x0 - 8, by, "f(b)", dim=15, ancora="end", math_=True)
    s += testo(ax, y0 + 18, "a", dim=16, math_=True) + testo(bx, y0 + 18, "b", dim=16, math_=True)
    return svg(w, h, s)


def teo_pendenze():
    w, h = 660, 262
    s = ""
    pannelli = [(VERDE, 1, "f ′(x) &gt; 0", "pendenza positiva", "f cresce"),
                (ROSSO, -1, "f ′(x) &lt; 0", "pendenza negativa", "f decresce"),
                (ARANCIO, 0, "f ′(x) = 0", "pendenza nulla", "f né cresce né decresce")]
    for i, (col, m, t1, t2, t3) in enumerate(pannelli):
        cx = 110 + i * 220
        ox, oy = cx - 60, 130
        s += linea(ox - 20, oy, ox + 140, oy, GRIGIO, 1.8, freccia=True) + linea(ox, oy + 50, ox, oy - 80, GRIGIO, 1.8, freccia=True)
        if m == 0:
            s += linea(ox - 10, oy - 30, ox + 125, oy - 30, col, 2.6, freccia=True)
        else:
            L = 105 if m > 0 else 72
            s += linea(ox - 25, oy + 25 * m * 0.7, ox + L, oy - L * m * 0.7, col, 2.6, freccia=True)
            s += arco_angolo(ox, oy, 26, 0 if m > 0 else -math.atan(0.7), math.atan(0.7) if m > 0 else 0, col)
        s += testo(cx, 22, t1, col, 16, math_=True)
        s += testo(cx, 212, t2, dim=14)
        s += testo(cx, 238, t3, col, 15, grassetto=True)
    return svg(w, h, s)


def teo_quattro_casi():
    w, h = 680, 210
    s = ""
    casi = [("MAX", "+", "−", True, False), ("MIN", "−", "+", False, True),
            ("NÉ MAX NÉ MIN", "+", "+", True, True), ("NÉ MAX NÉ MIN", "−", "−", False, False)]
    for i, (nome, s1, s2, su1, su2) in enumerate(casi):
        cx = 85 + i * 170
        y = 75
        c1 = VERDE if s1 == "+" else ROSSO
        c2 = VERDE if s2 == "+" else ROSSO
        s += testo(cx, 18, nome, ARANCIO, 15, grassetto=True)
        s += schema_segno(cx - 62, cx + 62, y, [(cx, "x₀")], [(cx - 36, s1, c1), (cx, "0", GRIGIO), (cx + 36, s2, c2)])
        s += freccia_segno(cx - 36, y + 62, su1, c1) + freccia_segno(cx + 36, y + 62, su2, c2)
        s += testo(cx - 36, y + 100, "cresce" if su1 else "decresce", c1, 14)
        s += testo(cx + 36, y + 120, "cresce" if su2 else "decresce", c2, 14)
    return svg(w, h, s)


def teo_esempio(cubica):
    w, h = 600, 290
    if cubica:
        f, ymin, ymax, nome = (lambda x: x ** 3), -3.2, 3.6, "f(x) = x³"
        segni, frecce, scritta = ("+", "+"), (True, True), "né max né min"
    else:
        f, ymin, ymax, nome = (lambda x: x ** 2), -0.8, 3.6, "f(x) = x²"
        segni, frecce, scritta = ("−", "+"), (False, True), "minimo"
    P, s = piano_xy(-1.9, 1.9, ymin, ymax, 300, h, "y")
    s += curva_xy(P, f, -1.9, 1.9, ROSSO, ymin, ymax)
    s += punto(*P(0, 0), ROSSO, 5)
    s += testo(*P(0.2, ymax - 0.3), nome, ROSSO, 17, ancora="start", math_=True)
    cx, y = 450, 110
    cols = [VERDE if t == "+" else ROSSO for t in segni]
    s += schema_segno(cx - 90, cx + 90, y, [(cx, "0")], [(cx - 50, segni[0], cols[0]), (cx, "0", GRIGIO), (cx + 50, segni[1], cols[1])], nome="f ′")
    s += freccia_segno(cx - 50, y + 62, frecce[0], cols[0]) + freccia_segno(cx + 50, y + 62, frecce[1], cols[1])
    s += testo(cx, y + 115, "x = 0: " + scritta, ARANCIO, 16, grassetto=True)
    return svg(w, h, s)


def teo_concavita_tre():
    w, h = 680, 270
    s = ""
    pannelli = [(lambda t: 0.85 * t, "f ′ costante", "f ″ = 0"),
                (lambda t: 0.9 * (math.exp(1.45 * t) - 1) / (math.exp(1.45) - 1), "f ′ cresce", "f ″ &gt; 0"),
                (lambda t: 0.9 * (1 - math.exp(-3.2 * t)) / (1 - math.exp(-3.2)), "f ′ decresce", "f ″ &lt; 0")]
    for i, (g, t1, t2) in enumerate(pannelli):
        ox, oy = 36 + i * 218, 220
        L = 160
        s += linea(ox - 12, oy, ox + L + 14, oy, GRIGIO, 1.8, freccia=True) + linea(ox, oy + 12, ox, oy - L - 22, GRIGIO, 1.8, freccia=True)
        s += testo(ox + L + 20, oy + 15, "x", dim=16, math_=True) + testo(ox - 14, oy - L - 16, "y", dim=16, math_=True)
        pts = [(ox + L * t / 100, oy - L * g(t / 100)) for t in range(101)]
        s += polilinea(pts, ARANCIO, 2.6)
        s += testo(ox + 22, oy - L + 10, t1, ARANCIO, 15, ancora="start", math_=True)
        s += testo(ox + 22, oy - L + 34, t2, ARANCIO, 15, ancora="start", math_=True)
    return svg(w, h, s)


def teo_segno_f2():
    w, h = 560, 190
    y = 70
    xs = [170, 290, 410]
    s = schema_segno(80, 500, y, [(x, pedice("x", str(i + 1))) for i, x in enumerate(xs)],
                     [(115, "+", VERDE), (230, "+", VERDE), (350, "−", ROSSO), (460, "+", VERDE)], nome="f ″")
    for x, su, col in ((115, True, VERDE), (230, True, VERDE), (350, False, ROSSO), (460, True, VERDE)):
        s += coppa(x, y + 58, su, col)
    for x in xs[1:]:
        s += punto(x, y + 58, ROSSO, 5)
    s += testo(350, y + 100, "flessi in x₂ e x₃: cambia la concavità", ROSSO, 15, grassetto=True)
    s += testo(170, y + 100, "in x₁ no", GRIGIO, 14)
    return svg(w, h, s)


def teo_flesso_cubica():
    w, h = 600, 290
    P, s = piano_xy(-1.9, 1.9, -3.4, 3.4, 300, h, "y")
    s += curva_xy(P, lambda x: x ** 3, -1.9, 0, ROSSO, -3.4, 3.4)
    s += curva_xy(P, lambda x: x ** 3, 0, 1.9, VERDE, -3.4, 3.4)
    s += punto(*P(0, 0), ARANCIO, 5.5)
    s += testo(*P(-1.85, 2.9), "f(x) = x³", dim=17, ancora="start", math_=True)
    s += testo(*P(1.85, -1.3), "convessa", VERDE, 15, ancora="end")
    s += testo(*P(-1.85, 1.0), "concava", ROSSO, 15, ancora="start")
    cx, y = 450, 110
    s += schema_segno(cx - 90, cx + 90, y, [(cx, "0")], [(cx - 50, "−", ROSSO), (cx, "0", GRIGIO), (cx + 50, "+", VERDE)], nome="f ″")
    s += coppa(cx - 50, y + 58, False, ROSSO) + coppa(cx + 50, y + 58, True, VERDE)
    s += testo(cx, y + 115, "x = 0: flesso", ARANCIO, 16, grassetto=True)
    return svg(w, h, s)


def genera_teoremi():
    return {
        "teoremi-estremi.svg": teo_estremi(),
        "teoremi-fermat-cubica.svg": teo_fermat_cubica(),
        "teoremi-rolle.svg": teo_rolle(),
        "teoremi-lagrange-secante.svg": teo_lagrange(False),
        "teoremi-lagrange-tangente.svg": teo_lagrange(True),
        "teoremi-pendenze.svg": teo_pendenze(),
        "teoremi-segno-derivata.svg": teo_quattro_casi(),
        "teoremi-esempio-parabola.svg": teo_esempio(False),
        "teoremi-esempio-cubica.svg": teo_esempio(True),
        "teoremi-concavita.svg": teo_concavita_tre(),
        "teoremi-segno-derivata-seconda.svg": teo_segno_f2(),
        "teoremi-flesso-cubica.svg": teo_flesso_cubica(),
    }


# ================================================================== TRIGONOMETRIA


def _dir(P, Q):
    """Angolo (matematico, antiorario, y verso l'alto) della direzione P → Q in pixel."""
    return math.atan2(-(Q[1] - P[1]), Q[0] - P[0])


def angolo_v(P, Q, R, raggio, colore, etichetta=None, dist=None, dim=17, math_=True, doppio=False):
    """Arco dell'angolo in P tra i lati PQ e PR (quello minore di π), con etichetta sulla bisettrice."""
    a1, a2 = _dir(P, Q), _dir(P, R)
    if (a2 - a1) % (2 * PI) > PI:
        a1, a2 = a2, a1
    s = arco_angolo(P[0], P[1], raggio, a1, a2, colore)
    if doppio:
        s += arco_angolo(P[0], P[1], raggio + 5, a1, a2, colore)
    if etichetta:
        m = a1 + ((a2 - a1) % (2 * PI)) / 2
        d = dist or raggio + 14
        s += testo(P[0] + d * math.cos(m), P[1] - d * math.sin(m), etichetta, colore, dim, math_=math_)
    return s


def etichetta_lato(P, Q, opposto, t, colore, dist=16, dim=17, math_=True):
    """Etichetta a metà del lato PQ, dalla parte opposta al punto `opposto`."""
    mx, my = (P[0] + Q[0]) / 2, (P[1] + Q[1]) / 2
    nx, ny = -(Q[1] - P[1]), Q[0] - P[0]
    L = math.hypot(nx, ny)
    nx, ny = nx / L, ny / L
    if (opposto[0] - mx) * nx + (opposto[1] - my) * ny > 0:
        nx, ny = -nx, -ny
    return testo(mx + dist * nx, my + dist * ny, t, colore, dim, math_=math_)


def etichetta_vertice(P, centro, t, colore, dist=18, dim=18):
    dx, dy = P[0] - centro[0], P[1] - centro[1]
    L = math.hypot(dx, dy)
    return testo(P[0] + dist * dx / L, P[1] + dist * dy / L, t, colore, dim)


def _versore(P, Q):
    L = math.hypot(Q[0] - P[0], Q[1] - P[1])
    return ((Q[0] - P[0]) / L, (Q[1] - P[1]) / L)


def sul_cerchio_px(cx, cy, r, gradi):
    a = math.radians(gradi)
    return (cx + r * math.cos(a), cy - r * math.sin(a))


def cerchio(cx, cy, r, colore=GRIGIO, spessore=2):
    return f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r}" fill="none" stroke="{colore}" stroke-width="{spessore}"/>'


def triangolo_lati(A, B, C, colore=GRIGIO, spessore=2.4):
    return polilinea([A, B, C, A], colore, spessore)


def trig_canonico():
    A, B, C = (60, 240), (390, 240), (255, 55)
    G = ((A[0] + B[0] + C[0]) / 3, (A[1] + B[1] + C[1]) / 3)
    s = triangolo_lati(A, B, C)
    for P, t in ((A, "A"), (B, "B"), (C, "C")):
        s += etichetta_vertice(P, G, t, ROSSO)
    s += etichetta_lato(B, C, A, "a", VERDE) + etichetta_lato(C, A, B, "b", VERDE) + etichetta_lato(A, B, C, "c", VERDE)
    s += angolo_v(A, B, C, 34, BLU, "α", 52) + angolo_v(B, C, A, 34, BLU, "β", 52) + angolo_v(C, A, B, 30, BLU, "γ", 48)
    return svg(450, 285, s)


def trig_rettangolo(c_px=330, b_px=170, lati=("a", "b", "c"), angoli=("β", "γ"), col_lati=(VERDE, VERDE, VERDE),
                    col_angoli=(BLU, BLU), alfa="α"):
    A = (70, 40 + b_px)
    B, C = (A[0] + c_px, A[1]), (A[0], A[1] - b_px)
    G = ((A[0] + B[0] + C[0]) / 3, (A[1] + B[1] + C[1]) / 3)
    s = triangolo_lati(A, B, C)
    s += quadratino(*A, (1, 0), (0, -1), 14)
    if alfa:
        s += testo(A[0] + 28, A[1] - 28, alfa, BLU, 15, math_=True)
    for P, t in ((A, "A"), (B, "B"), (C, "C")):
        s += etichetta_vertice(P, G, t, ROSSO)
    for (P, Q, O), t, col in zip(((B, C, A), (C, A, B), (A, B, C)), lati, col_lati):
        if t:
            s += etichetta_lato(P, Q, O, t, col, 20)
    if angoli[0]:
        s += angolo_v(B, C, A, 38, col_angoli[0], angoli[0], 62)
    if angoli[1]:
        s += angolo_v(C, A, B, 30, col_angoli[1], angoli[1], 50)
    return svg(A[0] + c_px + 60, A[1] + 45, s)


def trig_area(coseno=False):
    A, B, C = (50, 230), (440, 230), (175, 60)
    H = (C[0], A[1])
    G = ((A[0] + B[0] + C[0]) / 3, (A[1] + B[1] + C[1]) / 3)
    s = triangolo_lati(A, B, C)
    s += linea(*C, *H, GRIGIO, 1.6, "6 5") + quadratino(*H, (1, 0), (0, -1), 12)
    for P, t in ((A, "A"), (B, "B"), (C, "C")):
        s += etichetta_vertice(P, G, t, ROSSO)
    s += testo(H[0], H[1] + 20, "H", ROSSO, 18)
    s += angolo_v(A, B, C, 34, BLU, "α", 52)
    if coseno:
        s += etichetta_lato(C, A, B, "b", VERDE, 18) + etichetta_lato(B, C, A, "a", VERDE, 18)
        s += linea(A[0], A[1] + 40, H[0], H[1] + 40, ARANCIO, 3) + testo((A[0] + H[0]) / 2, A[1] + 58, "b cos α", ARANCIO, 16, math_=True)
        s += linea(H[0], H[1] + 40, B[0], B[1] + 40, VIOLA, 3) + testo((H[0] + B[0]) / 2, A[1] + 58, "c − b cos α", VIOLA, 16, math_=True)
        s += testo(C[0] + 10, (C[1] + H[1]) / 2 + 10, "b sin α", TEAL, 16, ancora="start", math_=True)
        s += angolo_v(B, C, A, 34, BLU, "β", 52) + angolo_v(C, A, B, 26, BLU, "γ", 44)
        return svg(490, 300, s)
    s += etichetta_lato(C, A, B, "b", VERDE, 18) + etichetta_lato(B, C, A, "a", VERDE, 18) + etichetta_lato(A, B, C, "c", VERDE, 40)
    s += angolo_v(B, C, A, 34, BLU, "β", 52) + angolo_v(C, A, B, 26, BLU, "γ", 44)
    s += testo(C[0] + 12, (C[1] + H[1]) / 2, "h", TEAL, 17, ancora="start", math_=True)
    return svg(490, 280, s)


def trig_corda():
    cx, cy, r = 200, 165, 130
    A, B = sul_cerchio_px(cx, cy, r, 180), sul_cerchio_px(cx, cy, r, 72)
    s = cerchio(cx, cy, r) + linea(*A, *sul_cerchio_px(cx, cy, r, 0), ROSSO, 2.6) + linea(*A, *B, ARANCIO, 2.6)
    s += punto(cx, cy, GRIGIO, 4) + testo(cx + 4, cy + 18, "O", dim=16)
    s += testo(A[0] - 16, A[1], "A", ARANCIO, 18) + testo(B[0] + 4, B[1] - 16, "B", ARANCIO, 18)
    s += testo(cx + 70, cy - 14, "diametro", ROSSO, 15) + testo((A[0] + B[0]) / 2 - 14, (A[1] + B[1]) / 2 - 14, "corda", ARANCIO, 15, ancora="end")
    return svg(400, 330, s)


def trig_angolo_centro():
    cx, cy, r = 200, 165, 130
    P, Q, V = sul_cerchio_px(cx, cy, r, 195), sul_cerchio_px(cx, cy, r, 80), sul_cerchio_px(cx, cy, r, -15)
    O = (cx, cy)
    s = cerchio(cx, cy, r) + linea(*P, *Q, ROSSO, 2.6)
    s += linea(*O, *P, GRIGIO, 1.8, "6 5") + linea(*O, *Q, GRIGIO, 1.8, "6 5")
    s += linea(*V, *P, ARANCIO, 1.8, "6 5") + linea(*V, *Q, ARANCIO, 1.8, "6 5")
    s += punto(*O, GRIGIO, 4) + testo(cx + 10, cy + 16, "O", dim=15)
    s += angolo_v(O, P, Q, 24, VIOLA, "2α", 44) + angolo_v(V, P, Q, 40, ARANCIO, "α", 60)
    s += punto(*V, ARANCIO, 4) + testo(V[0] + 14, V[1] + 6, "V", ARANCIO, 16, ancora="start")
    s += testo(P[0] - 14, P[1], "A", ROSSO, 17) + testo(Q[0], Q[1] - 16, "B", ROSSO, 17)
    return svg(400, 330, s)


def trig_stesso_arco():
    cx, cy, r = 200, 165, 130
    P, Q = sul_cerchio_px(cx, cy, r, 205), sul_cerchio_px(cx, cy, r, 62)
    s = cerchio(cx, cy, r) + linea(*P, *Q, ROSSO, 2.6)
    for g in (255, 295, 335):
        V = sul_cerchio_px(cx, cy, r, g)
        s += linea(*V, *P, ARANCIO, 1.8) + linea(*V, *Q, ARANCIO, 1.8) + angolo_v(V, P, Q, 26, ARANCIO, "α", 42, 15)
    for g in (105, 150):
        V = sul_cerchio_px(cx, cy, r, g)
        s += linea(*V, *P, BLU, 1.8) + linea(*V, *Q, BLU, 1.8) + angolo_v(V, P, Q, 18, BLU, "β", 34, 15)
    s += punto(cx, cy, GRIGIO, 4) + testo(cx - 14, cy - 2, "O", dim=15)
    s += testo(P[0] - 16, P[1], "A", ROSSO, 17) + testo(Q[0] + 12, Q[1] - 10, "B", ROSSO, 17)
    s += testo(345, 60, "β = π − α", BLU, 18, ancora="start", math_=True)
    return svg(470, 330, s)


def trig_teorema_corda():
    cx, cy, r = 210, 175, 140
    O = (cx, cy)
    A, C, B = sul_cerchio_px(cx, cy, r, 180), sul_cerchio_px(cx, cy, r, 0), sul_cerchio_px(cx, cy, r, 68)
    D, E = sul_cerchio_px(cx, cy, r, 285), sul_cerchio_px(cx, cy, r, 128)
    s = cerchio(cx, cy, r) + linea(*A, *C, GRIGIO, 1.8, "6 5")
    s += linea(*A, *D, BLU, 1.8) + linea(*B, *D, BLU, 1.8) + angolo_v(D, A, B, 28, BLU, "α", 46)
    s += linea(*A, *E, VERDE, 1.8) + linea(*B, *E, VERDE, 1.8) + angolo_v(E, A, B, 18, VERDE, "β", 34)
    s += linea(*B, *C, BLU, 2.2) + angolo_v(C, A, B, 30, BLU, "α", 48)
    s += quadratino(*B, _versore(B, A), _versore(B, C), 12)
    s += linea(*A, *B, ROSSO, 3)
    s += punto(*O, GRIGIO, 4) + testo(cx - 70, cy - 14, "r", dim=17, math_=True) + testo(cx + 70, cy - 14, "r", dim=17, math_=True)
    s += testo(A[0] - 16, A[1], "A", dim=18) + testo(C[0] + 16, C[1], "C", dim=18) + testo(B[0] + 6, B[1] - 16, "B", dim=18)
    s += testo(D[0], D[1] + 18, "D", BLU, 16) + testo(E[0] - 12, E[1] - 12, "E", VERDE, 16)
    return svg(430, 345, s)


def trig_seni():
    cx, cy, r = 200, 170, 140
    A, B, C = sul_cerchio_px(cx, cy, r, 196), sul_cerchio_px(cx, cy, r, 328), sul_cerchio_px(cx, cy, r, 72)
    G = ((A[0] + B[0] + C[0]) / 3, (A[1] + B[1] + C[1]) / 3)
    s = cerchio(cx, cy, r) + triangolo_lati(A, B, C)
    s += linea(cx, cy, *sul_cerchio_px(cx, cy, r, 342), GRIGIO, 1.6, "6 5") + punto(cx, cy, GRIGIO, 4)
    s += testo(*sul_cerchio_px(cx, cy, r * 0.4, 356), "r", dim=16, math_=True)
    for P, t in ((A, "A"), (B, "B"), (C, "C")):
        s += etichetta_vertice(P, G, t, ROSSO)
    s += etichetta_lato(B, C, A, "a", VERDE) + etichetta_lato(C, A, B, "b", VERDE) + etichetta_lato(A, B, C, "c", VERDE)
    s += angolo_v(A, B, C, 32, BLU, "α", 50) + angolo_v(B, C, A, 30, BLU, "β", 48) + angolo_v(C, A, B, 26, BLU, "γ", 44)
    return svg(400, 340, s)


def trig_esercizio_108():
    cx, cy, r = 210, 185, 140
    O = (cx, cy)
    al = math.degrees(math.asin(0.8))
    B, A, C = sul_cerchio_px(cx, cy, r, 80), sul_cerchio_px(cx, cy, r, 170), sul_cerchio_px(cx, cy, r, 80 - 2 * al)
    s = cerchio(cx, cy, r) + polilinea([A, B, C, A], ROSSO, 2.6)
    s += linea(*O, *A, GRIGIO, 1.6, "6 5") + linea(*O, *B, GRIGIO, 1.6, "6 5") + linea(*O, *C, GRIGIO, 1.6, "6 5")
    s += quadratino(*O, _versore(O, A), _versore(O, B), 12)
    s += angolo_v(O, B, C, 22, VIOLA, "2α", 42) + angolo_v(A, B, C, 40, BLU, "α", 58) + angolo_v(C, A, B, 40, ARANCIO, "π/4", 64, 15)
    s += etichetta_lato(A, B, C, "r√2", ROSSO, 20, 16) + etichetta_lato(B, C, A, "8/5 r", ROSSO, 26, 16)
    s += punto(*O, GRIGIO, 4) + testo(cx - 26, cy - 24, "O", dim=15)
    s += testo(A[0] - 16, A[1], "A", dim=18) + testo(B[0], B[1] - 16, "B", dim=18) + testo(C[0] + 16, C[1] + 4, "C", dim=18)
    return svg(430, 345, s)


def genera_trigonometria():
    return {
        "trig-triangolo-canonico.svg": trig_canonico(),
        "trig-rettangolo.svg": trig_rettangolo(),
        "trig-esempio-ipotenusa-5.svg": trig_rettangolo(320, 240, ("5", "3", "c = ?"), ("β", "γ"), (VERDE, VERDE, ROSSO)),
        "trig-esempio-pi6.svg": trig_rettangolo(330, 190, ("a = ?", "b = ?", "c = √3"), ("π/6", None), (ROSSO, ROSSO, VERDE)),
        "trig-area.svg": trig_area(False),
        "trig-coseno.svg": trig_area(True),
        "trig-corda.svg": trig_corda(),
        "trig-angolo-centro.svg": trig_angolo_centro(),
        "trig-stesso-arco.svg": trig_stesso_arco(),
        "trig-teorema-corda.svg": trig_teorema_corda(),
        "trig-teorema-seni.svg": trig_seni(),
        "trig-esercizio-corde.svg": trig_esercizio_108(),
    }


def scrivi(cartella, figure):
    os.makedirs(cartella, exist_ok=True)
    for nome, contenuto in figure.items():
        with open(os.path.join(cartella, nome), "w", encoding="utf-8") as f:
            f.write(contenuto)
    print(f"{len(figure)} figure in {os.path.relpath(cartella)}")


if __name__ == "__main__":
    scrivi(DIR_MATE, genera_goniometria())
    scrivi(DIR_MATE, genera_probabilita())
    scrivi(DIR_MATE, genera_equazioni())
    scrivi(DIR_MATE, genera_disequazioni())
    scrivi(DIR_MATE, genera_derivate())
    scrivi(DIR_MATE, genera_teoremi())
    scrivi(DIR_MATE, genera_trigonometria())
    scrivi(DIR_FIS, genera_onde())
    scrivi(DIR_FIS, genera_suono())
    scrivi(DIR_FIS, genera_luce())
    scrivi(DIR_FIS, genera_colori())
    scrivi(DIR_FIS, genera_fisica5())
    scrivi(DIR_FIS, genera_fisica5_aggiunte())
