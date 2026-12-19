from pathlib import Path
from zipfile import ZipFile

with ZipFile("MyWord-web.zip") as archive:
    files = {f.filename: archive.read(f) for f in archive.infolist()
             if not f.is_dir()}

for name in ("MyWord-Setup-x64.exe", "MyWord-Android.apk"):
    files["downloads/" + name] = Path(name).read_bytes()

def replace_once(name, old, new):
    data = files[name]
    if data.count(old.encode()) != 1:
        raise ValueError(f"Expected one copy of {old!r} in {name}")
    files[name] = data.replace(old.encode(), new.encode())

replace_once("index.html", "app.js?v=studio2", "app.js?v=installers12")
replace_once("app.js", "No installer download is needed.",
             "Or download MyWord 1.2 below.")
replace_once("app.js", "p.append(browserInstall);", """p.append(browserInstall);
  for (const [file, label] of [
    ["MyWord-Setup-x64.exe", "Windows x64 · EXE · Unsigned"],
    ["MyWord-Android.apk", "Android 8+ · APK · Signed by MyWord"]
  ]) {
    const link = node("a", label, "choice");
    link.href = "./downloads/" + file;
    link.download = file;
    p.append(link);
  }""")

root = Path("public").resolve()
for name, data in files.items():
    target = (root / name).resolve()
    if root not in target.parents:
        raise ValueError(f"Unsafe output path: {name}")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes(data)
