"""Lötplan der Variante für ESP32-Boards mit 30 Pins (ELEGOO ESP-32, „ESP32 DevKit V1“, USB-C).

Nur Daten, kein Ablauf. Löcher als (Spalte, Reihe): Spalte 1 = A am USB-Ende, Reihe 1 hinten, Reihe 14 vorn (LED-Seite).
Der ESP steckt mit der USB-Buchse am A-Ende. Von oben gesehen liegt dann die Reihe 3V3 … D23 vorn, VIN … EN hinten.
"""
P = 2.54


def X(h):
    return 54.13 - (h - 1) * P


def Y(c):
    return 3.49 + (c - 1) * P


ERSTE = 4          # Spalte D: letzter Stift am USB-Ende (VIN / 3V3)
HINTEN, VORN = 1, 11  # Reihenabstand 10 Raster = 25,4 mm (Hersteller nennt 25,64 mm)
PINS_VORN = ["3V3", "GND", "GPIO15", "GPIO2", "GPIO4", "GPIO16", "GPIO17", "GPIO5", "GPIO18", "GPIO19", "GPIO21",
             "GPIO3", "GPIO1", "GPIO22", "GPIO23"]
PINS_HINTEN = ["VIN", "GND", "GPIO13", "GPIO12", "GPIO14", "GPIO27", "GPIO26", "GPIO25", "GPIO33", "GPIO32", "GPIO35",
               "GPIO34", "VN", "VP", "EN"]
AUFDRUCK = {"GPIO16": "RX2", "GPIO17": "TX2", "GPIO3": "RX0", "GPIO1": "TX0"}

ESP = {(ERSTE + i, VORN): n for i, n in enumerate(PINS_VORN)} | {(ERSTE + i, HINTEN): n for i, n in enumerate(PINS_HINTEN)}

# Name: (Aufschrift, Loch 1, Loch 2)
WIDERSTAND = {
    "R22a": ("22 Ω", (9, 6), (15, 6)),
    "R22b": ("22 Ω", (1, 8), (1, 12)),
    "R220": ("220 Ω", (11, 8), (7, 8)),
    "R68bl": ("68 Ω", (2, 7), (2, 11)),
    "R68gr": ("68 Ω", (3, 7), (3, 11)),
    "R470": ("470 Ω", (19, 5), (19, 9)),
}
# Name: {Bein: Loch}
BAUTEIL = {
    "Elko": {"+": (4, 2), "−": (5, 2)},
    "Status": {"rot": (5, 12), "K": (4, 12), "grün": (3, 12), "blau": (2, 12)},
    "TSOP": {"OUT": (6, 13), "GND": (7, 13), "VS": (8, 13)},
    "BC337": {"C": (17, 13), "B": (18, 13), "E": (19, 13)},
    "IR1": {"A": (12, 12), "K": (13, 12)},
    "IR2": {"A": (15, 12), "K": (16, 12)},
    "EckeR": {"A": (1, 13), "K": (1, 14)},
    "EckeL": {"A": (20, 14), "K": (20, 13)},
}
# Verbindungen ohne Draht. Nachbarlöcher (2,54 mm): Zinnbrücke. Weiter weg: das Bein im ersten Loch nicht kürzen, sondern umbiegen
# und nur an beiden Enden löten.
BRUECKE = {
    "VIN (5 V) – Elko +": [(4, 1), (4, 2)],
    "GND – Elko −": [(5, 1), (5, 2)],
    "22 Ω – Ecke rechts": [(1, 12), (1, 13)],
    "68 Ω – Status blau": [(2, 11), (2, 12)],
    "68 Ω – Status grün": [(3, 11), (3, 12)],
    "Ecke links – T12": [(20, 13), (20, 12)],
    "Status-Kathode – GND": [(4, 12), (5, 11)],
    "IR 1 – IR 2": [(13, 12), (15, 12)],
    "IR 2 – Kollektor": [(16, 12), (17, 13)],
    "Emitter – S11": [(19, 13), (19, 11)],
}
# Isolierte Drähte in Lötreihenfolge: (Weg, Farbe, Zweck). Alle gerade von Loch zu Loch, denn ein Knick wird nirgends gehalten.
DRAHT = {
    "01": ([(7, 8), (5, 12)], "grün", "220 Ω → Status rot"),
    "02": ([(4, 11), (8, 13)], "weiß", "3V3 → TSOP VS"),
    "03": ([(9, 11), (6, 13)], "blau", "GPIO16 → TSOP OUT"),
    "04": ([(12, 11), (3, 7)], "grün", "GPIO18 → 68 Ω (Status grün)"),
    "05": ([(15, 6), (12, 12)], "gelb", "22 Ω → IR 1 Anode"),
    "06": ([(10, 11), (2, 7)], "grün", "GPIO17 → 68 Ω (Status blau)"),
    "07": ([(7, 11), (11, 8)], "grün", "GPIO2 → 220 Ω (Status rot)"),
    "08": ([(4, 2), (9, 6)], "rot", "5 V → 22 Ω (IR 1 und IR 2)"),
    "09": ([(4, 1), (1, 8)], "rot", "VIN (5 V) → 22 Ω (Ecken)"),
    "10": ([(5, 2), (19, 11)], "schwarz", "GND → Emitter"),
    "11": ([(14, 11), (19, 5)], "blau", "GPIO21 → 470 Ω"),
    "12": ([(19, 9), (18, 13)], "blau", "470 Ω → Basis"),
    "13": ([(20, 12), (16, 12)], "gelb", "Ecke links K → IR 2 K und Kollektor"),
    "14": ([(7, 13), (19, 13)], "schwarz", "GND → TSOP GND"),
    "15": ([(1, 14), (20, 14)], "gelb", "Ecke rechts K → Ecke links A"),
}
# Diese Drähte laufen über fertige Lötstellen: vorher Kaptonband darüber, zum Schluss löten.
KAPTON = {"14": [(8, 13), (17, 13), (18, 13)]}
VORAB = {"14"}     # erstes Ende vor allen anderen Drähten anlöten, sonst liegen dort schon zwei Drähte
# Was am Ende verbunden sein muss – und sonst nichts.
SOLL = [
    {"ESP.VIN", "Elko.+", "R22a.1", "R22b.1"},
    # Beide GND-Netze verbindet das gesteckte ESP-Board.
    {"ESP.GND@E1", "Elko.−", "TSOP.GND", "BC337.E"}, {"ESP.GND@E11", "Status.K"},
    {"ESP.3V3", "TSOP.VS"},
    {"ESP.GPIO16", "TSOP.OUT"},
    {"ESP.GPIO21", "R470.1"}, {"R470.2", "BC337.B"},
    {"ESP.GPIO2", "R220.1"}, {"R220.2", "Status.rot"},
    {"ESP.GPIO18", "R68gr.1"}, {"R68gr.2", "Status.grün"},
    {"ESP.GPIO17", "R68bl.1"}, {"R68bl.2", "Status.blau"},
    {"R22a.2", "IR1.A"}, {"IR1.K", "IR2.A"},
    {"R22b.2", "EckeR.A"}, {"EckeR.K", "EckeL.A"},
    {"IR2.K", "EckeL.K", "BC337.C"},
]


def umbiegen():
    """Löcher, deren Bein lang bleibt, weil es zum übernächsten oder schrägen Loch reicht."""
    return [w[0] for w in BRUECKE.values() if abs(w[0][0] - w[1][0]) + abs(w[0][1] - w[1][1]) > 1]


def loch(p):
    return f"{chr(64 + p[0])}{p[1]}"


def pins():
    """Loch → Pinname für alles, was in der Platte steckt."""
    d = {}

    def setze(p, n):
        assert p not in d, f"Loch {loch(p)} doppelt belegt: {d[p]} und {n}"
        d[p] = n

    for p, n in ESP.items():
        setze(p, f"ESP.{n}" + (f"@{loch(p)}" if n == "GND" else ""))
    for k, (_, a, b) in WIDERSTAND.items():
        setze(a, k + ".1")
        setze(b, k + ".2")
    for k, beine in BAUTEIL.items():
        for n, p in beine.items():
            setze(p, f"{k}.{n}")
    return d