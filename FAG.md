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

- `index.qmd`: introduction, tools and the week plan (not written yet)
- `Grundlag/`: basics from earlier subjects (e.g. programming in Python)
- `Emner/`: the subject's topics (the shell, files and permissions, packages, services, networking, scripts, embedded Linux on Raspberry Pi …)
- Approved pilot page: none yet

## Subject conventions

- Linux: Ubuntu (server and desktop) and Raspberry Pi OS Lite on a class set of Raspberry Pi 4, installed from scratch by each student. Say which one an example is for when they differ.
- Languages: bash and Python, possibly C# and others. Code rules for teaching pages: `.claude/skills/undervisningsside/fagregler.md`
- The template's example assignment (`Opgaver/Eksempelopgave*.qmd`) and slides (`Slides/eksempel_slides.qmd`) are still here; delete them when the first real ones exist.

## Course runs

- `November_2026`: the first run, branched from `main`. The current run.
