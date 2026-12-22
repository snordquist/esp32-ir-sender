"""Schreibt ANLEITUNG.md und dieselbe Anleitung als GitHub-Issue-Vorlage (nur in Issues lassen sich Häkchen antippen).

Löcher, Drähte und Längen kommen aus loetplan_daten.py. Vorher zeichnen.py laufen lassen.
"""
import os
import re

import loetplan_daten as d
import pruefen
from zeichnen import DRAHTSCHRITTE, schnitt

HIER = os.path.dirname(os.path.abspath(__file__))
WURZEL = os.path.join(HIER, "..")
REPO = "snordquist/esp32-ir-sender"
FARBE = {"rot": "🔴", "schwarz": "⚫", "weiß": "⚪", "blau": "🔵", "grün": "🟢", "gelb": "🟡"}
L = d.loch
B = {k: {n: L(p) for n, p in v.items()} for k, v in d.BAUTEIL.items()}


def widerstand(k, zweck):
    t, a, b = d.WIDERSTAND[k]
    return f"- [ ] **{t}** · {L(a)} – {L(b)} · {zweck}"


def draehte(nummern):
    z = []
    for k in nummern:
        w, f, zweck = d.DRAHT[k]
        z.append(f"- [ ] **{k}** {FARBE[f]} {f} · **{L(w[0])} → {L(w[-1])}** · {schnitt(w)} mm · {zweck}")
    return "\n".join(z)


def bruecken(biegen):
    lang = d.umbiegen()
    return "\n".join(f"- [ ] **{L(w[0])} {'→' if biegen else '–'} {L(w[1])}** · {k}" for k, w in d.BRUECKE.items() if (w[0] in lang) == biegen)


def klartext(name):
    """Name aus loetplan_daten.pins() → so, wie das Teil in der Anleitung heißt."""
    teil, bein = name.split("@")[0].split(".", 1)
    if teil == "ESP":
        return bein
    if teil in d.WIDERSTAND:
        return d.WIDERSTAND[teil][0]
    return {"BC337": "Transistor", "IR1": "IR 1", "IR2": "IR 2", "EckeR": "Ecke rechts", "EckeL": "Ecke links"}.get(teil, teil) + " " + bein


def durchgang():
    _, wurzel = pruefen.netze()
    n = {}
    for p, name in d.pins().items():
        n.setdefault(wurzel(p), []).append((name, L(p)))
    z = []
    for v in n.values():
        if len(v) > 1:
            v.sort(key=lambda x: not x[0].startswith("ESP."))
            v = [(klartext(x), l) for x, l in v]
            z.append("- [ ] " + " · ".join(f"**{l}** ({name})" for name, l in v))
    return "\n".join(z)


def bild(pfad, breite="90%"):
    return f'<p><img src="{pfad}" width="{breite}"></p>'


ALT = "../anleitung/bilder/"
TEXT = f"""# IR-Sender mit 30-Pin-ESP32 – Lötanleitung

*ELEGOO ESP-32 (USB-C, „ESP32 DEVKIT V1 TYPEC“) · Lochraster 60 × 40 mm · 4 IR-LEDs · IR-Empfänger · Status-LED*

> ⚠️ **Noch nicht gebaut.** Der Plan ist gerechnet und im Modell geprüft. Darum zuerst [Schritt 0](#schritt-0--board-prüfen).

{bild("bilder/d0_fertig.png", "70%")}

*Fertig bestückte Platte ohne ESP. Orange: IR-LEDs, weiß: Status-LED.*

### So liest du die Pläne

- **M10** heißt Spalte M, Reihe 10. Spalte A liegt am **USB-Ende**, Reihe 14 **vorn** bei den LEDs.
- **Oberseite** = Bauteile, **Unterseite** = Verbindungen und Drähte. Die Platte immer **über die lange Kante** drehen, dann bleibt A rechts.
- **Rote Kreise** sind die Lötstellen des Schritts, schon Verbautes ist blass.
- Gelbe Stifte sind belegt. Alle anderen Stifte des ESP bleiben frei von Draht und Zinnbrücken.

---

## Schritt 0 – Board prüfen

- [ ] ESP mit dem USB-Anschluss am A-Ende auf die Platte stecken: Die Stifte passen **ohne Zwang** in Reihe 1 und Reihe 11
- [ ] **VIN** steckt in **D1**, **3V3** in **D11**
- [ ] **GND** steckt in **E1** und in **E11**, **EN** in **R1**, **D23** in **R11**
- [ ] ESP wieder abziehen, am losen Board messen: Beide **GND**-Stifte haben Durchgang zueinander

Passt etwas davon nicht: **nicht löten**, erst den Plan anpassen.

---

## Teile

- [ ] ESP32 mit 30 Pins (ELEGOO)
- [ ] Buchsenleiste 2,54 mm, 8,5 mm hoch, **2 × 15 Pole**
- [ ] Lochraster 60 × 40 mm, doppelseitig, 14 × 20 Löcher
- [ ] 4 × IR-LED 940 nm, 5 mm: die übrigen **Sendedioden** aus dem Hailege-Set (meist klar oder bläulich, die schwarzen sind Empfänger)
- [ ] IR-Empfänger TSOP4838
- [ ] Transistor **2N2222A**, wie im ersten Sender
- [ ] RGB-LED 5 mm, **gemeinsame Kathode**
- [ ] Widerstände: 2 × 22 Ω, 2 × 68 Ω, 1 × 220 Ω, 1 × 470 Ω
- [ ] Elko 100 µF, mindestens 6,3 V, höchstens Ø 6,3 mm
- [ ] Silikonlitze 30 AWG in rot, schwarz, weiß, blau, grün, gelb
- [ ] Kaptonband, ein kurzer Streifen
- [ ] Wanne `druck/ir_sender_wanne.stl` und Haube `variante_30pin/haube_30pin.stl`
- [ ] Schraube M3×16 und Mutter M3

- [ ] Jede IR-LED geprüft: über 220 Ω kurz an 5 V, langes Bein an Plus. In der Frontkamera des Handys leuchtet sie violett
- [ ] Transistor gemessen (Diodentest, rotes Kabel an das mittlere Bein): Beide Außenbeine zeigen 0,6 bis 0,7 V, das mit dem **etwas höheren** Wert ist der **Emitter**

Statt der Hailege-LEDs passen auch TSAL6200, sie strahlen stärker. Links zu den Teilen stehen in der [Einkaufsliste](../docs/EINKAUFSLISTE.md), Werkzeug und Löttechnik in der [ersten Anleitung](../anleitung/ANLEITUNG.md#teile-und-werkzeug).

---

## Schritt 1 – Vorbereiten

- [ ] Zwei Buchsenleisten auf **15 Pole** kürzen: Kontakt der 16. Kammer herausziehen, mitten durch die leere Kammer schneiden
- [ ] „USB“ mit Bleistift neben Spalte A schreiben
- [ ] Reihe 1, 11, 12 und 13 mit Bleistift markieren

{bild("oben.png")}

---

## Schritt 2 – Widerstände und Elko

{bild("bilder/d2_widerstaende.png", "70%")}

{bild("bilder/s2_widerstaende.png")}

{widerstand("R22a", "IR 1 und IR 2")}
{widerstand("R22b", "Eck-LEDs")}
{widerstand("R470", "Basis des Transistors")}
{widerstand("R220", "Status rot")}
{widerstand("R68bl", "Status blau")}
{widerstand("R68gr", "Status grün")}
- [ ] **Elko** · Plus **{B["Elko"]["+"]}**, Minus **{B["Elko"]["−"]}** · der Streifen markiert Minus, der Körper liegt flach nach **vorn**
- [ ] Alle Beine unten auf 1 mm gekürzt, zwei Abschnitte als Reserve aufgehoben

**Farbringe** (Metallschicht, 5 Ringe): 22 Ω rot-rot-schwarz-gold-braun · 68 Ω blau-grau-schwarz-gold-braun · 220 Ω rot-rot-schwarz-schwarz-braun · 470 Ω gelb-violett-schwarz-schwarz-braun

Beine direkt am Körper rechtwinklig biegen. Die Widerstände liegen auf der Platte auf und überspannen 4 Raster (10,2 mm), der 22-Ω-Widerstand für IR 1 und IR 2 sechs Raster (15,2 mm).

---

## Schritt 3 – Buchsenleisten

{bild("bilder/d3_leisten.png", "70%")}

{bild("bilder/s3_leisten.png")}

- [ ] Hintere Leiste in **Reihe 1**, Spalte **D bis R**
- [ ] Vordere Leiste in **Reihe 11**, Spalte **D bis R**
- [ ] ESP als Lehre in beide Leisten gesteckt, VIN über D1, 3V3 über D11
- [ ] Je einen Stift an beiden Enden gelötet, beide Leisten liegen plan auf
- [ ] Die übrigen 13 Stifte je Leiste gelötet, Stifte **nicht kürzen**
- [ ] ESP wieder abgezogen

---

## Schritt 4 – IR-Empfänger und Transistor

<p><img src="bilder/d4_tsop_transistor.png" width="49%"> <img src="bilder/d4_von_hinten.png" width="49%"></p>

*Links von vorn, rechts von hinten: Beim Transistor zeigt die flache Seite nach hinten, beim TSOP die Kuppel nach vorn.*

{bild("bilder/s4_tsop_bc337.png")}

- [ ] **TSOP4838** · OUT **{B["TSOP"]["OUT"]}**, GND **{B["TSOP"]["GND"]}**, VS **{B["TSOP"]["VS"]}** · Kuppel nach **vorn**, Körper sitzt auf
- [ ] **2N2222A** · C **{B["BC337"]["C"]}**, B **{B["BC337"]["B"]}**, E **{B["BC337"]["E"]}** · flache Seite nach **hinten** (zum ESP), etwa 3 mm Bein stehen lassen
- [ ] Beine unten auf 1 mm gekürzt, **außer {B["BC337"]["E"]}** (Emitter): Dieses Bein bleibt lang für Schritt 6

> ⚠️ **Entscheidend ist der gemessene Emitter:** Er gehört nach **{B["BC337"]["E"]}**. Beim 2N2222A mit der Beinfolge E – B – C liegt dann die flache Seite hinten. Ein BC337 (C – B – E) käme andersherum hinein, flache Seite nach vorn.

Je Bein höchstens 3 s heizen. Beide Teile sitzen in **Reihe 13**, eine Reihe weiter vorn als beim ersten Sender.

---

## Schritt 5 – LEDs, ausgerichtet in der Wanne

{bild("bilder/d5_leds.png", "70%")}

{bild("bilder/s5_leds.png")}

> ⚠️ **Vor dem Biegen die Anode markieren** (langes Bein). Die **Ecke links** ist umgekehrt gepolt wie beim ersten Sender.

- [ ] Platte ohne LEDs in die Wanne gelegt
- [ ] **IR 1** · Anode **{B["IR1"]["A"]}**, Kathode **{B["IR1"]["K"]}** · geradeaus
- [ ] **IR 2** · Anode **{B["IR2"]["A"]}**, Kathode **{B["IR2"]["K"]}** · 20° nach oben
- [ ] **Ecke rechts** · Anode **{B["EckeR"]["A"]}**, Kathode **{B["EckeR"]["K"]}** · 45° nach rechts vorn
- [ ] **Ecke links** · Anode **{B["EckeL"]["A"]}**, Kathode **{B["EckeL"]["K"]}** · 45° nach links vorn
- [ ] **Status-LED** · rot **{B["Status"]["rot"]}**, langes Bein **{B["Status"]["K"]}**, grün **{B["Status"]["grün"]}**, blau **{B["Status"]["blau"]}** · geradeaus, **andersherum als beim ersten Sender**
- [ ] Alle fünf oben angeheftet, dann unten fertig gelötet und auf 1 mm gekürzt, **außer {B["Status"]["K"]}, {B["IR1"]["K"]} und {B["IR2"]["K"]}**: Diese Beine bleiben lang für Schritt 6
- [ ] Probe: Platte liegt wieder in der Wanne, alle LEDs sitzen ohne Druck in ihren Schlitzen

{bild(ALT + "d1_led_schnitt.png", "45%")}

Die LED liegt im Schlitz der Wanne. Beine etwa 1 mm hinter dem Bund nach unten biegen, die LED nicht bis auf die Platte ziehen.

---

## Schritt 6 – Verbindungen ohne Draht

{bild("bilder/s6_bruecken.png")}

**Zinnbrücken zum Nachbarloch:** beide Lötaugen erwärmen und Zinn dazwischen fließen lassen, ganz ohne Drahtstück.

{bruecken(False)}

**Lange Beine umbiegen:** flach zum Zielloch legen, dort kürzen und anlöten. Dazwischen bleibt alles frei von Zinn.

{bruecken(True)}

Reicht ein Bein nicht, ein abgeschnittenes Widerstandsbein danebenlegen.

---

## Schritt 7 – Drähte 01 bis 07

{bild("bilder/s7_draehte_a.png")}

- [ ] **Zuerst Draht 14 nur an G13 anlöten** ({d.DRAHT["14"][1]}, {schnitt(d.DRAHT["14"][0])} mm) und nach vorn über die Kante wegbiegen. Später liegen dort schon zwei Drähte
{draehte(DRAHTSCHRITTE[0][2])}

- Alle Drähte laufen **gerade** von Loch zu Loch, anliegend, aber nicht unter Zug. Die Reihenfolge einhalten: So liegt an keiner Lötstelle schon ein fremder Draht im Weg.
- Kein Draht ist kürzer als 9 mm. Trotzdem beim zweiten Ende den Draht mit der Pinzette nah an der Lötstelle halten und zügig löten, dann bleibt das erste Ende fest.
- Die Längen enthalten Zugabe. Ein Ende löten, flach auslegen, passend kürzen, 2 mm abisolieren, verzinnen, zweites Ende löten.

---

## Schritt 8 – Drähte 08 bis 15

{bild("bilder/s8_draehte_b.png")}

{draehte(DRAHTSCHRITTE[1][2])}

- **14** ist an G13 schon fest. Vor dem Verlegen **Kaptonband über H13, Q13 und R13** kleben, der Draht läuft gerade darüber zu S13.
- [ ] Alle Drähte liegen flach, nirgends mehr als zwei übereinander

{bild("bilder/d8_unterseite.png", "70%")}

*Fertige Unterseite, schräg von unten.*

---

## Schritt 9 – Prüfen, bevor der ESP draufkommt

{bild("unten.png")}

- [ ] Alle Lötstellen angesehen: glänzend, kein Zinn zum Nachbarloch

**Durchgang innerhalb jeder Zeile**

{durchgang()}

**Hier darf es nicht piepen**

- [ ] D1 (VIN) gegen E1 (GND), ein kurzer Piep vom Elko ist in Ordnung
- [ ] D11 (3V3) gegen E11 (GND)
- [ ] E1 gegen E11: Diese beiden GND verbindet erst der gesteckte ESP
- [ ] D1 (VIN) gegen D11 (3V3)
- [ ] {B["BC337"]["C"]} (Kollektor) gegen {B["BC337"]["E"]} (Emitter)
- [ ] D1 gegen E1 und E11 gegen F11 (Nachbarstifte)

---

## Schritt 10 – Erster Start

{bild("bilder/d10_esp.png", "70%")}

- [ ] ESP gesteckt, USB am A-Ende, **VIN über D1**
- [ ] USB-Kabel an den Rechner, nach 10 s wird nichts warm
- [ ] In `esphome/ir-sender.yaml` für den zweiten Sender einen **eigenen Namen** eingetragen, sonst stört er den ersten
- [ ] Firmware per USB geflasht
- [ ] Status-LED leuchtet rot, grün und blau
- [ ] IR-Befehl gesendet: Alle vier IR-LEDs flackern in der Frontkamera des Handys
- [ ] Fernbedienung auf den Empfänger gerichtet: Im Log erscheinen Codes

Die Pins sind dieselben wie beim ersten Sender. Hilfe bei Fehlern: [Fehlerbilder der ersten Anleitung](../anleitung/ANLEITUNG.md#schritt-10--erster-start), dort gelten aber andere Löcher und Drahtnummern.

---

## Schritt 11 – Gehäuse

{bild(ALT + "10_gehaeuse_explodiert.png", "49%")}

- [ ] Höhe des USB-Steckers gemessen, er passt in die Öffnung der Haube
- [ ] Platte mit gestecktem ESP senkrecht in die Wanne gesetzt
- [ ] Mutter M3 innen in den Schlitz der Haube geschoben
- [ ] Haube senkrecht aufgesetzt, Schraube M3×16 von unten handfest angezogen
- [ ] USB-Kabel eingesteckt, der Sender meldet sich

*Das Bild zeigt den ersten Sender. Die neue Haube unterscheidet sich nur in der USB-Öffnung.*
"""


def fuer_issue(t):
    """Relative Bilder und Links → feste Adressen, denn im Issue gibt es keinen Ordner."""
    def ziel(pfad):
        return os.path.normpath(os.path.join("variante_30pin", pfad))
    t = re.sub(r'src="([^"]+)"', lambda m: f'src="https://raw.githubusercontent.com/{REPO}/main/{ziel(m[1])}"', t)
    t = re.sub(r"\]\((?!http|#)([^)#]+)(#[^)]*)?\)", lambda m: f"](https://github.com/{REPO}/blob/main/{ziel(m[1])}{m[2] or ''})", t)
    return re.sub(r"\[([^\]]+)\]\(#[^)]*\)", r"\1", t).split("\n", 2)[2]


def main():
    assert not pruefen.main(), "Lötplan fehlerhaft"
    for pfad in re.findall(r'src="([^"]+)"', TEXT) + [p for p in re.findall(r"\]\((?!http|#)([^)#]+)", TEXT)]:
        assert os.path.exists(os.path.join(HIER, pfad)), f"fehlt: {pfad}"
    neu = f"https://github.com/{REPO}/issues/new?template=sender_30pin.md"
    kopf = f"<!-- Erzeugt von anleitung_bauen.py – hier nicht von Hand ändern. -->\n\n**Zum Abhaken:** [Neues Issue mit dieser Anleitung anlegen]({neu}). In dieser Datei lassen sich die Kästchen nicht antippen, im Issue schon.\n\n"
    open(os.path.join(HIER, "ANLEITUNG.md"), "w").write(kopf + TEXT)
    ordner = os.path.join(WURZEL, ".github", "ISSUE_TEMPLATE")
    os.makedirs(ordner, exist_ok=True)
    issue = fuer_issue(TEXT)
    assert len(issue) < 65000
    open(os.path.join(ordner, "sender_30pin.md"), "w").write(
        "---\nname: Sender mit 30 Pins bauen\nabout: Lötanleitung zum Abhaken\ntitle: \"IR-Sender mit 30-Pin-ESP32 bauen\"\n---\n" + issue)
    print("ANLEITUNG.md und Issue-Vorlage geschrieben,", issue.count("- [ ]"), "Kästchen,", len(issue), "Zeichen")


if __name__ == "__main__":
    main()
