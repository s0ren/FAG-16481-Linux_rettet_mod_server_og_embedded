# CLAUDE.md

This file guides Claude Code when working on this Quarto website.

@FAG.md

## What this is

A Quarto website (`project: type: website`), written in Danish, for one subject (fag) on a vocational programme. It is a portal for teaching materials: students find topics, exercises, project assignments and checklists; teachers collect and structure their material. Which subject, and for whom, is in FAG.md (imported above).

It is its own git repository, built from the template `s0ren/quarto_fag_site`:

- The template's `main` holds everything that is the same for all subjects. Generic improvements are made there.
- A subject's site keeps the template as the remote `skabelon` and merges `skabelon/main` to get improvements. The places a subject fills in are marked `FAG` (see "A new subject").

It runs in the dev container from `s0ren/quarto_claude_devcont`, mounted at `/workspaces/<repo>`. That repo has its own CLAUDE.md.

## Learning objectives

The subject's official målpinde are in [_fagbeskrivelse/fagbeskrivelse.md](_fagbeskrivelse/fagbeskrivelse.md) (the leading underscore keeps Quarto from rendering it as a page), taken from <https://hentdata.stil.dk/uddannelser>. FAG.md summarises them.

The objectives guide the material but are not strictly binding. Use them to:

- find gaps and suggest which topics need material
- connect a topic, exercise or assignment to the målpinde it covers (cite them by number, e.g. "målpind 13")
- set the level of the material (the level is in FAG.md)

Content may go beyond the objectives or leave some out, and the teacher decides. Don't remove or restructure existing material just to match the list.

## Layout

- `_quarto.yml`: site config: title, navbar, sidebar (`contents: auto`, built from all pages), `draft-mode: unlinked`, output to `output/` (`output-dir`). Top-level `lang: da`, `toc: true` and `author` apply to every page and every format. `format: html` sets theme (`cosmo` + `brand`), `styles.css` and `lightbox`. There is no site-wide PDF format. `margin` (PDF page margins) is set globally; slides override it with their own revealjs `margin`.
- `_variables.yml`: the subject's number, title, programme and level, and the site's and repo's addresses. Pages use them with `{{< var fag.titel >}}`; `_scripts/itslearning_cc.py` reads `site.url`. The site title in `_quarto.yml` must be set by hand (Quarto can't use variables there).
- Settings live in one place: put shared settings in `_quarto.yml` or a folder's `_metadata.yml`, and keep only page-specific settings (title, subtitle, date, `draft`, `maalpinde`, `bibliography`, `number-sections`, `format` for PDF) in a page's front matter. Don't repeat `format: html`, `lightbox`, `toc`, `lang` or author fields on pages. Never put an email address on the pages.
- `index.qmd`: front page: introduction, tools and the week plan (Forløb).
- `Grundlag/`: basics the students should know from earlier subjects or course runs.
- `Emner/`: the subject's own material, one topic per page.
- `Opgaver/`: project assignments, flat: `<Opgave>.qmd`, its checklist text in `_checkliste_<opgave>.qmd`, and the checklist as its own page `<Opgave>_checkliste.qmd`. `Opgaver/index.qmd` lists the assignments (a Quarto listing; `!*_checkliste.qmd` leaves the checklists out, and drafts are left out). `Opgave_1_Undersoegelse.qmd` with `_checkliste_opgave_1.qmd` and `Opgave_1_Undersoegelse_checkliste.qmd` shows the pattern.
  - An assignment that should also be a PDF adds `format: {html: default, typst: default}` to its front matter. `Opgaver/_metadata.yml` styles the resulting "PDF" link and sets `template-partials` (`_typst/typst-show.typ`). Typst can't be set in `_metadata.yml`, because a page can't opt out of an inherited format (the listing page would get a PDF too).
- `Oevelser/`: exercises (øvelser), flat, one `.qmd` per exercise, listed by `Oevelser/index.qmd` (a Quarto listing). The folder name has no æøå on purpose; the title is "Øvelser".
- `Slides/`: all slides (revealjs), with their images in `Slides/images/`. `Slides/index.qmd` lists them; `eksempel_slides.qmd` shows the setup (1920 x 1080, `smaller: true`, `margin: 0`, `min-scale: 0.2`, `max-scale: 2`, `toc: false`, a background colour per chapter, text and image in columns). Each deck belongs to a page or an assignment, which links to it (`../Slides/...`); the post-render script makes every link to a deck open in a new tab; links from slides go back with `../`. Slides can't live in `Opgaver/`, because its `template-partials` (Typst) breaks revealjs. Keep each slide to one idea, at most ~8 bullets or ~15 code lines, and check with `slide_hoejde.py`. Put HTML comments after the first heading: before it they make an empty slide.
- `Referencer/`: references
- `images/`: images for the front page
- `bib/`: bibliography (`.bib`)
- `about.qmd`: "Om sitet": how the site is organised and who is behind it. In the navbar.
- `laeringsmaal.qmd`: "Læringsmål" in the navbar. It includes `_fagbeskrivelse/fagbeskrivelse.md` with `{{< include >}}`, so the målpinde exist in one place only, and lists which pages cover which målpinde (from each page's `maalpinde:` field).
- `styles.css`: extra CSS for the HTML output
- `todo.md`: the teacher's local list of open tasks. Ignored by git and not rendered: `project: render` only builds `**/*.qmd`, so `.md` files are notes. Write pages as `.qmd`.
- `.claude/`: Claude Code setup for the site. `skills/undervisningsside/SKILL.md` holds the rules for teaching pages and `fagregler.md` next to it the subject's own code rules. `agents/skribent.md` writes one page by those rules (no shell, edits only its own page), and `agents/faktatjekker.md` reviews a finished page against official docs without editing it. `workflows/undervisningssider.js` chains them per topic (write → fact-check → revise), with topics as args `[{emne, fil, noter?}]`; afterwards the main session renders the site and reviews the result.
- `_typst/typst-show.typ`: a copy of Quarto's Typst partial. The only change is that the PDF date line also shows "Ændret". Re-copy it from `/opt/quarto/share/formats/typst/pandoc/quarto/` if a Quarto update breaks the PDFs.
- `_scripts/`: helper scripts (not rendered). `git_mtime.py` runs as pre-render (see Conventions). `slides_ny_fane.py` runs as post-render: it adds `target="_blank"` to every link to a deck in `Slides/` (also in the sidebar and listings) in all HTML files in `output/`, so don't add it by hand. `quarto preview` may skip it. `slide_hoejde.py` estimates the height of each revealjs slide after render (`python3 _scripts/slide_hoejde.py output/Slides/<navn>.html`) and flags slides that won't fit, at the deck's own size (read from the rendered HTML; 1280 x 720 if it isn't there) (it can't measure SVG or WebP images, or columns). `itslearning_cc.py` (with `itslearning_cc.lua`) packs pages as an IMS Common Cartridge 1.1 for itslearning's Course importer (`python3 _scripts/itslearning_cc.py <sider.qmd> -o _itslearning/<navn>.imscc`). It writes plain HTML without CSS, scripts or teacher comments and links to the site for pages outside the package. Output goes to `_itslearning/`, which git ignores.
- `_fagbeskrivelse/`: the official subject description (målpinde). Not rendered.
- `output/` and `.quarto/`: build output and cache, ignored by git. Don't edit them by hand.
- The `gh-pages` branch holds the published site. See Publishing. Don't edit it by hand.

## Conventions

- Write content in Danish, for the readers in FAG.md. Mark English passages with `{lang="en"}` (span or div) so spell checking and hyphenation use the right language.
- Store images locally next to the page (e.g. an `images/` folder) rather than linking to remote URLs, since Typst needs local files. Avoid spaces in image file names: Typst can't find them.
- Give images alt text with `fig-alt="..."` that describes what the picture actually shows. Images from others need a source and licence in the caption.
- Put new pages in the folder that fits. The sidebar picks them up automatically. A folder's `index.qmd` becomes its section page in the sidebar; give new folders one. Mark unfinished pages `draft: true`.
- Text used on more than one page lives in one `_`-prefixed file (not rendered on its own) and is pulled in with `{{< include _file.qmd >}}`. Edit the `_` file, not the pages.
- Missing photos are visible boxes (`::: {.billede-mangler}`, styled in `styles.css` as "📷 Foto mangler") on all pages, drafts and published, so the teacher sees what to photograph. Students may see them. Replace a box with the image when the photo exists.
- Every page has `date:` (the date it was created) in its front matter. The modified date comes from `date-modified: last-modified` in `_quarto.yml`. Quarto reads it from the file's modification time, which the pre-render script `_scripts/git_mtime.py` sets to the file's last commit (files with uncommitted changes keep their own time). Don't set it on pages.
- Where it helps, state which målpinde a page or assignment covers (`maalpinde: [..]` in the front matter).
- Subject-specific conventions (tools, hardware, demo repos) are in FAG.md and `fagregler.md`.

## Branches

On a subject's site, each course run (skoleforløb) has its own branch, named after month and year (e.g. `Marts_2027`). A new run branches from the latest one. Don't change older run branches. The template itself only has `main`.

## A new subject

1. Create an empty repo on GitHub for the site (e.g. `s0ren/FAG_<nr>_<navn>`, public if it's published with GitHub Pages).
2. Clone the template and point it at the new repo, keeping the template as `skabelon`:
   ```bash
   git clone https://github.com/s0ren/quarto_fag_site.git FAG_<nr>_<navn>
   cd FAG_<nr>_<navn>
   git remote rename origin skabelon
   git remote add origin https://github.com/s0ren/FAG_<nr>_<navn>.git
   git switch -c <Måned_år>
   ```
3. Fill in everything marked `FAG`: `_variables.yml`, the title in `_quarto.yml`, `FAG.md`, `.claude/skills/undervisningsside/fagregler.md`, `_fagbeskrivelse/fagbeskrivelse.md` (from hentdata.stil.dk) and `index.qmd`.
4. `quarto render`, commit, and `git push -u origin <Måned_år>`. In the GitHub repo's settings, set the default branch.
5. In the dev container repo's subject branch, mount the folder (see its FAG.md).

To get improvements from the template later: `git fetch skabelon` and `git merge skabelon/main`. Conflicts only happen in files the subject has changed; keep the subject's version of the `FAG` parts.

## Commands

```bash
quarto render              # build the whole site into output/
quarto render index.qmd    # render one page
quarto preview             # live preview
```

Render after changes to check that the site builds without errors.

## Publishing

The site is published with GitHub Pages at the address in `_variables.yml`, served from the `gh-pages` branch. There is no `_publish.yml` and no CI: publishing is done by hand.

1. Commit and push the course branch first, so the published site matches what is in git.
2. Stop any running `quarto preview`. It builds into the same `output/` folder and the two can collide.
3. From the repo root, run:

   ```bash
   quarto publish gh-pages --no-prompt --no-browser
   ```

   Quarto renders the whole site (the `git_mtime.py` pre-render script included), copies `output/` into a temporary worktree of `gh-pages`, commits it as "Built site for gh-pages" and pushes. The first time, enable GitHub Pages for the `gh-pages` branch in the repo's settings. The site updates within a minute or two.

Things to know:

- Only one version is online at a time. Whichever branch was published last is what students see, so publish from the current course branch only.
- Publishing pushes to GitHub, so ask the teacher before running it.
- Draft pages (`draft: true`) are published too. They aren't linked anywhere, but anyone with the address can open them.
- Pages that are renamed or moved get new addresses. Old links stop working unless the page has `aliases:`.
