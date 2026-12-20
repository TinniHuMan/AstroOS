# Astro OS — Native Edition

Native desktop-shell prototype built with Python and PySide6 (Qt 6).

## Run on Arch Linux

Install the Qt for Python package:

```bash
sudo pacman -S pyside6
```

From the repository root, start the desktop:

```bash
python native/main.py
```

The current prototype includes a full-screen desktop, top status panel, clock, dock, application menu, a real home-directory file browser, settings window, and About window.

## Notes

- This is a desktop shell running on top of Linux, not a new kernel or standalone distribution.
- The old HTML prototype is intentionally kept in the repository and is not used by this native edition.
- Exit the prototype with the application menu, or press `Ctrl+Alt+Q` after that shortcut is added in a later iteration.
- Test it inside the existing KDE session first. Do not replace the display manager or remove KDE while the shell is still experimental.
