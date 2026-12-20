# Architekturentscheidungen

Hier steht, warum der IR-Sender so gebaut ist, wie er ist. Jede Entscheidung folgt demselben Schema:
**Kontext → Entscheidung → Gründe → Folgen → verworfene Alternativen.** Wer etwas ändern will, sieht so,
welche Annahme er damit aufgibt.

Begriffe: [Glossar](GLOSSAR.md) · Bau: [Lötanleitung](../anleitung/ANLEITUNG.md) · Teile: [Einkaufsliste](EINKAUFSLISTE.md)

## Übersicht

| Nr. | Entscheidung | Stand |
|---|---|---|
| [E1](#e1-esp32-devkit-gesteckt-nicht-eingelötet) | ESP32-DevKit gesteckt, nicht eingelötet | gilt |
| [E2](#e2-lochraster-statt-eigener-leiterplatte) | Lochraster statt eigener Leiterplatte | gilt |
| [E3](#e3-vier-ir-leds-in-zwei-strängen-an-5-v-über-einen-transistor) | Vier IR-LEDs in zwei Strängen an 5 V über einen Transistor | gilt |
| [E4](#e4-abstrahlrichtungen-geradeaus-20-nach-oben-zwei-ecken-45) | Abstrahlrichtungen: geradeaus, 20° nach oben, zwei Ecken 45° | gilt |
| [E5](#e5-empfänger-tsop4838-an-33-v) | Empfänger TSOP4838 an 3,3 V | gilt |
| [E6](#e6-pinwahl-gpio21--gpio16--gpio2) | Pinwahl GPIO21 / GPIO16 / GPIO2 | gilt |
| [E7](#e7-elko-als-puffer-für-die-strompulse) | Elko als Puffer für die Strompulse | gilt |
| [E8](#e8-gehäuse-aus-wanne-und-haube-mit-einer-m3-schraube) | Gehäuse aus Wanne und Haube, mit einer M3-Schraube | gilt, Testdruck sitzt gut |
| [E9](#e9-silikonlitze-30-awg-mit-farbcode-statt-dupont-adern) | Silikonlitze 30 AWG mit Farbcode statt Dupont-Adern | gilt |
| [E10](#e10-esphome-mit-secretsyaml-öffentliches-repository) | ESPHome mit `secrets.yaml`, öffentliches Repository | gilt |
| [E11](#e11-eine-quelle-für-pdf-und-markdown) | Eine Quelle für PDF und Markdown | gilt |
| [E12](#e12-ein-prototyp-dann-vier-weitere) | Ein Prototyp, dann vier weitere | gilt |

---

## E1: ESP32-DevKit gesteckt, nicht eingelötet

**Kontext:** Der ESP32 ist das teuerste und empfindlichste Teil. Ein ESP32 war schon vorhanden, weitere kommen
erst, wenn der Prototyp funktioniert.

**Entscheidung:** Ein fertiges ESP32-DevKitC (38 Pin, USB-C) steckt in zwei Buchsenleisten (2 × 19 Pole,
8,5 mm hoch). Es wird nicht eingelötet.

**Gründe:**
- Tauschbar, wenn das Board defekt ist oder ein anderes Board passen soll.
- Beim Löten der Platte ist keine Hitze am ESP.
- USB, Spannungsregler und Programmierchip sind schon auf dem Board. Eigene Versorgung oder einen Programmieradapter braucht es nicht.

**Folgen:**
- Das Gehäuse ist um diese Bauhöhe herum konstruiert: zwischen ESP und Haube sind 1,4 mm Luft. Ein Board mit anderen
  Maßen (Länge über 48,4 mm, Reihenabstand ungleich 22,86 mm) passt nicht ([Einkaufsliste](EINKAUFSLISTE.md)).
- Die ganze Masse der Platte hängt an einem einzigen ESP-Stift, M10. Das reicht: Es fließen höchstens etwa 200 mA.

**Verworfen:**
- Nacktes ESP32-Modul auf eigener Platine: Dann bräuchte es Regler, USB-Wandler und Programmierung selbst.
- ESP direkt eingelötet: Er wäre nicht mehr tauschbar.

## E2: Lochraster statt eigener Leiterplatte

**Kontext:** Es sind wenige Teile und nur eine Handvoll Exemplare.

**Entscheidung:** Eine doppelseitige Lochrasterplatte 60 × 40 mm (14 × 20 Löcher). Die Verbindungen sind Lötbrücken
aus abgeschnittenen Bauteilbeinen und 14 kurze Drähte auf der Unterseite.

**Gründe:** Ohne Leiterplattenbestellung, Wartezeit und Mindestmenge zu bauen. Jedes Loch hat eine Adresse aus Spalte und Reihe, so wie sie auf die Platte gedruckt ist (z. B. M10),
damit die Anleitung eindeutig bleibt.

**Folgen:**
- Der Lötaufwand ist höher, und die Unterseite muss flach bleiben: höchstens zwei Drähte übereinander, etwa 1 mm Luft zum Boden.
- Lochplan, Netzliste und 3D-Lötplan werden von Skripten erzeugt. `werkzeuge/netzliste.py` prüft gegen, dass jedes Netz stimmt
  und keine Brücke an einem verbotenen Pin liegt.

**Verworfen:** Eine eigene Leiterplatte. Sie lohnt sich erst ab mehr Stück oder wenn sich das Design nicht mehr ändert.

## E3: Vier IR-LEDs in zwei Strängen an 5 V über einen Transistor

**Kontext:** Ein GPIO liefert nur etwa 20 mA, eine IR-LED braucht für gute Reichweite 50–100 mA.
Die Fernbedienungsempfänger der Geräte stehen in verschiedenen Richtungen.

**Entscheidung:**
- Vier TSAL6200 in **zwei Strängen à 2 LEDs**, jeder Strang mit eigenem 22-Ω-Widerstand.
- Die Stränge hängen an **5 V** (USB). Ein **BC337** gegen Masse schaltet sie, angesteuert über 470 Ω an der Basis.

**Gründe:**
- Zwei LEDs in Reihe brauchen etwa 2,7 V. An 3,3 V bliebe für den Widerstand zu wenig übrig, an 5 V passt es.
- Pro Strang gilt (≈ 4,8 V − 2 × 1,35 V − 0,15 V) / 22 Ω ≈ **80–90 mA**. Das liegt unter den 100 mA Dauerstrom der TSAL6200.
  Weil IR-Signale nur pulsen, ist der Mittelwert viel kleiner.
- Zwei Stränge statt vier Einzelzweigen sparen zwei Widerstände und halbieren den Gesamtstrom.
- Der Basisstrom von etwa 5,5 mA sättigt den BC337 für 170 mA sicher.

**Folgen:**
- Ist eine LED verpolt oder defekt, bleibt ihr **ganzer Strang** dunkel (Fehlerbild in Schritt 10).
- Der Spitzenstrom des Geräts liegt bei etwa 0,45 A (WLAN + LEDs), deshalb ein Netzteil mit mindestens 1 A.

**Verworfen:**
- LEDs direkt am GPIO: zu wenig Strom, und der Pin würde überlastet.
- MOSFET statt BC337: Bei 3,3 V Gate-Spannung schalten viele Typen nicht sicher durch. Der BC337 ist billig und robust.

## E4: Abstrahlrichtungen: geradeaus, 20° nach oben, zwei Ecken 45°

**Kontext:** Der Sender soll von einem Platz aus mehrere Geräte erreichen, zum Beispiel Fernseher, Receiver und
Klimagerät an der Wand.

**Entscheidung:**
- IR 1 schaut geradeaus.
- IR 2 ist 20° nach oben geneigt.
- Zwei Eck-LEDs schauen 45° nach rechts und links.
- Die Halbwertswinkel von je ±17° ergeben zusammen etwa **125° waagerecht** plus einen Streifen Richtung Decke.

**Gründe:** IR wird von Wänden und der Decke reflektiert. Mehrere Richtungen sind zuverlässiger als eine starke LED.

**Folgen:** Die LEDs liegen waagerecht in Schlitzen der Wanne. Die **Wanne ist die Biegelehre** beim Einlöten
([Schritt 5](../anleitung/ANLEITUNG.md#schritt-5--leds-ausgerichtet-in-der-wanne)). IR 2 hat dadurch das knappste Spiel
(0,15 mm).

## E5: Empfänger TSOP4838 an 3,3 V

**Kontext:** Zum Anlernen sollen Codes vorhandener Fernbedienungen gelesen werden.

**Entscheidung:** Ein TSOP4838 (38 kHz, demoduliert) an 3,3 V, der Ausgang direkt an einem GPIO. In ESPHome ist der Eingang
invertiert und hat einen Pullup.

**Gründe:** Der TSOP4838 ist ab 2,5 V spezifiziert. An 3,3 V braucht es keinen Pegelwandler zum ESP32, der keine 5 V verträgt.
38 kHz ist die gängigste Trägerfrequenz.

**Folgen:**
- Codes mit 36 oder 40 kHz werden schwächer empfangen, meist aber trotzdem gelesen.
- Die Kuppel sitzt hinter einem Fenster in der Haube.

## E6: Pinwahl GPIO21 / GPIO16 / GPIO2

**Kontext:**
- Auf dem DevKit sind einige Pins belegt oder heikel.
- GPIO6–11 (SD0–SD3, CLK, CMD) gehören zum Flash.
- GPIO0 ist ein Strapping-Pin: Liegt er beim Start auf Masse, startet der ESP im Download-Modus statt die Firmware zu laden.
- **Welche Pinreihe vorn steckt, legt das Gehäuse fest.** Die USB-Buchse sitzt am A-Ende der Platte. Damit steckt die
  CLK-Reihe des ESP (CLK, SD0, SD1, 15, 2, 0, 4, 16, 17, 5, 18, 19, GND, 21 …) vorn in Reihe 10 und die 5V-Reihe
  (5V, CMD, SD3, SD2, 13, GND, 12, 14, 27 …) hinten in Reihe 1.
- **Der Plan bis 20.12.2026 hatte die beiden Reihen vertauscht.** Er rechnete in Reihe 10 mit 5V, GPIO13, GND, GPIO14,
  GPIO27, GPIO25, GPIO32 und 3V3. Tatsächlich lagen dort CLK am 5V-Netz und GPIO0 an Masse: Der Flash antwortete nicht,
  und der ESP startete im Download-Modus (`boot:0x3`, „waiting for download“). Allein am USB-Kabel lief er einwandfrei.
  Gefunden über das Boot-Log und die Beschriftung auf der Unterseite des ESP.

**Entscheidung:**
- **GPIO21** (N10) Sender, Basis des BC337
- **GPIO16** (H10) Empfänger
- **GPIO2, GPIO18, GPIO17** (E10, K10, I10) Status-LED rot, grün, blau (RGB, gemeinsame Kathode)
- **Masse von M10**, 5V per Draht von **A1**, 3,3 V per Draht von **S1**
- A10, B10, C10 (CLK, SD0, SD1) und F10 (GPIO0) bekommen **keine Brücke, keinen Draht und kein Zinn in der Nähe**.

**Gründe:** Die Signalpins sind die, die in der vorderen Leiste an den Löchern des alten Plans liegen. So blieben beim
Umbau des Prototyps vier von acht Anschlüssen unverändert, umgelötet wurden nur 5V, 3,3 V, Masse und der Sendepin.
Alle fünf können per RMT senden oder empfangen bzw. per LEDC dimmen. GPIO16 und GPIO17 sind beim WROOM-32 frei (kein PSRAM).
GPIO2 ist ein Strapping-Pin, der beim Start nicht hochgezogen sein darf; die LED mit 220 Ω nach Masse zieht ihn eher herunter.
Grün und Blau brauchen an 3,3 V rund 3 V, deshalb nur 68 Ω: Bei 3,0 V fließen etwa 4 mA, selbst bei 2,6 V höchstens 10 mA.
Die zwei 68 Ω liegen in F9–F5 und G9–G5, weil dort nach dem Einlöten von Leisten, Elko und Transistor noch Platz war.

**Folgen:** In den Lochplänen sind die verbotenen Löcher A10, B10, C10 und F10 rot markiert. Die Anleitung verlangt beim
Einstecken eine Gegenprobe an der Beschriftung (5V in A1, CLK in A10), und die Netzliste rechnet mit beiden Pinreihen.

## E7: Elko als Puffer für die Strompulse

**Entscheidung:** 100 µF zwischen 5 V und GND, flach liegend unter dem ESP.

**Gründe:** Die LED-Pulse ziehen kurzzeitig 170 mA. Ein langes oder dünnes USB-Kabel lässt die Spannung dabei einbrechen.
Der Elko liefert den Pulsstrom aus der Nähe.

**Folgen:** Durchmesser höchstens 6,3 mm und Rastermaß 2,5 mm, sonst passt er nicht unter den ESP.

## E8: Gehäuse aus Wanne und Haube, mit einer M3-Schraube

**Entscheidung:**
- Zwei Druckteile: Die **Wanne** trägt die Platte auf einem umlaufenden Absatz und hat die LED-Schlitze.
- Die **Haube** sitzt in einem Falz und drückt die Platte mit vier Niederhaltern fest.
- USB-C ist an der Schmalseite, das Fenster für den TSOP vorn.
- Eine Schraube M3×16 hinten in der Mitte hält beide Teile zusammen. Sie kommt von unten, ihr Kopf ist versenkt. Die Mutter steckt in einem Schlitz,
  der nur von innen zugänglich ist. Die Rückwand ist dafür 5,2 mm dicker.

**Gründe:**
- Die erste Fassung war nur gesteckt. Im Testdruck (16.12.2026) saß die Haube, fiel aber ab, sobald man nur ein Teil festhielt.
- Die Schraube sitzt hinter der Platine in der Wand, so kommt kein Metall an die Lötstellen. Von oben und von vorn ist sie nicht zu sehen.
- Eine genügt, weil der Falz das Verdrehen verhindert. Im Testdruck vom 16.12.2026 sitzt das verschraubte Gehäuse gut.
- Normale Muttern statt Einpressmuttern, weiterhin ohne Stützmaterial druckbar.

**Verworfen:** Schraubdome außen an den Schmalseiten (unschön, 82 mm breit). Schrauben durch die Ecklöcher der Platte (nur etwa 2 mm, M3 bräuchte eine Bohrung). Rastnasen. Die Zunge der Wanne ist nur 1,2 mm dick und federt bei dieser Höhe kaum.

**Folgen:**
- Spiele aus dem CAD-Modell: LED 0,25 mm, Falz 0,15 mm, Niederhalter 0,1 mm, Drähte zum Boden etwa 1 mm.
- Diese Werte hängen vom Drucker ab. Die verschraubte Fassung ist noch nicht gedruckt. Deshalb rät die Anleitung, zuerst nur die Wanne zu drucken.
- Die Elektronik ist im CAD-Modell (`cad/ir_sender.FCStd`) als Maßreferenz enthalten, und die Kollisionen wurden dort geprüft.

## E9: Silikonlitze 30 AWG mit Farbcode statt Dupont-Adern

**Entscheidung:**
- Die Drähte auf der Unterseite sind aus 30-AWG-Silikonlitze.
- Feste Farben: rot = 5 V, schwarz = GND, weiß = 3,3 V, blau = Signale, grün = Status (vom Widerstand zum LED-Bein), gelb = IR-Stränge.
- Die Längen stehen je Draht in der Anleitung.
- Die Drähte laufen **gerade** von Loch zu Loch. Litze hält keinen Knick, ein straff anliegender Draht bleibt liegen.
  Die Stifte der Buchsenleiste führen ihn. Wo er über Lötstellen läuft (06 und 14), liegt Kaptonband darunter.

**Gründe:**
- Unter der Platte ist nur etwa 1 mm Platz. Zwei gekreuzte Dupont-Adern (je etwa 1,3 mm) wären schon zu hoch.
- Silikon schmilzt nicht am Lötkolben.
- Der Farbcode macht die Prüfung in Schritt 9 schneller.

## E10: ESPHome mit `secrets.yaml`, öffentliches Repository

**Entscheidung:** Die Firmware ist ESPHome (`esphome/ir-sender.yaml`). Alle Zugangsdaten stehen in `secrets.yaml`, die in
`.gitignore` steht. Im Repository liegt nur `secrets.example.yaml` mit Platzhaltern.

**Gründe:**
- ESPHome bindet sich direkt in Home Assistant ein und kann senden und empfangen, ohne eigene Firmware.
- Weil das Repository öffentlich ist, dürfen keine Zugangsdaten hinein.
- Secret Scanning und Push Protection sind auf GitHub eingeschaltet.

**Offen:** Der Proxy-Block für die Home-Assistant-Integration „Infrared“ ist nur als Kommentar vermerkt, weil seine Syntax
noch nicht geprüft ist.

## E11: Eine Quelle für PDF und Markdown

**Entscheidung:**
- Der Text der Anleitung steht nur in `werkzeuge/pdf_bauen.py`.
- `md_bauen.py` führt denselben Abschnitt mit eigenen Hilfsfunktionen aus und schreibt daraus `anleitung/ANLEITUNG.md`.
- Lochpläne und Drahtlängen erzeugt `plaene.py`.

**Gründe:** Zwei Fassungen von Hand auseinanderlaufen zu lassen, war das größte Fehlerrisiko. So sind PDF (zum Ausdrucken
an der Werkbank) und Markdown (auf GitHub lesbar) immer gleich.

**Folgen:** `ANLEITUNG.md` nie von Hand ändern, sie wird überschrieben.

## E12: Ein Prototyp, dann vier weitere

**Entscheidung:** Erst ein Exemplar bauen und testen: Druckpassung, Reichweite, Anlernen. Erst danach die ESP32 für vier
weitere kaufen.

**Gründe:** Fehler in Gehäuse oder Lochplan kosten beim ersten Exemplar einen Druck, bei fünf gleich fünf.

**Stand 14.12.2026:** Alles ist geplant und im CAD geprüft. Gebaut ist **noch nichts**, die Teile sind bestellt.
