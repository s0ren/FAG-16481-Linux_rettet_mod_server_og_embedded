"""Skøn over hver slides højde i en renderet revealjs-præsentation.

Brug:  python3 _scripts/slide_hoejde.py output/Slides/eksempel_slides.html

Scriptet åbner ikke en browser. Det tæller linjer i overskrifter, tekst, punkter,
kode og tabeller og regner dem om til pixels ud fra typiske størrelser i Quartos
revealjs-tema med `smaller: true`. Lærredets størrelse (`width` og `height`) læses
fra præsentationens `Reveal.initialize` i HTML-filen; findes de ikke, bruges
1280 x 720. Skriftstørrelserne i pixels er de samme uanset lærredet, så et større
lærred giver bare mere plads. Det er et skøn: brug det til at finde slides, der er
tæt på grænsen, og se dem så i browseren.
"""

import html
import math
import os
import re
import struct
import sys

# Lærredet. Standard er 1280 x 720; main() sætter de faktiske værdier fra HTML-filen.
BREDDE_SLIDE = 1280
HOEJDE = 720
TILGAENGELIG = 620      # ca. højden minus 100 px til luft, sidenummer og fod
ADVARSEL = 560          # tæt på grænsen (højden minus 160 px)

TITEL = 70              # h2-overskrift
TEKSTLINJE = 34         # brødtekst / punkt (smaller)
TEGN_PR_LINJE = 85      # tegn pr. tekstlinje ved 1280 px
KODELINJE = 27          # kodelinje
KODE_LUFT = 40          # polstring om en kodeblok (+ filnavn)
TABELRAEKKE = 42
TEGN_PR_CELLE = 38      # ved 1280 px
MERMAID = 260           # et lille diagram
AFSTAND = 14            # luft mellem blokke


def tekst(fragment):
    return html.unescape(re.sub(r"<[^>]+>", "", fragment)).strip()


def linjer(t, bredde=None):
    return max(1, math.ceil(len(t) / (bredde or TEGN_PR_LINJE)))


BREDDE = 1150           # brugbar bredde for et billede ved 1280 px
STRETCH = 180           # højeste højde for et r-stretch-billede ved 720 px


def saet_laerred(bredde, hoejde):
    """Tilpas grænser og linjebredder til lærredets størrelse."""
    global BREDDE_SLIDE, HOEJDE, TILGAENGELIG, ADVARSEL
    global TEGN_PR_LINJE, TEGN_PR_CELLE, BREDDE, STRETCH
    BREDDE_SLIDE, HOEJDE = bredde, hoejde
    TILGAENGELIG = hoejde - 100
    ADVARSEL = hoejde - 160
    TEGN_PR_LINJE = round(85 * bredde / 1280)
    TEGN_PR_CELLE = round(38 * bredde / 1280)
    BREDDE = bredde - 130
    STRETCH = round(180 * hoejde / 720)


def laes_laerred(s):
    """Læs width og height fra Reveal.initialize({...}); None hvis de ikke findes."""
    m = re.search(r"Reveal\.initialize\(\{(.*?)\}\);", s, re.S)
    if not m:
        return None
    w = re.search(r"^\s*width:\s*(\d+)\s*,", m.group(1), re.M)
    h = re.search(r"^\s*height:\s*(\d+)\s*,", m.group(1), re.M)
    if not (w and h):
        return None
    return int(w.group(1)), int(h.group(1))


def billedhoejde(src, bredde_attr, html_mappe):
    """Højden af et billede i slide-pixels ud fra PNG-filens størrelse og width-attributten."""
    sti = os.path.join(html_mappe, src)
    try:
        with open(sti, "rb") as f:
            hoved = f.read(24)
        w, h = struct.unpack(">II", hoved[16:24])
    except (OSError, struct.error):
        return 300                         # ukendt billede: gæt
    vist = min(float(bredde_attr or w), BREDDE)
    return round(vist * h / w)


def skøn(sektion, html_mappe="."):
    h = 0
    for m in re.finditer(r'<img[^>]*src="([^"]+)"[^>]*>', sektion):
        b = re.search(r'width="(\d+)', m.group(0)) or re.search(r'width:\s*(\d+)px', m.group(0))
        bh = billedhoejde(m.group(1), b.group(1) if b else None, html_mappe)
        if "r-stretch" in m.group(0):
            bh = min(bh, STRETCH)   # r-stretch: revealjs krymper billedet til den plads, der er tilbage
        h += bh + TEKSTLINJE + AFSTAND
    if re.search(r"<h2", sektion):
        h += TITEL
    # Kodeblokke
    for kode in re.findall(r"<pre[^>]*>(.*?)</pre>", sektion, re.S):
        n = len(tekst(kode).splitlines()) or 1
        h += KODE_LUFT + n * KODELINJE + AFSTAND
    sektion_uden_kode = re.sub(r"<pre.*?</pre>", "", sektion, flags=re.S)
    # Tabeller
    for tabel in re.findall(r"<table.*?</table>", sektion_uden_kode, re.S):
        for raekke in re.findall(r"<tr.*?</tr>", tabel, re.S):
            celler = re.findall(r"<t[dh][^>]*>(.*?)</t[dh]>", raekke, re.S)
            n = max([linjer(tekst(c), TEGN_PR_CELLE) for c in celler] or [1])
            h += n * TABELRAEKKE
        h += AFSTAND
    rest = re.sub(r"<table.*?</table>", "", sektion_uden_kode, flags=re.S)
    if "mermaid" in rest or "<svg" in rest:
        h += MERMAID
    # Punkter og afsnit
    for punkt in re.findall(r"<li[^>]*>(.*?)</li>", rest, re.S):
        h += linjer(tekst(punkt)) * TEKSTLINJE + 6
    rest = re.sub(r"<[ou]l.*?</[ou]l>", "", rest, flags=re.S)
    for afsnit in re.findall(r"<p[^>]*>(.*?)</p>", rest, re.S):
        t = tekst(afsnit)
        if t:
            h += linjer(t) * TEKSTLINJE + AFSTAND
    return h


def main(sti):
    s = open(sti, encoding="utf-8").read()
    laerred = laes_laerred(s)
    saet_laerred(*(laerred or (1280, 720)))
    kilde = "fra filen" if laerred else "standard, ikke fundet i filen"
    print(f"Lærred: {BREDDE_SLIDE} x {HOEJDE} ({kilde}); grænse {TILGAENGELIG} px, tæt på {ADVARSEL} px")
    dele = re.split(r'(?=<section id="[^"]*" class="slide level2)', s)[1:]
    print(f"{'nr':>3}  {'skøn':>5}  slide")
    for nr, sek in enumerate(dele, start=2):
        sek = sek.split("</section>")[0]
        titel = tekst((re.search(r"<h2[^>]*>(.*?)</h2>", sek, re.S) or [None, ""])[1])
        h = skøn(sek, os.path.dirname(sti))
        mærke = "FOR HØJ" if h > TILGAENGELIG else ("tæt på" if h > ADVARSEL else "")
        print(f"{nr:>3}  {h:>5}  {titel}  {mærke}")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "output/Slides/eksempel_slides.html")
