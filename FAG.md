# FAG.md

The subject-specific part of the site's instructions. CLAUDE.md imports it.

## Subject

- Subject: `16481` Linux rettet mod server og embedded, Datatekniker med speciale i programmering, niveau 3.0
- Readers: apprentices (lærlinge) on the Datatekniker programme, speciale programmering. They can program, but Linux, the shell and servers may be new to them.
- Site: <https://s0ren.github.io/FAG-16481-Linux_rettet_mod_server_og_embedded/>, source <https://github.com/s0ren/FAG-16481-Linux_rettet_mod_server_og_embedded>
- Folder in the dev container: `/workspaces/FAG-16481-Linux_rettet_mod_server_og_embedded`

## Learning objectives

The official målpinde are in `_fagbeskrivelse/fagbeskrivelse.md`. There are 10. Roughly:

- 1: a case assignment: describe, build and document a Linux-based solution on their own
- 2–5: the Linux environment, the shell and common commands, distributions and open source, how Linux and the kernel are built
- 6–8: the Linux programming environment, tools and programming model, on Linux servers and embedded Linux
- 9–10: finding information in the Linux documentation, and documenting their own solutions in it

## Content

- `index.qmd`: introduction, tools, the 3-day plan (Forløb) and assessment (Bedømmelse, with TJEK comments for the teacher)
- `Grundlag/`: basics from earlier subjects (e.g. programming in Python)
- `Emner/`: the subject's topics. Coming (written later, linked from Opgave 3 already): `eksekverbare_scripts.qmd`, `kommandolinjeparametre.qmd`, `signaler.qmd`, `systemd.qmd`, `makefile.qmd`, `man_pages.qmd`, `sense_hat.qmd`
- `Oevelser/`: exercises: `Oevelse_1_Opsaetning.qmd` (setting up the Raspberry Pi and Sense HAT) and `Oevelse_2_Sense_HAT.qmd` (the Sense HAT library and display)
- `Opgaver/`: three assignments, each with a checklist: `Opgave_1_Undersoegelse.qmd` (investigation and presentation), `Opgave_2_clearHat.qmd`, `Opgave_3_Service.qmd` (a service on the Raspberry Pi with Sense HAT)
- `Slides/embedded-linux.qmd`: the deck on embedded Linux (1920 x 1080, its own `custom.scss`)
- Approved pilot page: none yet

## Subject conventions

- Linux: Raspberry Pi OS Lite on a class set of Raspberry Pi 4, installed from scratch by each student. No Ubuntu: the Pi is both server and embedded machine.
- Languages: bash and Python, possibly C# and others. Code rules for teaching pages: `.claude/skills/undervisningsside/fagregler.md`
- The template's example assignment has been deleted (the real assignments replace it). `Slides/eksempel_slides.qmd` is kept as the pattern for new decks.

## Course runs

- `November_2026`: the first run, branched from `main`. The current run.
