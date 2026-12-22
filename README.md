# ESP32 IR-Sender für Home Assistant

Ein WLAN-Infrarot-Sender und -Empfänger zum Selberbauen: ein ESP32-DevKit, das gesteckt auf einer
Lochrasterplatte sitzt, vier IR-LEDs für eine breite Abdeckung, ein IR-Empfänger zum Anlernen von
Fernbedienungen und ein zweiteiliges 3D-Druck-Gehäuse. Gesteuert wird er über ESPHome aus Home Assistant.

![Bestückte Platte](anleitung/bilder/00_uebersicht.png)

**→ [Lötanleitung Schritt für Schritt](anleitung/ANLEITUNG.md)** · [als PDF zum Ausdrucken](anleitung/ir_sender_loetanleitung.pdf)
· [Einkaufsliste mit Links](docs/EINKAUFSLISTE.md)

> **Stand 14.12.2026:** Geplant und im CAD geprüft, die Teile sind bestellt. **Gebaut und getestet ist noch nichts.**
> Druckpassung, Reichweite und die ESPHome-Anbindung an die HA-Integration „Infrared“ sind offen.

## Inhaltsverzeichnis

- [Überblick](#überblick)
- [Dokumentation](#dokumentation)
- [Inhalt des Repositorys](#inhalt-des-repositorys)
- [Schaltung](#schaltung)
- [Teile](#teile)
- [ESPHome](#esphome)
- [Anleitung neu bauen](#anleitung-neu-bauen)
- [Stand und offene Punkte](#stand-und-offene-punkte)
- [Lizenz](#lizenz)

## Überblick

| | |
|---|---|
| Platine | Lochraster 60 × 40 mm (14 × 20 Löcher), ESP32-DevKitC 38 Pin in Buchsenleisten |
| Senden | 4× TSAL6200 in zwei Strängen à 2 LEDs, je ≈ 80 mA, geschaltet über BC337 an **GPIO21** |
| Abdeckung | geradeaus, 20° nach oben, zwei Eck-LEDs 45° schräg – zusammen ≈ 125° waagerecht plus Decke |
| Empfangen | TSOP4838 an 3,3 V, Ausgang an **GPIO16** |
| Status | RGB-LED mit gemeinsamer Kathode: rot **GPIO2**, grün **GPIO18**, blau **GPIO17** |
| Versorgung | über die USB-C-Buchse des ESP, Netzteil ≥ 1 A (Spitze ≈ 0,45 A) |
| Gehäuse | Wanne + Haube, 65,8 × 51 × 26,5 mm, mit einer Schraube M3×16 von unten verschraubt, ohne Stützmaterial druckbar |

## Dokumentation

| Dokument | Wofür |
|---|---|
| [Lötanleitung](anleitung/ANLEITUNG.md) ([PDF](anleitung/ir_sender_loetanleitung.pdf)) | Bau in 11 Schritten: Lochpläne, 3D-Ansichten, Drahtfarben und -längen, Prüftabelle, Fehlerbilder |
| [Einkaufsliste](docs/EINKAUFSLISTE.md) | Alle Teile mit Shop-Links und den Maßen, auf die es ankommt |
| [Architekturentscheidungen](docs/ARCHITEKTUR.md) | Warum der Sender so gebaut ist, mit Gründen und verworfenen Alternativen |
| [Glossar](docs/GLOSSAR.md) | Begriffe von Anode bis Zinnbrücke |

## Inhalt des Repositorys

| Ordner | Was |
|---|---|
| [`anleitung/`](anleitung/) | **[Lötanleitung](anleitung/ANLEITUNG.md)** und dieselbe als [PDF](anleitung/ir_sender_loetanleitung.pdf) (15 Seiten, Schritt für Schritt mit 3D-Ansichten, Lochplänen, Drahtfarben und -längen, Prüftabelle) und alle Bilder |
| [`druck/`](druck/) | STL und STEP für Wanne und Haube, bereits in Drucklage |
| [`cad/`](cad/) | FreeCAD-Modelle: `ir_sender.FCStd` (Gehäuse mit Elektronik als Maßreferenz), `ir_sender_loetplan.FCStd` (jedes Bauteil, jede Brücke, jeder Draht einzeln) |
| [`esphome/`](esphome/) | ESPHome-Konfiguration und Vorlage für `secrets.yaml` |
| [`variante_30pin/`](variante_30pin/) | Zweite Variante für ESP32-Boards mit **30 Pins** (ELEGOO, DevKit V1): eigener Lötplan und eigene Haube. Noch nicht gebaut |
| [`werkzeuge/`](werkzeuge/) | Python-Skripte für Lochpläne, PDF, Markdown-Anleitung und Netzliste |

## Schaltung

```
5V ─┬─ 22 Ω ── IR1 ─► IR2 ──┐
    ├─ 22 Ω ── Ecke R ─► Ecke L ──┤
    └─ Elko 100 µF ─ GND          C
GPIO21 ── 470 Ω ─────────── B  BC337
                                  E ── GND
3V3 ── TSOP4838 VS · GND ── GND · OUT ── GPIO16
GPIO2 ── 220 Ω ── Status rot   ─┐
GPIO18 ──  68 Ω ── Status grün  ─┼─ gemeinsame Kathode ── GND
GPIO17 ──  68 Ω ── Status blau  ─┘
```

GPIO12, SD2, SD3 und CMD bleiben frei – GPIO12 ist ein Strapping-Pin, die anderen gehören zum Flash. Eine Lötbrücke dort
verhindert das Booten. **Achtung:** CMD liegt direkt neben 5V, und manche Boards drucken dort „GND“ oder „CND“ auf.

## Teile

Kurzfassung, die vollständige Liste mit Links steht in der **[Einkaufsliste](docs/EINKAUFSLISTE.md)**.

| Teil | Anzahl |
|---|---|
| ESP32-DevKitC, 38 Pin, USB-C, höchstens 48,4 mm lang, Stiftreihen 22,86 mm auseinander | 1 |
| Buchsenleiste 1 × 20, RM 2,54, 8,5 mm hoch | 2 |
| Lochraster 60 × 40 mm, doppelseitig | 1 |
| IR-LED TSAL6200 | 4 |
| IR-Empfänger TSOP4838 | 1 |
| Transistor BC337-40 | 1 |
| RGB-LED 5 mm mit gemeinsamer Kathode (Status) | 1 |
| Widerstände 22 Ω (2), 68 Ω (2), 220 Ω (1), 470 Ω (1) | 6 |
| Elko 100 µF, 16 V, Ø ≤ 6,3 mm, RM 2,5 | 1 |
| Silikonlitze 30 AWG in 6 Farben | ca. 50 cm |

## ESPHome

```bash
cd esphome
cp secrets.example.yaml secrets.yaml   # ausfüllen – secrets.yaml ist in .gitignore
esphome run ir-sender.yaml
```

Für die Home-Assistant-Integration „Infrared“ (ab HA 2026.4) fehlt noch der ESPHome-Proxy-Block; er ist
in der YAML als Hinweis vermerkt, weil die Komponente noch experimentell ist.

**Alles auf einem Blatt:** [Steck- und Kabelplan mit RGB-LED (A4, PDF)](anleitung/steck_und_kabelplan.pdf)

## Anleitung neu bauen

```bash
python3 -m venv .venv && .venv/bin/pip install -r werkzeuge/requirements.txt
.venv/bin/python werkzeuge/plaene.py      # Lochpläne + Drahtlängen
.venv/bin/python werkzeuge/mutter_schnitt.py  # Schnittbild der Mutter-Tasche aus den STL-Dateien
# 3D-Bilder 00–09 und d5: werkzeuge/freecad_bilder.py in der Python-Konsole von FreeCAD ausführen
.venv/bin/python werkzeuge/pdf_bauen.py   # PDF
.venv/bin/python werkzeuge/md_bauen.py    # anleitung/ANLEITUNG.md aus demselben Inhalt
.venv/bin/python werkzeuge/netzliste.py   # Gegenprobe: Netze aus dem Lötplan
```

Der Text der Anleitung steht nur einmal, in `pdf_bauen.py`; `ANLEITUNG.md` wird daraus erzeugt und nicht von Hand geändert. Die 3D-Ansichten stammen aus den FreeCAD-Modellen. Die Schrift ist Arial (macOS) oder DejaVu Sans (Linux).

## Stand und offene Punkte

Entworfen und im Modell geprüft (Netzliste, Kollisionen, Einbau von Platte und Haube) – **noch nicht gebaut**.
Die Maße des ESP-Boards sind nachgemessen, Gehäusetoleranzen sind auf FDM-Druck ausgelegt (0,15–0,25 mm Spiel).
Rückmeldungen nach dem ersten Aufbau folgen.

- **Testdruck:** Die erste, nur gesteckte Fassung hielt nicht zusammen, deshalb ist das Gehäuse jetzt verschraubt. Verschraubt sitzt es gut (Druck vom 16.12.2026). Die LED-Passung (0,25 mm Spiel) ist noch nicht erprobt. Am besten zuerst nur die Wanne drucken und die LEDs einlegen.
- **Erster Aufbau:** Die Anleitung ist noch nicht an einem gebauten Exemplar erprobt. Korrekturen gern als Issue.
- **HA-Integration „Infrared“:** Der ESPHome-Proxy-Block fehlt noch in `esphome/ir-sender.yaml`, weil seine Syntax ungeprüft ist.

## Lizenz

[MIT](LICENSE)
