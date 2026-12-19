# 3D-Bilder der Lötanleitung aus cad/ir_sender_loetplan.FCStd.
# Läuft in FreeCAD mit Oberfläche (Python-Konsole oder Makro), nicht mit dem System-Python:
#   exec(open(os.path.expanduser("~/git/private/esp32-ir-sender/werkzeuge/freecad_bilder.py")).read())
# Schreibt 00–09 und d5 nach anleitung/bilder/. Die Detailbilder d1–d4 bleiben, wie sie sind.
import os
import time

import FreeCAD as App
import FreeCADGui as Gui
from PIL import Image, ImageChops
from PySide import QtGui

V = App.Vector
REPO = os.path.expanduser("~/git/private/esp32-ir-sender")
BILDER = os.path.join(REPO, "anleitung", "bilder")
MODELL = os.path.join(REPO, "cad", "ir_sender_loetplan.FCStd")

# Drähte wie in werkzeuge/plaene.py: WA zuerst, WB (mit 06 und 14 über Kapton) danach.
WA = ("01", "02", "03", "04", "05", "13", "15", "16", "17", "18")


def zuschneiden(f):
    im = Image.open(f).convert("RGB")
    bb = ImageChops.difference(im, Image.new("RGB", im.size, (255, 255, 255))).point(lambda p: 255 if p > 12 else 0).getbbox()
    im.crop((max(0, bb[0] - 20), max(0, bb[1] - 20), min(im.size[0], bb[2] + 20), min(im.size[1], bb[3] + 20))).save(f)


def kamera(richtung):
    zc = V(*richtung).normalize()
    xc = V(0, 0, 1).cross(zc)
    xc.normalize()
    yc = zc.cross(xc)
    return App.Rotation(App.Matrix(xc.x, yc.x, zc.x, 0, xc.y, yc.y, zc.y, 0, xc.z, yc.z, zc.z, 0, 0, 0, 0, 1))


def foto(v, name, rot):
    f = os.path.join(BILDER, name + ".png")
    for _ in range(10):  # die erste Aufnahme nach einem Umschalten ist manchmal leer
        if rot is None:
            v.viewBottom()
        else:
            v.setCameraOrientation(rot)
        Gui.SendMsgToActiveView("ViewFit")
        QtGui.QApplication.processEvents()
        Gui.updateGui()
        time.sleep(0.6)
        v.saveImage(f, 1600, 1100, "White")
        if Image.open(f).convert("L").getextrema()[0] < 200:
            break
    zuschneiden(f)


def bauen():
    offen = [d for d in App.listDocuments().values() if d.FileName == MODELL]
    L = offen[0] if offen else App.openDocument(MODELL)
    Gui.setActiveDocument(L.Name)
    v = Gui.activeDocument().activeView()
    v.setCameraType("Orthographic")
    iso = kamera((0.55, 1.2, 1.1))

    orig = {o.Name: (o.ViewObject.ShapeColor, o.ViewObject.Transparency, o.ViewObject.Visibility) for o in L.Objects}
    N = list(orig)
    R = [n for n in N if n.startswith("R_")]
    E = ["Elko_100uF"]
    H = ["Buchsenleiste_1", "Buchsenleiste_10"]
    T = ["TSOP4838", "BC337"]
    LED = ["IR_LED_1_geradeaus", "IR_LED_2_20Grad_hoch", "IR_LED_Ecke_rechts", "IR_LED_Ecke_links", "Status_LED"]
    B = [n for n in N if n.startswith("Bruecke")]
    D = sorted(n for n in N if n.startswith("Draht"))
    DA = [n for n in D if n[6:8] in WA]
    DB = [n for n in D if n not in DA]
    ALLE = R + E + H + T + LED

    schritte = [
        ("00_uebersicht", ALLE, [], iso),
        ("02_widerstaende", R + E, [], iso),
        ("03_leisten", H, R + E, iso),
        ("04_tsop_bc337", T, R + E + H, iso),
        ("05_leds", LED, R + E + H + T, iso),
        ("06_bruecken", B, ALLE, None),
        ("07_draehte_a", DA, B + ALLE, None),
        ("08_draehte_b", DB, B + DA + ALLE, None),
        ("09_fertig_unten", B + D + ["Loetpunkte"], ALLE, None),
    ]
    try:
        for name, neu, alt, rot in schritte:
            for o in L.Objects:
                n, vo = o.Name, o.ViewObject
                if n == "Lochraster":
                    vo.Visibility, vo.Transparency = True, 0
                elif n in neu:
                    vo.Visibility, vo.Transparency, vo.ShapeColor = True, 0, orig[n][0]
                elif n in alt:
                    vo.Visibility, vo.Transparency, vo.ShapeColor = True, 80, (0.65, 0.65, 0.65)
                else:
                    vo.Visibility = False
            foto(v, name, rot)
        # d5: alles außer dem ESP, schräg von unten
        for o in L.Objects:
            o.ViewObject.ShapeColor, o.ViewObject.Transparency = orig[o.Name][0], orig[o.Name][1]
            o.ViewObject.Visibility = o.Name != "ESP32_ausgeblendet"
        foto(v, "d5_unterseite_schraeg", kamera((0.35, 0.9, -1.0)))
    finally:
        for o in L.Objects:
            o.ViewObject.ShapeColor, o.ViewObject.Transparency, o.ViewObject.Visibility = orig[o.Name]
    print("ok", [s[0] for s in schritte] + ["d5_unterseite_schraeg"])


bauen()
