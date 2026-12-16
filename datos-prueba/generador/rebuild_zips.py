"""Restore Lima file times from the manifest, refresh sizes and SHA-256 in the manifest, rebuild the NAS ZIPs."""
import csv, hashlib, os, subprocess, sys, datetime, zipfile
ROOT = sys.argv[1]                      # .../datos-prueba
DS = os.path.join(ROOT, "dataset")
LIMA = datetime.timezone(datetime.timedelta(hours=-5))
man = os.path.join(ROOT, "manifiesto.csv")
rows = list(csv.DictReader(open(man, encoding="utf-8")))
# git does not keep empty folders: recreate the empty member folder used by test T7
os.makedirs(os.path.join(DS, "Caso-Linea47", "F-Nuevo-Ingreso"), exist_ok=True)
changed = []
for r in rows:
    p = os.path.join(DS, r["ruta"])
    data = open(p, "rb").read()
    h = hashlib.sha256(data).hexdigest()
    if h != r["sha256"] or str(len(data)) != r["bytes"]:
        changed.append((r["ruta"], r["sha256"][:12], h[:12]))
    r["sha256"], r["bytes"] = h, str(len(data))
    t = datetime.datetime.strptime(r["fecha_lima"], "%Y-%m-%d %H:%M:%S").replace(tzinfo=LIMA).timestamp()
    os.utime(p, (t, t))
with open(man, "w", encoding="utf-8", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0].keys()), lineterminator="\n")
    w.writeheader(); w.writerows(rows)
print("changed files:"); [print("  ", *c) for c in changed]
# directories: set to the newest file time inside, so they do not show the copy day either
for d, _, files in os.walk(DS, topdown=False):
    ts = [os.path.getmtime(os.path.join(d, x)) for x in files] + [os.path.getmtime(os.path.join(d, x)) for x in os.listdir(d) if os.path.isdir(os.path.join(d, x))]
    if ts:
        os.utime(d, (max(ts), max(ts)))
    elif d.endswith("F-Nuevo-Ingreso"):
        t = datetime.datetime(2026, 11, 26, 8, 0, tzinfo=LIMA).timestamp()   # created for a new hire
        os.utime(d, (t, t))
env = dict(os.environ, TZ="America/Lima")
for top in ["Caso-Linea47", "Intercambio", "Nuevos"]:
    out = os.path.join(ROOT, "paquetes", f"{top}.zip")
    if os.path.exists(out):
        os.remove(out)
    subprocess.run(["zip", "-q", "-r", "-9", out, top], cwd=DS, env=env, check=True)
    zf = zipfile.ZipFile(out)
    n = sum(1 for i in zf.infolist() if not i.is_dir())
    print(f"{top}.zip: {n} files, {os.path.getsize(out)} bytes")
