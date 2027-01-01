---
name: package-drive-lakewood
description: Rebuild the Drive Lakewood offline install zip from the current game folder. Use when the user asks to package, repackage, zip, or prepare Drive Lakewood for another machine.
---

# Package Drive Lakewood

Rebuild `DriveLakewood-offline.zip` from the current project files after the user edits the game.

## When to use

- "repackage"
- "package up everything"
- "zip it again"
- "prepare this for another machine"

## Steps

1. From the Drive Lakewood project root, run:

```bash
python .cursor/skills/package-drive-lakewood/scripts/package.py
```

2. Confirm the script printed the zip path, file count, and byte size.
3. Tell the user the zip is at `C:\Users\zsalz\Downloads\DriveLakewood-offline.zip`.
4. Mention any files changed since the previous zip if that is easy to see from timestamps.

## What the zip includes

Include the current game folder contents needed to run offline or on the LAN:

- `Drive Lakewood.html`
- `Drive Lakewood_files/`
- `air/`, `tex/`, `hills.png`, and the map JSON files (`map.json`, `chunks*.json`, `street.json`, and the rest)
- launchers: `play.bat`, `start_server.py`, `start_server.bat`, `start_lan.bat`, and `stop_servers.bat` if present

Leave out `_peek.py`, `_fetch_offline.py`, `__pycache__/`, `.cursor/`, and zip files.

## Install notes for the other machine

1. Unzip to get a `DriveLakewood` folder.
2. Python 3 must be installed.
3. Local play: `play.bat`
4. Same-network play: `start_lan.bat`
