"""Schreibt loetanleitung_30pin.pdf (A4, große Kästchen zum Abhaken mit dem Stift) aus dem Text von anleitung_bauen.py.

Braucht die angemeldete GitHub-CLI (gh, wandelt Markdown in HTML) und Google Chrome (druckt das PDF).
"""
import os
import re
import shutil
import subprocess
import tempfile
import time

from PIL import Image, ImageChops

import anleitung_bauen as a

ZIEL = os.path.join(a.HIER, "loetanleitung_30pin.pdf")
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
CSS = """
@page { size: A4; margin: 13mm 15mm 14mm; @bottom-center { content: "IR-Sender mit 30-Pin-ESP32 · Seite " counter(page) " von " counter(pages);
        font: 8pt Helvetica; color: #666 } }
body { font: 10.5pt/1.4 Helvetica, Arial, sans-serif; color: #111; margin: 0 }
h1 { font-size: 20pt; margin: 0 0 2mm } h2 { font-size: 16pt; margin: 0 0 3mm; break-before: page } h3 { font-size: 12pt; margin: 4mm 0 1mm }
h2.dran { break-before: auto; margin-top: 7mm } .neu { break-before: page }
hr { display: none } p { margin: 2mm 0 } a { color: #1a4f9c; text-decoration: none }
ul { margin: 2mm 0; padding-left: 5mm } li { margin: 1mm 0; break-inside: avoid }
ul:has(> li.k) { padding-left: 0 } li.k { list-style: none; display: flex; gap: 3.5mm; margin: 0; padding: 1.3mm 0; border-bottom: .2mm solid #e2e2e2 }
li.k > i { flex: 0 0 5.2mm; height: 5.2mm; border: .45mm solid #222; border-radius: .8mm; box-sizing: border-box }
blockquote { margin: 3mm 0; padding: 1mm 4mm; border-left: 1.2mm solid #e0a000; background: #fff7e0; break-inside: avoid }
img { max-height: 84mm; max-width: 100%; object-fit: contain } p:has(img) { text-align: center; margin: 1mm 0; break-inside: avoid }
p:has(img + img) img { max-width: 49% }
"""
# Bildhöhen in mm, damit jeder Schritt auf seine Seite passt (Vorgabe 84)
HOEHE = {"oben": 150, "s2_widerstaende": 88, "d2_widerstaende": 66, "d3_leisten": 78, "s3_leisten": 100, "s4_tsop_bc337": 96, "s5_leds": 94,
         "d5_leds": 64, "d1_led_schnitt": 110, "s6_bruecken": 112, "s7_draehte_a": 108, "s8_draehte_b": 100, "d8_unterseite": 52, "unten": 150}


def zuschnitt(pfad, ordner):
    """Weißen Rand abschneiden, damit der Plan die Seite ausnutzt."""
    im = Image.open(os.path.join(a.HIER, pfad)).convert("RGB")
    b = ImageChops.difference(im, Image.new("RGB", im.size, "white")).point(lambda p: 255 if p > 12 else 0).getbbox()
    ziel = os.path.join(ordner, pfad.replace("/", "_").replace("..", ""))
    im.crop(b).save(ziel)
    return ziel


def main():
    md = a.TEXT.split("\n", 1)[1]
    links = re.sub(r"\]\((?!http|#)([^)#]+)(#[^)]*)?\)",
                   lambda m: f"](https://github.com/{a.REPO}/blob/main/{os.path.normpath('variante_30pin/' + m[1])}{m[2] or ''})", md)
    text = re.sub(r"\[([^\]]+)\]\(#[^)]*\)", r"\1", links)
    text, n = re.subn(r"^- \[ \] ", "- KASTEN", text, flags=re.M)
    html = subprocess.run(["gh", "api", "markdown", "-f", "mode=markdown", "-F", "text=@-"], input=text, text=True, capture_output=True,
                          check=True, timeout=60).stdout
    html = re.sub(r"<li>\s*(?:<p[^>]*>)?KASTEN(.*?)(?:</p>)?\s*</li>", r'<li class="k"><i></i><span>\1</span></li>', html, flags=re.S)
    assert html.count('class="k"') == n and "KASTEN" not in html, "Kästchen verloren"
    html = re.sub(r'<a [^>]*href="[^"]*"[^>]*>\s*(<img[^>]*>)\s*</a>', r"\1", html)
    html = re.sub(r'<img[^>]*?src="([^"]+)"[^>]*>', lambda m: f'<img src="{m[1]}" style="max-height: {HOEHE.get(os.path.basename(m[1])[:-4], 84)}mm">', html)
    html = re.sub(r"<h2([^>]*)>(?=\s*Schritt 0)", r'<h2 class="dran">', html)
    seite = f"<!doctype html><meta charset=utf-8><base href='file://{a.HIER}/'><style>{CSS}</style><h1>IR-Sender mit 30-Pin-ESP32</h1>{html}"
    seite = re.sub(r"<p([^>]*)>(<strong>Durchgang innerhalb)", r'<p class="neu"\1>\2', seite)
    seite = re.sub(r"<p([^>]*)>(?=\s*<img[^>]*d1_led_schnitt)", r'<p class="neu"\1>', seite)
    t = tempfile.mkdtemp()
    seite = re.sub(r'<img src="([^"]+)"', lambda m: f'<img src="file://{zuschnitt(m[1], t)}"', seite)
    quelle = os.path.join(t, "a.html")
    open(quelle, "w").write(seite)
    if os.path.exists(ZIEL):
        os.remove(ZIEL)
    p = subprocess.Popen([CHROME, "--headless", "--disable-gpu", f"--user-data-dir={t}/chrome", "--allow-file-access-from-files",
                          "--no-pdf-header-footer", f"--print-to-pdf={ZIEL}", "file://" + quelle], stderr=subprocess.DEVNULL)
    for _ in range(80):                    # Chrome beendet sich nach dem Druck nicht immer von selbst
        time.sleep(0.5)
        if p.poll() is not None or (os.path.exists(ZIEL) and open(ZIEL, "rb").read().rstrip().endswith(b"%%EOF")):
            break
    p.kill()
    p.wait(30)
    shutil.rmtree(t, ignore_errors=True)       # Chrome schreibt beim Beenden manchmal noch nach
    assert os.path.exists(ZIEL) and open(ZIEL, "rb").read().rstrip().endswith(b"%%EOF"), "Chrome hat kein vollständiges PDF geschrieben"
    print("PDF geschrieben,", n, "Kästchen,", os.path.getsize(ZIEL) // 1024, "kB")


if __name__ == "__main__":
    main()
