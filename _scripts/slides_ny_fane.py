"""Post-render: links til slides åbner i en ny fane.

Sætter target="_blank" på hvert <a>, der peger på et deck i Slides/
(alle .html-filer dér undtagen index.html). Det gælder også sidebjælken
og listerne, som Quarto selv laver, og hvor man ikke kan skrive
{target="_blank"} på linket.

Scriptet gennemgår alle HTML-filer i output-mappen, ikke kun dem, der
lige er renderet: sidebjælken står på hver side, og en render af én side
bygger ikke de andre om. Links, der allerede har en target, røres ikke.
"""

import os
import re

OUTPUT = os.environ.get("QUARTO_PROJECT_OUTPUT_DIR", "output")
SLIDES = os.path.abspath(os.path.join(OUTPUT, "Slides"))

A_TAG = re.compile(r"<a\b[^>]*>", re.IGNORECASE)
HREF = re.compile(r"""\bhref\s*=\s*["']([^"']*)["']""", re.IGNORECASE)
TARGET = re.compile(r"\btarget\s*=", re.IGNORECASE)


def er_slides(href, mappe):
    """Peger href (relativ til mappe) på et deck i Slides/?"""
    if re.match(r"^[a-z][a-z0-9+.-]*:|^//|^#", href, re.IGNORECASE):
        return False  # eksterne links, mailto: og ankre på samme side
    sti = href.split("#")[0].split("?")[0]
    if not sti.endswith(".html"):
        return False
    fuld = os.path.abspath(os.path.join(mappe, sti))
    return os.path.dirname(fuld) == SLIDES and os.path.basename(fuld) != "index.html"


def ret_fil(path):
    mappe = os.path.dirname(os.path.abspath(path))
    with open(path, encoding="utf-8") as f:
        html = f.read()

    def ret_tag(m):
        tag = m.group(0)
        href = HREF.search(tag)
        if not href or TARGET.search(tag) or not er_slides(href.group(1), mappe):
            return tag
        return tag[:-1].rstrip("/").rstrip() + ' target="_blank">'

    ny = A_TAG.sub(ret_tag, html)
    if ny != html:
        with open(path, "w", encoding="utf-8") as f:
            f.write(ny)
        return True
    return False


def main():
    if not os.path.isdir(SLIDES):
        return
    rettet = 0
    for rod, _, filer in os.walk(OUTPUT):
        for navn in filer:
            if navn.endswith(".html") and ret_fil(os.path.join(rod, navn)):
                rettet += 1
    if rettet:
        print(f"slides_ny_fane: links til slides åbner i ny fane i {rettet} filer")


if __name__ == "__main__":
    main()
