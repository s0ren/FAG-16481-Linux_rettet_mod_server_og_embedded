# Fagregler

The subject's own rules for teaching pages (16481 Linux rettet mod server og embedded). The skill (SKILL.md) reads this file.

## Language and tools

- Systems: Ubuntu (server and desktop) and Raspberry Pi OS. <!-- TJEK: hvilke versioner? fx Ubuntu 24.04 LTS og Raspberry Pi OS (Bookworm) -->
- Shell: bash. Scripting: bash and Python 3. Other languages (e.g. C#) only where the teacher asks.
- Students work in a terminal: on their own Linux machine or VM, over SSH to a server, or on a Raspberry Pi.

## What an example looks like

- Commands the student types: a `bash` code block with one command per line and no prompt, so it can be copied. Show the output in a separate block (`text`) when it matters.
- Commands that need root use `sudo` and say why.
- Scripts: a file with a shebang (`#!/usr/bin/env bash` or `#!/usr/bin/env python3`), made executable with `chmod +x`, and a code block with `filename=`.
- Say where a command or file differs between Ubuntu and Raspberry Pi OS.
- Never put real passwords, keys or IP addresses of the school's machines on the pages; use placeholders like `<brugernavn>` and documentation addresses (`192.0.2.x`).

## Hardware or standard setup

- Raspberry Pi for embedded Linux. <!-- TJEK: model og standardopstilling, hvis der er en -->

## Where facts are checked

- The man pages (<https://man7.org/linux/man-pages/>, and `man <kommando>`), the GNU Bash manual, the Python documentation (<https://docs.python.org/3/>), Ubuntu's documentation (<https://documentation.ubuntu.com/>) and the Raspberry Pi documentation (<https://www.raspberrypi.com/documentation/>).

## How examples are tested

- Bash and Python examples that need neither root nor hardware can be run in the dev container (Ubuntu 22.04); say so in the IKKE AFPRØVET comment when they have been.
- Everything else (services, packages, networking, Raspberry Pi) is tested by the teacher.
