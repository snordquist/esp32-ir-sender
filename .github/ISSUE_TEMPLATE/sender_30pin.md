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
- **Oberseite** = Bauteile, **Unterseite** = Brücken und Drähte. Die Platte immer **über die lange Kante** drehen, dann bleibt A rechts.
- **Rote Kreise** sind die Lötstellen des Schritts, schon Verbautes ist blass.
- Gelbe Stifte sind belegt. Alle anderen Stifte des ESP bleiben frei von Draht und Zinnbrücken.

---

## Schritt 0 – Board prüfen

- [ ] ESP mit dem USB-Anschluss am A-Ende auf die Platte stecken: Die Stifte passen **ohne Zwang** in Reihe 1 und Reihe 11
- [ ] **VIN** steckt in **D1**, **3V3** in **D11**
- [ ] **GND** steckt in **E11**, **EN** in **R1**, **D23** in **R11**
- [ ] ESP wieder abziehen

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

- [ ] **22 Ω** · M6 – M10 · IR 1 und IR 2
- [ ] **22 Ω** · A8 – A12 · Eck-LEDs
- [ ] **470 Ω** · N9 – R9 · Basis des Transistors
- [ ] **220 Ω** · G9 – C9 · Status rot
- [ ] **68 Ω** · J8 – F8 · Status blau
- [ ] **68 Ω** · L7 – H7 · Status grün
- [ ] **Elko** · Plus **D8**, Minus **E8** · der Streifen markiert Minus, der Körper liegt flach nach hinten
- [ ] Alle Beine unten auf 1 mm gekürzt
- [ ] **Abgeschnittene Beine aufgehoben**, sie werden die Brücken in Schritt 6

**Farbringe** (Metallschicht, 5 Ringe): 22 Ω rot-rot-schwarz-gold-braun · 68 Ω blau-grau-schwarz-gold-braun · 220 Ω rot-rot-schwarz-schwarz-braun · 470 Ω gelb-violett-schwarz-schwarz-braun

Beine direkt am Körper rechtwinklig biegen. Die Widerstände liegen auf der Platte auf und überspannen 4 Raster (10,2 mm).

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
- [ ] Beine unten auf 1 mm gekürzt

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
- [ ] **Status-LED** · rot **B12**, langes Bein **C12**, grün **D12**, blau **E12** · geradeaus
- [ ] Alle fünf oben angeheftet, dann unten fertig gelötet und auf 1 mm gekürzt
- [ ] Probe: Platte liegt wieder in der Wanne, alle LEDs sitzen ohne Druck in ihren Schlitzen

<p><img src="https://raw.githubusercontent.com/snordquist/esp32-ir-sender/main/anleitung/bilder/d1_led_schnitt.png" width="45%"></p>

Die LED liegt im Schlitz der Wanne. Beine etwa 1 mm hinter dem Bund nach unten biegen, die LED nicht bis auf die Platte ziehen.

---

## Schritt 6 – Brücken auf der Unterseite

<p><img src="https://raw.githubusercontent.com/snordquist/esp32-ir-sender/main/variante_30pin/bilder/s6_bruecken.png" width="90%"></p>

- [ ] **A8 – B8 – C8 – D8** · 5 V
- [ ] **E8 – E9 – E10 – E11** · GND
- [ ] **G11 – G10 – G9** · GPIO2
- [ ] **J11 – J10 – J9 – J8** · GPIO17
- [ ] **L11 – L10 – L9 – L8 – L7** · GPIO18
- [ ] **N11 – N10 – N9** · GPIO21
- [ ] **A12 – A13** · 22 Ω → Ecke rechts
- [ ] **M12 – N12 – O12** · IR 1 → IR 2
- [ ] **P12 – Q12 – Q13** · IR 2 → Kollektor

Beinrest gerade ziehen, flach über die Löcher legen und an jedem Loch anlöten.

---

## Schritt 7 – Drähte 01 bis 07

<p><img src="https://raw.githubusercontent.com/snordquist/esp32-ir-sender/main/variante_30pin/bilder/s7_draehte_a.png" width="90%"></p>

- [ ] **01** 🔴 rot · **D1 → D8** · 30 mm · VIN (5 V) → Elko +
- [ ] **02** 🔴 rot · **D1 → M6** · 40 mm · VIN (5 V) → 22 Ω
- [ ] **03** 🟡 gelb · **M10 → L12** · 20 mm · 22 Ω → IR 1 Anode
- [ ] **04** 🟢 grün · **C9 → B12** · 20 mm · 220 Ω → Status rot
- [ ] **05** 🟢 grün · **F8 → E12** · 25 mm · 68 Ω → Status blau
- [ ] **06** 🟢 grün · **H7 → D12** · 35 mm · 68 Ω → Status grün
- [ ] **07** ⚫ schwarz · **C12 → E11** · 20 mm · Status-Kathode → GND

- **06** wie im Plan führen: vor Reihe 10 über die Brücke in Spalte E, dann **zwischen Spalte C und D** durch die Stiftreihe. So liegen nirgends drei Drähte übereinander.
- Die Längen enthalten Zugabe. Ein Ende löten, flach auslegen, passend kürzen, 2 mm abisolieren, verzinnen, zweites Ende löten.

---

## Schritt 8 – Drähte 08 bis 14

<p><img src="https://raw.githubusercontent.com/snordquist/esp32-ir-sender/main/variante_30pin/bilder/s8_draehte_b.png" width="90%"></p>

- [ ] **08** 🔵 blau · **I11 → F13** · 25 mm · GPIO16 → TSOP OUT
- [ ] **09** ⚫ schwarz · **E10 → G13** · 25 mm · GND → TSOP GND
- [ ] **10** ⚪ weiß · **D11 → H13** · 25 mm · 3V3 → TSOP VS
- [ ] **11** 🔵 blau · **R9 → R13** · 25 mm · 470 Ω → Basis
- [ ] **12** 🟡 gelb · **T13 → Q12** · 20 mm · Ecke links K → Kollektor
- [ ] **13** ⚫ schwarz · **G13 → S13** · 45 mm · GND → Emitter
- [ ] **14** 🟡 gelb · **A14 → T14** · 60 mm · Ecke rechts K → Ecke links A

- **09** beginnt an der GND-Brücke in **E10** und geht **zwischen Spalte F und G** durch die Stiftreihe.
- **13** liegt zwischen Reihe 13 und Reihe 14, **14** gerade auf Reihe 14.
- [ ] Alle Drähte liegen flach, nirgends mehr als zwei übereinander

<p><img src="https://raw.githubusercontent.com/snordquist/esp32-ir-sender/main/variante_30pin/bilder/d8_unterseite.png" width="70%"></p>

*Fertige Unterseite, schräg von unten.*

---

## Schritt 9 – Prüfen, bevor der ESP draufkommt

<p><img src="https://raw.githubusercontent.com/snordquist/esp32-ir-sender/main/variante_30pin/unten.png" width="90%"></p>

- [ ] Alle Lötstellen angesehen: glänzend, kein Zinn zum Nachbarloch

**Durchgang innerhalb jeder Zeile**

- [ ] **D11** (3V3) · **H13** (TSOP VS)
- [ ] **E11** (GND) · **E8** (Elko −) · **C12** (Status K) · **G13** (TSOP GND) · **S13** (Transistor E)
- [ ] **G11** (GPIO2) · **G9** (220 Ω)
- [ ] **I11** (GPIO16) · **F13** (TSOP OUT)
- [ ] **J11** (GPIO17) · **J8** (68 Ω)
- [ ] **L11** (GPIO18) · **L7** (68 Ω)
- [ ] **N11** (GPIO21) · **N9** (470 Ω)
- [ ] **D1** (VIN) · **M6** (22 Ω) · **A8** (22 Ω) · **D8** (Elko +)
- [ ] **M10** (22 Ω) · **L12** (IR 1 A)
- [ ] **A12** (22 Ω) · **A13** (Ecke rechts A)
- [ ] **C9** (220 Ω) · **B12** (Status rot)
- [ ] **F8** (68 Ω) · **E12** (Status blau)
- [ ] **H7** (68 Ω) · **D12** (Status grün)
- [ ] **R9** (470 Ω) · **R13** (Transistor B)
- [ ] **Q13** (Transistor C) · **P12** (IR 2 K) · **T13** (Ecke links K)
- [ ] **M12** (IR 1 K) · **O12** (IR 2 A)
- [ ] **A14** (Ecke rechts K) · **T14** (Ecke links A)

**Hier darf es nicht piepen**

- [ ] D1 (VIN) gegen E11 (GND), ein kurzer Piep vom Elko ist in Ordnung
- [ ] D11 (3V3) gegen E11 (GND)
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
