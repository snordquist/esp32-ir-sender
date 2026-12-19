"""Zeichnet aus den Druckdateien, wie die Mutter M3 in der Haube sitzt (anleitung/bilder/d6_mutter_schnitt.png).

Links: senkrechter Schnitt durch die Rückwand in der Mitte, Gehäuse in Einbaulage.
Rechts: waagerechter Schnitt auf Höhe der Mutter, von oben gesehen.
"""
import math
import os

import matplotlib
import trimesh

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon, Rectangle

HIER = os.path.dirname(os.path.abspath(__file__))
DRUCK = os.path.join(HIER, "..", "druck")
ZIEL = os.path.join(HIER, "..", "anleitung", "bilder", "d6_mutter_schnitt.png")

HOEHE = 26.5          # Außenhöhe des Gehäuses
MITTE_X = 30.0        # Schraube hinten in der Mitte
LOCH_Y = -3.6         # Schraubenachse, in Einbaulage (Haube ist im Druck um y gespiegelt)
MUTTER_Z = (14.1, 16.5)  # Mutter M3, 2,4 mm hoch, liegt im Schlitz

haube = trimesh.load(os.path.join(DRUCK, "ir_sender_haube.stl"))
wanne = trimesh.load(os.path.join(DRUCK, "ir_sender_wanne.stl"))

fig, (a, b) = plt.subplots(1, 2, figsize=(11, 5.6), gridspec_kw={"width_ratios": [1, 1.25]})

# --- links: senkrechter Schnitt -------------------------------------------------
for e in wanne.section(plane_origin=[MITTE_X, 0, 0], plane_normal=[1, 0, 0]).discrete:
    a.fill(e[:, 1], e[:, 2], fc="#e4e4e4", ec="#555", lw=1)
for e in haube.section(plane_origin=[MITTE_X, 0, 0], plane_normal=[1, 0, 0]).discrete:
    a.fill(-e[:, 1], HOEHE - e[:, 2], fc="#cfe0ff", ec="#1f5fe0", lw=1)
# Zylinderkopf 5,5 × 3 mm liegt auf der Druckhaut (z = 3,3), der Schaft reicht 16 mm darüber
a.add_patch(Rectangle((LOCH_Y - 1.5, 3.3), 3.0, 16.0, fc="#555", ec="k", alpha=0.35, zorder=4))
a.add_patch(Rectangle((LOCH_Y - 2.75, 0.3), 5.5, 3.0, fc="#555", ec="k", alpha=0.35, zorder=4))
a.add_patch(Rectangle((LOCH_Y - 2.75, MUTTER_Z[0]), 5.5, MUTTER_Z[1] - MUTTER_Z[0], fc="#9a9a9a", ec="k", hatch="///", zorder=5))
a.annotate("", xy=(-0.6, 15.3), xytext=(4.5, 15.3), arrowprops=dict(arrowstyle="-|>", color="#b00000", lw=2))
a.text(4.8, 15.3, "Mutter von innen\nhineinschieben", color="#b00000", va="center", fontsize=9)
a.annotate("Schlitz in der\nRückwand der Haube", xy=(-0.8, 16.9), xytext=(2.5, 22.0), fontsize=9,
           arrowprops=dict(arrowstyle="-", lw=0.8))
a.annotate("M3×16 von unten,\nKopf versenkt", xy=(LOCH_Y + 1.5, 1.5), xytext=(2.5, 4.5), fontsize=9,
           arrowprops=dict(arrowstyle="-", lw=0.8))
a.annotate("0,2 mm Druckhaut", xy=(LOCH_Y + 1.4, 3.4), xytext=(2.5, 8.5), fontsize=9,
           arrowprops=dict(arrowstyle="-", lw=0.8))
a.text(-9.5, 27.3, "außen / hinten", fontsize=8.5, color="#444")
a.text(4.0, 27.3, "innen →", fontsize=8.5, color="#444")
a.set_xlim(-10, 12); a.set_ylim(-0.8, 28.5); a.set_aspect("equal"); a.axis("off")
a.set_title("Schnitt durch die Rückwand (blau Haube, grau Wanne)", fontsize=10)

# --- rechts: waagerechter Schnitt auf Höhe der Mutter, von oben -------------------
z_druck = HOEHE - sum(MUTTER_Z) / 2  # Haube liegt im Druck auf dem Deckel
sec = haube.section(plane_origin=[0, 0, z_druck], plane_normal=[0, 0, 1])
for e in sec.discrete:
    b.fill(e[:, 0], -e[:, 1], fc="#cfe0ff", ec="#1f5fe0", lw=1)
# Mutter: Schlüsselweite 5,5 mm, Ecke voran in den Schlitz
r = 5.5 / 2 / 0.8660
ecken = [(MITTE_X + r * math.sin(math.radians(60 * i)), LOCH_Y + r * math.cos(math.radians(60 * i))) for i in range(6)]
b.add_patch(Polygon(ecken, closed=True, fc="#9a9a9a", ec="k", hatch="///", zorder=5))
b.add_patch(plt.Circle((MITTE_X, LOCH_Y), 1.5, fc="white", ec="k", zorder=6))
b.annotate("", xy=(MITTE_X, 0.9), xytext=(MITTE_X, 5.0), arrowprops=dict(arrowstyle="-|>", color="#b00000", lw=2), zorder=7)
b.text(MITTE_X - 10, 4.6, "innen ↑", fontsize=9, color="#444")
b.text(MITTE_X + 0.8, 3.8, "Mutter von innen", color="#b00000", fontsize=9)
b.annotate("Spitze zentriert\ndie Mutter", xy=(MITTE_X, LOCH_Y - r + 0.3), xytext=(MITTE_X + 5, -8.5), fontsize=9,
           arrowprops=dict(arrowstyle="-", lw=0.8))
b.text(MITTE_X - 10, -8.5, "Rückwand", fontsize=9, color="#1f5fe0")
b.set_xlim(MITTE_X - 11, MITTE_X + 11); b.set_ylim(-10, 6); b.set_aspect("equal"); b.axis("off")
b.set_title("Auf Höhe der Mutter, von oben", fontsize=10)

fig.tight_layout()
fig.savefig(ZIEL, dpi=170, facecolor="white")
print("ok", ZIEL)
