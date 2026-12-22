"""Zeichnet den Lötplan der 30-Pin-Variante: oben.png, unten.png und das zweiseitige loetplan_30pin.pdf (A4 quer)."""
import math
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages
import matplotlib.patheffects as pe
from matplotlib.patches import Circle, FancyArrow, Polygon, Rectangle

import loetplan_daten as d
import pruefen

HIER = os.path.dirname(os.path.abspath(__file__))
HEX = {"gelb": "#f2c200", "blau": "#1f5fe0", "grün": "#14a032", "weiß": "#ffffff", "schwarz": "#111111", "rot": "#e01818"}
DRAHTSCHRITTE = (("s7_draehte_a", "Schritt 7: Drähte 01 bis 07", [f"{i:02d}" for i in range(1, 8)]),
                 ("s8_draehte_b", "Schritt 8: Drähte 08 bis 15", [f"{i:02d}" for i in range(8, 16)]))
GRAU, KUPFER = "#9a9a9a", "#e69500"
X, Y = d.X, d.Y
KANTE_USB = X(d.ERSTE) + 9.98          # Platinenkante des ESP am USB-Ende, aus dem Maßfoto
ESP_L, ESP_B = 51.74, 29.0
ESP_Y = (Y(d.HINTEN) + Y(d.VORN)) / 2


def schnitt(pts):
    l = sum(math.dist((X(a), Y(b)), (X(c), Y(e))) for (a, b), (c, e) in zip(pts, pts[1:]))
    return int(math.ceil((l + 11) / 5) * 5)     # je Ende 1,5 mm durchs Loch und 4 mm abisoliert


def platte(ax, unten):
    fy = (lambda y: 40 - y) if unten else (lambda y: y)
    ax.add_patch(Rectangle((0, 0), 60, 40, fc="#2f7d46", ec="#1b4d2a", lw=1.5, zorder=0))
    for h in range(1, 21):
        for c in range(1, 15):
            ax.add_patch(Circle((X(h), fy(Y(c))), 0.45, fc="#e8e0c8", ec="#9a8f70", lw=0.4, zorder=1))
        for y, va in ((-1.0, "top"), (41.0, "bottom")):
            ax.text(X(h), y, chr(64 + h), ha="center", va=va, fontsize=7.5)
    for c in range(1, 15):
        ax.text(-1.2, fy(Y(c)), c, ha="right", va="center", fontsize=7.5)
        ax.text(61.2, fy(Y(c)), c, ha="left", va="center", fontsize=7.5)
    ax.text(65.5, 20, "USB-Ende", rotation=90, ha="center", va="center", fontsize=9, fontweight="bold")
    ax.text(30, fy(48.5 if not unten else 43.8), "VORNE (LED-Seite)", ha="center", va="center", fontsize=9, fontweight="bold")
    ax.set_xlim(-5, 68)
    ax.set_ylim(*((-6, 45) if unten else (-5, 50)))
    ax.set_aspect("equal")
    ax.axis("off")
    return fy


def esp_pins(ax, fy, blass):
    for reihe in (d.HINTEN, d.VORN):
        x0 = X(d.ERSTE + 14) - 1.27
        ax.add_patch(Rectangle((x0, fy(Y(reihe)) - 1.27), 15 * d.P, 2.54, fc="#222", ec="none", alpha=0.25 if blass else 0.9, zorder=2))
    belegt = {p for pts in d.BRUECKE.values() for p in pts} | {p for w, _, _ in d.DRAHT.values() for p in (w[0], w[-1])}
    for (h, c), n in d.ESP.items():
        t = d.AUFDRUCK.get(n, n.replace("GPIO", "D"))
        nutz = (h, c) in belegt
        ax.add_patch(Circle((X(h), fy(Y(c))), 0.5, fc="#ffd24d" if nutz else "#ddd", ec="none", zorder=3))
        ax.text(X(h), fy(Y(c) + (1.9 if c == 1 else 1.35)), t, ha="center", va="center", fontsize=5.6, rotation=90 if len(t) > 3 else 0,
                color="white", fontweight="bold" if nutz else "normal", alpha=1 if nutz else 0.75, zorder=12)


def schild(ax, x, y, t, fc="#000", fs=6.5):
    ax.text(x, y, t, ha="center", va="center", fontsize=fs, color="white", fontweight="bold", zorder=13,
            bbox=dict(boxstyle="round,pad=0.12", fc=fc, ec="none", alpha=0.85))


def ringe(ax, fy, loecher):
    for h, c in loecher:
        ax.add_patch(Circle((X(h), fy(Y(c))), 1.05, fc="none", ec="#e00000", lw=1.4, zorder=20))


def oben(ax, titel, schritt=None):
    """schritt 2–5: nur bis dahin Verbautes, Früheres grau. None: alles farbig."""
    da = lambda s: schritt is None or s <= schritt
    neu = lambda s: schritt is None or s == schritt
    ton = lambda s, f: f if neu(s) else "#b9b9b9"
    fy = platte(ax, False)
    ax.add_patch(Rectangle((KANTE_USB - ESP_L, ESP_Y - ESP_B / 2), ESP_L, ESP_B, fc="none", ec="white", ls="--", lw=1.2, zorder=3))
    ax.add_patch(Rectangle((KANTE_USB - 5.2, ESP_Y - 4.5), 7.4, 9, fc="none", ec="white", ls="--", lw=1.0, zorder=3))
    if da(3):
        esp_pins(ax, fy, not neu(3))
    if schritt == 2:
        ringe(ax, fy, [p for _, a, b in d.WIDERSTAND.values() for p in (a, b)] + list(d.BAUTEIL["Elko"].values()))
    elif schritt == 3:
        ringe(ax, fy, d.ESP)
    elif schritt == 4:
        ringe(ax, fy, [p for k in ("TSOP", "BC337") for p in d.BAUTEIL[k].values()])
    elif schritt == 5:
        ringe(ax, fy, [p for k in ("IR1", "IR2", "EckeR", "EckeL", "Status") for p in d.BAUTEIL[k].values()])
    for k, (t, a, b) in d.WIDERSTAND.items():
        (xa, ya), (xb, yb) = (X(a[0]), Y(a[1])), (X(b[0]), Y(b[1]))
        ax.plot([xa, xb], [ya, yb], color="#ccc", lw=1.4, zorder=4)
        xm, ym = (xa + xb) / 2, (ya + yb) / 2
        w, h = (6.4, 2.1) if ya == yb else (2.1, 6.4)
        ax.add_patch(Rectangle((xm - w / 2, ym - h / 2), w, h, fc=ton(2, "#e2bd72"), ec="#5a4210", lw=0.7, zorder=5))
        ax.text(xm, ym, t, ha="center", va="center", fontsize=6.3, rotation=0 if ya == yb else 90, zorder=14, fontweight="bold")
    e = d.BAUTEIL["Elko"]
    xm = (X(e["+"][0]) + X(e["−"][0])) / 2
    ax.add_patch(Rectangle((xm - 3.15, Y(e["+"][1]) + 1.2), 6.3, 11, fc=ton(2, "#2b4fa8"), ec="#111", zorder=4))
    ax.text(xm, Y(e["+"][1]) + 7, "100 µF\nliegend", ha="center", va="center", fontsize=6.5, color="white", zorder=14)
    schild(ax, X(e["+"][0]), Y(e["+"][1]), "+", "#b00000", 8)
    schild(ax, X(e["−"][0]), Y(e["−"][1]), "−", "#000", 8)
    if not da(4):
        ax.set_title(titel, fontsize=11, fontweight="bold")
        return
    t = d.BAUTEIL["TSOP"]
    ax.add_patch(Rectangle((X(8) - 0.5, Y(13) - 1.2), 6.1, 4.6, fc=ton(4, "#3a3a5a"), ec="#000", zorder=4))
    ax.add_patch(Circle((X(7), Y(13) + 3.0), 1.3, fc="#666", ec="white", lw=0.6, zorder=5))
    for n, (h, c) in t.items():
        schild(ax, X(h), Y(c) + 1.7, n, fs=5)
    # 2N2222A von oben: runde Seite vorn, flache Seite hinten (zum ESP)
    w = [math.radians(x) for x in range(-33, 214, 3)]
    ax.add_patch(Polygon([(X(18) + 2.4 * math.cos(x), Y(13) + 2.4 * math.sin(x)) for x in w], fc=ton(4, "#111"), ec="#555", zorder=4))
    for n, (h, c) in d.BAUTEIL["BC337"].items():
        schild(ax, X(h), Y(c) + 0.2, n, "#444", 6)
    if not da(5):
        ax.set_title(titel, fontsize=11, fontweight="bold")
        return
    for k, (dx, dy, lab) in {"IR1": (0, 1, "IR 1"), "IR2": (0, 1, "IR 2\n20° hoch"), "EckeR": (.7, .7, "Ecke R"),
                             "EckeL": (-.7, .7, "Ecke L"), "Status": (0, 1, "Status")}.items():
        b = d.BAUTEIL[k]
        xm = sum(X(p[0]) for p in b.values()) / len(b)
        ym = sum(Y(p[1]) for p in b.values()) / len(b)
        ax.add_patch(FancyArrow(xm, ym + (1.2 if dy == 1 else 0), dx * 8.5, dy * 8.5, width=2.8, head_width=4.4, head_length=2.4,
                                length_includes_head=True, fc="#f4f4f4" if k == "Status" else "#e0522a", ec="#222", lw=0.6, zorder=6))
        ax.text(xm + dx * 12, ym + dy * 12 + (0.8 if dy == 1 else 0), lab, ha="center", va="center", fontsize=6.5, fontweight="bold")
        for n, (h, c) in b.items():
            f = {"rot": "#e01818", "grün": "#14a032", "blau": "#1f5fe0"}.get(n, "#000")
            schild(ax, X(h), Y(c), {"rot": "rt", "grün": "gn", "blau": "bl"}.get(n, n), f, 6)
    ax.set_title(titel, fontsize=11, fontweight="bold")


def unten(ax, titel, schritt=None, neu=None):
    """schritt 6: nur Brücken. neu = Drahtnummern dieses Schritts; frühere Drähte grau, spätere fehlen."""
    fy = platte(ax, True)
    esp_pins(ax, fy, True)
    for (h, c), n in d.pins().items():
        if not n.startswith("ESP."):
            ax.add_patch(Circle((X(h), fy(Y(c))), 0.8, fc="#cfcfcf", ec="#555", lw=0.6, zorder=3))
            teil, bein = n.split(".")
            if teil in d.BAUTEIL:
                ax.text(X(h), fy(Y(c)), {"OUT": "O", "GND": "G", "VS": "V", "rot": "r", "grün": "g", "blau": "b"}.get(bein, bein),
                        ha="center", va="center", fontsize=6, zorder=15, fontweight="bold",
                        path_effects=[pe.withStroke(linewidth=1.8, foreground="white")])
    for pts in d.BRUECKE.values():
        ax.plot([X(h) for h, _ in pts], [fy(Y(c)) for _, c in pts], color=KUPFER if schritt in (None, 6) else "#c9b48a", lw=4, solid_capstyle="round", zorder=4)
    for k, loecher in d.KAPTON.items():
        for h, c in loecher if schritt is None or (neu and k in neu) else ():
            ax.add_patch(Rectangle((X(h) - 1.2, fy(Y(c)) - 1.5), 2.4, 3, fc="#ff9d2e", ec="#a85a00", lw=0.6, alpha=0.75, zorder=6))
    for k, (pts, f, _) in d.DRAHT.items():
        if schritt == 6 or (neu and k > max(neu)):
            continue
        xs, ys = [X(h) for h, _ in pts], [fy(Y(c)) for _, c in pts]
        if neu and k not in neu:
            ax.plot(xs, ys, color="#a8b0a8", lw=2.6, solid_capstyle="round", solid_joinstyle="round", zorder=5)
            continue
        ax.plot(xs, ys, color="#000", lw=3.4, solid_capstyle="round", solid_joinstyle="round", zorder=7)
        ax.plot(xs, ys, color=HEX[f], lw=2.3, solid_capstyle="round", solid_joinstyle="round", zorder=7.1)
        for x, y in ((xs[0], ys[0]), (xs[-1], ys[-1])):
            ax.add_patch(Circle((x, y), 0.95, fc="none", ec="#e00000", lw=1.3, zorder=8))
        i = max(range(len(xs) - 1), key=lambda j: math.dist((xs[j], ys[j]), (xs[j + 1], ys[j + 1])))
        t = {"01": 0.12, "02": 0.65, "03": 0.2, "04": 0.8, "06": 0.75, "07": 0.8, "12": 0.35}.get(k, 0.5)
        ax.text(xs[i] + t * (xs[i + 1] - xs[i]), ys[i] + t * (ys[i + 1] - ys[i]), k, fontsize=6.3, ha="center", va="center", fontweight="bold", zorder=16,
                bbox=dict(boxstyle="round,pad=0.12", fc="white", ec="#000", lw=0.7))
    ax.set_title(titel, fontsize=11, fontweight="bold")


def bild(name, zeichner, titel, **k):
    fig, ax = plt.subplots(figsize=(10.5, 8), dpi=170)
    zeichner(ax, titel, **k)
    fig.tight_layout()
    fig.savefig(os.path.join(HIER, name + ".png"), facecolor="white")
    plt.close(fig)


def liste(ax, titel, kopf, zeilen, xs):
    n = len(zeilen) + 1
    ax.set_xlim(0, 100)
    ax.set_ylim(n + 0.3, -0.3)
    ax.axis("off")
    ax.set_title(titel, fontsize=11, fontweight="bold", loc="left")
    for x, t in zip(xs, kopf):
        ax.text(x, 0.4, t, fontsize=8, color="#555", va="center")
    for i, z in enumerate(zeilen, 1):
        ax.plot([0, 100], [i - 0.1] * 2, color="#ddd", lw=0.6)
        for x, t in zip(xs, z):
            if t in HEX:
                ax.plot([x + 0.5, x + 5], [i + 0.4] * 2, color="#000", lw=5)
                ax.plot([x + 0.5, x + 5], [i + 0.4] * 2, color=HEX[t], lw=3.6)
                ax.text(x + 7, i + 0.4, t, fontsize=8.5, va="center")
            else:
                ax.text(x, i + 0.4, t, fontsize=8.5, va="center")


def main():
    if pruefen.main():
        raise SystemExit("Lötplan fehlerhaft, nichts gezeichnet.")
    for f, name, titel in ((oben, "oben", "Oberseite: Bestückung (ESP gestrichelt)"),
                           (unten, "unten", "Unterseite: Verbindungen und Drähte (Platte über die lange Kante gedreht)")):
        bild(name, f, titel)
    os.makedirs(os.path.join(HIER, "bilder"), exist_ok=True)
    for name, titel, schritt in (("s2_widerstaende", "Schritt 2: Widerstände und Elko", 2), ("s3_leisten", "Schritt 3: Buchsenleisten", 3),
                                 ("s4_tsop_bc337", "Schritt 4: IR-Empfänger und Transistor", 4), ("s5_leds", "Schritt 5: LEDs", 5)):
        bild("bilder/" + name, oben, "Oberseite – " + titel, schritt=schritt)
    bild("bilder/s6_bruecken", unten, "Unterseite – Schritt 6: Verbindungen ohne Draht", schritt=6)
    for name, titel, nummern in DRAHTSCHRITTE:
        bild("bilder/" + name, unten, "Unterseite – " + titel, schritt=7, neu=nummern)
    with PdfPages(os.path.join(HIER, "loetplan_30pin.pdf"), metadata={"CreationDate": None}) as pdf:
        fig = plt.figure(figsize=(11.69, 8.27))
        fig.text(0.5, 0.95, "IR-Sender mit 30-Pin-ESP32 (ELEGOO, DevKit V1)", ha="center", fontsize=14, fontweight="bold")
        oben(fig.add_axes([0.0, 0.18, 0.5, 0.7]), "1. Oberseite")
        unten(fig.add_axes([0.5, 0.18, 0.5, 0.7]), "2. Unterseite, über die lange Kante gedreht")
        fig.text(0.04, 0.05, "Vor dem Löten prüfen: ESP mit der USB-Buchse am A-Ende auf die Platte legen. VIN muss über D1 liegen, 3V3 über D11.\n"
                 "Stecken die Stiftreihen nicht zwanglos in Reihe 1 und Reihe 11, nicht löten.\n"
                 "Gelb hinterlegte Stifte sind belegt, alle anderen Stifte des ESP bleiben frei von Zinn und Draht.", fontsize=9, linespacing=1.6)
        pdf.savefig(fig)
        plt.close(fig)
        fig = plt.figure(figsize=(11.69, 8.27))
        liste(fig.add_axes([0.04, 0.42, 0.56, 0.5]), "Drähte in Lötreihenfolge", ["Nr.", "von → nach", "Farbe", "Länge", "Zweck"],
              [[k, f"{d.loch(p[0])} → {d.loch(p[-1])}", f, f"{schnitt(p)} mm", z] for k, (p, f, z) in d.DRAHT.items()], [0, 7, 24, 42, 54])
        liste(fig.add_axes([0.64, 0.58, 0.33, 0.34]), "Zinnbrücken und umgebogene Beine (zuerst)", ["Löcher", "verbindet"],
              [[" – ".join(d.loch(q) for q in p), k] for k, p in d.BRUECKE.items()], [0, 55])
        liste(fig.add_axes([0.04, 0.08, 0.4, 0.27]), "Widerstände", ["Wert", "Löcher", "Aufgabe"],
              [[t, f"{d.loch(a)} – {d.loch(b)}", z] for (t, a, b), z in zip(d.WIDERSTAND.values(), (
                  "IR 1 und IR 2", "Ecken rechts und links", "Status rot", "Status blau", "Status grün", "Basis des Transistors"))], [0, 20, 48])
        liste(fig.add_axes([0.5, 0.03, 0.47, 0.34]), "Durchgang messen, ohne ESP", ["von", "nach", "Soll"],
              [["D1 (VIN)", "D2, A8, M6", "Durchgang"], ["E1 (GND)", "E2, S13, G13", "Durchgang"], ["E11 (GND)", "D12", "Durchgang"], ["D11 (3V3)", "H13", "Durchgang"],
               ["I11 (RX2)", "F13", "Durchgang"], ["D1 (VIN)", "E1 (GND)", "kein Dauerton (Elko)"], ["D11 (3V3)", "E11 (GND)", "kein Durchgang"],
               ["D1 (VIN)", "D11 (3V3)", "kein Durchgang"], ["D1 (VIN)", "L12, A13", "je 22 Ω"], ["N11 (D21)", "R13", "470 Ω"],
               ["G11 (D2)", "E12", "220 Ω"], ["L11 (D18)", "C12", "68 Ω"], ["J11 (TX2)", "B12", "68 Ω"]], [0, 27, 68])
        pdf.savefig(fig)
        plt.close(fig)
    print("ok")


if __name__ == "__main__":
    main()
