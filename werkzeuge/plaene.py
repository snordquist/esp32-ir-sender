"""Zeichnet die 2D-Lochpläne (anleitung/bilder/p*.png) und schreibt die Drahtlängen nach laengen.json."""
import json, math, os, sys
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Circle, Wedge, FancyArrow

HIER = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HIER, "..", "anleitung", "bilder")
P = 2.54
X = lambda h: 54.13 - (h - 1) * P
Y = lambda c: 3.49 + (c - 1) * P

# Steckt der ESP mit der USB-Buchse am A-Ende, sitzt die CLK-Reihe vorn in Reihe 10 und die 5V-Reihe hinten in Reihe 1.
# (Bis 2026-12-20 stand hier die 5V-Reihe in Reihe 10 – gespiegelt, der Prototyp lief damit nicht.)
ESP_A = {1: 'CLK', 2: 'SD0', 3: 'SD1', 4: 'G15', 5: 'G2', 6: 'G0', 7: 'G4', 8: 'G16', 9: 'G17', 10: 'G5',
         11: 'G18', 12: 'G19', 13: 'GND', 14: 'G21', 15: 'RX', 16: 'TX', 17: 'G22', 18: 'G23', 19: 'GND'}
ESP_B = {1: '5V', 2: 'CMD', 3: 'SD3', 4: 'SD2', 5: 'G13', 6: 'GND', 7: 'G12', 8: 'G14', 9: 'G27', 10: 'G26',
         11: 'G25', 12: 'G33', 13: 'G32', 14: 'G35', 15: 'G34', 16: 'SVN', 17: 'SVP', 18: 'EN', 19: '3V3'}
FREI = ("CLK", "SD0", "SD1", "G0")  # dürfen in Reihe 10 nichts tragen

# Elko-Beine in Reihe 8: + an J (10), − an K (11) – so ist der Prototyp gelötet.
ELKO_PLUS, ELKO_MINUS = 10, 11

RES = {"R_22a": ("22 Ω", 1, 9, 5), "R_22b": ("22 Ω", 3, 8, 4), "R_220": ("220 Ω", 5, 9, 5), "R_470": ("470 Ω", 14, 9, 5),
       "R_gr": ("68 Ω", 6, 9, 5), "R_bl": ("68 Ω", 7, 9, 5)}
# RGB-Status-LED (gemeinsame Kathode), alle vier Beine in Reihe 12. Der Körper liegt mittig zwischen C und D.
STATUS_BEINE = {(2, 12): ("rt", "#e01818"), (3, 12): ("K", "#111111"), (4, 12): ("gr", "#14a032"), (5, 12): ("bl", "#1f5fe0")}
LEDS = {"IR1": ((12, 12), (13, 12), (0, 1), "IR 1"), "IR2": ((15, 12), (16, 12), (0, 1), "IR 2 (20° hoch)"),
        "EckeR": ((1, 13), (1, 14), (0.7, 0.7), "Ecke rechts"), "EckeL": ((20, 13), (20, 14), (-0.7, 0.7), "Ecke links"),
        "Status": ((4, 12), (3, 12), (0, 1), "Status (RGB)")}
BR = {"B_G2": [(5, 10), (5, 9)], "B_G21": [(14, 10), (14, 9)],
      "B_IR12": [(13, 12), (14, 12), (15, 12)], "B_IR2C": [(16, 12), (17, 12)]}
# Gerade Drähte als (Spalte, Reihe). Zwischenpunkte führen zwischen den Stiften der Buchsenleiste (Reihe 10) hindurch.
WEGE = {
    "01": ([(1, 5), (9.5, 10), (12, 12)], "22 Ω → IR 1 Anode"),
    "02": ([(14, 5), (16.5, 10), (18, 12)], "470 Ω → Basis"),
    "03": ([(5, 5), (3.5, 10), (2, 12)], "220 Ω → Status rot"),
    "04": ([(19, 1), (19.5, 10), (18, 10.6), (8, 12)], "3V3 (S1) → TSOP VS"),
    "05": ([(13, 10), (7, 12)], "GND (M10) → TSOP GND"),
    "13": ([(8, 10), (6, 12)], "GPIO16 → TSOP OUT"),
    "15": ([(9, 10), (7, 5)], "GPIO17 → 68 Ω blau"),
    "16": ([(11, 10), (6, 5)], "GPIO18 → 68 Ω grün"),
    "17": ([(7, 9), (6.5, 10), (5, 12)], "68 Ω → Status blau"),
    "18": ([(6, 9), (5.5, 10), (4, 12)], "68 Ω → Status grün"),
    "19": ([(1, 1), (0.4, 5), (1, 9)], "5V (A1) → erster 22 Ω"),
    "07": ([(1, 9), (3, 8)], "5V → zweiter 22 Ω"),
    "08": ([(3, 4), (1.5, 10), (1, 13)], "22 Ω → Ecke rechts Anode"),
    "09": ([(1, 14), (20, 13)], "Ecke re. K → Ecke li. A"),
    "10": ([(20, 14), (17, 12)], "Ecke links K → Kollektor"),
    "11": ([(3, 8), (ELKO_PLUS, 8)], "5V → Elko +"),
    "12": ([(ELKO_MINUS, 8), (13, 10)], "Elko − → GND (M10)"),
    # zuletzt, über Klebeband auf den Lötstellen in Reihe 12
    "06": ([(7, 12), (19, 12)], "TSOP GND → Emitter"),
    "14": ([(3, 12), (7, 12)], "Status-Kathode → GND"),
}
W = {k: ([(X(h), Y(c)) for h, c in pts], lab) for k, (pts, lab) in WEGE.items()}
GREY = "#b8b8b8"
FARBE = {"01": "gelb", "02": "blau", "03": "grün", "04": "weiß", "05": "schwarz", "06": "schwarz", "07": "rot",
         "08": "gelb", "09": "gelb", "10": "gelb", "11": "rot", "12": "schwarz", "13": "blau", "14": "schwarz",
         "15": "blau", "16": "blau", "17": "grün", "18": "grün", "19": "rot"}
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


def draw(fname, bottom, new, old, title=None, esp_labels=False, pads=True, ax=None, rgb=False):
    """Zeichnet einen Plan als PNG, oder in ein vorhandenes ax (fname None). rgb: Status-LED bunt, Transistor ohne Blickrichtung."""
    fig = None
    if ax is None:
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
            bad = n in FREI
            ax.text(X(h), yb, n, rotation=90, ha="center", va="top" if not bottom else "bottom", fontsize=6,
                    color="#d00000" if bad else "#222", fontweight="bold", zorder=9)
        ax.text(X(19) - 2.6, yb, "ESP-Pin\n(Reihe 10)", ha="right", va="top" if not bottom else "bottom", fontsize=6, color="#444")
        # In Reihe 1 sind nur die beiden Versorgungspins belegt.
        for h in (1, 19):
            ax.text(X(h), fy(Y(1)) + (-1.9 if not bottom else 1.9), ESP_B[h], ha="center", va="center", fontsize=5.5, color="white",
                    fontweight="bold", zorder=9, bbox=dict(boxstyle="round,pad=0.12", fc="#b00000", ec="none"))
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
        if rgb:  # Steckplan: gilt für BC337 und 2N2222A, deshalb rund
            ax.add_patch(Circle((xm, y + sgn * 0.4), 2.6, fc=col(k, "bc"), ec="#000", lw=0.5, zorder=4, alpha=al(k) * 0.9))
        else:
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
                                fc="#f4f4f4" if kind == "status" and k in new else col(k, kind), ec="#222", lw=0.5,
                                zorder=4, alpha=al(k)))
        if kind == "status" and k in new:
            for i, f in enumerate(("#e01818", "#14a032", "#1f5fe0")):
                ax.add_patch(Circle((xm + (i - 1) * 0.85, ym + dy * 2.6), 0.42, fc=f, ec="none", zorder=5))
        if k == "Status" and k in new:
            for (h, c), (n, f) in STATUS_BEINE.items():
                ax.text(X(h), fy(Y(c)) - dy * 1.9, n, ha="center", va="center", fontsize=6, fontweight="bold", color="white",
                        zorder=9, bbox=dict(boxstyle="round,pad=0.12", fc=f, ec="none"))
                if pads: pad(ax, fy, h, c, "#e00000")
        elif k in new:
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
            # Nummer bei 30 % des längsten Stücks, so überdecken sich die Schilder an Kreuzungen nicht
            a0, b0 = max(zip(pts, pts[1:]), key=lambda s: math.dist(*s))
            t = {"14": .5, "17": .75, "18": .75}.get(k, .3)  # sonst lägen Schilder auf D12 bzw. auf 05
            x0, y0 = a0[0] + t * (b0[0] - a0[0]), a0[1] + t * (b0[1] - a0[1])
            ax.text(x0, fy(y0), k, fontsize=6.5, ha="center", va="center", color="black", fontweight="bold", zorder=10,
                    bbox=dict(boxstyle="round,pad=0.15", fc="white", ec="#000", lw=0.8))
    if title:
        ax.set_title(title, fontsize=10, fontweight="bold")
    if fig is None:
        return
    fig.tight_layout()
    fig.savefig(f"{OUT}/{fname}.png", facecolor="white")
    plt.close(fig)


R = list(RES); B = list(BR)
WA = ["W01", "W02", "W03", "W04", "W05", "W13", "W15", "W16", "W17", "W18"]; WB = ["W19", "W07", "W08", "W09", "W10", "W11", "W12", "W06", "W14"]
HDR = ["HDR_A", "HDR_B"]; LED = list(LEDS)
TOP_ALL = R + ["ELKO"] + HDR + ["TSOP", "BC"] + LED
draw("p00_oben_gesamt", False, TOP_ALL, [], "Oberseite – Bestückung (ESP abgenommen)", esp_labels=True, pads=False)
draw("p02_widerstaende", False, R + ["ELKO"], [], "Schritt 2: Widerstände und Elko (Oberseite)")
draw("p03_leisten", False, HDR, R + ["ELKO"], "Schritt 3: Buchsenleisten (Oberseite)", esp_labels=True)
draw("p04_tsop_bc", False, ["TSOP", "BC"], R + ["ELKO"] + HDR, "Schritt 4: TSOP4838 und BC337 (Oberseite)")
draw("p05_leds", False, LED, R + ["ELKO"] + HDR + ["TSOP", "BC"], "Schritt 5: LEDs (Oberseite)")
draw("p06_bruecken", True, B, TOP_ALL, "Schritt 6: Lötbrücken (Unterseite)", esp_labels=True)
draw("p07_draehte_a", True, WA, TOP_ALL + B, "Schritt 7: Drähte 01–05, 13 und 15–18 (Unterseite)", esp_labels=True)
draw("p08_draehte_b", True, WB, TOP_ALL + B + WA, "Schritt 8: Drähte 19 und 07–12, zuletzt 06 und 14 (Unterseite)", esp_labels=True)
draw("p09_unten_gesamt", True, B + WA + WB, TOP_ALL, "Unterseite – fertig", esp_labels=True, pads=False)
print("ok")

lens = {}
for k, (pts, lab) in W.items():
    l = sum(math.dist(a, b) for a, b in zip(pts, pts[1:]))
    lens[k] = {"pfad": round(l, 1), "schnitt": int(math.ceil((l + 2 * 1.5 + 2 * 4) / 5) * 5), "farbe": FARBE[k]}
json.dump(lens, open(os.path.join(HIER, "laengen.json"), "w"), ensure_ascii=False, indent=1)
print(lens)


# ---------- Steck- und Kabelplan auf einem A4-Blatt, mit RGB-LED ----------
def loch(p):
    return f"{chr(64 + p[0])}{p[1]}"


def led_detail(ax):
    ax.set_xlim(0, 10); ax.set_ylim(0, 10); ax.axis("off")
    ax.set_title("Bunte LED (gemeinsame Kathode)", fontsize=9, fontweight="bold", loc="left")
    ax.add_patch(Wedge((3.6, 8.3), 1.35, 0, 180, fc="#f4f4f4", ec="#222", lw=1))
    ax.add_patch(Rectangle((2.25, 7.1), 2.7, 1.2, fc="#f4f4f4", ec="#222", lw=1))
    ax.add_patch(Rectangle((2.0, 6.8), 3.2, 0.35, fc="#dddddd", ec="#222", lw=1))
    # Reihenfolge wie im Plan der Oberseite: links Spalte E (blau) … rechts Spalte B (rot)
    beine = ((2.4, "#1f5fe0", 3.4, "blau → E12 (17)"), (3.2, "#14a032", 3.4, "grün → D12 (18)"),
             (4.0, "#111111", 2.6, "lang, K → C12 (14)"), (4.8, "#e01818", 3.4, "rot → B12 (03)"))
    for i, (x, f, unten, t) in enumerate(beine):
        ax.plot([x, x], [6.8, unten], color=f, lw=3, solid_capstyle="butt")
        ax.annotate(t, xy=(x, unten + 0.2), xytext=(5.9, 6.0 - i * 1.25), fontsize=6.8, va="center", color=f if f != "#111111" else "#111",
                    fontweight="bold", arrowprops=dict(arrowstyle="-", color=f, lw=0.7))
    ax.text(0, 0.6, "Alle vier Beine bleiben dran. Reihenfolge wie oben im\nPlan (E D C B), vorher mit dem Diodentest prüfen.", fontsize=6.5, color="#b00000")


def tabelle(ax, titel, kopf, zeilen, breiten):
    ax.set_xlim(0, sum(breiten)); ax.set_ylim(max(9.2, len(zeilen) + 1.2), -0.2); ax.axis("off")
    ax.set_title(titel, fontsize=9, fontweight="bold", loc="left")
    xs = [sum(breiten[:i]) for i in range(len(breiten))]
    for x, t in zip(xs, kopf):
        ax.text(x, 0.5, t, fontsize=6.5, va="center", color="#555")
    for i, z in enumerate(zeilen):
        y = 1.5 + i
        ax.plot([0, sum(breiten)], [y - 0.5] * 2, color="#ddd", lw=0.6)
        for x, t in zip(xs, z):
            if t in HEX or t == "blank":
                ax.plot([x + .1, x + .9], [y, y], color="#000", lw=4.2, solid_capstyle="round")
                ax.plot([x + .1, x + .9], [y, y], color=HEX.get(t, NEWC["br"]), lw=3, solid_capstyle="round")
                ax.text(x + 1.3, y, t, fontsize=7, va="center")
            else:
                ax.text(x, y, t, fontsize=7, va="center", fontweight="bold" if x == 0 else None)


def steckplan():
    fig = plt.figure(figsize=(11.69, 8.27), dpi=200)
    fig.text(0.5, 0.972, "IR-Sender – Steck- und Kabelplan mit bunter LED", ha="center", va="center", fontsize=13, fontweight="bold")
    a = fig.add_axes([0.01, 0.335, 0.49, 0.585]); b = fig.add_axes([0.5, 0.335, 0.49, 0.585])
    draw(None, False, TOP_ALL, [], "1. Stecken: Oberseite (ESP abgenommen)", esp_labels=True, pads=False, ax=a, rgb=True)
    draw(None, True, B + WA + WB, TOP_ALL, "2. Verkabeln: Unterseite (Platte umgedreht)", esp_labels=True, pads=False, ax=b, rgb=True)
    led_detail(fig.add_axes([0.03, 0.04, 0.24, 0.255]))
    reihe = [k[1:] for k in WA + WB]
    zeile = lambda k: [k, f"{loch(WEGE[k][0][0])} → {loch(WEGE[k][0][-1])}", FARBE[k], f"{lens[k]['schnitt']} mm", WEGE[k][1]]
    br = {"B_G2": "GPIO2", "B_G21": "GPIO21", "B_IR12": "IR 1 → IR 2", "B_IR2C": "IR 2 → Kollektor"}
    for x, w, t, ks in ((0.275, 0.262, "Drähte, in Lötreihenfolge", reihe[:10]), (0.55, 0.262, "", reihe[10:])):
        tabelle(fig.add_axes([x, 0.04, w, 0.255]), t, ["Nr.", "von → nach", "Farbe", "Länge", "Zweck"], [zeile(k) for k in ks],
                [1.2, 3.1, 3.7, 2.2, 7.2])
    tabelle(fig.add_axes([0.83, 0.04, 0.16, 0.255]), "Blanke Brücken", ["Löcher", "verbindet"],
            [[" – ".join(loch(q) for q in BR[k]), br[k]] for k in BR], [5.4, 5.0])
    fig.text(0.03, 0.018, "A10 (CLK), B10, C10 und F10 (GPIO0) bleiben frei.  Vor Draht 06 und 14: Kaptonband über D12–F12 und H12–R12.  68 Ω in F9–F5 und G9–G5.  "
             "Transistor: E S12, B R12, C Q12 – BC337 mit der flachen Seite nach vorn, 2N2222A (E-B-C) nach hinten.",
             fontsize=7, color="#222")
    fig.savefig(os.path.join(OUT, "p10_steckplan.png"), facecolor="white")
    fig.savefig(os.path.join(OUT, "..", "steck_und_kabelplan.pdf"), facecolor="white")
    plt.close(fig)


steckplan()
