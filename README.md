# Astro OS

Astro OS is a personal Linux distribution project built on Arch Linux. The goal is to grow from a reproducible, testable Arch-based system into a distinctive desktop operating system with its own Astro Desktop experience.

> **Status:** Early development. The current GitHub Pages preview is a browser-based UI prototype, not a bootable operating system.

## Project principles

- Arch Linux base, built with Archiso.
- Ukrainian-first interface and documentation.
- Dark navy visual identity.
- Astro Desktop: bottom Dock, top panel, workspaces, launcher and Control Center.
- AstraStore as the future app discovery and installation interface.
- Safe development workflow: build and test in a virtual machine before considering installation beside Windows.

## Development stages

1. Define the base system and build a bootable Archiso image.
2. Verify boot, networking, graphics and basic hardware support in a VM.
3. Add the Astro Desktop shell and core applications.
4. Add AstraStore and system settings.
5. Test on the target laptop using a live USB before planning any disk changes.

## Safety

Astro OS is experimental. Do not use an installer that repartitions disks or modifies the bootloader until it has been deliberately designed, reviewed, backed up and tested. The first releases are for virtual-machine testing only.

See [the roadmap](docs/ROADMAP.md) and [Archiso notes](packaging/archiso/README.md).
