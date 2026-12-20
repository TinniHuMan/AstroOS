# Astro OS distribution

This folder contains the first Archiso-based distribution setup.

## Current target

- Arch Linux kernel and userspace
- Xorg session for broad VirtualBox compatibility
- Native Astro Desktop written with Python and PySide6
- The existing KDE installation on the development VM remains untouched

## Build

From the repository root on an Arch Linux machine:

```bash
chmod +x distribution/build-iso.sh
./distribution/build-iso.sh
```

The script installs the Archiso build tools if needed, copies the official
Archiso `releng` profile, adds Astro OS packages and the native desktop,
then builds an ISO in `out/`.

## First boot

The initial image is a live-system development build. Log in to the live
console and run:

```bash
startx
```

The next milestone is configuring automatic graphical login and adding a
safe installer. Do not use the installer milestone until dual-boot handling
and disk selection have been tested carefully.

## Important

This is an early Arch-based distribution, not a new Linux kernel. The ISO
contains the Astro Desktop as its graphical session. The developer's existing
Arch/KDE installation is not modified by building the ISO.
