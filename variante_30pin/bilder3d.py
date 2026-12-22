"""3D-Bilder der 30-Pin-Anleitung: baut die Platte aus loetplan_daten.py und fotografiert jeden Schritt.

Läuft in FreeCAD mit Oberfläche: exec(open(os.path.expanduser("~/git/private/esp32-ir-sender/variante_30pin/bilder3d.py")).read())
Legt ein eigenes Dokument an und schließt es wieder. LEDs und TSOP kommen aus cad/ir_sender_loetplan.FCStd.
"""
import importlib
import math
import os
import re
import sys
import time

import FreeCAD as App
import FreeCADGui as Gui
import Part
from PIL import Image, ImageChops, ImageDraw, ImageFont
from PySide import QtGui

ORT = os.path.expanduser("~/git/private/esp32-ir-sender/variante_30pin")
sys.path.insert(0, ORT)
import loetplan_daten
D = importlib.reload(loetplan_daten)
V = App.Vector
OBEN = 1.6                                    # Oberseite der Platte
RING = {"schwarz": (.05, .05, .05), "braun": (.42, .2, .05), "rot": (.85, .05, .05), "gelb": (.95, .85, .05), "violett": (.5, .1, .7),
        "blau": (.05, .15, .85), "grau": (.55, .55, .55), "gold": (.8, .62, .15)}
RINGE = {"22 Ω": "rot rot schwarz gold braun", "68 Ω": "blau grau schwarz gold braun", "220 Ω": "rot rot schwarz schwarz braun",
         "470 Ω": "gelb violett schwarz schwarz braun"}
LITZE = {"gelb": (.95, .76, 0), "blau": (.12, .37, .88), "grün": (.08, .63, .2), "weiß": (1, 1, 1), "schwarz": (.07, .07, .07), "rot": (.88, .1, .1)}
METALL = (.78, .78, .8)
TEILE = []                                    # (Gruppe, Form, Farbe)
SCHILD = {}                                   # Gruppe → [(Text, Punkt)]


def ort(loch, z=0.0):
    return V(D.X(loch[0]), D.Y(loch[1]), z)


def dazu(g, form, farbe):
    TEILE.append((g, form, farbe))


def stab(a, b, r):
    return Part.makeCylinder(r, (b - a).Length, a, b - a)


def bein(g, loch, z):
    dazu(g, stab(ort(loch, -1.0), ort(loch, z), 0.3), METALL)


def modell():
    platte = Part.makeBox(60, 40, OBEN)
    platte = platte.cut(Part.makeCompound([Part.makeCylinder(0.5, 4, ort((h, c), -1)) for h in range(1, 21) for c in range(1, 15)]))
    dazu("platte", platte, (.16, .46, .25))
    for k, (wert, a, b) in D.WIDERSTAND.items():
        z = OBEN + 1.25
        p, q = ort(a, z), ort(b, z)
        r = (q - p).normalize()
        for l in (a, b):
            bein("widerstand", l, z)
        dazu("widerstand", stab(p, q, 0.3), METALL)
        m = (p + q) * 0.5
        dazu("widerstand", stab(m - r * 2.6, m + r * 2.6, 1.05).fuse([stab(m - r * 3.2, m - r * 1.9, 1.25), stab(m + r * 1.9, m + r * 3.2, 1.25)]),
             (.45, .72, .85))
        for i, f in enumerate(RINGE[wert].split()):
            s = m + r * (-2.7 + i * 1.2 + (0.6 if i == 4 else 0))
            dazu("widerstand", stab(s, s + r * 0.55, 1.31), RING[f])
        SCHILD.setdefault("widerstand", []).append((wert, m + V(0, 0, 1.3)))
    e = D.BAUTEIL["Elko"]
    plus, minus = ort(e["+"]), ort(e["−"])
    m, z = (plus + minus) * 0.5, OBEN + 3.15
    for l in (e["+"], e["−"]):
        bein("widerstand", l, z)
        dazu("widerstand", stab(ort(l, z), ort(l, z) - V(0, 1.4, 0), 0.3), METALL)
    dazu("widerstand", Part.makeCylinder(3.1, 11, V(m.x, m.y - 1.2, z), V(0, -1, 0)), (.1, .16, .42))
    dazu("widerstand", Part.makeCylinder(3.14, 10.6, V(m.x, m.y - 1.4, z), V(0, -1, 0), 50).copy(), (.1, .16, .42))
    streifen = Part.makeCylinder(3.16, 10.4, V(0, 0, 0), V(0, 0, 1), 55)
    lage = App.Placement(V(m.x, m.y - 1.5, z), App.Rotation(V(1, 0, 0), 90))
    streifen.rotate(V(0, 0, 0), V(0, 0, 1), 110)   # zeigt nach oben und zur Seite des Minusbeins
    streifen.Placement = lage.multiply(streifen.Placement)
    dazu("widerstand", streifen, (.85, .87, .9))
    for i in range(len(TEILE) - 7, len(TEILE)):   # Beine, Körper und Streifen: nach vorn statt nach hinten
        g, f, c = TEILE[i]
        TEILE[i] = (g, f.mirror(V(0, m.y, 0), V(0, 1, 0)), c)
    SCHILD["widerstand"] += [("Elko", V(m.x, m.y + 7, z + 3.1)), ("+", ort(e["+"], z)), ("−", ort(e["−"], z))]
    for reihe, t in ((D.HINTEN, "Reihe 1"), (D.VORN, "Reihe 11")):
        x0, y = D.X(D.ERSTE + 14) - 1.27, D.Y(reihe)
        l = Part.makeBox(15 * D.P, 2.5, 8.5, V(x0, y - 1.25, OBEN))
        l = l.cut(Part.makeCompound([Part.makeBox(1, 1, 7, V(D.X(D.ERSTE + i) - .5, y - .5, OBEN + 2)) for i in range(15)]))
        dazu("leiste", l, (.12, .12, .13))
        for i in range(15):
            dazu("leiste", Part.makeBox(.64, .64, 3.5, V(D.X(D.ERSTE + i) - .32, y - .32, -1.5)), (.85, .7, .3))
        SCHILD.setdefault("leiste", []).append((t + ", D bis R", V(D.X(D.ERSTE + 7), y, OBEN + 8.5)))
    # 2N2222A: flache Seite nach hinten, runde Seite zu den LEDs
    t = D.BAUTEIL["BC337"]
    b = ort(t["B"], OBEN + 3)
    koerper = Part.makeCylinder(2.4, 4.6, b).common(Part.makeBox(6, 6, 6, b - V(3, 1.3, 0.5)))
    dazu("tsop", koerper, (.1, .1, .1))
    for n, l in t.items():
        bein("tsop", l, OBEN + 3)
    SCHILD.setdefault("tsop", []).append(("Transistor", b + V(0, 0, 4.6)))
    q = App.openDocument(os.path.join(ORT, "..", "cad", "ir_sender_loetplan.FCStd"), True) if "ir_sender_loetplan" not in App.listDocuments() \
        else App.getDocument("ir_sender_loetplan")
    s = q.getObject("TSOP4838").Shape.copy()
    s.translate(V(0, D.P, 0))
    dazu("tsop", s, (.2, .2, .26))
    SCHILD["tsop"].append(("TSOP4838", V(s.BoundBox.Center.x, s.BoundBox.Center.y, s.BoundBox.ZMax)))
    for n, txt, f in (("IR_LED_1_geradeaus", "IR 1", 0), ("IR_LED_2_20Grad_hoch", "IR 2", 0), ("IR_LED_Ecke_rechts", "Ecke rechts", 0),
                      ("IR_LED_Ecke_links", "Ecke links", 0), ("Status_LED", "Status", 1)):
        s = q.getObject(n).Shape.copy()
        dazu("led", s, (.96, .96, .96) if f else (.95, .45, .28))
        SCHILD.setdefault("led", []).append((txt, V(s.BoundBox.Center.x, s.BoundBox.Center.y, s.BoundBox.ZMax)))
    kante, my = D.X(D.ERSTE) + 9.98, (D.Y(D.HINTEN) + D.Y(D.VORN)) / 2
    z = OBEN + 8.5 + 2.5
    dazu("esp", Part.makeBox(51.74, 29, 1.6, V(kante - 51.74, my - 14.5, z)), (.13, .13, .15))
    dazu("esp", Part.makeBox(18, 18, 3.2, V(kante - 45.4, my - 9, z + 1.6)), (.75, .76, .78))
    dazu("esp", Part.makeBox(6, 18, .8, V(kante - 51.4, my - 9, z + 1.6)), (.1, .1, .1))
    dazu("esp", Part.makeBox(7.4, 9, 3.2, V(kante - 5.2, my - 4.5, z + 1.6)), (.8, .81, .83))
    for reihe in (D.HINTEN, D.VORN):
        dazu("esp", Part.makeBox(15 * D.P, 2.5, 2.5, V(D.X(D.ERSTE + 14) - 1.27, D.Y(reihe) - 1.25, z - 2.5)), (.1, .1, .1))
    SCHILD["esp"] = [("USB", V(kante, my, z + 4.8)), ("VIN", V(D.X(D.ERSTE), D.Y(D.HINTEN), z + 1.6)), ("3V3", V(D.X(D.ERSTE), D.Y(D.VORN), z + 1.6))]
    for w in D.BRUECKE.values():
        for a, c in zip(w, w[1:]):
            dazu("bruecke", stab(ort(a, -.5), ort(c, -.5), .3), METALL)
    for k, (w, f, _) in D.DRAHT.items():
        for a, c in zip(w, w[1:]):
            dazu("draht", stab(ort(a, -1.2), ort(c, -1.2), .38), LITZE[f])
        for a in w[1:-1]:
            dazu("draht", Part.makeSphere(.38, ort(a, -1.2)), LITZE[f])
    for l in D.pins():
        dazu("lot", Part.makeCone(.95, .35, .9, ort(l, 0), V(0, 0, -1)), (.8, .8, .83))


def kamera(richtung):
    zc = V(*richtung).normalize()
    xc = V(0, 0, 1).cross(zc).normalize()
    yc = zc.cross(xc)
    return App.Rotation(App.Matrix(xc.x, yc.x, zc.x, 0, xc.y, yc.y, zc.y, 0, xc.z, yc.z, zc.z, 0, 0, 0, 0, 1))


def foto(v, name, rot, schilder):
    f = os.path.join(ORT, "bilder", name + ".png")
    W, H = 1600, 1100
    for _ in range(10):
        v.setCameraOrientation(rot)
        Gui.SendMsgToActiveView("ViewFit")
        QtGui.QApplication.processEvents()
        Gui.updateGui()
        time.sleep(0.5)
        v.saveImage(f, W, H, "White")
        if Image.open(f).convert("L").getextrema()[0] < 200:
            break
    kam = v.getCamera()                       # Text im Inventor-Format
    mitte = V(*[float(x) for x in re.search(r"position\s+(\S+)\s+(\S+)\s+(\S+)", kam).groups()])
    hoehe = float(re.search(r"height\s+(\S+)", kam)[1])
    xc, yc = rot.multVec(V(1, 0, 0)), rot.multVec(V(0, 1, 0))
    im = Image.open(f).convert("RGB")
    z = ImageDraw.Draw(im)
    schrift = ImageFont.truetype("/System/Library/Fonts/Supplemental/Arial Bold.ttf", 30)
    belegt = []
    for t, p in schilder:
        r = p - mitte
        x, y = W / 2 + r.dot(xc) / hoehe * H, H / 2 - r.dot(yc) / hoehe * H
        if t in "+−":
            z.text((x, y), t, font=schrift, fill="black", anchor="mm", stroke_width=5, stroke_fill="white")
            continue
        yt, breit = y - 62, z.textlength(t, font=schrift) + 24
        while any(abs(x - u) < (breit + b) / 2 and abs(yt - v) < 52 for u, v, b in belegt):
            yt -= 10                          # Schilder stapeln statt überdecken
        belegt.append((x, yt, breit))
        z.line((x, y, x, yt), fill="black", width=3)
        k = z.textbbox((x, yt), t, font=schrift, anchor="mm")
        z.rounded_rectangle((k[0] - 9, k[1] - 7, k[2] + 9, k[3] + 7), 7, fill="white", outline="black", width=2)
        z.text((x, yt), t, font=schrift, fill="black", anchor="mm")
    b = ImageChops.difference(im, Image.new("RGB", im.size, "white")).point(lambda p: 255 if p > 12 else 0).getbbox()
    im.crop((max(0, b[0] - 20), max(0, b[1] - 20), min(W, b[2] + 20), min(H, b[3] + 20))).save(f, optimize=True)


def bauen():
    modell()
    fest = [(i, g, f) for i, (g, f, _) in enumerate(TEILE) if g in ("widerstand", "leiste", "tsop", "led")]
    for n, (i, g, f) in enumerate(fest):
        for j, h, e in fest[n + 1:]:
            if g != h and f.BoundBox.intersect(e.BoundBox) and f.common(e).Volume > .01:
                print("KOLLISION", g, i, h, j, round(f.common(e).Volume, 2))
    trans = Part.makeCompound([f for g, f, _ in TEILE if g == "tsop"][:1])
    print("Transistor – LEDs:", round(min(trans.distToShape(f)[0] for g, f, _ in TEILE if g == "led"), 2), "mm")
    doc = App.newDocument("ir30_bilder")
    try:
        objekte = []
        for i, (g, f, farbe) in enumerate(TEILE):
            o = doc.addObject("Part::Feature", f"{g}_{i}")
            o.Shape = f
            objekte.append((g, o, farbe))
        doc.recompute()
        Gui.setActiveDocument(doc.Name)
        v = Gui.getDocument(doc.Name).activeView()
        v.setCameraType("Orthographic")
        iso, hinten, unten = kamera((.45, 1.1, 1.25)), kamera((.3, -.9, 1.3)), kamera((.35, .8, -1.3))
        alle = ["widerstand", "leiste", "tsop", "led"]
        for name, neu, alt, rot in (("d0_fertig", alle, [], iso), ("d2_widerstaende", ["widerstand"], [], iso),
                                    ("d3_leisten", ["leiste"], ["widerstand"], iso), ("d4_tsop_transistor", ["tsop"], ["widerstand", "leiste"], iso),
                                    ("d4_von_hinten", ["tsop"], [], hinten), ("d5_leds", ["led"], ["widerstand", "leiste", "tsop"], iso),
                                    ("d8_unterseite", ["bruecke", "draht", "lot"], ["led"], unten), ("d10_esp", ["esp"] + alle, [], iso)):
            for g, o, farbe in objekte:
                vo = o.ViewObject
                vo.Visibility = g == "platte" or g in neu or g in alt
                vo.ShapeColor = tuple(float(x) for x in ((.72, .74, .74) if g in alt else farbe))
                vo.LineWidth = 1
                vo.Transparency = 0
            foto(v, name, rot, [] if name in ("d8_unterseite", "d0_fertig") else SCHILD["esp"] if name == "d10_esp" else [s for g in neu for s in SCHILD.get(g, [])])
    finally:
        App.closeDocument(doc.Name)
    print("3D-Bilder fertig")


bauen()
