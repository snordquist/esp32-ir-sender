# Glossar

Begriffe aus der [Lötanleitung](../anleitung/ANLEITUNG.md) und den [Architekturentscheidungen](ARCHITEKTUR.md),
alphabetisch.

| Begriff | Bedeutung |
|---|---|
| **Absatz** | Umlaufende Stufe innen in der Wanne, auf der die Lochrasterplatte liegt. |
| **Adresse** | So heißt jedes Loch der Platte, wie aufgedruckt: Spalte A–T (A am USB-Ende), Reihe 1–14 von hinten nach vorn. Beispiel: M10 = Spalte M, Reihe 10. |
| **Anode (A)** | Pluspol einer LED, das **lange Bein**. Strom fließt von der Anode zur Kathode. |
| **AWG** | American Wire Gauge, Maß für den Drahtquerschnitt. Je größer die Zahl, desto dünner: 30 AWG ≈ 0,05 mm². |
| **Basis (B)** | Steuerbein des Transistors. Ein kleiner Strom hier schaltet einen großen Strom zwischen Kollektor und Emitter. |
| **BC337** | Kleiner NPN-Transistor im TO-92-Gehäuse (halbrund, drei Beine). Er schaltet hier die IR-LEDs. |
| **Brücke (Lötbrücke)** | Gewollte Verbindung zweier benachbarter Lötaugen auf der Unterseite, aus einem abgeschnittenen Bauteilbein. |
| **Buchsenleiste** | Reihe aus Steckkontakten im Raster 2,54 mm. In sie wird der ESP gesteckt. |
| **Bund** | Der breitere Ring unten am Körper einer 5-mm-LED. Bis zu ihm sitzt die LED im Gehäuseschlitz. |
| **CMD** | Leitung des ESP32 zum internen Flash-Speicher (GPIO11). Auf dem 38-Pin-Board liegt sie neben 5V und ist manchmal falsch mit „GND“ oder „CND“ beschriftet. Sie bleibt frei. |
| **Dauerstrom / Pulsstrom** | Dauerstrom ist der Strom, den ein Bauteil ständig verträgt. Ein Pulsstrom darf für kurze Pulse höher sein. IR-Signale bestehen nur aus Pulsen. |
| **DevKitC** | Entwicklungsboard mit ESP32-Modul, USB-Anschluss, Spannungsregler und Programmierchip. Hier die Ausführung mit 38 Pins. |
| **Doppelseitig (durchkontaktiert)** | Lochrasterplatte mit Lötaugen auf beiden Seiten, die durch das Loch verbunden sind. Deshalb kann eine LED von oben angeheftet werden. |
| **Dupont-Kabel** | Steckbrücken für Steckbretter. Ihre Adern sind für die Unterseite dieser Platte zu dick. |
| **Durchgangsprüfer** | Einstellung am Multimeter, die piept, wenn zwei Punkte leitend verbunden sind. |
| **Elko** | Elektrolytkondensator. Er puffert die 5 V, wenn die LEDs pulsen. Er ist **gepolt**: Der Streifen am Elko markiert Minus. |
| **Emitter (E)** | Bein des NPN-Transistors, das an Masse (GND) liegt. |
| **ESPHome** | Firmware-Baukasten für ESP32 und ESP8266. Die Geräte beschreibt man in YAML, Home Assistant bindet sie direkt ein. |
| **Falz** | Stufe am Rand von Haube und Wanne, in die die beiden Teile ineinandergreifen. Sie zentriert die Haube. |
| **Flussmittel** | Reinigt die Lötstelle beim Löten, damit das Zinn fließt. Es steckt im Lötzinn und zusätzlich im Flussmittelstift. |
| **Gemeinsame Kathode** | Bauart einer mehrfarbigen LED: Alle Farben teilen sich den Minuspol, das lange Bein. Gegenstück ist die gemeinsame Anode, bei der das lange Bein der Pluspol ist. |
| **GND** | Masse, der gemeinsame Minuspol der Schaltung. |
| **GPIO** | General Purpose Input/Output, ein frei programmierbarer Pin des ESP32. |
| **Halbwertswinkel** | Winkel, bei dem eine LED nur noch halb so hell strahlt wie geradeaus. Beim TSAL6200 sind es ±17°. |
| **Haube** | Oberer Gehäuseteil mit Decke, Niederhaltern, USB-Öffnung und Fenster für den Empfänger. |
| **IR (Infrarot)** | Licht mit 940 nm Wellenlänge, für das Auge unsichtbar. Eine Handykamera zeigt es oft als violettes Leuchten. |
| **Kalte Lötstelle** | Matte, körnige oder kugelige Lötstelle, bei der das Zinn nicht richtig geflossen ist. Sie leitet unzuverlässig, also nachlöten. |
| **Kathode (K)** | Minuspol einer LED, das **kurze Bein**. Auf der Seite ist der Bund abgeflacht. |
| **Kollektor (C)** | Bein des NPN-Transistors, über das der geschaltete Strom hereinkommt. Hier hängen die LED-Stränge daran. |
| **Lochraster** | Platte mit Löchern im Raster 2,54 mm, um die herum Lötaugen aus Kupfer liegen. Die Verbindungen lötet man selbst. |
| **Lötauge** | Kupferring um ein Loch, an dem gelötet wird. |
| **Meißelspitze** | Lötspitze mit flacher, abgeschrägter Kante. Sie überträgt mehr Wärme als eine Nadelspitze. |
| **Netz** | Alle Punkte, die elektrisch miteinander verbunden sind, zum Beispiel das 5-V-Netz. |
| **Niederhalter** | Vier Zapfen an der Haube, die die Platte auf den Absatz der Wanne drücken. |
| **NPN** | Bauart eines Transistors, der nach Masse schaltet. Strom in die Basis schaltet ihn durch. |
| **Oberseite / Unterseite** | Die Oberseite ist die Bauteilseite. Die Unterseite ist die Lötseite mit Brücken und Drähten. |
| **Pullup** | Widerstand, der einen Eingang auf High zieht, solange nichts anderes ihn treibt. Hier ist er im ESP32 eingebaut und in ESPHome eingeschaltet. |
| **Rastermaß (RM)** | Abstand der Löcher oder Beine. Bei Lochraster und Buchsenleisten 2,54 mm, beim Elko 2,5 mm. |
| **Reihe** | Lochreihe der Platte, 1–14, von hinten nach vorn. Die Nummern sind auf die Schmalseiten gedruckt. |
| **RGB-LED** | LED mit Rot, Grün und Blau in einem Gehäuse und vier Beinen. Als Status-LED geht nur die Bauart mit gemeinsamer Kathode, angeschlossen wird nur Rot. |
| **RMT** | Remote Control Peripheral des ESP32. Diese Hardware erzeugt und liest IR-Signale zeitgenau. |
| **Silikonlitze** | Feindrähtiger Draht mit Silikonisolierung. Er ist flexibel und schmilzt nicht am Lötkolben. |
| **Spalte** | Lochspalte der Platte, A–T, auf eine Längsseite gedruckt. A liegt am USB-Ende. |
| **Status-LED** | Sichtbare LED an GPIO13, aus Home Assistant schaltbar. Beim ersten Start zeigt sie, dass Firmware und Verdrahtung stimmen. Statt einer einfarbigen LED geht eine RGB-LED mit gemeinsamer Kathode, von der nur Rot angeschlossen wird. |
| **Strang (LED-Strang)** | Zwei LEDs hintereinander geschaltet, mit einem gemeinsamen Vorwiderstand. Strang 1: IR 1 + IR 2, Strang 2: die Eck-LEDs. |
| **Strapping-Pin** | Pin, den der ESP32 beim Start einliest, um die Betriebsart zu wählen. Hier wichtig: **GPIO12**. Eine Brücke dort kann das Booten verhindern. |
| **Träger (Trägerfrequenz)** | IR-Fernbedienungen schalten das Licht schnell ein und aus, meist mit 38 kHz, damit der Empfänger Sonnen- und Lampenlicht ausblenden kann. |
| **TSAL6200** | IR-Sendediode von Vishay, 940 nm, 5 mm, 100 mA Dauerstrom. |
| **TSOP4838** | IR-Empfängermodul von Vishay für 38-kHz-Träger. Es filtert und demoduliert und gibt ein sauberes Digitalsignal aus (aktiv low). |
| **Vorwiderstand** | Widerstand in Reihe zu einer LED, der den Strom begrenzt. Hier 22 Ω je IR-Strang und 220 Ω für die Status-LED. |
| **Wanne** | Unterer Gehäuseteil mit Absatz für die Platte und Schlitzen für die IR-LEDs. Beim Einlöten dient sie als Biegelehre. |
| **Zinnbrücke** | **Ungewollte** Verbindung durch zu viel Zinn zwischen zwei Lötaugen. Mit Entlötlitze entfernen. |
