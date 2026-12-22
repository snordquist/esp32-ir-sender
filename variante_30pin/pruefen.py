"""Prüft den Lötplan der 30-Pin-Variante: Netze gegen das Soll, Abstände der Drähte und Brücken zu fremden Lötstellen."""
import math
import sys

import loetplan_daten as d

MIN_BLANK = 1.6    # blanke Brücke zu fremder Lötstelle (Mitte zu Mitte)
MIN_DRAHT = 1.0    # isolierter Draht zu fremder Lötstelle


def mm(p):
    return d.X(p[0]), d.Y(p[1])


def abstand(p, a, b):
    (px, py), (ax, ay), (bx, by) = mm(p), mm(a), mm(b)
    l2 = (bx - ax) ** 2 + (by - ay) ** 2
    t = max(0, min(1, ((px - ax) * (bx - ax) + (py - ay) * (by - ay)) / l2))
    return math.dist((px, py), (ax + t * (bx - ax), ay + t * (by - ay)))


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
            for p, name in d.pins().items():
                if wurzel(p) == wurzel(pts[0]):
                    continue
                m = min(abstand(p, a, b) for a, b in zip(pts, pts[1:]))
                if m < grenze:
                    fehler.append(f"{art} {k}: nur {m:.2f} mm zu {d.loch(p)} ({name})")
    print("Fehler:" if fehler else "Netze und Abstände in Ordnung.")
    print("\n".join("  " + f for f in fehler))
    return bool(fehler)


if __name__ == "__main__":
    sys.exit(main())
