---
name: undervisningsside
description: Write or revise a teaching page (undervisningsside) for the subject's site — a topic page in Grundlag/ or Emner/ with explanation, code examples and exercises. Use when asked to write material on a topic in the subject, e.g. "skriv en side om løkker".
---

# Undervisningsside

How to write a teaching page for the subject's site. Read the site's CLAUDE.md (and FAG.md, which it imports) first; this skill adds the rules for teaching content. The subject's own rules for code, tools and sources are in [fagregler.md](fagregler.md) next to this file: read it too, and follow it where it is more specific than this file.

## Readers and tone

- The readers are named in FAG.md (usually apprentices, lærlinge, at the level given there). They can follow instructions, but the subject's topics may be new to them.
- Danish, plain and direct. Short paragraphs. Explain a term the first time it is used.
- English technical terms are fine where Danish has no common word. Mark them the first time: `[pull request]{lang="en"}`.
- No filler and no marketing tone. Every section should help the student do or understand something.

## Where the page goes

- `Grundlag/`: basics the students should know from earlier subjects or course runs.
- `Emner/`: the subject's own material.
- One page per topic: `<folder>/<emne>.qmd`, file name in lower case without spaces or æøå (e.g. `loekker.qmd`).
- Images go in `<folder>/images/`, with `fig-alt` describing what the picture shows.

## Front matter

```yaml
---
title: "Løkker"
subtitle: "Gentag kode med for og while"   # optional
date: 2026-11-29                          # the day the page is created
maalpinde: [3, 5]                         # numbers from _fagbeskrivelse/fagbeskrivelse.md
draft: true                               # always; the teacher removes it after review
---
```

- `maalpinde`: the målpinde the page actually helps with. Read `_fagbeskrivelse/fagbeskrivelse.md`. Two to four is typical; don't list every loosely related one.
- Don't add `author`, `lang`, `toc`, `lightbox` or `format: html`; they come from `_quarto.yml`. Add `format: {html: default, typst: default}` only if the teacher asks for a PDF.

## Structure

Use these sections, in this order, with these headings. Leave a section out only if it has nothing to say.

1. Intro paragraph (no heading): what the topic is and why it matters, in two to four sentences, with a concrete situation.
2. `## Formål`: what the student can do after the page, as a short list ("Du kan …").
3. `## Målpinde`: one line linking to the Læringsmål page, e.g. `Siden arbejder med målpind 3 og 5 (se [Læringsmål](../laeringsmaal.qmd)).` Use the same numbers as `maalpinde`.
4. `## Forudsætninger`: what the student must know or have (pages, tools, setup). Link to other site pages only if they exist; otherwise name the topic in plain text.
5. `## <Forklaring>`: one or more sections with the concepts. Use a heading that names the content, not the word "Forklaring". Diagrams or tables where they help.
6. `## Eksempel` (or several `## Eksempel: …`): complete code the student can run, following fagregler.md.
7. `## Øvelser`: numbered, from easy to harder. The last one may be marked *Ekstra*. Each exercise says what to observe or hand in.
8. `## Typiske fejl`: short list of mistakes and how to spot them.
9. `## Læs videre` (optional): one or two good tutorials that add something, with a `###` per article. Read them first and point out errors in them. Exercises may refer to this section.
10. `## Kilder`: links to the documentation the page is based on.

## Code

- Language, framework, tools, versions and project layout: see fagregler.md.
- Code blocks get a language and, where there is one, a file name: ```` ```{.python filename="main.py"} ````.
- Follow the requirements the assignments set for the students' own code: configuration as named constants at the top, short functions, Danish comments that explain *why*.

## Checking the facts

- Check every library name, function signature, default value and version against official sources (fagregler.md names them). Use the web-fetch agent; don't rely on memory.
- Put the sources you used in `## Kilder`.
- Anything you could not confirm gets an HTML comment for the teacher right where it matters: `<!-- TJEK: … -->`. These comments don't show on the site.
- Unless fagregler.md says the examples are run in the dev container, add at the top of the body `<!-- IKKE AFPRØVET: eksemplerne er tjekket mod dokumentationen, men ikke kørt. -->` until the teacher has run them.
- Right below it, keep one comment block that starts with `TJEKLISTE TIL LÆREREN (afprøves, før draft: true fjernes):` and numbers every test, TJEK point and BILLEDE point on the page, ending with a step to remove IKKE AFPRØVET, the checklist and the TJEK/BILLEDE comments. Update it whenever the page changes.
- Where the teacher's own photo or screenshot would help (3–5 per page at most), mark the spot with a visible box, on drafts and published pages alike (students may see it):
  ```
  ::: {.billede-mangler}
  What the picture should show. Se lignende billeder: [Source](url).
  :::
  ```
  (styled in `styles.css` as an orange "📷 Foto mangler" box). Replace the box with the image when it exists.

## When several agents write pages at the same time

- Only create or edit the files you were asked to write (your page and its `images/`).
- Don't edit `_quarto.yml`, `CLAUDE.md`, `FAG.md`, index pages or other pages.
- Don't run `quarto render` or `quarto preview`; parallel builds collide in `output/`. The main session builds afterwards.
- Report back: files written, målpinde chosen and why, sources used, and every TJEK comment.

## Finishing (main session)

- `quarto render` the page and fix warnings.
- Leave `draft: true`. Tell the teacher what to check, especially the TJEK comments and whether the code has been run.
