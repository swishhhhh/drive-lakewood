"""Rebuild the Drive Lakewood offline install zip."""

import os
import zipfile

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "..", ".."))
OUT = os.path.join(os.path.dirname(ROOT), "DriveLakewood-offline.zip")
SKIP_NAMES = {"_peek.py", "_fetch_offline.py"}
SKIP_DIRS = {"__pycache__", ".cursor", ".git"}
SKIP_SUFFIXES = {".pyc", ".zip"}


def should_skip_file(name):
    if name in SKIP_NAMES:
        return True
    return any(name.endswith(suffix) for suffix in SKIP_SUFFIXES)


def main():
    if not os.path.isfile(os.path.join(ROOT, "Drive Lakewood.html")):
        raise SystemExit(f"Drive Lakewood.html not found in {ROOT}")

    if os.path.exists(OUT):
        os.remove(OUT)

    count = 0
    with zipfile.ZipFile(OUT, "w", compression=zipfile.ZIP_DEFLATED) as archive:
        for dirpath, dirnames, filenames in os.walk(ROOT):
            dirnames[:] = [name for name in dirnames if name not in SKIP_DIRS]
            for name in filenames:
                if should_skip_file(name):
                    continue
                full = os.path.join(dirpath, name)
                rel = os.path.relpath(full, os.path.dirname(ROOT))
                archive.write(full, rel)
                count += 1

    with zipfile.ZipFile(OUT) as archive:
        bad = archive.testzip()
        if bad:
            raise SystemExit(f"Zip is corrupt at {bad}")
        names = [name.replace("\\", "/") for name in archive.namelist()]

    required = [
        "DriveLakewood/Drive Lakewood.html",
        "DriveLakewood/play.bat",
        "DriveLakewood/start_server.py",
        "DriveLakewood/map.json",
        "DriveLakewood/street.json",
        "DriveLakewood/hills.png",
        "DriveLakewood/air/index.json",
        "DriveLakewood/tex/sky.hdr",
        "DriveLakewood/Drive Lakewood_files/main.js.download",
        "DriveLakewood/Drive Lakewood_files/hills.js.download",
    ]
    missing = [name for name in required if name not in names]
    if missing:
        raise SystemExit("Zip is missing: " + ", ".join(missing))

    print(f"wrote {OUT}")
    print(f"files {count}")
    print(f"bytes {os.path.getsize(OUT)}")


if __name__ == "__main__":
    main()
