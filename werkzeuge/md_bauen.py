"""Baut anleitung/ANLEITUNG.md aus demselben Inhalt wie das PDF.

Der Inhalt steht nur einmal, in pdf_bauen.py (Abschnitt zwischen „BOX =“ und „def deko“).
Dieses Skript führt genau diesen Abschnitt mit Markdown-Bausteinen statt ReportLab aus.
"""
import json
import os
import re

HIER = os.path.dirname(os.path.abspath(__file__))
ZIEL = os.path.join(HIER, "..", "anleitung", "ANLEITUNG.md")
LEN = json.load(open(os.path.join(HIER, "laengen.json")))

quelle = open(os.path.join(HIER, "pdf_bauen.py"), encoding="utf-8").read()
inhalt = quelle[quelle.index("\nBOX = "):quelle.index("\ndef deko")]


def md(text):
    """ReportLab-Absatzauszeichnung → Markdown."""
    t = re.sub(r"</?font[^>]*>", "", text)
    t = re.sub(r"</?b>", "**", t)
    t = re.sub(r"</?i>", "*", t)
    t = t.replace("****", "")
    return t.strip()


class Block:
    def __init__(self, text):
        self.md = text


def P(text, stil="p"):
    t = md(text)
    if stil == "h0":
        return Block(f"# {t}")
    if stil == "h1":
        return Block(f"## {t}")
    if stil == "h2":
        return Block(f"### {t}")
    if stil == "s":
        return Block(f"*{t}*")
    if stil == "warn":
        return Block(f"> ⚠️ {t}")
    return Block(t)


def bild(name, breite="100%"):
    return f'<img src="bilder/{name}.png" width="{breite}">'


def img(name, width=None, height=None):
    breite = f"{max(45, min(100, round((width or 170) / 170 * 100)))}%"
    return Block(f"<p>{bild(name, breite)}</p>")


def two_img(a, b, h=None, k=1.0):
    if h:
        return Block(f"<p>{bild(a, '49%')} {bild(b, '49%')}</p>")
    return Block(f"<p>{bild(a, '32%')} {bild(b, f'{round(66 * k)}%')}</p>")


def zelle(c):
    if isinstance(c, Block):
        return c.md.replace("\n", " ")
    if isinstance(c, list):
        return " ".join(zelle(x) for x in c)
    return md(str(c)).replace("|", "\\|")


def table(rows, widths=None, header=True, zebra=True):
    zeilen = [[zelle(c) for c in r] for r in rows]
    if not header:
        zeilen.insert(0, [" "] * len(zeilen[0]))
    out = ["| " + " | ".join(zeilen[0]) + " |", "|" + "---|" * len(zeilen[0])]
    out += ["| " + " | ".join(r) + " |" for r in zeilen[1:]]
    return Block("\n".join(out))


def Table(data, colWidths=None, style=None):
    """Nur als Layout-Tabelle benutzt (Bild neben Text): Zellen nacheinander ausgeben."""
    teile = []
    for r in data:
        for c in r:
            teile += c if isinstance(c, list) else [c]
    return Block("\n\n".join(x.md for x in teile))


def TableStyle(*a, **k):
    return None


def steps(items):
    return Block("\n".join(f"{i}. {md(t)}" for i, t in enumerate(items, 1)))


def bullets(items, style="p"):
    return Block("\n".join(f"- {md(t)}" for t in items))


def Spacer(*a):
    return Block("")


def PageBreak():
    return Block("---")


mm = 1
umgebung = dict(P=P, img=img, two_img=two_img, table=table, Table=Table, TableStyle=TableStyle, steps=steps,
                bullets=bullets, Spacer=Spacer, PageBreak=PageBreak, mm=mm, LEN=LEN)
exec(inhalt, umgebung)

teile = [b.md for b in umgebung["story"] if b.md != ""]


def anker(titel):
    """Anker wie GitHub: klein, Satzzeichen weg, Leerzeichen → '-'."""
    return re.sub(r"[^\w\- ]", "", titel.lower()).replace(" ", "-")


kapitel = [t[3:] for t in teile if t.startswith("## ")]
inhalt_md = ("## Inhalt\n\n" + "\n".join(f"- [{k}](#{anker(k)})" for k in kapitel) +
             "\n\nWeitere Dokumente: [Einkaufsliste mit Links](../docs/EINKAUFSLISTE.md) · "
             "[Architekturentscheidungen](../docs/ARCHITEKTUR.md) · [Glossar](../docs/GLOSSAR.md)")
erst = teile.index("---")
teile[erst + 1:erst + 1] = [inhalt_md, "---"]
text = "\n\n".join(teile)
text = re.sub(r"(\n\n---)+\s*$", "", text)
kopf = ("<!-- Erzeugt von werkzeuge/md_bauen.py aus werkzeuge/pdf_bauen.py – hier nicht von Hand ändern. -->\n\n"
        "Als PDF zum Ausdrucken: [ir_sender_loetanleitung.pdf](ir_sender_loetanleitung.pdf)\n\n")
open(ZIEL, "w", encoding="utf-8").write(kopf + text + "\n")
print("ok", ZIEL)
