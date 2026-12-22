"""Haube der 30-Pin-Variante: aus cad/ir_sender.FCStd, nur die USB-Öffnung ist versetzt. Die Wanne bleibt unverändert.

Aufruf: /Applications/FreeCAD.app/Contents/Resources/bin/freecadcmd variante_30pin/gehaeuse.py
Schreibt haube_30pin.stl/.step (Drucklage, auf dem Deckel) und ir_sender_30pin.FCStd.
"""
import os

import FreeCAD as App
import Mesh
import MeshPart
import Part

V = App.Vector
HIER = os.path.expanduser("~/git/private/esp32-ir-sender/variante_30pin")
QUELLE = os.path.join(HIER, "..", "cad", "ir_sender.FCStd")

# Board: Herstellermaße 51,74 × 29 mm; Lage aus dem Lötplan (Stifte D1–R1 und D11–R11)
X_USB = 54.13 - 3 * 2.54 + 9.98       # Platinenkante am USB-Ende
MITTE_Y = 3.49 + 5 * 2.54             # Mitte zwischen Reihe 1 und Reihe 11
LEISTE_OBEN = 15.6                    # Oberkante der Buchsenleisten
KRAGEN = 2.5                          # Kunststoff der Stiftleiste unter dem Board
OEFFNUNG = (13.6, 14.5, 25.1)         # Breite, Unterkante, Oberkante: für Stecker mit und ohne Kragenhöhe


def kasten(x0, x1, y0, y1, z0, z1):
    return Part.makeBox(x1 - x0, y1 - y0, z1 - z0, V(x0, y0, z0))


def board(kragen):
    z = LEISTE_OBEN + kragen
    return {"ESP_Platine": kasten(X_USB - 51.74, X_USB, MITTE_Y - 14.5, MITTE_Y + 14.5, z, z + 1.6),
            "ESP_Modul": kasten(X_USB - 51.4, X_USB - 25.9, MITTE_Y - 9, MITTE_Y + 9, z + 1.6, z + 4.8),
            "USB_C": kasten(X_USB - 5.2, X_USB + 2.2, MITTE_Y - 4.5, MITTE_Y + 4.5, z + 1.6, z + 4.8)}


def stecker(kragen):
    """Umspritzung 12,4 × 6,6 mm, wie im Ausgangsmodell."""
    m = LEISTE_OBEN + kragen + 3.2
    return kasten(X_USB + 2.2, X_USB + 22, MITTE_Y - 6.2, MITTE_Y + 6.2, m - 3.3, m + 3.3)


q = App.openDocument(QUELLE)
haube, wanne = q.getObject("Haube").Shape.copy(), q.getObject("Wanne").Shape.copy()
haube = haube.fuse(kasten(60.5, 62.9, 7.5, 22.5, 14.0, 24.5)).removeSplitter()
b, z0, z1 = OEFFNUNG
loch = kasten(58.2, 64.0, MITTE_Y - b / 2, MITTE_Y + b / 2, z0, z1)
loch = loch.makeFillet(1.2, [e for e in loch.Edges if abs(e.tangentAt(e.FirstParameter).x) > 0.99])
haube = haube.cut(loch).removeSplitter()
assert haube.isValid() and len(haube.Solids) == 1, "Haube ungültig"

teile = {n: q.getObject(n).Shape.copy() for n in ("Lochraster", "IR_LED_1", "IR_LED_2", "Status_LED", "IR_Ecke_rechts", "IR_Ecke_links",
                                                  "Schraube_M3x16", "Mutter_M3")}
for n in ("TSOP", "BC337"):                       # beide eine Reihe weiter vorn (Reihe 13)
    teile[n] = q.getObject(n).Shape.copy()
    teile[n].translate(V(0, 2.54, 0))
for n, reihe in (("Buchsenleiste_hinten", 1), ("Buchsenleiste_vorn", 11)):
    y = 3.49 + (reihe - 1) * 2.54
    teile[n] = kasten(54.13 - 17 * 2.54 - 1.27, 54.13 - 3 * 2.54 + 1.27, y - 1.25, y + 1.25, 7.1, LEISTE_OBEN)
fehler = 0
for kragen in (0.0, KRAGEN):
    alle = dict(teile, **board(kragen), Stecker=stecker(kragen))
    for g, s in (("Haube", haube), ("Wanne", wanne)):
        for n, t in alle.items():
            v = s.common(t).Volume
            alt = q.getObject(g).Shape.common(q.getObject(n).Shape).Volume if q.getObject(n) else 0
            if v > 0.01:
                print(f"Kragen {kragen}: {g} schneidet {n}: {v:.2f} mm³ (Ausgangsmodell {alt:.2f})")
                fehler += v > alt + 0.01
    namen = list(alle)
    for i, a in enumerate(namen):
        for c in namen[i + 1:]:
            v = alle[a].common(alle[c]).Volume
            if v > 0.01 and {a, c} != {"Schraube_M3x16", "Mutter_M3"}:
                print(f"Kragen {kragen}: {a} schneidet {c}: {v:.2f} mm³")
                fehler += 1
    esp = Part.makeCompound(list(board(kragen).values()))
    print(f"Kragen {kragen}: Luft Board–Haube {esp.distToShape(haube)[0]:.2f} mm, Stecker–Haube {stecker(kragen).distToShape(haube)[0]:.2f} mm")
print("FEHLER" if fehler else "Keine Kollisionen.", "Haube – Wanne:", round(haube.common(wanne).Volume, 3), "mm³")

druck = haube.copy()
druck.rotate(V(0, 0, 0), V(1, 0, 0), 180)
druck.translate(V(0, 0, 26.5))
alt = Mesh.Mesh(os.path.join(HIER, "..", "druck", "ir_sender_haube.stl")).BoundBox
m = MeshPart.meshFromShape(Shape=druck, LinearDeflection=0.03, AngularDeflection=0.2)
m.write(os.path.join(HIER, "haube_30pin.stl"))
druck.exportStep(os.path.join(HIER, "haube_30pin.step"))
print("STL dicht:", m.isSolid(), "neu", m.BoundBox, "alt", alt)

n = App.newDocument("ir_sender_30pin")
for name, s in dict(teile, **board(KRAGEN), Wanne=wanne, Haube=haube).items():
    n.addObject("Part::Feature", name).Shape = s
n.saveAs(os.path.join(HIER, "ir_sender_30pin.FCStd"))
