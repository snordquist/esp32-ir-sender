# ESP32 IR-Sender für Home Assistant

Ein WLAN-Infrarot-Sender und -Empfänger zum Selberbauen: ein ESP32-DevKit, das gesteckt auf einer
Lochrasterplatte sitzt, vier IR-LEDs für eine breite Abdeckung, ein IR-Empfänger zum Anlernen von
Fernbedienungen und ein zweiteiliges 3D-Druck-Gehäuse. Gesteuert wird er über ESPHome aus Home Assistant.

![Bestückte Platte](anleitung/bilder/00_uebersicht.png)

**→ [Lötanleitung Schritt für Schritt](anleitung/ANLEITUNG.md)** · [als PDF zum Ausdrucken](anleitung/ir_sender_loetanleitung.pdf)

| | |
|---|---|
| Platine | Lochraster 60 × 40 mm (14 × 20 Löcher), ESP32-DevKitC 38 Pin in Buchsenleisten |
| Senden | 4× TSAL6200 in zwei Reihen à 2 LEDs, je ≈ 80 mA, geschaltet über BC337 an **GPIO32** |
| Abdeckung | geradeaus, 20° nach oben, zwei Eck-LEDs 45° schräg – zusammen ≈ 125° waagerecht plus Decke |
| Empfangen | TSOP4838 an 3,3 V, Ausgang an **GPIO14** |
| Status | LED an **GPIO13** |
| Versorgung | über die USB-C-Buchse des ESP, Netzteil ≥ 1 A (Spitze ≈ 0,45 A) |
| Gehäuse | Wanne + Haube, 65,8 × 45,8 × 26,5 mm, ohne Schrauben, ohne Stützmaterial druckbar |

## Inhalt

| Ordner | Was |
|---|---|
| [`anleitung/`](anleitung/) | **[Lötanleitung](anleitung/ANLEITUNG.md)** und dieselbe als [PDF](anleitung/ir_sender_loetanleitung.pdf) (14 Seiten, Schritt für Schritt mit 3D-Ansichten, Lochplänen, Drahtfarben und -längen, Prüftabelle) und alle Bilder |
| [`druck/`](druck/) | STL und STEP für Wanne und Haube, bereits in Drucklage |
| [`cad/`](cad/) | FreeCAD-Modelle: `ir_sender.FCStd` (Gehäuse mit Elektronik als Maßreferenz), `ir_sender_loetplan.FCStd` (jedes Bauteil, jede Brücke, jeder Draht einzeln) |
| [`esphome/`](esphome/) | ESPHome-Konfiguration und Vorlage für `secrets.yaml` |
| [`werkzeuge/`](werkzeuge/) | Python-Skripte für Lochpläne, PDF, Markdown-Anleitung und Netzliste |

## Schaltung

```
5V ─┬─ 22 Ω ── IR1 ─► IR2 ──┐
    ├─ 22 Ω ── Ecke R ─► Ecke L ──┤
    └─ Elko 100 µF ─ GND          C
GPIO32 ── 470 Ω ─────────── B  BC337
                                  E ── GND
3V3 ── TSOP4838 VS · GND ── GND · OUT ── GPIO14
GPIO13 ── 220 Ω ── Status-LED ── GND
```

GPIO12, SD2 und SD3 bleiben frei – GPIO12 ist ein Strapping-Pin, eine Lötbrücke dort verhindert das Booten.

## Teile

| Teil | Anzahl |
|---|---|
| ESP32-DevKitC, 38 Pin (z. B. „ESP-32S“, USB-C, Stiftreihen 23 mm auseinander) | 1 |
| Buchsenleiste 2,54 mm, 40-polig (ergibt 2 × 19) | 1 |
| Lochraster 60 × 40 mm, doppelseitig | 1 |
| IR-LED TSAL6200 | 4 |
| IR-Empfänger TSOP4838 | 1 |
| Transistor BC337-40 | 1 |
| LED 5 mm rot, gelb oder grün (Status) | 1 |
| Widerstände 22 Ω (2), 220 Ω (1), 470 Ω (1) | 4 |
| Elko 100–220 µF, ≥ 6,3 V, Ø ≤ 6,3 mm | 1 |
| Silikonlitze 30 AWG in 6 Farben | ca. 50 cm |

## ESPHome

```bash
cd esphome
cp secrets.example.yaml secrets.yaml   # ausfüllen – secrets.yaml ist in .gitignore
esphome run ir-sender.yaml
```

Für die Home-Assistant-Integration „Infrared“ (ab HA 2026.4) fehlt noch der ESPHome-Proxy-Block; er ist
in der YAML als Hinweis vermerkt, weil die Komponente noch experimentell ist.

## Anleitung neu bauen

```bash
python3 -m venv .venv && .venv/bin/pip install -r werkzeuge/requirements.txt
.venv/bin/python werkzeuge/plaene.py      # Lochpläne + Drahtlängen
.venv/bin/python werkzeuge/pdf_bauen.py   # PDF
.venv/bin/python werkzeuge/md_bauen.py    # anleitung/ANLEITUNG.md aus demselben Inhalt
.venv/bin/python werkzeuge/netzliste.py   # Gegenprobe: Netze aus dem Lötplan
```

Der Text der Anleitung steht nur einmal, in `pdf_bauen.py`; `ANLEITUNG.md` wird daraus erzeugt und nicht von Hand geändert. Die 3D-Ansichten stammen aus den FreeCAD-Modellen. Die Schrift ist Arial (macOS) oder DejaVu Sans (Linux).

## Stand

Entworfen und im Modell geprüft (Netzliste, Kollisionen, Einbau von Platte und Haube) – **noch nicht gebaut**.
Die Maße des ESP-Boards sind nachgemessen, Gehäusetoleranzen sind auf FDM-Druck ausgelegt (0,15–0,25 mm Spiel).
Rückmeldungen nach dem ersten Aufbau folgen.

## Lizenz

MIT, siehe [LICENSE](LICENSE).
