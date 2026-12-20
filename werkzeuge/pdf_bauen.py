"""Baut anleitung/ir_sender_loetanleitung.pdf aus den Bildern in anleitung/bilder und laengen.json."""
import os, json
HIER = os.path.dirname(os.path.abspath(__file__))
LEN = json.load(open(os.path.join(HIER, "laengen.json")))
from PIL import Image as PImage, ImageOps
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import (SimpleDocTemplate, Paragraph, Spacer, Image, Table, TableStyle, PageBreak,
                                KeepTogether, ListFlowable, ListItem)
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

# Schrift mit Ω, µ, →: Arial (macOS) oder DejaVu Sans (Linux)
_FONTS = [("/System/Library/Fonts/Supplemental/Arial.ttf", "/System/Library/Fonts/Supplemental/Arial Bold.ttf",
           "/System/Library/Fonts/Supplemental/Arial Italic.ttf"),
          ("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
           "/usr/share/fonts/truetype/dejavu/DejaVuSans-Oblique.ttf")]
_f = next(f for f in _FONTS if all(os.path.exists(x) for x in f))
pdfmetrics.registerFont(TTFont("Arial", _f[0]))
pdfmetrics.registerFont(TTFont("Arial-Bold", _f[1]))
pdfmetrics.registerFont(TTFont("Arial-Italic", _f[2]))
from reportlab.lib.fonts import addMapping
addMapping("Arial", 0, 0, "Arial"); addMapping("Arial", 1, 0, "Arial-Bold"); addMapping("Arial", 0, 1, "Arial-Italic")

BASE = os.path.join(HIER, "..", "anleitung")
IMG = f"{BASE}/bilder"
CROP = f"{BASE}/bilder/_zugeschnitten"
os.makedirs(CROP, exist_ok=True)

GRUEN = colors.HexColor("#1f6b3a")
st = {
    "h0": ParagraphStyle("h0", fontName="Arial-Bold", fontSize=22, leading=27, textColor=GRUEN, spaceAfter=4),
    "inhalt": ParagraphStyle("inhalt", fontName="Arial-Bold", fontSize=15, leading=19, textColor=GRUEN, spaceAfter=8),
    "h1": ParagraphStyle("h1", fontName="Arial-Bold", fontSize=15, leading=19, textColor=GRUEN, spaceBefore=2, spaceAfter=5),
    "h2": ParagraphStyle("h2", fontName="Arial-Bold", fontSize=11, leading=14, spaceBefore=6, spaceAfter=3),
    "p": ParagraphStyle("p", fontName="Arial", fontSize=9.5, leading=13, spaceAfter=4),
    "s": ParagraphStyle("s", fontName="Arial", fontSize=8, leading=10.5, textColor=colors.HexColor("#555555")),
    "t": ParagraphStyle("t", fontName="Arial", fontSize=8.5, leading=11),
    "tb": ParagraphStyle("tb", fontName="Arial-Bold", fontSize=8.5, leading=11),
    "warn": ParagraphStyle("warn", fontName="Arial", fontSize=9.5, leading=13, backColor=colors.HexColor("#fff3cd"),
                           borderColor=colors.HexColor("#e0b000"), borderWidth=0.8, borderPadding=5, spaceBefore=4, spaceAfter=8),
}
P = lambda t, s="p": Paragraph(t, st[s])


def crop(name):
    src = f"{IMG}/{name}.png"; dst = f"{CROP}/{name}.png"
    im = PImage.open(src).convert("RGB")
    bb = ImageOps.invert(im).getbbox()
    if bb:
        pad = 20
        bb = (max(bb[0] - pad, 0), max(bb[1] - pad, 0), min(bb[2] + pad, im.width), min(bb[3] + pad, im.height))
        im = im.crop(bb)
    im.save(dst)
    return dst, im.size


def img(name, width=None, height=None):
    path, (w, h) = crop(name)
    if width and height:
        s = min(width / w, height / h)
    elif width:
        s = width / w
    else:
        s = height / h
    return Image(path, w * s, h * s)


def bullets(items, style="p"):
    return ListFlowable([ListItem(P(i, style), leftIndent=12, value="•") for i in items], bulletType="bullet",
                        start="•", leftIndent=12, bulletFontName="Arial")


def steps(items):
    return ListFlowable([ListItem(P(i), leftIndent=16) for i in items], bulletType="1", leftIndent=16,
                        bulletFontName="Arial-Bold", bulletFontSize=9.5)


def table(rows, widths, header=True, zebra=True):
    data = [[P(c, "tb" if (header and r == 0) else "t") if isinstance(c, str) else c for c in row] for r, row in enumerate(rows)]
    t = Table(data, colWidths=widths, repeatRows=1 if header else 0)
    sty = [("GRID", (0, 0), (-1, -1), 0.4, colors.HexColor("#bbbbbb")),
           ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
           ("TOPPADDING", (0, 0), (-1, -1), 2.5), ("BOTTOMPADDING", (0, 0), (-1, -1), 2.5)]
    if header:
        sty.append(("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#e3efe6")))
    if zebra:
        for r in range(1 if header else 0, len(rows)):
            if r % 2 == 0:
                sty.append(("BACKGROUND", (0, r), (-1, r), colors.HexColor("#f6f6f6")))
    t.setStyle(TableStyle(sty))
    return t


def two_img(a, b, h=None, k=1.0):
    W = 170 * mm
    if h:
        t = Table([[img(a, width=W * 0.5, height=h), img(b, width=W * 0.5, height=h)]], colWidths=[W * 0.5, W * 0.5])
    else:
        t = Table([[img(a, width=W * 0.32, height=60 * mm), img(b, width=W * 0.68 * k)]], colWidths=[W * 0.32, W * 0.68])
    t.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "MIDDLE"), ("ALIGN", (0, 0), (-1, -1), "CENTER")]))
    return t


BOX = "□"
story = []

# ---------- Titel ----------
story += [P("IR-Sender mit ESP32 – Lötanleitung", "h0"),
          P("Lochraster 60 × 40 mm · 4 IR-LEDs · IR-Empfänger · Status-LED · Stand 14.12.2026", "s"),
          Spacer(1, 4 * mm),
          img("00_uebersicht", width=150 * mm, height=72 * mm),
          P("Fertig bestückte Platte, ESP32 abgenommen. Der ESP steckt später in den beiden schwarzen Buchsenleisten.", "s"),
          Spacer(1, 3 * mm),
          P("So liest du die Pläne", "h2"),
          bullets([
              "Jedes Loch hat eine Adresse aus <b>Spalte und Reihe</b>, genau wie auf die Platte gedruckt: <b>M10</b> heißt Spalte M, Reihe 10. "
              "<b>Spalte A–T</b> beginnt am <b>USB-Ende</b>, <b>Reihe 1–14</b> zählt von hinten nach vorn. "
              "Reihe 1 und 10 sind die Buchsenleisten, die LEDs sitzen vorn in Reihe 12–14.",
              "<b>Die bedruckte Seite ist die Oberseite.</b> Liegt die Buchstabenkante (Reihe 14) von dir weg, steht A rechts – "
              "dort ist das USB-Ende. Genau so liegen die Pläne der Oberseite.",
              "<b>Oberseite</b> = Bauteilseite. <b>Unterseite</b> = Lötseite, hier liegen Brücken und Drähte.",
              "Die Platte <b>immer über die lange Kante drehen</b>. Dann bleibt das USB-Ende rechts, nur vorn und hinten tauschen. "
              "Genau so sind die Pläne der Unterseite gezeichnet.",
              "In jedem Schritt ist <b>Neues farbig</b>, schon Verbautes grau. <font color='#e00000'><b>Rote Kreise</b></font> "
              "sind die Lötstellen dieses Schritts.",
              "Am Rand der Pläne steht unter jeder Spalte, welcher ESP-Pin dort in Reihe 10 steckt. "
              "<font color='#d00000'><b>CLK, SD0, SD1 und G0</b></font> (A10, B10, C10, F10) sind tabu: keine Brücke, kein Draht, kein Zinn daneben. In Reihe 1 steckt die andere Pinreihe des ESP; dort sind nur <b>A1 (5V)</b> und <b>S1 (3V3)</b> belegt.",
          ]),
          PageBreak()]

# ---------- Teile / Werkzeug ----------
story += [P("Teile und Werkzeug", "h1"),
          table([["Teil", "Anzahl", "Hinweis"],
                 ["ESP32-DevKitC, 38 Pin (ESP-32S, USB-C)", "1", "wird nur gesteckt"],
                 ["Buchsenleiste 2,54 mm, 8,5 mm hoch, je 19 Pole", "2", "aus zwei 20er- oder einer 40er-Leiste (Schritt 1)"],
                 ["Lochraster 60 × 40 mm", "1", "14 × 20 Löcher"],
                 ["IR-LED TSAL6200 (5 mm)", "4", "langes Bein = Anode (A)"],
                 ["IR-Empfänger TSOP4838", "1", "Linse (Kuppel) nach vorn"],
                 ["Transistor BC337-40", "1", "flache Seite nach vorn"],
                 ["RGB-LED 5 mm, gemeinsame Kathode", "1", "Status, alle drei Farben genutzt (Schritt 5)"],
                 ["Widerstand 22 Ω", "2", "je ein LED-Strang"],
                 ["Widerstand 220 Ω", "1", "Status-LED rot"],
                 ["Widerstand 68 Ω", "2", "Status-LED grün und blau"],
                 ["Widerstand 470 Ω", "1", "Basis"],
                 ["Elko 100–220 µF, ≥ 6,3 V, Ø ≤ 6,3 mm", "1", "Streifen = Minus"],
                 ["Silikonlitze 30 AWG (0,05 mm²), 6 Farben", "ca. 50 cm", "Farben und Längen: Abschnitt „Draht, Farben und Höhen“"],
                 ["Gehäuse: Wanne + Haube", "1", "druck/ir_sender_wanne.stl, …_haube.stl"],
                 ["Innensechskantschraube M3×16 + Mutter M3", "1", "hält Haube und Wanne zusammen"]],
                [80 * mm, 22 * mm, 68 * mm]),
          Spacer(1, 4 * mm),
          table([["Werkzeug", "Warum"],
                 ["Lötkolben 330–350 °C, Meißelspitze", "gibt die Wärme besser ab als eine Nadelspitze"],
                 ["Lötzinn 0,5–0,8 mm mit Flussmittelkern", "bleihaltig (Sn60Pb40) fließt leichter"],
                 ["Flussmittelstift", "für Brücken und nachgelötete Drähte"],
                 ["Entlötlitze oder Entlötpumpe", "zum Korrigieren"],
                 ["Seitenschneider (bündig), Flachzange, Pinzette", "Beine kürzen, biegen, halten"],
                 ["Dritte Hand", "Platte halten"],
                 ["Kaptonband (hitzefest), schmal", "Isolierung über Reihe 12 vor den Drähten 06 und 14 (Schritt 8)"],
                 ["Multimeter mit Durchgangsprüfer", "Prüfen vor dem ersten Einschalten"],
                 ["Schutzbrille", "abgeschnittene Beine fliegen"]],
                [80 * mm, 90 * mm]),
          Spacer(1, 4 * mm),
          P("Eine gute Lötstelle", "h2"),
          steps(["Spitze so ansetzen, dass sie <b>Lötauge und Bein zugleich</b> berührt, 1–2 s warten.",
                 "Zinn an die <b>Gegenseite</b> des Beins halten, nicht an die Spitze. Es fließt zur Wärme.",
                 "Wenig Zinn, bis ein kleiner <b>glänzender Kegel</b> steht. Erst Zinn weg, dann Kolben weg.",
                 "Nicht bewegen, bis es erstarrt ist. Matt und kugelig = kalte Lötstelle: kurz nachwärmen.",
                 "Insgesamt 2–3 s. LEDs, TSOP und Transistor nie länger als 3 s am Stück heizen."]),
          P("Beim Löten lüften – der Rauch kommt vom Flussmittel und reizt die Atemwege. Nach der Arbeit mit bleihaltigem Lot "
            "<b>Hände waschen</b>, nicht nebenher essen.", "p"),
          P("<b>Abgeschnittene Widerstandsbeine aufheben</b> – sie sind die Brücken in Schritt 6.", "warn"),
          PageBreak()]

# ---------- Draht, Farben, Höhen ----------
FARBEN = [["Farbe", "Bedeutung", "Drähte"],
          ["<font color='#e01818'><b>rot</b></font>", "5 V", "07, 11, 19"],
          ["<b>schwarz</b>", "Masse (GND)", "05, 06, 12, 14"],
          ["<b>weiß</b>", "3,3 V", "04"],
          ["<font color='#1f5fe0'><b>blau</b></font>", "Signale vom/zum ESP (Basis, GPIO16, GPIO18, GPIO17)", "02, 13, 15, 16"],
          ["<font color='#14a032'><b>grün</b></font>", "Status-LED (Widerstand → Bein)", "03, 17, 18"],
          ["<font color='#c09a00'><b>gelb</b></font>", "Strom durch die IR-LEDs", "01, 08, 09, 10"],
          ["blank (Beinreste)", "kurze Brücken über benachbarte Löcher", "4 Brücken"]]
story += [P("Draht, Farben und Höhen", "h1"),
          P("Womit wird verbunden?", "h2"),
          bullets(["<b>Bauteilbeine</b> stecken in den Löchern und werden direkt gelötet.",
                   "<b>Blanke Brücken</b> (abgeschnittene Widerstandsbeine) verbinden Löcher, die direkt nebeneinander "
                   "oder über Eck liegen – 5 Stück, Schritt 6.",
                   "<b>Isolierte Drähte</b> nur dort, wo ein Weg andere Lötstellen kreuzt oder länger ist – 18 Stück, Schritt 7 und 8."]),
          P("Welcher Draht? Die 30-AWG-Silikonlitze, nicht die Dupont-Kabel", "h2"),
          bullets(["<b>Strom reicht:</b> Der stärkste Draht trägt rund 160 mA (ein LED-Strang). 30 AWG verträgt auf wenigen Zentimetern "
                   "deutlich mehr. Die 5V-Versorgung des ESP läuft über seinen eigenen Pin, nicht über die Drähte.",
                   "<b>Platz:</b> Unter der Platte sind im Gehäuse 3,5 mm frei, an der engsten Stelle bleiben nach den Drähten nur rund 1 mm. "
                   "Die Silikonlitze ist deutlich unter 1 mm dick (am besten kurz nachmessen), eine Dupont-Ader ca. 1,3 mm – "
                   "zwei gekreuzte Dupont-Adern wären schon zu hoch.",
                   "<b>Hitze:</b> Silikon schmilzt nicht am Lötkolben, PVC (Dupont) schon. Das verzeiht Anfängerfehler.",
                   "Dupont-Kabel eignen sich gut zum <b>Üben</b> auf der Restplatte."]),
          P("Silikonlitze abisolieren", "h2"),
          bullets(["Nur <b>2 mm</b> abisolieren. Die Isolierung ist weich: mit dem Daumennagel gegen den Zeigefinger kneifen und abziehen, "
                   "oder Abisolierzange in der kleinsten Kerbe (0,25 mm).",
                   "Die feinen Adern sofort verdrillen und <b>vorverzinnen</b> – dann spleißt nichts auf.",
                   "Länge nach der Tabelle in Schritt 7/8 zuschneiden. Sie enthält je Ende 1,5 mm für den Weg zum Lötauge und 4 mm Zugabe. "
                   "Nach dem ersten Lötpunkt am Ziel passend kürzen."]),
          P("Farbcode", "h2"),
          table(FARBEN, [42 * mm, 88 * mm, 40 * mm]),
          P("Höhenregel für die Unterseite", "h2"),
          table([["Was", "Wie weit unten herausstehen lassen"],
                 ["Beine von Widerständen, Elko, LEDs, TSOP, BC337", "nach dem Löten auf <b>1 mm</b> kürzen (bündiger Seitenschneider)"],
                 ["Stifte der Buchsenleisten", "<b>nicht kürzen</b> (ragen ca. 1,5 mm heraus). Nur wenn länger als 2,5 mm: auf 1,5 mm kürzen"],
                 ["Drähte", "flach an der Platte, an einer Stelle höchstens <b>zwei</b> Drähte übereinander"],
                 ["Lötstellen", "kleiner Kegel, keine Kugel"]], [70 * mm, 100 * mm]),
          PageBreak()]

# ---------- Schritt 1 ----------
story += [P("Schritt 1 – Vorbereiten", "h1"),
          P("Buchsenleisten kürzen", "h2"),
          P("<b>Zwei 20er-Leisten</b> (wie in der Einkaufsliste): Bei jeder nur die <b>letzte Kammer</b> opfern, wie unten "
            "in Schritt 2 und 3 beschrieben. <b>Eine 40er-Leiste:</b> alle Schritte.", "p"),
          steps(["Bei der 40er-Leiste die <b>20. Kammer</b> abzählen – sie wird geopfert. Danach hast du ein Stück mit 19 und eines mit 20 Polen.",
                 "Den Kontakt der 20. Kammer mit der Flachzange unten am Bein herausziehen (klemmt er, von oben mit einer Nadel nachdrücken).",
                 "Mitten durch die leere Kammer schneiden: Seitenschneider mit der flachen Seite zum Teil, das du behältst, "
                 "oder mit dem Cutter von beiden Seiten einritzen und brechen.",
                 "Beim Stück mit 20 Polen genauso die <b>letzte Kammer</b> opfern: Kontakt herausziehen, durch die leere Kammer schneiden. "
                 "Jetzt hast du zwei Stücke mit je 19 Polen.",
                 "Die Schnittkanten auf flach aufgelegtem Schleifpapier glatt ziehen."]),
          P("Platte vorbereiten", "h2"),
          steps(["Mit Bleistift <b>„USB“</b> an die Schmalseite neben Spalte A schreiben.",
                 "Spalten und Reihen sind aufgedruckt. Reihe 1, 10 und 12 zusätzlich mit Bleistift markieren, dann verzählst du dich nicht.",
                 "Erst auf einer Restplatte üben: fünf Widerstandsbeine, eine Brücke über drei Löcher, einen Draht. "
                 "Eine halbe Stunde Übung spart später Nacharbeit."]),
          Spacer(1, 3 * mm),
          img("p00_oben_gesamt", width=155 * mm),
          P("Gesamtplan der Oberseite – zum Ausdrucken und Abhaken.", "s"),
          PageBreak()]

# ---------- Schritt 2 ----------
story += [P("Schritt 2 – Widerstände und Elko", "h1"),
          P("Sie liegen flach unter dem ESP. Weil die Platte beim Löten auf dem Kopf liegt, kommen die flachsten Teile zuerst.", "p"),
          two_img("02_widerstaende", "p02_widerstaende"),
          table([["Teil", "Loch 1", "Loch 2", BOX],
                 ["22 Ω (Strang 1, für IR 1 + IR 2)", "A9", "A5", BOX],
                 ["22 Ω (Strang 2, für die Eck-LEDs)", "C8", "C4", BOX],
                 ["220 Ω (Status-LED)", "E9", "E5", BOX],
                 ["470 Ω (Basis)", "N9", "N5", BOX],
                 ["68 Ω (Status grün)", "F9", "F5", BOX],
                 ["68 Ω (Status blau)", "G9", "G5", BOX],
                 ["Elko 100 µF, liegend, Körper nach hinten", "+ J8", "− K8", BOX]],
                [88 * mm, 30 * mm, 30 * mm, 12 * mm]),
          Spacer(1, 2 * mm),
          two_img("d2_widerstand_leiste_seite", "d3_elko_seite", h=45 * mm),
          P("Links: Widerstand liegt flach unter dem späteren ESP (grau). Rechts: Elko liegend, Beine direkt am Körper abgewinkelt.", "s"),
          steps(["Widerstand: Beine <b>direkt am Körper</b> (1–2 mm) rechtwinklig biegen, sodass sie von Reihe 9 bis Reihe 5 passen "
                 "(4 Raster, 10,2 mm; beim 22 Ω von Strang 2 von Reihe 8 bis 4). Ganz durchstecken, der Körper <b>liegt auf</b>.",
                 "Auf der Unterseite die Beine leicht <b>nach außen spreizen</b> (45°), dann fällt nichts heraus, wenn du die Platte drehst.",
                 "Elko: Der <b>Streifen</b> auf dem Elko markiert <b>Minus</b> → Spalte K. Beide Beine ca. <b>1 mm hinter dem Gehäuse</b> "
                 "um 90° biegen, durchstecken, bis der Körper flach nach hinten auf der Platte liegt.",
                 "Löten, Beine unten auf <b>1 mm</b> kürzen, <b>Reste aufheben</b> (gerade Stücke ≥ 8 mm sind Brücken für Schritt 6)."]),
          P("<b>Die zwei 68 Ω kamen mit der bunten Status-LED dazu.</b> Sind die Buchsenleisten schon eingelötet, lassen sie sich "
            "nachträglich setzen, F9–F5 und G9–G5 sind frei. Unten liegt F9 direkt neben dem Leistenstift F10 (GPIO0): "
            "wenig Zinn, kein Kontakt zum Stift.", "warn"),
          PageBreak()]

# ---------- Schritt 3 ----------
story += [P("Schritt 3 – Buchsenleisten", "h1"),
          two_img("03_leisten", "p03_leisten"),
          table([["Leiste", "Löcher", BOX],
                 ["vordere Leiste (5V/3V3-Seite des ESP)", "Reihe 10, Spalte A–S", BOX],
                 ["hintere Leiste", "Reihe 1, Spalte A–S", BOX]], [88 * mm, 60 * mm, 12 * mm]),
          Spacer(1, 2 * mm),
          steps(["Spalte T bleibt bei beiden Leisten frei.",
                 "Die Leiste <b>bis zum Anschlag</b> einstecken: Der Kunststoff liegt plan auf der Platte, die Stifte ragen unten ca. 1,5 mm heraus. "
                 "<b>Nicht kürzen.</b>",
                 "Den ESP in <b>beide</b> Leisten stecken, USB-Buchse nach rechts, und das Ganze in die Platte setzen. "
                 "<b>Gegenprobe an der Beschriftung des ESP:</b> Der Pin <b>5V</b> steckt hinten in <b>A1</b>, der Pin <b>CLK</b> vorn in <b>A10</b>. "
                 "Der ESP ist die Lehre für den Abstand der Leisten.",
                 "Erst je <b>einen Stift an beiden Enden</b> jeder Leiste anlöten. Prüfen, ob beide Leisten gerade und plan aufliegen.",
                 "Dann die übrigen 17 Stifte je Leiste löten.",
                 "<b>ESP wieder abziehen.</b> Bis Schritt 10 bleibt er draußen."]),
          P("Kritisch: A10, B10, C10 (CLK, SD0, SD1 – Leitungen zum Flash) und F10 (GPIO0). Dort darf kein Zinn zum Nachbarloch "
            "laufen, sonst startet der ESP nicht. Dasselbe gilt in Reihe 1 für B1, C1 und D1 (CMD, SD3, SD2). <b>B1 neben 5V ist keine "
            "Masse</b>, auch wenn auf manchen Boards dort „GND“ oder „CND“ steht. Masse liegt in Reihe 10 an <b>M10</b> und S10.", "warn"),
          PageBreak()]

# ---------- Schritt 4 ----------
story += [P("Schritt 4 – IR-Empfänger und Transistor", "h1"),
          two_img("04_tsop_bc337", "p04_tsop_bc"),
          table([["Teil", "Beine", "Ausrichtung", BOX],
                 ["TSOP4838", "OUT F12 · GND G12 · VS H12", "Kuppel (Linse) nach <b>vorn</b>", BOX],
                 ["BC337", "C → Q12 · B → R12 · E → S12", "flache Seite nach <b>vorn</b>", BOX]],
                [24 * mm, 70 * mm, 54 * mm, 12 * mm]),
          Spacer(1, 2 * mm),
          img("d4_tsop_bc337_nah", width=105 * mm),
          P("TSOP (links, Kuppel nach vorn) und BC337 (rechts, flache Seite nach vorn) zwischen Leiste und LEDs.", "s"),
          steps(["<b>TSOP:</b> Von vorn auf die Kuppel geschaut sind die Beine von links nach rechts OUT – GND – VS. "
                 "<b>So weit einstecken, bis der Körper aufsitzt.</b> "
                 "So liegt die Linse hinter dem Fenster der Haube.",
                 "<b>BC337:</b> Von vorn auf die flache Seite geschaut sind die Beine von links nach rechts C – B – E. "
                 "<b>Nicht ganz durchdrücken</b>: ca. 3 mm Bein zwischen Körper und Platte lassen, die Beine gerade, nicht gespreizt. "
                 "Die Höhe ist unkritisch, darüber sind 8 mm Luft.",
                 "Jeweils das mittlere Bein zuerst löten, Sitz prüfen, dann die äußeren. Höchstens 3 s je Bein. Unten auf 1 mm kürzen."]),
          P("Gegenprobe vor dem Einlöten: Die Pinbelegung steht auf dem Datenblatt des Herstellers. "
            "Beim BC337 hilft der Diodentest des Multimeters: Rot an B, Schwarz an C bzw. E zeigt je ca. 0,6–0,7 V.", "s"),
          PageBreak()]

# ---------- Schritt 5 ----------
story += [P("Schritt 5 – LEDs, ausgerichtet in der Wanne", "h1"),
          two_img("05_leds", "p05_leds", k=0.72),
          table([["LED", "Anode A (langes Bein)", "Kathode K", "Richtung", BOX],
                 ["IR 1", "L12", "M12", "geradeaus", BOX],
                 ["IR 2", "O12", "P12", "20° nach oben", BOX],
                 ["IR Ecke rechts", "A13", "A14", "45° nach rechts vorn", BOX],
                 ["IR Ecke links", "T13", "T14", "45° nach links vorn", BOX],
                 ["Status RGB (s. u.)", "rot B12 · grün D12 · blau E12", "C12 (langes Bein)", "geradeaus", BOX]],
                [32 * mm, 40 * mm, 28 * mm, 48 * mm, 12 * mm]),
          Spacer(1, 2 * mm),
          Table([[img("d1_led_schnitt", width=42 * mm),
                   [P("Schnitt durch IR 1 in Wanne und Haube: Die LED liegt waagerecht im Schlitz, ihre Beine knicken direkt "
                      "hinter dem Bund nach unten durch die Platte. Der Bund schwebt 0,1 mm über der Platte.", "s"),
                    P("<b>Vor dem Biegen die Anode markieren</b> (z. B. Edding-Punkt auf dem langen Bein). Nach dem Biegen und "
                      "Kürzen sind beide Beine gleich lang. Zweites Merkmal: Die <b>abgeflachte Stelle am Bund</b> liegt auf der "
                      "Seite der Kathode.", "warn")]]], colWidths=[56 * mm, 114 * mm],
                style=TableStyle([("VALIGN", (0, 0), (-1, -1), "MIDDLE")])),
          P("Die LEDs liegen waagerecht und schauen durch die Wand. Ihre Lage gibt die <b>Wanne als Lehre</b> vor:", "p"),
          steps(["Platte ohne LEDs in die Wanne legen.",
                 "LED von oben in ihren Schlitz legen, Kuppel nach außen. Die Beine zeigen nach hinten über die Platte.",
                 "Jedes Bein mit der Pinzette <b>ca. 1 mm hinter dem Bund</b> rechtwinklig nach unten biegen und in sein Loch stecken "
                 "(die Löcher liegen direkt hinter dem Bund). Bei den Eck-LEDs laufen die Beine schräg nach hinten zu ihren Löchern. "
                 "<b>IR 2</b> liegt 20° geneigt im Schlitz: Die Beine erst nach dem Einlegen biegen, sodass sie ohne Zug senkrecht "
                 "in ihre Löcher gehen – der Knick ist dann flacher als 90°. "
                 "Nicht ganz durchziehen: Die LED muss im Schlitz liegen, nicht auf der Platte.",
                 "Alle fünf LEDs so einsetzen. Jede LED von <b>oben</b> mit einem Punkt Zinn am Lötauge anheften "
                 "(die Platte ist beidseitig).",
                 "Platte herausnehmen, auf der Unterseite fertig löten, Beine kürzen.",
                 "Probe: Platte wieder einlegen – alle LEDs müssen ohne Druck in ihren Schlitzen liegen."]),
          P("<b>Status-LED: RGB mit gemeinsamer Kathode, alle vier Beine bleiben dran.</b> Diodentest: Schwarz an das lange Bein, "
            "Rot an ein kurzes – die Farbe glimmt. Üblich ist die Reihenfolge rot – lang – grün – blau. Die LED so in den Schlitz legen, "
            "dass das <b>rote Bein nach B12</b>, das <b>lange nach C12</b>, <b>grün nach D12</b> und <b>blau nach E12</b> geht. "
            "Die vier Beine liegen enger als das Raster: die äußeren beiden nach dem Knick leicht auseinanderbiegen. "
            "Das lange Bein vor dem Biegen markieren.", "warn"),
          PageBreak()]

# ---------- Schritt 6 ----------
story += [P("Schritt 6 – Lötbrücken auf der Unterseite", "h1"),
          img("p06_bruecken", width=150 * mm),
          table([["Brücke", "Löcher", "verbindet", BOX],
                 ["GPIO2", "E10 – E9", "GPIO2 → 220 Ω", BOX],
                 ["GPIO21", "N10 – N9", "GPIO21 → 470 Ω", BOX],
                 ["IR 1 → IR 2", "M12 – N12 – O12", "Kathode IR 1 → Anode IR 2", BOX],
                 ["IR 2 → C", "P12 – Q12", "Kathode IR 2 → Kollektor", BOX]],
                [26 * mm, 64 * mm, 58 * mm, 12 * mm]),
          Spacer(1, 2 * mm),
          steps(["Ein abgeschnittenes Widerstandsbein gerade ziehen, flach über die Lötaugen legen und an <b>jedem</b> Auge anlöten.",
                 "Bei zwei benachbarten Löchern genügt es, die beiden Beinreste zueinander zu biegen und zu verlöten.",
                 "Wo schon ein Bauteilbein steckt, die Brücke an dessen Lötstelle anlegen und kurz nachwärmen (Flussmittel hilft).",
                 "<b>A10 bekommt keine Brücke</b>, obwohl A9 direkt daneben liegt: A10 ist CLK. Die 5 V kommen in Schritt 8 per Draht 19 von A1.",
                 "Kein Zinn von N10 hinüber nach <b>M10</b> – dort liegt Masse."]),
          PageBreak()]

# ---------- Schritt 7 + 8 ----------
WA = [["01", "A5", "L12", "22 Ω Strang 1 → Anode IR 1"],
      ["02", "N5", "R12", "470 Ω → Basis"],
      ["03", "E5", "B12", "220 Ω → Status rot"],
      ["04", "S1", "H12", "3V3-Pin → TSOP VS"],
      ["05", "M10", "G12", "GND-Pin → TSOP GND"],
      ["13", "H10", "F12", "GPIO16 → TSOP OUT"],
      ["15", "I10", "G5", "GPIO17 → 68 Ω blau"],
      ["16", "K10", "F5", "GPIO18 → 68 Ω grün"],
      ["17", "G9", "E12", "68 Ω → Status blau"],
      ["18", "F9", "D12", "68 Ω → Status grün"]]
WB = [["19", "A1", "A9", "5V-Pin → 22 Ω Strang 1"],
      ["07", "A9", "C8", "5V → 22 Ω Strang 2"],
      ["08", "C4", "A13", "22 Ω Strang 2 → Anode Ecke rechts"],
      ["09", "A14", "T13", "Kathode Ecke rechts → Anode Ecke links"],
      ["10", "T14", "Q12", "Kathode Ecke links → Kollektor"],
      ["11", "C8", "J8", "5V → Elko +"],
      ["12", "K8", "M10", "Elko − → GND-Pin"],
      ["06", "G12", "S12", "TSOP GND → Emitter, über das Band"],
      ["14", "C12", "G12", "Kathode Status → TSOP GND, über das Band"]]
hdr = ["Nr.", "von", "nach", "Zweck", "Farbe", "Länge", BOX]
FHEX = {"gelb": "#c09a00", "blau": "#1f5fe0", "grün": "#14a032", "weiß": "#777777", "schwarz": "#000000", "rot": "#e01818"}
def wrows(rows):
    out = []
    for r in rows:
        f = LEN[r[0]]["farbe"]
        out.append(r + [f"<font color='{FHEX[f]}'><b>{f}</b></font>", f"{LEN[r[0]]['schnitt']} mm", BOX])
    return out
WW = [12 * mm, 18 * mm, 18 * mm, 68 * mm, 18 * mm, 16 * mm, 10 * mm]
story += [P("Schritt 7 – Drähte: Signale und Masse", "h1"),
          img("p07_draehte_a", width=150 * mm),
          table([hdr] + wrows(WA), WW),
          Spacer(1, 2 * mm),
          steps(["Draht nach der Tabelle zuschneiden, an beiden Enden 2 mm abisolieren, vorverzinnen.",
                 "Die Löcher an den Enden sind schon belegt. Das verzinnte Ende <b>flach an den Beinstumpf</b> bzw. Leistenstift legen, "
                 "mit der Pinzette halten und die vorhandene Lötstelle kurz nachwärmen, bis das Zinn den Draht umschließt.",
                 "Ein Ende löten, den Draht <b>gerade</b> zum Ziel legen, dort kürzen und das zweite Ende löten. Er soll straff "
                 "anliegen, aber <b>nicht ziehen</b> – dauernder Zug löst das Lötauge.",
                 "In Reihe 10 stehen die Leistenstifte heraus. Dort <b>zwischen zwei Stiften</b> durchführen: 01 zwischen I und J, "
                 "02 zwischen P und Q, 03 zwischen C und D, 17 zwischen F und G, 18 zwischen E und F. 04 kommt von S1, läuft außen an S10 vorbei (zwischen S und T) und dann vor R10 entlang. Die Stifte halten den Draht in der Spur.",
                 "Kreuzungen sind erlaubt, die Drähte sind isoliert. Höchstens zwei übereinander.",
                 "Nach jedem Draht im Plan abhaken."]),
          PageBreak(),
          P("Schritt 8 – Drähte: 5V, Elko, Eck-LEDs und Masse", "h1"),
          img("p08_draehte_b", width=150 * mm),
          table([hdr] + wrows(WB), WW),
          Spacer(1, 2 * mm),
          steps(["Drähte <b>19 und 07–12</b> wie in Schritt 7 löten. <b>19</b> am Plattenrand neben Spalte A entlangführen, nicht über die "
                 "Lötstelle A5. <b>08</b> in Reihe 10 zwischen den Stiften A und B durchführen.",
                 "Alle Beine in Reihe 12 auf 1 mm kürzen. Jetzt einen schmalen Streifen <b>Kaptonband</b> über die Lötstellen D12–F12 und "
                 "einen über H12–R12 kleben. <b>C12, G12 und S12 bleiben frei.</b>",
                 "<b>Zuletzt 06 und 14</b> gerade über das Band legen und löten. Das Band verhindert, dass sich ein Beinstumpf durch die "
                 "weiche Isolierung drückt."]),
          P("Alle Drähte müssen flach liegen: Unter der Platte ist an der engsten Stelle nur rund 1 mm Luft bis zum Boden. "
            "Den Rand der Platte frei lassen, dort liegt sie in der Wanne auf.", "warn"),
          PageBreak()]

# ---------- Schritt 9 ----------
story += [P("Schritt 9 – Prüfen, bevor der ESP draufkommt", "h1"),
          two_img("d5_unterseite_schraeg", "p09_unten_gesamt", h=62 * mm),
          P("Sichtprüfung", "h2"),
          bullets(["Platte gegen das Licht halten, mit Lupe oder Handy-Zoom jede Lötstelle ansehen: glänzend, kegelförmig, kein Zinn zum Nachbarloch.",
                   "Besonders A10, B10, C10 und F10 (CLK, SD0, SD1, GPIO0).",
                   "Beinreste ≤ 1 mm, Drähte flach."]),
          P("Durchgangsprüfung mit dem Multimeter", "h2"),
          table([["Netz", "Diese Löcher müssen untereinander Durchgang haben", BOX],
                 ["5V", "A1 · A9 · C8 · Elko + J8", BOX],
                 ["GND", "M10 · Elko − K8 · TSOP GND G12 · Emitter S12 · Status K C12", BOX],
                 ["3V3", "S1 · TSOP VS H12", BOX],
                 ["GPIO16", "H10 · TSOP OUT F12", BOX],
                 ["GPIO21", "N10 · N9", BOX],
                 ["Basis", "N5 · Basis R12", BOX],
                 ["GPIO2", "E10 · E9", BOX],
                 ["Status rot", "E5 · B12", BOX],
                 ["GPIO18 / grün", "K10 · F5 │ F9 · D12", BOX],
                 ["GPIO17 / blau", "I10 · G5 │ G9 · E12", BOX],
                 ["IR-Strang 1", "A5 · L12 │ M12 · O12 │ P12 · Kollektor Q12", BOX],
                 ["IR-Strang 2", "C4 · A13 │ A14 · T13 │ T14 · Kollektor Q12", BOX]],
                [24 * mm, 124 * mm, 12 * mm]),
          Spacer(1, 2 * mm),
          table([["Darf KEINEN Durchgang haben", BOX],
                 ["5V A1 ↔ GND M10", BOX], ["3V3 S1 ↔ GND M10", BOX], ["5V A1 ↔ 3V3 S1", BOX],
                 ["A10 ↔ A9 (CLK darf nicht am 5V-Netz hängen)", BOX], ["F10 ↔ GND M10 (GPIO0 muss frei sein)", BOX],
                 ["Kollektor Q12 ↔ Emitter S12", BOX],
                 ["A10, B10, C10, F10 ↔ jedes Nachbarloch und GND M10", BOX]], [148 * mm, 12 * mm]),
          P("„│“ trennt Abschnitte, die über eine LED laufen – zwischen ihnen piept der Prüfer nicht.", "s"),
          PageBreak()]

# ---------- Schritt 10 ----------
story += [P("Schritt 10 – Erster Start", "h1"),
          steps(["ESP in die Buchsenleisten stecken, <b>USB-Buchse rechts</b> am USB-Ende der Platte.",
                 "USB-Kabel an den <b>Rechner</b>. Nach 10 s mit dem Finger fühlen: Wird ein Bauteil warm, sofort abziehen.",
                 "ESPHome per USB flashen (TX GPIO21, RX GPIO16 invertiert mit Pullup, Status-LED rot GPIO2, grün GPIO18, blau GPIO17). "
                 "Der erste Flash geht nur über USB, alle weiteren drahtlos.",
                 "Erst danach an ein Netzteil mit mindestens 1 A umstecken.",
                 "Status-LED in HA nacheinander rot, grün und blau schalten – jede Farbe muss leuchten. Leuchtet eine falsche Farbe, in der ESPHome-Konfiguration die Pins tauschen statt umzulöten.",
                 "<b>IR-LEDs prüfen:</b> Einen IR-Befehl senden und dabei mit der <b>Frontkamera</b> des Handys auf die LEDs schauen. "
                 "Die Kamera zeigt IR als violettes Flackern. Alle vier müssen blinken – sie hängen in zwei Strängen, "
                 "ein dunkler Strang zeigt also auf dessen Draht oder Brücke.",
                 "Empfänger prüfen: Eine Fernbedienung auf den TSOP richten, im ESPHome-Log müssen Codes erscheinen."]),
          Spacer(1, 3 * mm),
          P("Farben der Status-LED", "h2"),
          P("Im Normalbetrieb bleibt die LED dunkel; sie meldet nur Abweichungen. Die Farben folgen IEC 60073 "
            "(grün normal, gelb eingeschränkt, rot Fehler), jeder Zustand ist zusätzlich am Muster erkennbar. "
            "Die mit ESPHome markierten Zustände zeigt der Sender selbst an. "
            "Weitere Farben setzt eine Automation in Home Assistant (<i>light.turn_on</i> mit <i>rgb_color</i>).", "p"),
          table([["Farbe", "Bedeutung", "kommt von"],
                 ["aus", "alles in Ordnung (Normalbetrieb)", "–"],
                 ["weiß, kurzer Blitz", "sendet gerade einen IR-Befehl", "ESPHome"],
                 ["blau, pulsierend", "sucht WLAN", "ESPHome"],
                 ["grün, 2 s", "mit Home Assistant verbunden", "ESPHome"],
                 ["gelb, bleibt an", "WLAN da, aber keine Verbindung zu Home Assistant", "ESPHome"],
                 ["rot, blinkend", "Fehler: seit 5 min kein WLAN", "ESPHome"],
                 ["lila (Vorschlag)", "Anlernmodus, wartet auf die Fernbedienung", "Home Assistant"]],
                [40 * mm, 95 * mm, 35 * mm]),
          P("Grün und Blau leuchten an 3,3 V schwächer als Rot. Mischfarben wie Weiß, Gelb und Lila stimmen deshalb nur ungefähr; "
            "die Helligkeit je Farbe lässt sich in HA über <i>rgb_color</i> ausgleichen.", "s"),
          Spacer(1, 4 * mm),
          table([["Fehlerbild", "Wahrscheinliche Ursache"],
                 ["ESP startet nicht / Bootschleife", "Zinn an A10, B10, C10 (Flash) oder 5V–GND-Schluss"],
                 ["Flashen bricht ab, Log zeigt „waiting for download“", "F10 (GPIO0) hat Kontakt zu Masse, oder A10 (CLK) hängt am 5V-Netz"],
                 ["Keine IR-LED leuchtet", "BC337 verdreht, Draht 02 oder Brücke GPIO21"],
                 ["Nur IR 1 + IR 2 oder nur die Eck-LEDs", "Drähte 07–10 bzw. 01 / Brücken des anderen Strangs"],
                 ["Ein Strang dunkel, obwohl seine Drähte und Brücken Durchgang haben", "eine LED dieses Strangs verpolt (langes Bein = Anode)"],
                 ["Empfänger liefert nichts", "TSOP verdreht (Kuppel nach vorn, OUT links), Draht 13 oder 04"],
                 ["Status-LED: eine Farbe fehlt", "Draht 03 / 17 / 18, Draht 15 / 16 oder ein 68 Ω; rot und Kathode C12 prüfen"],
                 ["Status-LED: Farben vertauscht", "Beinreihenfolge anders als rot – lang – grün – blau: Pins in der YAML tauschen"],
                 ["Status-LED leuchtet gar nicht", "LED mit gemeinsamer Anode statt Kathode, oder Draht 14"]],
                [70 * mm, 100 * mm]),
          PageBreak()]

# ---------- Schritt 11 ----------
story += [P("Schritt 11 – Gehäuse", "h1"),
          two_img("10_gehaeuse_explodiert", "11_gehaeuse_zu", h=70 * mm),
          steps(["Wanne und Haube drucken (keine Stützen nötig; Haube mit der Decke nach unten). "
                 "Am besten zuerst nur die Wanne drucken und die LED-Passung testen.",
                 "Bestückte Platte mit gestecktem ESP <b>senkrecht von oben</b> in die Wanne setzen. "
                 "Die LEDs gleiten in ihre Schlitze, die Platte liegt auf dem umlaufenden Absatz.",
                 "<b>Mutter M3</b> in die Haube stecken: Haube mit der offenen Seite nach oben hinlegen. Innen in der Mitte der Rückwand, "
                 "etwa auf halber Höhe, ist ein flacher Schlitz (5,8 × 2,7 mm). Die Mutter liegend und <b>mit einer Ecke voran</b> "
                 "hineinschieben, bis sie anstößt – die Spitze am Ende des Schlitzes zentriert sie über dem Schraubenloch. "
                 "Mit der Schraube von oben durchs Loch prüfen, ob es frei ist.",
                 "USB-Kabel noch nicht einstecken.",
                 "Haube senkrecht aufsetzen, dabei nicht kippen, damit die Mutter im Schlitz bleibt. Ihre vier Niederhalter drücken die "
                 "Platte auf den Absatz, der Falz zentriert nur – er hält nicht.",
                 "Alles zusammenhalten, umdrehen und die Schraube <b>M3×16</b> von unten einsetzen. Das Loch sieht beim ersten Mal "
                 "geschlossen aus, das ist Absicht: Die Schraube drückt durch eine 0,2 mm dünne Druckhaut. Handfest anziehen, nicht mehr.",
                 "USB-Kabel durch die Öffnung an der Schmalseite einstecken."]),
          Spacer(1, 2 * mm),
          img("d6_mutter_schnitt", width=150 * mm),
          P("Die Mutter sitzt in einer Tasche, die nur von innen offen ist. Beim Anziehen zieht die Schraube sie nach unten gegen "
            "die Rückwand der Haube und presst so Haube und Wanne zusammen. Eine Tasche von außen wäre sichtbar, eine von unten "
            "offene würde die Mutter herausziehen, statt die Haube zu halten.", "s"),
          P("Rutscht die Mutter beim Aufsetzen aus dem Schlitz: ein Streifen Klebeband innen über die Öffnung kleben.", "warn"),
          Spacer(1, 3 * mm),
          table([["Stelle", "Spiel"],
                 ["Lochraster in der Wanne", "0,5 mm je Seite"],
                 ["LED in ihrer Bohrung", "0,25 mm rundum (IR 2 schräg: 0,15 mm)"],
                 ["Haube auf der Wanne (Falz)", "0,15 mm"],
                 ["ESP zur Haube", "1,4 mm"],
                 ["Niederhalter auf dem Lochraster", "0,1 mm"],
                 ["Unterseite (Drähte) zum Boden", "ca. 1 mm an der engsten Stelle"],
                 ["USB-Stecker in der Öffnung (13,6 × 8,6 mm)", "0,28 mm"]],
                [90 * mm, 80 * mm]),
          Spacer(1, 3 * mm),
          img("12_gehaeuse_unten", width=85 * mm, height=50 * mm),
          P("Unterseite: Die Schraube sitzt versenkt hinten in der Mitte.", "s"),
          P("Außenmaß 65,8 × 51 × 26,5 mm. Dateien: druck/ir_sender_wanne.stl, druck/ir_sender_haube.stl.", "s")]


def deko(c, d):
    c.saveState()
    c.setFont("Arial", 7.5); c.setFillColor(colors.HexColor("#888888"))
    c.drawString(20 * mm, 10 * mm, "IR-Sender ESP32 – Lötanleitung")
    c.drawRightString(190 * mm, 10 * mm, f"Seite {d.page}")
    c.restoreState()


# ---------- Inhaltsverzeichnis (nur im PDF; md_bauen.py baut seins aus den Überschriften) ----------
from reportlab.platypus.tableofcontents import TableOfContents


class Dokument(SimpleDocTemplate):
    def afterFlowable(self, f):
        if isinstance(f, Paragraph) and f.style.name == "h1":
            text = f.getPlainText()
            schluessel = f"k{id(f)}"
            self.canv.bookmarkPage(schluessel)
            self.canv.addOutlineEntry(text, schluessel, 0)
            self.notify("TOCEntry", (0, text, self.page, schluessel))


verzeichnis = TableOfContents(dotsMinLevel=0)
verzeichnis.levelStyles = [ParagraphStyle("toc0", fontName="Arial", fontSize=10.5, leading=17, leftIndent=0)]
erst = next(i for i, f in enumerate(story) if isinstance(f, Paragraph) and f.getPlainText() == "Teile und Werkzeug")
story[erst:erst] = [Paragraph("Inhalt", st["inhalt"]), verzeichnis, Spacer(1, 6 * mm),
                    Paragraph("Weitere Dokumente im Repository: <b>docs/EINKAUFSLISTE.md</b> (Teile mit Links), "
                              "<b>docs/ARCHITEKTUR.md</b> (Entscheidungen und ihre Gründe), "
                              "<b>docs/GLOSSAR.md</b> (Begriffe).", st["p"]),
                    PageBreak()]

doc = Dokument(f"{BASE}/ir_sender_loetanleitung.pdf", pagesize=A4, leftMargin=20 * mm, rightMargin=20 * mm,
               topMargin=16 * mm, bottomMargin=17 * mm, title="IR-Sender ESP32 – Lötanleitung", author="esp32-ir-sender")
doc.multiBuild(story, onFirstPage=deko, onLaterPages=deko)
print("ok")
