# Variante für ESP32-Boards mit 30 Pins

Für das ELEGOO ESP-32 (USB-C, CP2102, Aufdruck „ESP32 DEVKIT V1 TYPEC“). Schaltung, Bauteile und Firmware sind dieselben
wie beim [38-Pin-Sender](../README.md), nur Lötplan und Haube sind neu.

> **Stand 22.12.2026:** Entworfen und im Modell geprüft, **nicht gebaut**. Die Maße stammen von der Produktseite.

**→ [Lötanleitung Schritt für Schritt](ANLEITUNG.md)** · [Zum Abhaken als Issue](https://github.com/snordquist/esp32-ir-sender/issues/new?template=sender_30pin.md) · [Anleitung als PDF](loetanleitung_30pin.pdf) · [Lötplan als PDF](loetplan_30pin.pdf) · [Oberseite](oben.png) · [Unterseite](unten.png)

## Zuerst am echten Board prüfen

1. **Reihenabstand:** Der Hersteller nennt 25,64 mm, der Plan rechnet mit 25,4 mm (10 Raster). Das Board muss ohne Zwang
   in Reihe 1 und Reihe 11 stecken.
2. **Aufdruck:** USB-Buchse am A-Ende, dann liegt VIN über D1 und 3V3 über D11.
3. **USB-Stecker:** Die Öffnung ist 13,6 × 10,6 mm und passt im Modell mit und ohne den 2,5 mm hohen Kunststoffkragen der
   Stiftleiste. Die wirkliche Höhe vor dem Druck messen.

## Unterschiede zum 38-Pin-Sender

| | 38 Pin | 30 Pin |
|---|---|---|
| Buchsenleisten | 2 × 19 Pole in Reihe 1 und 10 | 2 × 15 Pole in Reihe 1 und 11, Spalten D bis R |
| Masse, 5 V, 3,3 V | M10, A1, S1 | E1 und E11, D1, D11 |
| TSOP4838 und Transistor | Reihe 12 | Reihe 13 |
| Ecke links | Anode T13, Kathode T14 | **umgekehrt:** Anode T14, Kathode T13 |
| Status-LED | rot am USB-Ende | **umgedreht:** blau am USB-Ende |
| Drähte | 19 | 15, alle gerade, keiner kürzer als 9 mm |
| Wanne | [`ir_sender_wanne.stl`](../druck/ir_sender_wanne.stl) | dieselbe |
| Haube | [`ir_sender_haube.stl`](../druck/ir_sender_haube.stl) | [`haube_30pin.stl`](haube_30pin.stl), USB-Öffnung 1,3 mm versetzt und höher |

## Neu erzeugen

```bash
python3 variante_30pin/pruefen.py               # Netze und Abstände
.venv/bin/python variante_30pin/zeichnen.py     # Pläne und PDF
# 3D-Bilder: bilder3d.py in FreeCAD mit Oberfläche ausführen, siehe Kopf der Datei
.venv/bin/python variante_30pin/anleitung_bauen.py   # ANLEITUNG.md und Issue-Vorlage
.venv/bin/python variante_30pin/pdf_bauen.py          # Anleitung als PDF zum Abhaken mit dem Stift
/Applications/FreeCAD.app/Contents/Resources/bin/freecadcmd variante_30pin/gehaeuse.py  # Haube, mit Kollisionsprüfung
```

Der Lötplan steht nur in `loetplan_daten.py`.
