"""Contact sheet of every file in the test set (review aid, not uploaded to the NAS).
Usage: python3 contact_sheet.py <datos-prueba folder>"""
import csv, os, subprocess, sys, tempfile
from PIL import Image, ImageDraw, ImageFont

ROOT = sys.argv[1]
DS = os.path.join(ROOT, "dataset")
rows = list(csv.DictReader(open(os.path.join(ROOT, "manifiesto.csv"), encoding="utf-8")))
COLS, TW, TH, PAD, LAB = 8, 310, 310, 20, 52
F = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
f_lab, f_ph, f_ph2, f_title = ImageFont.truetype(F, 15), ImageFont.truetype(FB, 20), ImageFont.truetype(F, 16), ImageFont.truetype(FB, 30)
n = len(rows)
nrows = (n + COLS - 1) // COLS
W = COLS * (TW + PAD) + PAD
H = 70 + nrows * (TH + LAB + PAD)
sheet = Image.new("RGB", (W, H), "white")
d = ImageDraw.Draw(sheet)
d.text((PAD, 18), f"Dataset Línea 47 (sintético) - {n} archivos - Caso-Linea47 / Intercambio / Nuevos - SYNTHETIC TEST", font=f_title, fill="black")

def placeholder(title, sub):
    im = Image.new("RGB", (TW, TH), (236, 240, 241))
    dd = ImageDraw.Draw(im)
    for txt, font, y in ((title, f_ph, TH // 2 - 24), (sub, f_ph2, TH // 2 + 8)):
        w = dd.textlength(txt, font=font)
        dd.text(((TW - w) / 2, y), txt, font=font, fill=(60, 70, 75))
    return im

for k, r in enumerate(rows):
    path = os.path.join(DS, r["ruta"])
    kb = f"{int(r['bytes']) // 1024} KB"
    name = os.path.basename(path)
    if r["tipo"] in ("image", "screenshot", "photo"):
        im = Image.open(path).convert("RGB")
        im.thumbnail((TW, TH))
    elif r["tipo"] == "video":
        with tempfile.TemporaryDirectory() as t:
            fr = os.path.join(t, "f.jpg")
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", "2", "-i", path, "-frames:v", "1", fr], check=True)
            im = Image.open(fr).convert("RGB")
        im.thumbnail((TW, TH))
        dd = ImageDraw.Draw(im)
        dd.rectangle((0, 0, 82, 26), fill="black"); dd.text((8, 3), "VIDEO", font=f_ph2, fill="white")
    elif r["tipo"] == "audio":
        im = placeholder("MEMO DE VOZ" if name.startswith("Voz") else "NOTA DE VOZ", kb)
    elif r["tipo"] == "pdf":
        im = placeholder("ACTA PDF", kb)
    elif name.endswith(".md"):
        im = placeholder("INDICADORES", kb)
    else:
        im = placeholder("CHAT/TEXTO" if name.startswith("Chat") else "RUTA", kb)
    cx, cy = PAD + (k % COLS) * (TW + PAD), 70 + (k // COLS) * (TH + LAB + PAD)
    sheet.paste(im, (cx + (TW - im.width) // 2, cy + (TH - im.height) // 2))
    folder = os.path.dirname(r["ruta"]).replace("Caso-Linea47/", "").replace("Caso-Linea47", "") or "Caso-Linea47"
    label = name if len(name) <= 34 else "…" + name[-33:]
    d.text((cx, cy + TH + 4), folder, font=f_lab, fill=(90, 90, 90))
    d.text((cx, cy + TH + 24), label, font=f_lab, fill="black")
out = os.path.join(ROOT, "hoja-de-contactos.jpg")
sheet.save(out, quality=82, optimize=True)
print(out, sheet.size, os.path.getsize(out) // 1024, "KB")
