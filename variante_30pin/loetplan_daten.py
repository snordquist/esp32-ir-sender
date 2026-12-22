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
    "R22a": ("22 Ω", (13, 6), (13, 10)),
    "R22b": ("22 Ω", (1, 8), (1, 12)),
    "R220": ("220 Ω", (7, 9), (3, 9)),
    "R68bl": ("68 Ω", (10, 8), (6, 8)),
    "R68gr": ("68 Ω", (12, 7), (8, 7)),
    "R470": ("470 Ω", (14, 9), (18, 9)),
}
# Name: {Bein: Loch}
BAUTEIL = {
    "Elko": {"+": (4, 8), "−": (5, 8)},
    "Status": {"rot": (2, 12), "K": (3, 12), "grün": (4, 12), "blau": (5, 12)},
    "TSOP": {"OUT": (6, 13), "GND": (7, 13), "VS": (8, 13)},
    "BC337": {"C": (17, 13), "B": (18, 13), "E": (19, 13)},
    "IR1": {"A": (12, 12), "K": (13, 12)},
    "IR2": {"A": (15, 12), "K": (16, 12)},
    "EckeR": {"A": (1, 13), "K": (1, 14)},
    "EckeL": {"A": (20, 14), "K": (20, 13)},
}
# Blanke Brücken auf der Unterseite
BRUECKE = {
    "5 V": [(1, 8), (2, 8), (3, 8), (4, 8)],
    "GND": [(5, 8), (5, 9), (5, 10), (5, 11)],
    "GPIO2": [(7, 11), (7, 10), (7, 9)],
    "GPIO17": [(10, 11), (10, 10), (10, 9), (10, 8)],
    "GPIO18": [(12, 11), (12, 10), (12, 9), (12, 8), (12, 7)],
    "GPIO21": [(14, 11), (14, 10), (14, 9)],
    "22 Ω → Ecke rechts": [(1, 12), (1, 13)],
    "IR 1 → IR 2": [(13, 12), (14, 12), (15, 12)],
    "IR 2 → Kollektor": [(16, 12), (17, 12), (17, 13)],
}
# Isolierte Drähte: (Weg, Farbe, Zweck). Zwischenpunkte führen zwischen den Lötstellen hindurch.
DRAHT = {
    "01": ([(4, 1), (4, 8)], "rot", "VIN (5 V) → Elko +"),
    "02": ([(4, 1), (13, 6)], "rot", "VIN (5 V) → 22 Ω"),
    "03": ([(13, 10), (12, 12)], "gelb", "22 Ω → IR 1 Anode"),
    "04": ([(3, 9), (2, 12)], "grün", "220 Ω → Status rot"),
    "05": ([(6, 8), (5.5, 11), (5, 12)], "grün", "68 Ω → Status blau"),
    "06": ([(8, 7), (6.4, 8.8), (5.9, 9.3), (4.5, 9.5), (3.5, 10.4), (3.5, 11.5), (4, 12)], "grün", "68 Ω → Status grün"),
    "07": ([(3, 12), (5, 11)], "schwarz", "Status-Kathode → GND"),
    "08": ([(9, 11), (6, 13)], "blau", "GPIO16 → TSOP OUT"),
    "09": ([(5, 10), (6.5, 10.4), (6.5, 12.5), (7, 13)], "schwarz", "GND → TSOP GND"),
    "10": ([(4, 11), (5, 11.5), (7.5, 12), (8, 13)], "weiß", "3V3 → TSOP VS"),
    "11": ([(18, 9), (18.7, 11), (18, 13)], "blau", "470 Ω → Basis"),
    "12": ([(20, 13), (19.3, 12), (17, 12)], "gelb", "Ecke links K → Kollektor"),
    "13": ([(7, 13), (7.7, 13.5), (18.3, 13.5), (19, 13)], "schwarz", "GND → Emitter"),
    "14": ([(1, 14), (20, 14)], "gelb", "Ecke rechts K → Ecke links A"),
}
# Was am Ende verbunden sein muss – und sonst nichts.
SOLL = [
    {"ESP.VIN", "Elko.+", "R22a.1", "R22b.1"},
    {"ESP.GND@E11", "Elko.−", "Status.K", "TSOP.GND", "BC337.E"},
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
