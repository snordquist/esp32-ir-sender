<!-- Erzeugt von werkzeuge/md_bauen.py aus werkzeuge/pdf_bauen.py – hier nicht von Hand ändern. -->

Als PDF zum Ausdrucken: [ir_sender_loetanleitung.pdf](ir_sender_loetanleitung.pdf)

# IR-Sender mit ESP32 – Lötanleitung

*Lochraster 60 × 40 mm · 4 IR-LEDs · IR-Empfänger · Status-LED · Stand 14.12.2026*

<p><img src="bilder/00_uebersicht.png" width="88%"></p>

*Fertig bestückte Platte, ESP32 abgenommen. Der ESP steckt später in den beiden schwarzen Buchsenleisten.*

### So liest du die Pläne

- Jedes Loch hat eine Adresse aus **Spalte und Reihe**, genau wie auf die Platte gedruckt: **M10** heißt Spalte M, Reihe 10. **Spalte A–T** beginnt am **USB-Ende**, **Reihe 1–14** zählt von hinten nach vorn. Reihe 1 und 10 sind die Buchsenleisten, die LEDs sitzen vorn in Reihe 12–14.
- **Die bedruckte Seite ist die Oberseite.** Liegt die Buchstabenkante (Reihe 14) von dir weg, steht A rechts – dort ist das USB-Ende. Genau so liegen die Pläne der Oberseite.
- **Oberseite** = Bauteilseite. **Unterseite** = Lötseite, hier liegen Brücken und Drähte.
- Die Platte **immer über die lange Kante drehen**. Dann bleibt das USB-Ende rechts, nur vorn und hinten tauschen. Genau so sind die Pläne der Unterseite gezeichnet.
- In jedem Schritt ist **Neues farbig**, schon Verbautes grau. **Rote Kreise** sind die Lötstellen dieses Schritts.
- Am Rand der Pläne steht unter jeder Spalte, welcher ESP-Pin dort in Reihe 10 steckt. **CLK, SD0, SD1 und G0** (A10, B10, C10, F10) sind tabu: keine Brücke, kein Draht, kein Zinn daneben. In Reihe 1 steckt die andere Pinreihe des ESP; dort sind nur **A1 (5V)** und **S1 (3V3)** belegt.

---

## Inhalt

- [Teile und Werkzeug](#teile-und-werkzeug)
- [Draht, Farben und Höhen](#draht-farben-und-höhen)
- [Schritt 1 – Vorbereiten](#schritt-1--vorbereiten)
- [Schritt 2 – Widerstände und Elko](#schritt-2--widerstände-und-elko)
- [Schritt 3 – Buchsenleisten](#schritt-3--buchsenleisten)
- [Schritt 4 – IR-Empfänger und Transistor](#schritt-4--ir-empfänger-und-transistor)
- [Schritt 5 – LEDs, ausgerichtet in der Wanne](#schritt-5--leds-ausgerichtet-in-der-wanne)
- [Schritt 6 – Lötbrücken auf der Unterseite](#schritt-6--lötbrücken-auf-der-unterseite)
- [Schritt 7 – Drähte: Signale und Masse](#schritt-7--drähte-signale-und-masse)
- [Schritt 8 – Drähte: 5V, Elko, Eck-LEDs und Masse](#schritt-8--drähte-5v-elko-eck-leds-und-masse)
- [Schritt 9 – Prüfen, bevor der ESP draufkommt](#schritt-9--prüfen-bevor-der-esp-draufkommt)
- [Schritt 10 – Erster Start](#schritt-10--erster-start)
- [Schritt 11 – Gehäuse](#schritt-11--gehäuse)

Weitere Dokumente: [Einkaufsliste mit Links](../docs/EINKAUFSLISTE.md) · [Architekturentscheidungen](../docs/ARCHITEKTUR.md) · [Glossar](../docs/GLOSSAR.md)

---

## Teile und Werkzeug

| Teil | Anzahl | Hinweis |
|---|---|---|
| ESP32-DevKitC, 38 Pin (ESP-32S, USB-C) | 1 | wird nur gesteckt |
| Buchsenleiste 2,54 mm, 8,5 mm hoch, je 19 Pole | 2 | aus zwei 20er- oder einer 40er-Leiste (Schritt 1) |
| Lochraster 60 × 40 mm | 1 | 14 × 20 Löcher |
| IR-LED TSAL6200 (5 mm) | 4 | langes Bein = Anode (A) |
| IR-Empfänger TSOP4838 | 1 | Linse (Kuppel) nach vorn |
| Transistor BC337-40 | 1 | flache Seite nach vorn |
| RGB-LED 5 mm, gemeinsame Kathode | 1 | Status, alle drei Farben genutzt (Schritt 5) |
| Widerstand 22 Ω | 2 | je ein LED-Strang |
| Widerstand 220 Ω | 1 | Status-LED rot |
| Widerstand 68 Ω | 2 | Status-LED grün und blau |
| Widerstand 470 Ω | 1 | Basis |
| Elko 100–220 µF, ≥ 6,3 V, Ø ≤ 6,3 mm | 1 | Streifen = Minus |
| Silikonlitze 30 AWG (0,05 mm²), 6 Farben | ca. 50 cm | Farben und Längen: Abschnitt „Draht, Farben und Höhen“ |
| Gehäuse: Wanne + Haube | 1 | druck/ir_sender_wanne.stl, …_haube.stl |
| Innensechskantschraube M3×16 + Mutter M3 | 1 | hält Haube und Wanne zusammen |

| Werkzeug | Warum |
|---|---|
| Lötkolben 330–350 °C, Meißelspitze | gibt die Wärme besser ab als eine Nadelspitze |
| Lötzinn 0,5–0,8 mm mit Flussmittelkern | bleihaltig (Sn60Pb40) fließt leichter |
| Flussmittelstift | für Brücken und nachgelötete Drähte |
| Entlötlitze oder Entlötpumpe | zum Korrigieren |
| Seitenschneider (bündig), Flachzange, Pinzette | Beine kürzen, biegen, halten |
| Dritte Hand | Platte halten |
| Kaptonband (hitzefest), schmal | Isolierung über Reihe 12 vor den Drähten 06 und 14 (Schritt 8) |
| Multimeter mit Durchgangsprüfer | Prüfen vor dem ersten Einschalten |
| Schutzbrille | abgeschnittene Beine fliegen |

### Eine gute Lötstelle

1. Spitze so ansetzen, dass sie **Lötauge und Bein zugleich** berührt, 1–2 s warten.
2. Zinn an die **Gegenseite** des Beins halten, nicht an die Spitze. Es fließt zur Wärme.
3. Wenig Zinn, bis ein kleiner **glänzender Kegel** steht. Erst Zinn weg, dann Kolben weg.
4. Nicht bewegen, bis es erstarrt ist. Matt und kugelig = kalte Lötstelle: kurz nachwärmen.
5. Insgesamt 2–3 s. LEDs, TSOP und Transistor nie länger als 3 s am Stück heizen.

Beim Löten lüften – der Rauch kommt vom Flussmittel und reizt die Atemwege. Nach der Arbeit mit bleihaltigem Lot **Hände waschen**, nicht nebenher essen.

> ⚠️ **Abgeschnittene Widerstandsbeine aufheben** – sie sind die Brücken in Schritt 6.

---

## Draht, Farben und Höhen

### Womit wird verbunden?

- **Bauteilbeine** stecken in den Löchern und werden direkt gelötet.
- **Blanke Brücken** (abgeschnittene Widerstandsbeine) verbinden Löcher, die direkt nebeneinander oder über Eck liegen – 5 Stück, Schritt 6.
- **Isolierte Drähte** nur dort, wo ein Weg andere Lötstellen kreuzt oder länger ist – 18 Stück, Schritt 7 und 8.

### Welcher Draht? Die 30-AWG-Silikonlitze, nicht die Dupont-Kabel

- **Strom reicht:** Der stärkste Draht trägt rund 160 mA (ein LED-Strang). 30 AWG verträgt auf wenigen Zentimetern deutlich mehr. Die 5V-Versorgung des ESP läuft über seinen eigenen Pin, nicht über die Drähte.
- **Platz:** Unter der Platte sind im Gehäuse 3,5 mm frei, an der engsten Stelle bleiben nach den Drähten nur rund 1 mm. Die Silikonlitze ist deutlich unter 1 mm dick (am besten kurz nachmessen), eine Dupont-Ader ca. 1,3 mm – zwei gekreuzte Dupont-Adern wären schon zu hoch.
- **Hitze:** Silikon schmilzt nicht am Lötkolben, PVC (Dupont) schon. Das verzeiht Anfängerfehler.
- Dupont-Kabel eignen sich gut zum **Üben** auf der Restplatte.

### Silikonlitze abisolieren

- Nur **2 mm** abisolieren. Die Isolierung ist weich: mit dem Daumennagel gegen den Zeigefinger kneifen und abziehen, oder Abisolierzange in der kleinsten Kerbe (0,25 mm).
- Die feinen Adern sofort verdrillen und **vorverzinnen** – dann spleißt nichts auf.
- Länge nach der Tabelle in Schritt 7/8 zuschneiden. Sie enthält je Ende 1,5 mm für den Weg zum Lötauge und 4 mm Zugabe. Nach dem ersten Lötpunkt am Ziel passend kürzen.

### Farbcode

| Farbe | Bedeutung | Drähte |
|---|---|---|
| **rot** | 5 V | 07, 11, 19 |
| **schwarz** | Masse (GND) | 05, 06, 12, 14 |
| **weiß** | 3,3 V | 04 |
| **blau** | Signale vom/zum ESP (Basis, GPIO16, GPIO18, GPIO17) | 02, 13, 15, 16 |
| **grün** | Status-LED (Widerstand → Bein) | 03, 17, 18 |
| **gelb** | Strom durch die IR-LEDs | 01, 08, 09, 10 |
| blank (Beinreste) | kurze Brücken über benachbarte Löcher | 4 Brücken |

### Höhenregel für die Unterseite

| Was | Wie weit unten herausstehen lassen |
|---|---|
| Beine von Widerständen, Elko, LEDs, TSOP, BC337 | nach dem Löten auf **1 mm** kürzen (bündiger Seitenschneider) |
| Stifte der Buchsenleisten | **nicht kürzen** (ragen ca. 1,5 mm heraus). Nur wenn länger als 2,5 mm: auf 1,5 mm kürzen |
| Drähte | flach an der Platte, an einer Stelle höchstens **zwei** Drähte übereinander |
| Lötstellen | kleiner Kegel, keine Kugel |

---

## Schritt 1 – Vorbereiten

### Buchsenleisten kürzen

**Zwei 20er-Leisten** (wie in der Einkaufsliste): Bei jeder nur die **letzte Kammer** opfern, wie unten in Schritt 2 und 3 beschrieben. **Eine 40er-Leiste:** alle Schritte.

1. Bei der 40er-Leiste die **20. Kammer** abzählen – sie wird geopfert. Danach hast du ein Stück mit 19 und eines mit 20 Polen.
2. Den Kontakt der 20. Kammer mit der Flachzange unten am Bein herausziehen (klemmt er, von oben mit einer Nadel nachdrücken).
3. Mitten durch die leere Kammer schneiden: Seitenschneider mit der flachen Seite zum Teil, das du behältst, oder mit dem Cutter von beiden Seiten einritzen und brechen.
4. Beim Stück mit 20 Polen genauso die **letzte Kammer** opfern: Kontakt herausziehen, durch die leere Kammer schneiden. Jetzt hast du zwei Stücke mit je 19 Polen.
5. Die Schnittkanten auf flach aufgelegtem Schleifpapier glatt ziehen.

### Platte vorbereiten

1. Mit Bleistift **„USB“** an die Schmalseite neben Spalte A schreiben.
2. Spalten und Reihen sind aufgedruckt. Reihe 1, 10 und 12 zusätzlich mit Bleistift markieren, dann verzählst du dich nicht.
3. Erst auf einer Restplatte üben: fünf Widerstandsbeine, eine Brücke über drei Löcher, einen Draht. Eine halbe Stunde Übung spart später Nacharbeit.

<p><img src="bilder/p00_oben_gesamt.png" width="91%"></p>

*Gesamtplan der Oberseite – zum Ausdrucken und Abhaken.*

---

## Schritt 2 – Widerstände und Elko

Sie liegen flach unter dem ESP. Weil die Platte beim Löten auf dem Kopf liegt, kommen die flachsten Teile zuerst.

<p><img src="bilder/02_widerstaende.png" width="32%"> <img src="bilder/p02_widerstaende.png" width="66%"></p>

| Teil | Loch 1 | Loch 2 | □ |
|---|---|---|---|
| 22 Ω (Strang 1, für IR 1 + IR 2) | A9 | A5 | □ |
| 22 Ω (Strang 2, für die Eck-LEDs) | C8 | C4 | □ |
| 220 Ω (Status-LED) | E9 | E5 | □ |
| 470 Ω (Basis) | N9 | N5 | □ |
| 68 Ω (Status grün) | F9 | F5 | □ |
| 68 Ω (Status blau) | G9 | G5 | □ |
| Elko 100 µF, liegend, Körper nach hinten | + J8 | − K8 | □ |

<p><img src="bilder/d2_widerstand_leiste_seite.png" width="49%"> <img src="bilder/d3_elko_seite.png" width="49%"></p>

*Links: Widerstand liegt flach unter dem späteren ESP (grau). Rechts: Elko liegend, Beine direkt am Körper abgewinkelt.*

1. Widerstand: Beine **direkt am Körper** (1–2 mm) rechtwinklig biegen, sodass sie von Reihe 9 bis Reihe 5 passen (4 Raster, 10,2 mm; beim 22 Ω von Strang 2 von Reihe 8 bis 4). Ganz durchstecken, der Körper **liegt auf**.
2. Auf der Unterseite die Beine leicht **nach außen spreizen** (45°), dann fällt nichts heraus, wenn du die Platte drehst.
3. Elko: Der **Streifen** auf dem Elko markiert **Minus** → Spalte K. Beide Beine ca. **1 mm hinter dem Gehäuse** um 90° biegen, durchstecken, bis der Körper flach nach hinten auf der Platte liegt.
4. Löten, Beine unten auf **1 mm** kürzen, **Reste aufheben** (gerade Stücke ≥ 8 mm sind Brücken für Schritt 6).

> ⚠️ **Die zwei 68 Ω kamen mit der bunten Status-LED dazu.** Sind die Buchsenleisten schon eingelötet, lassen sie sich nachträglich setzen, F9–F5 und G9–G5 sind frei. Unten liegt F9 direkt neben dem Leistenstift F10 (GPIO0): wenig Zinn, kein Kontakt zum Stift.

---

## Schritt 3 – Buchsenleisten

<p><img src="bilder/03_leisten.png" width="32%"> <img src="bilder/p03_leisten.png" width="66%"></p>

| Leiste | Löcher | □ |
|---|---|---|
| vordere Leiste (5V/3V3-Seite des ESP) | Reihe 10, Spalte A–S | □ |
| hintere Leiste | Reihe 1, Spalte A–S | □ |

1. Spalte T bleibt bei beiden Leisten frei.
2. Die Leiste **bis zum Anschlag** einstecken: Der Kunststoff liegt plan auf der Platte, die Stifte ragen unten ca. 1,5 mm heraus. **Nicht kürzen.**
3. Den ESP in **beide** Leisten stecken, USB-Buchse nach rechts, und das Ganze in die Platte setzen. **Gegenprobe an der Beschriftung des ESP:** Der Pin **5V** steckt hinten in **A1**, der Pin **CLK** vorn in **A10**. Der ESP ist die Lehre für den Abstand der Leisten.
4. Erst je **einen Stift an beiden Enden** jeder Leiste anlöten. Prüfen, ob beide Leisten gerade und plan aufliegen.
5. Dann die übrigen 17 Stifte je Leiste löten.
6. **ESP wieder abziehen.** Bis Schritt 10 bleibt er draußen.

> ⚠️ Kritisch: A10, B10, C10 (CLK, SD0, SD1 – Leitungen zum Flash) und F10 (GPIO0). Dort darf kein Zinn zum Nachbarloch laufen, sonst startet der ESP nicht. Dasselbe gilt in Reihe 1 für B1, C1 und D1 (CMD, SD3, SD2). **B1 neben 5V ist keine Masse**, auch wenn auf manchen Boards dort „GND“ oder „CND“ steht. Masse liegt in Reihe 10 an **M10** und S10.

---

## Schritt 4 – IR-Empfänger und Transistor

<p><img src="bilder/04_tsop_bc337.png" width="32%"> <img src="bilder/p04_tsop_bc.png" width="66%"></p>

| Teil | Beine | Ausrichtung | □ |
|---|---|---|---|
| TSOP4838 | OUT F12 · GND G12 · VS H12 | Kuppel (Linse) nach **vorn** | □ |
| BC337 | C → Q12 · B → R12 · E → S12 | flache Seite nach **vorn** | □ |

<p><img src="bilder/d4_tsop_bc337_nah.png" width="62%"></p>

*TSOP (links, Kuppel nach vorn) und BC337 (rechts, flache Seite nach vorn) zwischen Leiste und LEDs.*

1. **TSOP:** Von vorn auf die Kuppel geschaut sind die Beine von links nach rechts OUT – GND – VS. **So weit einstecken, bis der Körper aufsitzt.** So liegt die Linse hinter dem Fenster der Haube.
2. **BC337:** Von vorn auf die flache Seite geschaut sind die Beine von links nach rechts C – B – E. **Nicht ganz durchdrücken**: ca. 3 mm Bein zwischen Körper und Platte lassen, die Beine gerade, nicht gespreizt. Die Höhe ist unkritisch, darüber sind 8 mm Luft.
3. Jeweils das mittlere Bein zuerst löten, Sitz prüfen, dann die äußeren. Höchstens 3 s je Bein. Unten auf 1 mm kürzen.

*Gegenprobe vor dem Einlöten: Die Pinbelegung steht auf dem Datenblatt des Herstellers. Beim BC337 hilft der Diodentest des Multimeters: Rot an B, Schwarz an C bzw. E zeigt je ca. 0,6–0,7 V.*

---

## Schritt 5 – LEDs, ausgerichtet in der Wanne

<p><img src="bilder/05_leds.png" width="32%"> <img src="bilder/p05_leds.png" width="48%"></p>

| LED | Anode A (langes Bein) | Kathode K | Richtung | □ |
|---|---|---|---|---|
| IR 1 | L12 | M12 | geradeaus | □ |
| IR 2 | O12 | P12 | 20° nach oben | □ |
| IR Ecke rechts | A13 | A14 | 45° nach rechts vorn | □ |
| IR Ecke links | T13 | T14 | 45° nach links vorn | □ |
| Status RGB (s. u.) | rot B12 · grün D12 · blau E12 | C12 (langes Bein) | geradeaus | □ |

<p><img src="bilder/d1_led_schnitt.png" width="45%"></p>

*Schnitt durch IR 1 in Wanne und Haube: Die LED liegt waagerecht im Schlitz, ihre Beine knicken direkt hinter dem Bund nach unten durch die Platte. Der Bund schwebt 0,1 mm über der Platte.*

> ⚠️ **Vor dem Biegen die Anode markieren** (z. B. Edding-Punkt auf dem langen Bein). Nach dem Biegen und Kürzen sind beide Beine gleich lang. Zweites Merkmal: Die **abgeflachte Stelle am Bund** liegt auf der Seite der Kathode.

Die LEDs liegen waagerecht und schauen durch die Wand. Ihre Lage gibt die **Wanne als Lehre** vor:

1. Platte ohne LEDs in die Wanne legen.
2. LED von oben in ihren Schlitz legen, Kuppel nach außen. Die Beine zeigen nach hinten über die Platte.
3. Jedes Bein mit der Pinzette **ca. 1 mm hinter dem Bund** rechtwinklig nach unten biegen und in sein Loch stecken (die Löcher liegen direkt hinter dem Bund). Bei den Eck-LEDs laufen die Beine schräg nach hinten zu ihren Löchern. **IR 2** liegt 20° geneigt im Schlitz: Die Beine erst nach dem Einlegen biegen, sodass sie ohne Zug senkrecht in ihre Löcher gehen – der Knick ist dann flacher als 90°. Nicht ganz durchziehen: Die LED muss im Schlitz liegen, nicht auf der Platte.
4. Alle fünf LEDs so einsetzen. Jede LED von **oben** mit einem Punkt Zinn am Lötauge anheften (die Platte ist beidseitig).
5. Platte herausnehmen, auf der Unterseite fertig löten, Beine kürzen.
6. Probe: Platte wieder einlegen – alle LEDs müssen ohne Druck in ihren Schlitzen liegen.

> ⚠️ **Status-LED: RGB mit gemeinsamer Kathode, alle vier Beine bleiben dran.** Diodentest: Schwarz an das lange Bein, Rot an ein kurzes – die Farbe glimmt. Üblich ist die Reihenfolge rot – lang – grün – blau. Die LED so in den Schlitz legen, dass das **rote Bein nach B12**, das **lange nach C12**, **grün nach D12** und **blau nach E12** geht. Die vier Beine liegen enger als das Raster: die äußeren beiden nach dem Knick leicht auseinanderbiegen. Das lange Bein vor dem Biegen markieren.

---

## Schritt 6 – Lötbrücken auf der Unterseite

<p><img src="bilder/p06_bruecken.png" width="88%"></p>

| Brücke | Löcher | verbindet | □ |
|---|---|---|---|
| GPIO2 | E10 – E9 | GPIO2 → 220 Ω | □ |
| GPIO21 | N10 – N9 | GPIO21 → 470 Ω | □ |
| IR 1 → IR 2 | M12 – N12 – O12 | Kathode IR 1 → Anode IR 2 | □ |
| IR 2 → C | P12 – Q12 | Kathode IR 2 → Kollektor | □ |

1. Ein abgeschnittenes Widerstandsbein gerade ziehen, flach über die Lötaugen legen und an **jedem** Auge anlöten.
2. Bei zwei benachbarten Löchern genügt es, die beiden Beinreste zueinander zu biegen und zu verlöten.
3. Wo schon ein Bauteilbein steckt, die Brücke an dessen Lötstelle anlegen und kurz nachwärmen (Flussmittel hilft).
4. **A10 bekommt keine Brücke**, obwohl A9 direkt daneben liegt: A10 ist CLK. Die 5 V kommen in Schritt 8 per Draht 19 von A1.
5. Kein Zinn von N10 hinüber nach **M10** – dort liegt Masse.

---

## Schritt 7 – Drähte: Signale und Masse

<p><img src="bilder/p07_draehte_a.png" width="88%"></p>

| Nr. | von | nach | Zweck | Farbe | Länge | □ |
|---|---|---|---|---|---|---|
| 01 | A5 | L12 | 22 Ω Strang 1 → Anode IR 1 | **gelb** | 45 mm | □ |
| 02 | N5 | R12 | 470 Ω → Basis | **blau** | 35 mm | □ |
| 03 | E5 | B12 | 220 Ω → Status rot | **grün** | 35 mm | □ |
| 04 | S1 | H12 | 3V3-Pin → TSOP VS | **weiß** | 65 mm | □ |
| 05 | M10 | G12 | GND-Pin → TSOP GND | **schwarz** | 30 mm | □ |
| 13 | H10 | F12 | GPIO16 → TSOP OUT | **blau** | 20 mm | □ |
| 15 | I10 | G5 | GPIO17 → 68 Ω blau | **blau** | 25 mm | □ |
| 16 | K10 | F5 | GPIO18 → 68 Ω grün | **blau** | 30 mm | □ |
| 17 | G9 | E12 | 68 Ω → Status blau | **grün** | 25 mm | □ |
| 18 | F9 | D12 | 68 Ω → Status grün | **grün** | 25 mm | □ |

1. Draht nach der Tabelle zuschneiden, an beiden Enden 2 mm abisolieren, vorverzinnen.
2. Die Löcher an den Enden sind schon belegt. Das verzinnte Ende **flach an den Beinstumpf** bzw. Leistenstift legen, mit der Pinzette halten und die vorhandene Lötstelle kurz nachwärmen, bis das Zinn den Draht umschließt.
3. Ein Ende löten, den Draht **gerade** zum Ziel legen, dort kürzen und das zweite Ende löten. Er soll straff anliegen, aber **nicht ziehen** – dauernder Zug löst das Lötauge.
4. In Reihe 10 stehen die Leistenstifte heraus. Dort **zwischen zwei Stiften** durchführen: 01 zwischen I und J, 02 zwischen P und Q, 03 zwischen C und D, 17 zwischen F und G, 18 zwischen E und F. 04 kommt von S1, läuft außen an S10 vorbei (zwischen S und T) und dann vor R10 entlang. Die Stifte halten den Draht in der Spur.
5. Kreuzungen sind erlaubt, die Drähte sind isoliert. Höchstens zwei übereinander.
6. Nach jedem Draht im Plan abhaken.

---

## Schritt 8 – Drähte: 5V, Elko, Eck-LEDs und Masse

<p><img src="bilder/p08_draehte_b.png" width="88%"></p>

| Nr. | von | nach | Zweck | Farbe | Länge | □ |
|---|---|---|---|---|---|---|
| 19 | A1 | A9 | 5V-Pin → 22 Ω Strang 1 | **rot** | 35 mm | □ |
| 07 | A9 | C8 | 5V → 22 Ω Strang 2 | **rot** | 20 mm | □ |
| 08 | C4 | A13 | 22 Ω Strang 2 → Anode Ecke rechts | **gelb** | 35 mm | □ |
| 09 | A14 | T13 | Kathode Ecke rechts → Anode Ecke links | **gelb** | 60 mm | □ |
| 10 | T14 | Q12 | Kathode Ecke links → Kollektor | **gelb** | 25 mm | □ |
| 11 | C8 | J8 | 5V → Elko + | **rot** | 30 mm | □ |
| 12 | K8 | M10 | Elko − → GND-Pin | **schwarz** | 20 mm | □ |
| 06 | G12 | S12 | TSOP GND → Emitter, über das Band | **schwarz** | 45 mm | □ |
| 14 | C12 | G12 | Kathode Status → TSOP GND, über das Band | **schwarz** | 25 mm | □ |

1. Drähte **19 und 07–12** wie in Schritt 7 löten. **19** am Plattenrand neben Spalte A entlangführen, nicht über die Lötstelle A5. **08** in Reihe 10 zwischen den Stiften A und B durchführen.
2. Alle Beine in Reihe 12 auf 1 mm kürzen. Jetzt einen schmalen Streifen **Kaptonband** über die Lötstellen D12–F12 und einen über H12–R12 kleben. **C12, G12 und S12 bleiben frei.**
3. **Zuletzt 06 und 14** gerade über das Band legen und löten. Das Band verhindert, dass sich ein Beinstumpf durch die weiche Isolierung drückt.

> ⚠️ Alle Drähte müssen flach liegen: Unter der Platte ist an der engsten Stelle nur rund 1 mm Luft bis zum Boden. Den Rand der Platte frei lassen, dort liegt sie in der Wanne auf.

---

## Schritt 9 – Prüfen, bevor der ESP draufkommt

<p><img src="bilder/d5_unterseite_schraeg.png" width="49%"> <img src="bilder/p09_unten_gesamt.png" width="49%"></p>

### Sichtprüfung

- Platte gegen das Licht halten, mit Lupe oder Handy-Zoom jede Lötstelle ansehen: glänzend, kegelförmig, kein Zinn zum Nachbarloch.
- Besonders A10, B10, C10 und F10 (CLK, SD0, SD1, GPIO0).
- Beinreste ≤ 1 mm, Drähte flach.

### Durchgangsprüfung mit dem Multimeter

| Netz | Diese Löcher müssen untereinander Durchgang haben | □ |
|---|---|---|
| 5V | A1 · A9 · C8 · Elko + J8 | □ |
| GND | M10 · Elko − K8 · TSOP GND G12 · Emitter S12 · Status K C12 | □ |
| 3V3 | S1 · TSOP VS H12 | □ |
| GPIO16 | H10 · TSOP OUT F12 | □ |
| GPIO21 | N10 · N9 | □ |
| Basis | N5 · Basis R12 | □ |
| GPIO2 | E10 · E9 | □ |
| Status rot | E5 · B12 | □ |
| GPIO18 / grün | K10 · F5 │ F9 · D12 | □ |
| GPIO17 / blau | I10 · G5 │ G9 · E12 | □ |
| IR-Strang 1 | A5 · L12 │ M12 · O12 │ P12 · Kollektor Q12 | □ |
| IR-Strang 2 | C4 · A13 │ A14 · T13 │ T14 · Kollektor Q12 | □ |

| Darf KEINEN Durchgang haben | □ |
|---|---|
| 5V A1 ↔ GND M10 | □ |
| 3V3 S1 ↔ GND M10 | □ |
| 5V A1 ↔ 3V3 S1 | □ |
| A10 ↔ A9 (CLK darf nicht am 5V-Netz hängen) | □ |
| F10 ↔ GND M10 (GPIO0 muss frei sein) | □ |
| Kollektor Q12 ↔ Emitter S12 | □ |
| A10, B10, C10, F10 ↔ jedes Nachbarloch und GND M10 | □ |

*„│“ trennt Abschnitte, die über eine LED laufen – zwischen ihnen piept der Prüfer nicht.*

---

## Schritt 10 – Erster Start

1. ESP in die Buchsenleisten stecken, **USB-Buchse rechts** am USB-Ende der Platte.
2. USB-Kabel an den **Rechner**. Nach 10 s mit dem Finger fühlen: Wird ein Bauteil warm, sofort abziehen.
3. ESPHome per USB flashen (TX GPIO21, RX GPIO16 invertiert mit Pullup, Status-LED rot GPIO2, grün GPIO18, blau GPIO17). Der erste Flash geht nur über USB, alle weiteren drahtlos.
4. Erst danach an ein Netzteil mit mindestens 1 A umstecken.
5. Status-LED in HA nacheinander rot, grün und blau schalten – jede Farbe muss leuchten. Leuchtet eine falsche Farbe, in der ESPHome-Konfiguration die Pins tauschen statt umzulöten.
6. **IR-LEDs prüfen:** Einen IR-Befehl senden und dabei mit der **Frontkamera** des Handys auf die LEDs schauen. Die Kamera zeigt IR als violettes Flackern. Alle vier müssen blinken – sie hängen in zwei Strängen, ein dunkler Strang zeigt also auf dessen Draht oder Brücke.
7. Empfänger prüfen: Eine Fernbedienung auf den TSOP richten, im ESPHome-Log müssen Codes erscheinen.

### Farben der Status-LED

Im Normalbetrieb bleibt die LED dunkel; sie meldet nur Abweichungen. Die Farben folgen IEC 60073 (grün normal, gelb eingeschränkt, rot Fehler), jeder Zustand ist zusätzlich am Muster erkennbar. Die mit ESPHome markierten Zustände zeigt der Sender selbst an. Weitere Farben setzt eine Automation in Home Assistant (*light.turn_on* mit *rgb_color*).

| Farbe | Bedeutung | kommt von |
|---|---|---|
| aus | alles in Ordnung (Normalbetrieb) | – |
| weiß, kurzer Blitz | sendet gerade einen IR-Befehl | ESPHome |
| blau, pulsierend | sucht WLAN | ESPHome |
| grün, 2 s | mit Home Assistant verbunden | ESPHome |
| gelb, bleibt an | WLAN da, aber keine Verbindung zu Home Assistant | ESPHome |
| rot, blinkend | Fehler: seit 5 min kein WLAN | ESPHome |
| lila (Vorschlag) | Anlernmodus, wartet auf die Fernbedienung | Home Assistant |

*Grün und Blau leuchten an 3,3 V schwächer als Rot. Mischfarben wie Weiß, Gelb und Lila stimmen deshalb nur ungefähr; die Helligkeit je Farbe lässt sich in HA über *rgb_color* ausgleichen.*

| Fehlerbild | Wahrscheinliche Ursache |
|---|---|
| ESP startet nicht / Bootschleife | Zinn an A10, B10, C10 (Flash) oder 5V–GND-Schluss |
| Flashen bricht ab, Log zeigt „waiting for download“ | F10 (GPIO0) hat Kontakt zu Masse, oder A10 (CLK) hängt am 5V-Netz |
| Keine IR-LED leuchtet | BC337 verdreht, Draht 02 oder Brücke GPIO21 |
| Nur IR 1 + IR 2 oder nur die Eck-LEDs | Drähte 07–10 bzw. 01 / Brücken des anderen Strangs |
| Ein Strang dunkel, obwohl seine Drähte und Brücken Durchgang haben | eine LED dieses Strangs verpolt (langes Bein = Anode) |
| Empfänger liefert nichts | TSOP verdreht (Kuppel nach vorn, OUT links), Draht 13 oder 04 |
| Status-LED: eine Farbe fehlt | Draht 03 / 17 / 18, Draht 15 / 16 oder ein 68 Ω; rot und Kathode C12 prüfen |
| Status-LED: Farben vertauscht | Beinreihenfolge anders als rot – lang – grün – blau: Pins in der YAML tauschen |
| Status-LED leuchtet gar nicht | LED mit gemeinsamer Anode statt Kathode, oder Draht 14 |

---

## Schritt 11 – Gehäuse

<p><img src="bilder/10_gehaeuse_explodiert.png" width="49%"> <img src="bilder/11_gehaeuse_zu.png" width="49%"></p>

1. Wanne und Haube drucken (keine Stützen nötig; Haube mit der Decke nach unten). Am besten zuerst nur die Wanne drucken und die LED-Passung testen.
2. Bestückte Platte mit gestecktem ESP **senkrecht von oben** in die Wanne setzen. Die LEDs gleiten in ihre Schlitze, die Platte liegt auf dem umlaufenden Absatz.
3. **Mutter M3** in die Haube stecken: Haube mit der offenen Seite nach oben hinlegen. Innen in der Mitte der Rückwand, etwa auf halber Höhe, ist ein flacher Schlitz (5,8 × 2,7 mm). Die Mutter liegend und **mit einer Ecke voran** hineinschieben, bis sie anstößt – die Spitze am Ende des Schlitzes zentriert sie über dem Schraubenloch. Mit der Schraube von oben durchs Loch prüfen, ob es frei ist.
4. USB-Kabel noch nicht einstecken.
5. Haube senkrecht aufsetzen, dabei nicht kippen, damit die Mutter im Schlitz bleibt. Ihre vier Niederhalter drücken die Platte auf den Absatz, der Falz zentriert nur – er hält nicht.
6. Alles zusammenhalten, umdrehen und die Schraube **M3×16** von unten einsetzen. Das Loch sieht beim ersten Mal geschlossen aus, das ist Absicht: Die Schraube drückt durch eine 0,2 mm dünne Druckhaut. Handfest anziehen, nicht mehr.
7. USB-Kabel durch die Öffnung an der Schmalseite einstecken.

<p><img src="bilder/d6_mutter_schnitt.png" width="88%"></p>

*Die Mutter sitzt in einer Tasche, die nur von innen offen ist. Beim Anziehen zieht die Schraube sie nach unten gegen die Rückwand der Haube und presst so Haube und Wanne zusammen. Eine Tasche von außen wäre sichtbar, eine von unten offene würde die Mutter herausziehen, statt die Haube zu halten.*

> ⚠️ Rutscht die Mutter beim Aufsetzen aus dem Schlitz: ein Streifen Klebeband innen über die Öffnung kleben.

| Stelle | Spiel |
|---|---|
| Lochraster in der Wanne | 0,5 mm je Seite |
| LED in ihrer Bohrung | 0,25 mm rundum (IR 2 schräg: 0,15 mm) |
| Haube auf der Wanne (Falz) | 0,15 mm |
| ESP zur Haube | 1,4 mm |
| Niederhalter auf dem Lochraster | 0,1 mm |
| Unterseite (Drähte) zum Boden | ca. 1 mm an der engsten Stelle |
| USB-Stecker in der Öffnung (13,6 × 8,6 mm) | 0,28 mm |

<p><img src="bilder/12_gehaeuse_unten.png" width="50%"></p>

*Unterseite: Die Schraube sitzt versenkt hinten in der Mitte.*

*Außenmaß 65,8 × 51 × 26,5 mm. Dateien: druck/ir_sender_wanne.stl, druck/ir_sender_haube.stl.*
