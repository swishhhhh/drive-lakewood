import os, re
root = r"c:\Users\zsalz\Downloads\DriveLakewood"
jsdir = os.path.join(root, "Drive Lakewood_files")
html = open(os.path.join(root, "Drive Lakewood.html"), encoding="utf-8").read()
ids = set(re.findall(r'id="([^"]+)"', html))
needed = set()
for name in os.listdir(jsdir):
    if not name.endswith(".download"):
        continue
    text = open(os.path.join(jsdir, name), encoding="utf-8", errors="replace").read()
    needed.update(re.findall(r"\$\('([A-Za-z0-9_-]+)'\)", text))
    needed.update(re.findall(r'getElementById\("([A-Za-z0-9_-]+)"\)', text))
    needed.update(re.findall(r"getElementById\('([A-Za-z0-9_-]+)'\)", text))
missing = sorted(needed - ids)
print("missing", len(missing))
for m in missing:
    print(m)
