---
name: Sender mit 30 Pins bauen
about: Lötanleitung zum Abhaken
title: "IR-Sender mit 30-Pin-ESP32 bauen"
---
*ELEGOO ESP-32 (USB-C, „ESP32 DEVKIT V1 TYPEC“) · Lochraster 60 × 40 mm · 4 IR-LEDs · IR-Empfänger · Status-LED*

> ⚠️ **Noch nicht gebaut.** Der Plan ist gerechnet und im Modell geprüft. Darum zuerst Schritt 0.

<p><img src="https://raw.githubusercontent.com/snordquist/esp32-ir-sender/main/variante_30pin/bilder/d0_fertig.png" width="70%"></p>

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

Statt der Hailege-LEDs passen auch TSAL6200, sie strahlen stärker. Links zu den Teilen stehen in der [Einkaufsliste](https://github.com/snordquist/esp32-ir-sender/blob/main/docs/EINKAUFSLISTE.md), Werkzeug und Löttechnik in der [ersten Anleitung](https://github.com/snordquist/esp32-ir-sender/blob/main/anleitung/ANLEITUNG.md#teile-und-werkzeug).

---

## Schritt 1 – Vorbereiten

- [ ] Zwei Buchsenleisten auf **15 Pole** kürzen: Kontakt der 16. Kammer herausziehen, mitten durch die leere Kammer schneiden
- [ ] „USB“ mit Bleistift neben Spalte A schreiben
- [ ] Reihe 1, 11, 12 und 13 mit Bleistift markieren

<p><img src="https://raw.githubusercontent.com/snordquist/esp32-ir-sender/main/variante_30pin/oben.png" width="90%"></p>

---

## Schritt 2 – Widerstände und Elko

<p><img src="https://raw.githubusercontent.com/snordquist/esp32-ir-sender/main/variante_30pin/bilder/d2_widerstaende.png" width="70%"></p>

<p><img src="https://raw.githubusercontent.com/snordquist/esp32-ir-sender/main/variante_30pin/bilder/s2_widerstaende.png" width="90%"></p>

- [ ] **22 Ω** · I6 – O6 · IR 1 und IR 2
- [ ] **22 Ω** · A8 – A12 · Eck-LEDs
- [ ] **470 Ω** · S5 – S9 · Basis des Transistors
- [ ] **220 Ω** · K8 – G8 · Status rot
- [ ] **68 Ω** · B7 – B11 · Status blau
- [ ] **68 Ω** · C7 – C11 · Status grün
- [ ] **Elko** · Plus **D2**, Minus **E2** · der Streifen markiert Minus, der Körper liegt flach nach **vorn**
- [ ] Alle Beine unten auf 1 mm gekürzt, zwei Abschnitte als Reserve aufgehoben

**Farbringe** (Metallschicht, 5 Ringe): 22 Ω rot-rot-schwarz-gold-braun · 68 Ω blau-grau-schwarz-gold-braun · 220 Ω rot-rot-schwarz-schwarz-braun · 470 Ω gelb-violett-schwarz-schwarz-braun

Beine direkt am Körper rechtwinklig biegen. Die Widerstände liegen auf der Platte auf und überspannen 4 Raster (10,2 mm), der 22-Ω-Widerstand für IR 1 und IR 2 sechs Raster (15,2 mm).

---

## Schritt 3 – Buchsenleisten

<p><img src="https://raw.githubusercontent.com/snordquist/esp32-ir-sender/main/variante_30pin/bilder/d3_leisten.png" width="70%"></p>

<p><img src="https://raw.githubusercontent.com/snordquist/esp32-ir-sender/main/variante_30pin/bilder/s3_leisten.png" width="90%"></p>

- [ ] Hintere Leiste in **Reihe 1**, Spalte **D bis R**
- [ ] Vordere Leiste in **Reihe 11**, Spalte **D bis R**
- [ ] ESP als Lehre in beide Leisten gesteckt, VIN über D1, 3V3 über D11
- [ ] Je einen Stift an beiden Enden gelötet, beide Leisten liegen plan auf
- [ ] Die übrigen 13 Stifte je Leiste gelötet, Stifte **nicht kürzen**
- [ ] ESP wieder abgezogen

---

## Schritt 4 – IR-Empfänger und Transistor

<p><img src="https://raw.githubusercontent.com/snordquist/esp32-ir-sender/main/variante_30pin/bilder/d4_tsop_transistor.png" width="49%"> <img src="https://raw.githubusercontent.com/snordquist/esp32-ir-sender/main/variante_30pin/bilder/d4_von_hinten.png" width="49%"></p>

*Links von vorn, rechts von hinten: Beim Transistor zeigt die flache Seite nach hinten, beim TSOP die Kuppel nach vorn.*

<p><img src="https://raw.githubusercontent.com/snordquist/esp32-ir-sender/main/variante_30pin/bilder/s4_tsop_bc337.png" width="90%"></p>

- [ ] **TSOP4838** · OUT **F13**, GND **G13**, VS **H13** · Kuppel nach **vorn**, Körper sitzt auf
- [ ] **2N2222A** · C **Q13**, B **R13**, E **S13** · flache Seite nach **hinten** (zum ESP), etwa 3 mm Bein stehen lassen
- [ ] Beine unten auf 1 mm gekürzt, **außer S13** (Emitter): Dieses Bein bleibt lang für Schritt 6

> ⚠️ **Entscheidend ist der gemessene Emitter:** Er gehört nach **S13**. Beim 2N2222A mit der Beinfolge E – B – C liegt dann die flache Seite hinten. Ein BC337 (C – B – E) käme andersherum hinein, flache Seite nach vorn.

Je Bein höchstens 3 s heizen. Beide Teile sitzen in **Reihe 13**, eine Reihe weiter vorn als beim ersten Sender.

---

## Schritt 5 – LEDs, ausgerichtet in der Wanne

<p><img src="https://raw.githubusercontent.com/snordquist/esp32-ir-sender/main/variante_30pin/bilder/d5_leds.png" width="70%"></p>

<p><img src="https://raw.githubusercontent.com/snordquist/esp32-ir-sender/main/variante_30pin/bilder/s5_leds.png" width="90%"></p>

> ⚠️ **Vor dem Biegen die Anode markieren** (langes Bein). Die **Ecke links** ist umgekehrt gepolt wie beim ersten Sender.

- [ ] Platte ohne LEDs in die Wanne gelegt
- [ ] **IR 1** · Anode **L12**, Kathode **M12** · geradeaus
- [ ] **IR 2** · Anode **O12**, Kathode **P12** · 20° nach oben
- [ ] **Ecke rechts** · Anode **A13**, Kathode **A14** · 45° nach rechts vorn
- [ ] **Ecke links** · Anode **T14**, Kathode **T13** · 45° nach links vorn
- [ ] **Status-LED** · rot **E12**, langes Bein **D12**, grün **C12**, blau **B12** · geradeaus, **andersherum als beim ersten Sender**
- [ ] Alle fünf oben angeheftet, dann unten fertig gelötet und auf 1 mm gekürzt, **außer D12, M12 und P12**: Diese Beine bleiben lang für Schritt 6
- [ ] Probe: Platte liegt wieder in der Wanne, alle LEDs sitzen ohne Druck in ihren Schlitzen

<p><img src="https://raw.githubusercontent.com/snordquist/esp32-ir-sender/main/anleitung/bilder/d1_led_schnitt.png" width="45%"></p>

Die LED liegt im Schlitz der Wanne. Beine etwa 1 mm hinter dem Bund nach unten biegen, die LED nicht bis auf die Platte ziehen.

---

## Schritt 6 – Verbindungen ohne Draht

<p><img src="https://raw.githubusercontent.com/snordquist/esp32-ir-sender/main/variante_30pin/bilder/s6_bruecken.png" width="90%"></p>

**Zinnbrücken zum Nachbarloch:** beide Lötaugen erwärmen und Zinn dazwischen fließen lassen, ganz ohne Drahtstück.

- [ ] **D1 – D2** · VIN (5 V) – Elko +
- [ ] **E1 – E2** · GND – Elko −
- [ ] **A12 – A13** · 22 Ω – Ecke rechts
- [ ] **B11 – B12** · 68 Ω – Status blau
- [ ] **C11 – C12** · 68 Ω – Status grün
- [ ] **T13 – T12** · Ecke links – T12

**Lange Beine umbiegen:** flach zum Zielloch legen, dort kürzen und anlöten. Dazwischen bleibt alles frei von Zinn.

- [ ] **D12 → E11** · Status-Kathode – GND
- [ ] **M12 → O12** · IR 1 – IR 2
- [ ] **P12 → Q13** · IR 2 – Kollektor
- [ ] **S13 → S11** · Emitter – S11

Reicht ein Bein nicht, ein abgeschnittenes Widerstandsbein danebenlegen.

---

## Schritt 7 – Drähte 01 bis 07

<p><img src="https://raw.githubusercontent.com/snordquist/esp32-ir-sender/main/variante_30pin/bilder/s7_draehte_a.png" width="90%"></p>

- [ ] **Zuerst Draht 14 nur an G13 anlöten** (schwarz, 45 mm) und nach vorn über die Kante wegbiegen. Später liegen dort schon zwei Drähte
- [ ] **01** 🟢 grün · **G8 → E12** · 25 mm · 220 Ω → Status rot
- [ ] **02** ⚪ weiß · **D11 → H13** · 25 mm · 3V3 → TSOP VS
- [ ] **03** 🔵 blau · **I11 → F13** · 25 mm · GPIO16 → TSOP OUT
- [ ] **04** 🟢 grün · **L11 → C7** · 40 mm · GPIO18 → 68 Ω (Status grün)
- [ ] **05** 🟡 gelb · **O6 → L12** · 30 mm · 22 Ω → IR 1 Anode
- [ ] **06** 🟢 grün · **J11 → B7** · 35 mm · GPIO17 → 68 Ω (Status blau)
- [ ] **07** 🟢 grün · **G11 → K8** · 25 mm · GPIO2 → 220 Ω (Status rot)

- Alle Drähte laufen **gerade** von Loch zu Loch, anliegend, aber nicht unter Zug. Die Reihenfolge einhalten: So liegt an keiner Lötstelle schon ein fremder Draht im Weg.
- Kein Draht ist kürzer als 9 mm. Trotzdem beim zweiten Ende den Draht mit der Pinzette nah an der Lötstelle halten und zügig löten, dann bleibt das erste Ende fest.
- Die Längen enthalten Zugabe. Ein Ende löten, flach auslegen, passend kürzen, 2 mm abisolieren, verzinnen, zweites Ende löten.

---

## Schritt 8 – Drähte 08 bis 15

<p><img src="https://raw.githubusercontent.com/snordquist/esp32-ir-sender/main/variante_30pin/bilder/s8_draehte_b.png" width="90%"></p>

- [ ] **08** 🔴 rot · **D2 → I6** · 30 mm · 5 V → 22 Ω (IR 1 und IR 2)
- [ ] **09** 🔴 rot · **D1 → A8** · 35 mm · VIN (5 V) → 22 Ω (Ecken)
- [ ] **10** ⚫ schwarz · **E2 → S11** · 55 mm · GND → Emitter
- [ ] **11** 🔵 blau · **N11 → S5** · 35 mm · GPIO21 → 470 Ω
- [ ] **12** 🔵 blau · **S9 → R13** · 25 mm · 470 Ω → Basis
- [ ] **13** 🟡 gelb · **T12 → P12** · 25 mm · Ecke links K → IR 2 K und Kollektor
- [ ] **14** ⚫ schwarz · **G13 → S13** · 45 mm · GND → TSOP GND
- [ ] **15** 🟡 gelb · **A14 → T14** · 60 mm · Ecke rechts K → Ecke links A

- **14** ist an G13 schon fest. Vor dem Verlegen **Kaptonband über H13, Q13 und R13** kleben, der Draht läuft gerade darüber zu S13.
- [ ] Alle Drähte liegen flach, nirgends mehr als zwei übereinander

<p><img src="https://raw.githubusercontent.com/snordquist/esp32-ir-sender/main/variante_30pin/bilder/d8_unterseite.png" width="70%"></p>

*Fertige Unterseite, schräg von unten.*

---

## Schritt 9 – Prüfen, bevor der ESP draufkommt

<p><img src="https://raw.githubusercontent.com/snordquist/esp32-ir-sender/main/variante_30pin/unten.png" width="90%"></p>

- [ ] Alle Lötstellen angesehen: glänzend, kein Zinn zum Nachbarloch

**Durchgang innerhalb jeder Zeile**

- [ ] **D11** (3V3) · **H13** (TSOP VS)
- [ ] **E11** (GND) · **D12** (Status K)
- [ ] **G11** (GPIO2) · **K8** (220 Ω)
- [ ] **I11** (GPIO16) · **F13** (TSOP OUT)
- [ ] **J11** (GPIO17) · **B7** (68 Ω)
- [ ] **L11** (GPIO18) · **C7** (68 Ω)
- [ ] **N11** (GPIO21) · **S5** (470 Ω)
- [ ] **D1** (VIN) · **I6** (22 Ω) · **A8** (22 Ω) · **D2** (Elko +)
- [ ] **E1** (GND) · **E2** (Elko −) · **G13** (TSOP GND) · **S13** (Transistor E)
- [ ] **O6** (22 Ω) · **L12** (IR 1 A)
- [ ] **A12** (22 Ω) · **A13** (Ecke rechts A)
- [ ] **G8** (220 Ω) · **E12** (Status rot)
- [ ] **B11** (68 Ω) · **B12** (Status blau)
- [ ] **C11** (68 Ω) · **C12** (Status grün)
- [ ] **S9** (470 Ω) · **R13** (Transistor B)
- [ ] **Q13** (Transistor C) · **P12** (IR 2 K) · **T13** (Ecke links K)
- [ ] **M12** (IR 1 K) · **O12** (IR 2 A)
- [ ] **A14** (Ecke rechts K) · **T14** (Ecke links A)

**Hier darf es nicht piepen**

- [ ] D1 (VIN) gegen E1 (GND), ein kurzer Piep vom Elko ist in Ordnung
- [ ] D11 (3V3) gegen E11 (GND)
- [ ] E1 gegen E11: Diese beiden GND verbindet erst der gesteckte ESP
- [ ] D1 (VIN) gegen D11 (3V3)
- [ ] Q13 (Kollektor) gegen S13 (Emitter)
- [ ] D1 gegen E1 und E11 gegen F11 (Nachbarstifte)

---

## Schritt 10 – Erster Start

<p><img src="https://raw.githubusercontent.com/snordquist/esp32-ir-sender/main/variante_30pin/bilder/d10_esp.png" width="70%"></p>

- [ ] ESP gesteckt, USB am A-Ende, **VIN über D1**
- [ ] USB-Kabel an den Rechner, nach 10 s wird nichts warm
- [ ] In `esphome/ir-sender.yaml` für den zweiten Sender einen **eigenen Namen** eingetragen, sonst stört er den ersten
- [ ] Firmware per USB geflasht
- [ ] Status-LED leuchtet rot, grün und blau
- [ ] IR-Befehl gesendet: Alle vier IR-LEDs flackern in der Frontkamera des Handys
- [ ] Fernbedienung auf den Empfänger gerichtet: Im Log erscheinen Codes

Die Pins sind dieselben wie beim ersten Sender. Hilfe bei Fehlern: [Fehlerbilder der ersten Anleitung](https://github.com/snordquist/esp32-ir-sender/blob/main/anleitung/ANLEITUNG.md#schritt-10--erster-start), dort gelten aber andere Löcher und Drahtnummern.

---

## Schritt 11 – Gehäuse

<p><img src="https://raw.githubusercontent.com/snordquist/esp32-ir-sender/main/anleitung/bilder/10_gehaeuse_explodiert.png" width="49%"></p>

- [ ] Höhe des USB-Steckers gemessen, er passt in die Öffnung der Haube
- [ ] Platte mit gestecktem ESP senkrecht in die Wanne gesetzt
- [ ] Mutter M3 innen in den Schlitz der Haube geschoben
- [ ] Haube senkrecht aufgesetzt, Schraube M3×16 von unten handfest angezogen
- [ ] USB-Kabel eingesteckt, der Sender meldet sich

*Das Bild zeigt den ersten Sender. Die neue Haube unterscheidet sich nur in der USB-Öffnung.*
