"""Zeichnet die 2D-Lochpläne (anleitung/bilder/p*.png) und schreibt die Drahtlängen nach laengen.json."""
import os, sys
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Circle, Wedge, FancyArrow

HIER = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HIER, "..", "anleitung", "bilder")
P = 2.54
X = lambda h: 54.13 - (h - 1) * P
Y = lambda c: 3.49 + (c - 1) * P
cx = lambda h: X(h) - 1.27
cy = lambda c: Y(c) + 1.27

ESP_A = {1: '5V', 2: 'CMD', 3: 'SD3', 4: 'SD2', 5: 'G13', 6: 'GND', 7: 'G12', 8: 'G14', 9: 'G27', 10: 'G26',
         11: 'G25', 12: 'G33', 13: 'G32', 14: 'G35', 15: 'G34', 16: 'SVN', 17: 'SVP', 18: 'EN', 19: '3V3'}

# Elko-Beine in Reihe 8: + an J (10), − an K (11) – so ist der Prototyp gelötet.
ELKO_PLUS, ELKO_MINUS = 10, 11

RES = {"R_22a": ("22 Ω", 1, 9, 5), "R_22b": ("22 Ω", 3, 8, 4), "R_220": ("220 Ω", 5, 9, 5), "R_470": ("470 Ω", 14, 9, 5)}
LEDS = {"IR1": ((12, 12), (13, 12), (0, 1), "IR 1"), "IR2": ((15, 12), (16, 12), (0, 1), "IR 2 (20° hoch)"),
        "EckeR": ((1, 13), (1, 14), (0.7, 0.7), "Ecke rechts"), "EckeL": ((20, 13), (20, 14), (-0.7, 0.7), "Ecke links"),
        "Status": ((4, 12), (3, 12), (0, 1), "Status (RGB: Rot an A, langes Bein an K)")}
BR = {"B_5V": [(1, 10), (1, 9)], "B_G13": [(5, 10), (5, 9)], "B_G32": [(13, 10), (13, 9), (14, 9)],
      "B_IR12": [(13, 12), (14, 12), (15, 12)], "B_IR2C": [(16, 12), (17, 12)]}
W = {
    "01": ([(X(1), Y(5)), (X(1), cy(5)), (cx(11), cy(5)), (cx(11), Y(12)), (X(12), Y(12))], "22 Ω → IR 1 Anode"),
    "02": ([(X(14), Y(5)), (X(14), cy(5)), (cx(17), cy(5)), (cx(17), Y(12)), (X(18), Y(12))], "470 Ω → Basis"),
    "03": ([(X(5), Y(5)), (X(5), cy(4)), (cx(4), cy(4)), (cx(4), Y(12)), (X(4), Y(12))], "220 Ω → Status-Anode"),
    "04": ([(X(19), Y(10)), (X(19), cy(10)), (cx(8), cy(10)), (cx(8), Y(12)), (X(8), Y(12))], "3V3 → TSOP VS"),
    "05": ([(X(6), Y(10)), (cx(6), Y(10)), (cx(6), Y(12)), (X(7), Y(12))], "GND → TSOP GND"),
    "06": ([(X(7), Y(12)), (X(7), cy(12)), (X(19), cy(12)), (X(19), Y(12))], "TSOP GND → Emitter"),
    "13": ([(X(8), Y(10)), (X(8), cy(11)), (X(6), cy(11)), (X(6), Y(12))], "GPIO14 → TSOP OUT"),
    "14": ([(X(3), Y(12)), (X(3), cy(12)), (X(7), cy(12)), (X(7), Y(12))], "Status-Kathode → GND"),
    "07": ([(X(1), Y(9)), (X(1), cy(8)), (X(3), cy(8)), (X(3), Y(8))], "5V → zweiter 22 Ω"),
    "08": ([(X(3), Y(4)), (X(3), cy(4)), (cx(1), cy(4)), (cx(1), Y(13)), (X(1), Y(13))], "22 Ω → Ecke rechts Anode"),
    "09": ([(X(1), Y(14)), (X(1), cy(13)), (X(20), cy(13)), (X(20), Y(13))], "Ecke rechts K → Ecke links A"),
    "10": ([(X(20), Y(14)), (X(20), Y(14) + 1.27), (cx(16), Y(14) + 1.27), (cx(16), Y(12)), (X(17), Y(12))], "Ecke links K → Kollektor"),
    "11": ([(X(3), Y(8)), (X(3), cy(7)), (X(ELKO_PLUS), cy(7)), (X(ELKO_PLUS), Y(8))], "5V → Elko +"),
    "12": ([(X(ELKO_MINUS), Y(8)), (X(ELKO_MINUS), cy(8)), (X(6), cy(8)), (X(6), Y(10))], "Elko − → GND"),
}
GREY = "#b8b8b8"
FARBE = {"01": "gelb", "02": "blau", "03": "grün", "04": "weiß", "05": "schwarz", "06": "schwarz", "07": "rot",
         "08": "gelb", "09": "gelb", "10": "gelb", "11": "rot", "12": "schwarz", "13": "blau", "14": "schwarz"}
HEX = {"gelb": "#f2c200", "blau": "#1f5fe0", "grün": "#14a032", "weiß": "#ffffff", "schwarz": "#111111", "rot": "#e01818"}
NEWC = {"res": "#c8962e", "elko": "#2b4fa8", "hdr": "#222222", "led": "#e0522a", "status": "#d9b400", "tsop": "#3a3a5a",
        "bc": "#111111", "br": "#e69500", "w": "#6c5ce7"}


def setup(ax, bottom):
    fy = (lambda y: 40 - y) if bottom else (lambda y: y)
    ax.add_patch(Rectangle((0, 0), 60, 40, fc="#2f7d46", ec="#1b4d2a", lw=1.5, zorder=0))
    for h in range(1, 21):
        for c in range(1, 15):
            ax.add_patch(Circle((X(h), fy(Y(c))), 0.45, fc="#e8e0c8", ec="#9a8f70", lw=0.4, zorder=1))
    for h in range(1, 21):
        ax.text(X(h), -1.6, chr(64 + h), ha="center", va="top", fontsize=7, color="#333")
        ax.text(X(h), 41.6, chr(64 + h), ha="center", va="bottom", fontsize=7, color="#333")
    for c in range(1, 15):
        ax.text(-1.4, fy(Y(c)), str(c), ha="right", va="center", fontsize=7, color="#333")
        ax.text(61.4, fy(Y(c)), str(c), ha="left", va="center", fontsize=7, color="#333")
    ax.text(30, -11 if not bottom else 51, "Spalte (A = USB-Ende, wie auf der Platte gedruckt)", ha="center", va="center", fontsize=7.5, color="#333")
    ax.text(-5.2, 20, "Reihe", rotation=90, ha="center", va="center", fontsize=7.5, color="#333")
    ax.annotate("USB-Ende", xy=(60, 20), xytext=(66.5, 20), ha="left", va="center", fontsize=8, fontweight="bold",
                rotation=90, color="#444")
    vorne = fy(40)
    ax.text(30, vorne + (4.2 if not bottom else -4.2), "▲ VORNE (LED-Seite) ▲" if not bottom else "▼ VORNE (LED-Seite) ▼", ha="center",
            va="bottom" if not bottom else "top", fontsize=8, fontweight="bold", color="#444")
    ax.set_xlim(-8, 70)
    ax.set_ylim(-13, 53)
    ax.set_aspect("equal")
    ax.axis("off")
    return fy


def pad(ax, fy, h, c, col, z=6):
    ax.add_patch(Circle((X(h), fy(Y(c))), 0.85, fc="none", ec=col, lw=1.6, zorder=z))


def draw(fname, bottom, new, old, title=None, esp_labels=False, pads=True):
    fig, ax = plt.subplots(figsize=(7.2, 6.0), dpi=200)
    fy = setup(ax, bottom)
    show = set(new) | set(old)
    col = lambda k, kind: (NEWC[kind] if k in new else GREY)
    al = lambda k: 1.0 if k in new else 0.55
    lw_new = lambda k: 1.0 if k in new else 0.6

    # Header
    for k, c in (("HDR_B", 1), ("HDR_A", 10)):
        if k in show:
            y = fy(Y(c))
            ax.add_patch(Rectangle((X(19) - 1.27, y - 1.27), 19 * P, 2.54, fc=col(k, "hdr"), ec="none",
                                   alpha=0.85 if k in new else 0.35, zorder=2))
            for h in range(1, 20):
                ax.add_patch(Circle((X(h), y), 0.4, fc="#ddd", ec="none", zorder=3))
                if k in new and pads:
                    pad(ax, fy, h, c, "#e00000")
    if esp_labels:
        yb = -4.0 if not bottom else 44.0
        for h, n in ESP_A.items():
            bad = n in ("CMD", "SD3", "SD2", "G12")
            ax.text(X(h), yb, n, rotation=90, ha="center", va="top" if not bottom else "bottom", fontsize=6,
                    color="#d00000" if bad else "#222", fontweight="bold", zorder=9)
        ax.text(X(19) - 2.6, yb, "ESP-Pin\n(Reihe 10)", ha="right", va="top" if not bottom else "bottom", fontsize=6, color="#444")
    # Widerstände
    for k, (lab, h, c1, c2) in RES.items():
        if k not in show: continue
        x = X(h); y1, y2 = fy(Y(c1)), fy(Y(c2))
        ax.plot([x, x], [y1, y2], color="#999" if k not in new else "#777", lw=1.0, zorder=3)
        ym = (y1 + y2) / 2
        ax.add_patch(Rectangle((x - 0.9, ym - 3.2), 1.8, 6.4, fc=col(k, "res"), ec="#5a4210", lw=0.6, zorder=4, alpha=al(k)))
        if k in new:
            ax.text(x + 1.4, ym, lab, rotation=90, ha="left", va="center", fontsize=7, color="white", fontweight="bold", zorder=9)
            if pads:
                pad(ax, fy, h, c1, "#e00000"); pad(ax, fy, h, c2, "#e00000")
    # Elko
    if "ELKO" in show:
        k = "ELKO"
        xm = (X(ELKO_PLUS) + X(ELKO_MINUS)) / 2
        y0 = fy(Y(8) - 1.2); y1 = fy(Y(8) - 1.2 - 11)
        ax.add_patch(Rectangle((xm - 3.15, min(y0, y1)), 6.3, 11, fc=col(k, "elko"), ec="#111", lw=0.6, zorder=4, alpha=al(k) * 0.9))
        if k in new:
            ax.text(X(ELKO_PLUS), fy(Y(8)) + (1.3 if not bottom else -1.3), "+", ha="center", va="center", fontsize=11, color="white",
                    fontweight="bold", zorder=9)
            ax.text(X(ELKO_MINUS), fy(Y(8)) + (1.3 if not bottom else -1.3), "−", ha="center", va="center", fontsize=11, color="white",
                    fontweight="bold", zorder=9)
            ax.text(xm, (y0 + y1) / 2, "100 µF\nliegend", ha="center", va="center", fontsize=6.5, color="white", zorder=9)
            if pads:
                pad(ax, fy, ELKO_PLUS, 8, "#e00000"); pad(ax, fy, ELKO_MINUS, 8, "#e00000")
    # TSOP
    if "TSOP" in show:
        k = "TSOP"
        ax.add_patch(Rectangle((X(8) - 1.2, fy(Y(12)) - 1.4), X(6) - X(8) + 2.4, 2.8, fc=col(k, "tsop"), ec="#000", lw=0.5,
                               zorder=4, alpha=al(k) * 0.85))
        if k in new:
            for h, n in ((6, "OUT"), (7, "GND"), (8, "VS")):
                ax.text(X(h), fy(Y(12)) + (-2.3 if not bottom else 2.3), n, ha="center", va="center", fontsize=5.2,
                        color="white", fontweight="bold", zorder=9, bbox=dict(boxstyle="round,pad=0.1", fc="#000", ec="none", alpha=0.6))
                if pads: pad(ax, fy, h, 12, "#e00000")
            if not bottom:
                ax.add_patch(Circle(((X(6) + X(8)) / 2, fy(Y(12)) + 1.6), 1.0, fc="#555", ec="white", lw=0.6, zorder=8))
                ax.text((X(6) + X(8)) / 2, fy(Y(12)) + 3.6, "Linse", ha="center", fontsize=6.5, color="white", zorder=9)
    # BC337
    if "BC" in show:
        k = "BC"
        xm = X(18); y = fy(Y(12))
        sgn = 1 if not bottom else -1
        # runde Seite nach hinten, flache Seite nach vorn
        ax.add_patch(Wedge((xm, y + sgn * 0.9), 2.6, 180 if sgn > 0 else 0, 360 if sgn > 0 else 180, fc=col(k, "bc"), ec="#000",
                           lw=0.5, zorder=4, alpha=al(k) * 0.9))
        if k in new:
            for h, n in ((17, "C"), (18, "B"), (19, "E")):
                ax.text(X(h), y - sgn * 2.3, n, ha="center", va="center", fontsize=7, color="white", fontweight="bold", zorder=9,
                        bbox=dict(boxstyle="round,pad=0.1", fc="#000", ec="none", alpha=0.6))
                if pads: pad(ax, fy, h, 12, "#e00000")
    # LEDs
    for k, (a, kk, d, lab) in LEDS.items():
        if k not in show: continue
        kind = "status" if k == "Status" else "led"
        xa, ya = X(a[0]), fy(Y(a[1])); xk, yk = X(kk[0]), fy(Y(kk[1]))
        xm, ym = (xa + xk) / 2, (ya + yk) / 2
        dx, dy = d[0], d[1] * (1 if not bottom else -1)
        ax.add_patch(FancyArrow(xm, ym, dx * 5.5, dy * 5.5, width=2.6, head_width=4.2, head_length=2.2, length_includes_head=True,
                                fc=col(k, kind), ec="#222", lw=0.5, zorder=4, alpha=al(k)))
        if k in new:
            for (x, y, n) in ((xa, ya, "A"), (xk, yk, "K")):
                ax.text(x + (0 if k.startswith("Ecke") else 0), y - dy * 1.9 if not k.startswith("Ecke") else y,
                        n, ha="center", va="center", fontsize=7, fontweight="bold", color="white", zorder=9,
                        bbox=dict(boxstyle="round,pad=0.12", fc="#000", ec="none", alpha=0.55) if k.startswith("Ecke") else None)
                if pads: pad(ax, fy, *((a if n == "A" else kk)), "#e00000")
    # Brücken
    for k, pts in BR.items():
        if k not in show: continue
        xs = [X(h) for h, c in pts]; ys = [fy(Y(c)) for h, c in pts]
        ax.plot(xs, ys, color=col(k, "br"), lw=3.2 if k in new else 2, solid_capstyle="round", zorder=7, alpha=al(k))
        if k in new and pads:
            for h, c in pts: pad(ax, fy, h, c, "#e00000", z=8)
    # Drähte
    for k, (pts, lab) in W.items():
        kk = "W" + k
        if kk not in show: continue
        xs = [p[0] for p in pts]; ys = [fy(p[1]) for p in pts]
        if kk in new:
            ax.plot(xs, ys, color="#000", lw=3.4, solid_capstyle="round", solid_joinstyle="round", zorder=6.9)
            ax.plot(xs, ys, color=HEX[FARBE[k]], lw=2.4, solid_capstyle="round", solid_joinstyle="round", zorder=7)
        else:
            ax.plot(xs, ys, color=GREY, lw=1.3, solid_capstyle="round", solid_joinstyle="round", zorder=7, alpha=0.55)
        if kk in new:
            for x, y in (pts[0], pts[-1]):
                ax.add_patch(Circle((x, fy(y)), 0.85, fc="none", ec="#e00000", lw=1.6, zorder=8))
            # Nummer am Anfang
            x0, y0 = pts[1]
            ax.text(x0, fy(y0), k, fontsize=6.5, ha="center", va="center", color="black", fontweight="bold", zorder=10,
                    bbox=dict(boxstyle="round,pad=0.15", fc="white", ec="#000", lw=0.8))
    if title:
        ax.set_title(title, fontsize=10, fontweight="bold")
    fig.tight_layout()
    fig.savefig(f"{OUT}/{fname}.png", facecolor="white")
    plt.close(fig)


R = list(RES); B = list(BR)
WA = ["W01", "W02", "W03", "W04", "W05", "W06", "W13", "W14"]; WB = ["W07", "W08", "W09", "W10", "W11", "W12"]
HDR = ["HDR_A", "HDR_B"]; LED = list(LEDS)
TOP_ALL = R + ["ELKO"] + HDR + ["TSOP", "BC"] + LED
draw("p00_oben_gesamt", False, TOP_ALL, [], "Oberseite – Bestückung (ESP abgenommen)", esp_labels=True, pads=False)
draw("p02_widerstaende", False, R + ["ELKO"], [], "Schritt 2: Widerstände und Elko (Oberseite)")
draw("p03_leisten", False, HDR, R + ["ELKO"], "Schritt 3: Buchsenleisten (Oberseite)", esp_labels=True)
draw("p04_tsop_bc", False, ["TSOP", "BC"], R + ["ELKO"] + HDR, "Schritt 4: TSOP4838 und BC337 (Oberseite)")
draw("p05_leds", False, LED, R + ["ELKO"] + HDR + ["TSOP", "BC"], "Schritt 5: LEDs (Oberseite)")
draw("p06_bruecken", True, B, TOP_ALL, "Schritt 6: Lötbrücken (Unterseite)", esp_labels=True)
draw("p07_draehte_a", True, WA, TOP_ALL + B, "Schritt 7: Drähte 01–06, 13 und 14 (Unterseite)", esp_labels=True)
draw("p08_draehte_b", True, WB, TOP_ALL + B + WA, "Schritt 8: Drähte 07–12 (Unterseite)", esp_labels=True)
draw("p09_unten_gesamt", True, B + WA + WB, TOP_ALL, "Unterseite – fertig", esp_labels=True, pads=False)
print("ok")

import json, math
lens = {}
for k, (pts, lab) in W.items():
    l = sum(math.dist(a, b) for a, b in zip(pts, pts[1:]))
    lens[k] = {"pfad": round(l, 1), "schnitt": int(math.ceil((l + 2 * 1.5 + 2 * 4) / 5) * 5), "farbe": FARBE[k]}
json.dump(lens, open(os.path.join(HIER, "laengen.json"), "w"), ensure_ascii=False, indent=1)
print(lens)
