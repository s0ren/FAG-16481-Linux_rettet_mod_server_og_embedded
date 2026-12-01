# Fagregler

The subject's own rules for teaching pages (16481 Linux rettet mod server og embedded). The skill (SKILL.md) reads this file.

## Language and tools

- System: Raspberry Pi OS Lite only (no Ubuntu). The Raspberry Pi is both the subject's server and its embedded Linux machine.
- Raspberry Pi OS: always the latest Raspberry Pi OS Lite (64-bit), which changes over time. Installation instructions tell the student to choose the latest Lite version, not a named one. Each page that depends on the OS says which version it was written and tested for (Debian release name and Raspberry Pi OS release date), e.g. in a callout near the top: "Siden er lavet til Raspberry Pi OS Lite (<udgave>, <dato>)". Look up the current version when writing the page; don't guess it.
- Shell: bash. Scripting: bash and Python 3. Other languages (e.g. C#) only where the teacher asks.
- Students work in a terminal on the Raspberry Pi over SSH from their own computer. The Pis run headless: no screen or keyboard is attached, except in emergencies.

## What an example looks like

- Commands the student types: a `bash` code block with one command per line and no prompt, so it can be copied. Show the output in a separate block (`text`) when it matters.
- Commands that need root use `sudo` and say why.
- Scripts: a file with a shebang (`#!/usr/bin/env bash` or `#!/usr/bin/env python3`), made executable with `chmod +x`, and a code block with `filename=`.
- Never put real passwords, keys or IP addresses of the school's machines on the pages; use placeholders like `<brugernavn>` and documentation addresses (`192.0.2.x`).

## Hardware or standard setup

- The school has a class set of Raspberry Pi 4. Write for the Pi 4; mention other models only where it matters.
- No fixed setup: each student installs everything from scratch, starting with flashing Raspberry Pi OS Lite to the SD card. Pages must not assume anything is preinstalled or configured beyond what earlier pages have covered.
- The Pi has no desktop (Lite) and runs headless, so the student works over SSH (or VS Code Remote-SSH). A screen and keyboard only in emergencies.
- The Pi must use a specific school WiFi network. Never put its name or password on the pages: use placeholders (`<skolens-wifi>`, `<wifi-adgangskode>`) and say the teacher hands them out.

## Where facts are checked

- The man pages (<https://man7.org/linux/man-pages/>, and `man <kommando>`), the GNU Bash manual, the Python documentation (<https://docs.python.org/3/>), the Debian documentation (<https://www.debian.org/doc/>, Raspberry Pi OS is based on Debian) and the Raspberry Pi documentation (<https://www.raspberrypi.com/documentation/>).

## How examples are tested

- Bash and Python examples that need neither root nor hardware can be run in the dev container; say so in the IKKE AFPRØVET comment when they have been. The container is Ubuntu 22.04, not Raspberry Pi OS, so versions and defaults may differ.
- Everything else (services, packages, networking, Raspberry Pi) is tested by the teacher.
