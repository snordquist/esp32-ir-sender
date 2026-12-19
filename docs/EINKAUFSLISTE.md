# Einkaufsliste

Alles für **einen** IR-Sender. Die Reichelt-Links wurden am 14.12.2026 geprüft. Bei Artikeln, die bei Reichelt
nicht passen, steht ein Suchlink mit den Maßen, auf die es ankommt.

Zurück zur [Lötanleitung](../anleitung/ANLEITUNG.md) · [README](../README.md)

## Elektronik

| Teil | Anzahl | Artikel | Link | Worauf es ankommt |
|---|---:|---|---|---|
| ESP32-DevKitC, 38 Pin, USB-C | 1 | z. B. „ESP-32S“ / „ESP32-WROOM-32 DevKit“ | [Suche bei Amazon](https://www.amazon.de/s?k=ESP32+38+Pin+USB-C+CP2102+DevKitC) | **Das Gehäuse passt nur bei diesen Maßen:** Platine höchstens 48,4 mm lang, Stiftreihen 22,86 mm (9 Raster) auseinander, 2 × 19 Stifte, USB-C an der Schmalseite. Die Maße vor dem Kauf auf den Produktfotos prüfen. Der [NodeMCU ESP32 USB-C von Joy-IT bei Reichelt](https://www.reichelt.de/de/de/shop/produkt/nodemcu_esp32_wifi-_und_bluetooth-modul_usb-c-395400) ist mit 54 mm **zu lang**. |
| Buchsenleiste 1 × 20, RM 2,54, Höhe 8,5 mm | 2 | BL 1X20G8 2,54 | [Reichelt 51827](https://www.reichelt.de/de/de/shop/produkt/20pol_buchsenleiste_gerade_rm_2_54_h_8_5mm-51827) | Je einen Pol abtrennen, das ergibt 2 × 19 Pole ([Schritt 1](../anleitung/ANLEITUNG.md#schritt-1--vorbereiten)). Eine 40er-Leiste geht auch. Die **8,5 mm Höhe** sind im Gehäuse eingeplant. |
| Lochrasterplatine doppelseitig 60 × 40 mm | 1 | – | [Reichelt 319112](https://www.reichelt.de/de/de/shop/produkt/lochrasterplatine_doppelseitig_60_x_40_mm-319112) | 14 × 20 Löcher, durchkontaktiert |
| IR-LED 940 nm, 5 mm | 4 | TSAL6200 | [Reichelt 284134](https://www.reichelt.de/de/de/shop/produkt/infrarot-diode_gaalas_940_nm_34_5_mm_t-1_3_4-284134) | Am besten eine oder zwei als Reserve |
| IR-Empfänger 38 kHz | 1 | TSOP 4838 | [Reichelt 158403](https://www.reichelt.de/de/de/shop/produkt/ir-empfaenger-module_38khz_90_side-view-158403) | Bauform mit 3 Beinen, Kuppel vorn |
| Transistor NPN | 1 | BC 337-40 | [Reichelt 4987](https://www.reichelt.de/de/de/shop/produkt/bipolartransistor_npn_45v_0_8a_0_625w_to-92-4987) | TO-92, 800 mA. Ein BC337-25 tut es auch. |
| Widerstand 22 Ω, 0207 | 2 | METALL 22,0 | [Reichelt 11621](https://www.reichelt.de/de/de/shop/produkt/widerstand_metallschicht_22_0_ohm_0207_0_6_w_1_-11621) | 0,6 W reicht, die Pulse sind kurz |
| Widerstand 220 Ω, 0207 | 1 | METALL 220 | [Reichelt 11627](https://www.reichelt.de/de/de/shop/produkt/widerstand_metallschicht_220_ohm_0207_0_6_w_1_-11627) | Status-LED |
| Widerstand 68 Ω, 0207 | 2 | MF0207FTE52-68R (YAGEO) | [Reichelt-Suche „Metallschicht 68 Ohm 0207“](https://www.reichelt.de/de/de/shop/suche/metallschicht%2068%20ohm%200207) | Status grün und blau. Steckt meist im Widerstandssortiment. |
| Widerstand 470 Ω, 0207 | 1 | METALL 470 | [Reichelt 11826](https://www.reichelt.de/de/de/shop/produkt/widerstand_metallschicht_470_ohm_0207_0_6_w_1_-11826) | Basis des Transistors |
| Elko 100 µF, 16 V, Ø 5 mm, RM 2,5 | 1 | RAD FR 100/16 | [Reichelt 121252](https://www.reichelt.de/de/de/shop/produkt/elko_radial_100_f_16_v_105_low_esr_5x11_mm_rm_2_5_ammo-121252) | Höchstens Ø 6,3 mm, Rastermaß 2,5 mm (liegt flach unter dem ESP) |
| RGB-LED 5 mm, gemeinsame Kathode | 1 | – | noch kein geprüfter Link | Status in drei Farben (rot GPIO13, grün GPIO25, blau GPIO27, [Anleitung, Schritt 5](../anleitung/ANLEITUNG.md)). Beim Kauf auf **gemeinsame Kathode** achten, nicht Anode. Notlösung: einfarbige LED, dann entfallen die zwei 68 Ω und die Drähte 15–18. |
| Silikonlitze 30 AWG (0,05 mm²), 6 Farben | ca. 50 cm | z. B. TUOFENG 30 AWG | [Suche bei Amazon](https://www.amazon.de/s?k=TUOFENG+30+AWG+Silikon+Litze) | Farben rot, schwarz, weiß, blau, grün, gelb ([Farbcode](../anleitung/ANLEITUNG.md#draht-farben-und-höhen)). Dupont-Adern sind zu dick. |

## Versorgung

| Teil | Anzahl | Artikel | Link | Worauf es ankommt |
|---|---:|---|---|---|
| USB-Netzteil 5 V, mindestens 1 A, USB-C | 1 | GOOBAY 45298 | [Reichelt 268087](https://www.reichelt.de/de/de/shop/produkt/usb-ladegeraet_5_v_1_a_usb-c_schwarz-268087) | In weiß: [Reichelt 268088](https://www.reichelt.de/de/de/shop/produkt/usb-ladegeraet_5_v_1_a_usb-c_weiss-268088). Jedes vorhandene Handy-Netzteil mit USB-C-Kabel geht auch. |

## Gehäuse

| Teil | Anzahl | Hinweis |
|---|---:|---|
| Wanne + Haube aus dem 3D-Drucker | 1 | [`druck/ir_sender_wanne.stl`](../druck/ir_sender_wanne.stl), [`druck/ir_sender_haube.stl`](../druck/ir_sender_haube.stl). Beide liegen schon in Drucklage und brauchen keine Stützen. PLA oder PETG |

Dazu kommt **eine Innensechskantschraube M3×16 und eine Mutter M3** ([Suche bei Reichelt](https://www.reichelt.de/de/de/shop/suche/M3x16%20innensechskant)), zum Beispiel aus einem M3-Sortiment. Kleber ist nicht nötig.

## Werkzeug und Verbrauchsmaterial

Das meiste ist in einer Lötwerkstatt schon vorhanden. Die Links führen zu einer Suche bei Reichelt.

| Werkzeug | Link | Warum |
|---|---|---|
| Lötkolben mit Temperaturregelung, Meißelspitze | [Suche](https://www.reichelt.de/de/de/shop/suche/l%C3%B6tstation) | 330–350 °C, die Meißelspitze gibt die Wärme besser ab |
| Lötzinn 0,5–0,8 mm mit Flussmittelkern | [Suche](https://www.reichelt.de/de/de/shop/suche/l%C3%B6tzinn%200%2C5%20mm) | Bleihaltig (Sn60Pb40) fließt leichter, bleifrei geht auch |
| Flussmittelstift | [Suche](https://www.reichelt.de/de/de/shop/suche/flussmittelstift) | Für Brücken und Drähte |
| Kaptonband (Polyimid), schmal | [Suche](https://www.reichelt.de/de/de/shop/suche/kaptonband) | Isolierung unter den Drähten 06 und 14 |
| Entlötlitze | [Suche](https://www.reichelt.de/de/de/shop/suche/entl%C3%B6tlitze) | Zum Korrigieren |
| Seitenschneider (bündig schneidend) | [Suche](https://www.reichelt.de/de/de/shop/suche/seitenschneider%20b%C3%BCndig) | Beine kürzen |
| Pinzette, Flachzange, dritte Hand | [Suche](https://www.reichelt.de/de/de/shop/suche/dritte%20hand) | Biegen und Halten |
| Multimeter mit Durchgangsprüfer | [Suche](https://www.reichelt.de/de/de/shop/suche/multimeter) | [Schritt 9](../anleitung/ANLEITUNG.md#schritt-9--prüfen-bevor-der-esp-draufkommt), vor dem ersten Einschalten |
| Schutzbrille | [Suche](https://www.reichelt.de/de/de/shop/suche/schutzbrille) | Abgeschnittene Beine fliegen |

## Mehrere Sender bauen

Für jeden weiteren Sender braucht es dieselbe Elektronik noch einmal, ohne Werkzeug. Bei Widerständen und LEDs
lohnt sich oft eine 10er-Packung, und ein paar Teile als Reserve schaden nicht.
