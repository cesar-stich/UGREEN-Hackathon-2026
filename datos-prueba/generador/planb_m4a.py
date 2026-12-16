"""Plan B packages: same case, with every WhatsApp voice note (.opus) converted to AAC .m4a, for a NAS that rejects .opus."""
import os, shutil, subprocess, sys, hashlib, zipfile
ROOT = sys.argv[1]
DS = os.path.join(ROOT, "dataset")
TMP = os.path.join(sys.argv[2], "planb")
shutil.rmtree(TMP, ignore_errors=True)
os.makedirs(TMP)
out_lines = []
for top in ["Caso-Linea47", "Nuevos"]:
    shutil.copytree(os.path.join(DS, top), os.path.join(TMP, top), copy_function=shutil.copy2)
    if top == "Caso-Linea47":
        os.makedirs(os.path.join(TMP, top, "F-Nuevo-Ingreso"), exist_ok=True)
    for d, _, files in os.walk(os.path.join(TMP, top)):
        for f in files:
            if not f.endswith(".opus"):
                continue
            src = os.path.join(d, f)
            dst = src[:-5] + ".m4a"
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, "-map_metadata", "-1", "-fflags", "+bitexact",
                            "-flags:a", "+bitexact", "-c:a", "aac", "-b:a", "64k", "-ac", "1", "-ar", "48000", dst], check=True)
            st = os.stat(src)
            os.remove(src)
            os.utime(dst, (st.st_atime, st.st_mtime))
            out_lines.append((os.path.relpath(dst, TMP), hashlib.sha256(open(dst, "rb").read()).hexdigest()))
    for d, _, files in os.walk(os.path.join(TMP, top), topdown=False):
        ts = [os.path.getmtime(os.path.join(d, x)) for x in os.listdir(d)]
        if ts:
            os.utime(d, (max(ts), max(ts)))
env = dict(os.environ, TZ="America/Lima")
for top in ["Caso-Linea47", "Nuevos"]:
    out = os.path.join(ROOT, "paquetes", f"{top}-planB-m4a.zip")
    if os.path.exists(out):
        os.remove(out)
    subprocess.run(["zip", "-q", "-r", "-9", out, top], cwd=TMP, env=env, check=True)
    print(out, os.path.getsize(out))
for p, h in sorted(out_lines):
    print(h, p)
