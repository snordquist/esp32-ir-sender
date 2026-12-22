"""Prüft den Lötplan der 30-Pin-Variante: Netze gegen das Soll, Abstände der Drähte und Brücken zu fremden Lötstellen."""
import math
import sys

import loetplan_daten as d

MIN_BLANK = 1.6    # blanke Brücke zu fremder Lötstelle (Mitte zu Mitte)
MIN_KREUZ = 1.0    # zwischen zwei Kreuzungen, sonst liegen drei Drähte übereinander
MIN_LAENGE = 9.0   # kürzere Drähte lösen sich am ersten Ende, wenn das zweite heiß wird
MIN_DRAHT = 1.0    # isolierter Draht zu fremder Lötstelle


def mm(p):
    return d.X(p[0]), d.Y(p[1])


def abstand(p, a, b):
    (px, py), (ax, ay), (bx, by) = mm(p), mm(a), mm(b)
    l2 = (bx - ax) ** 2 + (by - ay) ** 2
    t = max(0, min(1, ((px - ax) * (bx - ax) + (py - ay) * (by - ay)) / l2))
    return math.dist((px, py), (ax + t * (bx - ax), ay + t * (by - ay)))


def kreuzungen():
    """Alle Stellen, an denen sich zwei Drähte kreuzen: [(Draht, Draht, Punkt in mm)]."""
    teile = [(k, mm(a), mm(b)) for k, (pts, _, _) in d.DRAHT.items() for a, b in zip(pts, pts[1:])]
    aus = []
    for i, (k, a, b) in enumerate(teile):
        for l, c, e in teile[i + 1:]:
            r, s = (b[0] - a[0], b[1] - a[1]), (e[0] - c[0], e[1] - c[1])
            n = r[0] * s[1] - r[1] * s[0]
            if k == l or abs(n) < 1e-9:
                continue
            t = ((c[0] - a[0]) * s[1] - (c[1] - a[1]) * s[0]) / n
            u = ((c[0] - a[0]) * r[1] - (c[1] - a[1]) * r[0]) / n
            p = (a[0] + t * r[0], a[1] + t * r[1])
            enden = [mm(w[j]) for x in (k, l) for w in (d.DRAHT[x][0],) for j in (0, -1)]
            if -1e-6 <= t <= 1 + 1e-6 and -1e-6 <= u <= 1 + 1e-6 and min(math.dist(p, q) for q in enden) > 0.01:
                aus.append((k, l, p))
    return aus


def stellen():
    """Alle Lötstellen: Bauteilbeine, Stifte und die Ecken und Enden der Brücken."""
    return {p: k for k, w in d.BRUECKE.items() for p in w} | d.pins()


def enge():
    """Je Drahtende, was das Löten erschwert: (Draht, Loch, Drahtenden im selben Loch, andere Drahtenden im Nachbarloch, schon liegende Drähte)."""
    enden = [(k, w[i]) for k, (w, _, _) in d.DRAHT.items() for i in (0, -1)]
    aus = []
    for k, p in enden:
        gleich = sum(q == p for l, q in enden if l != k)
        neben = sum(0.1 < math.dist(mm(p), mm(q)) < 3.7 for l, q in enden if l != k)
        davor = sum(p not in (w[0], w[-1]) and min(abstand(p, a, b) for a, b in zip(w, w[1:])) < 1.5 for l, (w, _, _) in d.DRAHT.items() if l < k and not (k in d.VORAB and p == d.DRAHT[k][0][0]))
        aus.append((k, d.loch(p), gleich, neben, davor))
    return aus


def netze():
    pins, par = d.pins(), {}

    def f(a):
        par.setdefault(a, a)
        while par[a] != a:
            a = par[a]
        return a

    for pts in d.BRUECKE.values():
        for a, b in zip(pts, pts[1:]):
            par[f(a)] = f(b)
    for pts, _, _ in d.DRAHT.values():
        par[f(pts[0])] = f(pts[-1])
    n = {}
    for p, name in pins.items():
        n.setdefault(f(p), set()).add(name)
    return list(n.values()), f


def main():
    fehler = []
    ist, wurzel = netze()
    ist = [n for n in ist if len(n) > 1]
    for n in ist:
        print("  " + " – ".join(sorted(n)))
        if n not in d.SOLL:
            fehler.append(f"Netz nicht im Soll: {sorted(n)}")
    fehler += [f"Netz fehlt: {sorted(s)}" for s in d.SOLL if s not in ist]
    for k, pts in list(d.DRAHT.items()):
        for p in (pts[0][0], pts[0][-1]):
            if p not in d.pins() and not any(p in b for b in d.BRUECKE.values()):
                fehler.append(f"Draht {k} endet im leeren Loch {d.loch(p)}")
    for art, menge, grenze in (("Brücke", {k: v for k, v in d.BRUECKE.items()}, MIN_BLANK),
                               ("Draht", {k: v[0] for k, v in d.DRAHT.items()}, MIN_DRAHT)):
        for k, pts in menge.items():
            for p, name in stellen().items():
                if wurzel(p) == wurzel(pts[0]) or p in d.KAPTON.get(k, []):
                    continue
                m = min(abstand(p, a, b) for a, b in zip(pts, pts[1:]))
                if m < grenze:
                    fehler.append(f"{art} {k}: nur {m:.2f} mm zu {d.loch(p)} ({name})")
    for k, (w, _, _) in d.DRAHT.items():
        if len(w) > 2:
            fehler.append(f"Draht {k} hat einen Knick, der nirgends gehalten wird")
        if math.dist(mm(w[0]), mm(w[-1])) < MIN_LAENGE:
            fehler.append(f"Draht {k} ist mit {math.dist(mm(w[0]), mm(w[-1])):.1f} mm zu kurz zum Löten")
    for k, w in d.BRUECKE.items():
        if len(w) > 2 or math.dist(mm(w[0]), mm(w[1])) > 5.1:
            fehler.append(f"Brücke {k} ist zu lang, besser ein Draht")
    for k, p, gleich, neben, davor in enge():
        if gleich or davor:
            fehler.append(f"Draht {k} an {p}: {gleich} weitere Drahtenden im Loch, {davor} liegende Drähte unter 1,5 mm")
    kreuz = kreuzungen()
    for i, (a, b, p) in enumerate(kreuz):
        for c, e, q in kreuz[i + 1:]:
            if len({a, b, c, e}) == 3 and math.dist(p, q) < MIN_KREUZ:
                fehler.append(f"Drähte {', '.join(sorted({a, b, c, e}))} liegen übereinander (Kreuzungen nur {math.dist(p, q):.2f} mm auseinander)")
    print("Fehler:" if fehler else "Netze und Abstände in Ordnung.")
    print("\n".join("  " + f for f in fehler))
    return bool(fehler)


if __name__ == "__main__":
    sys.exit(main())
