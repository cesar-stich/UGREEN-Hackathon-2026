"""Blur vehicle brand badges (third-party trademarks) in four dataset photos, keeping EXIF."""
import sys
from PIL import Image, ImageFilter, ImageDraw

BASE = sys.argv[1]
JOBS = {
    # path: (quality, [boxes])
    "Caso-Linea47/A-Julio-Ramos/IMG-20261111-WA0016.jpg": (82, [(624, 372, 678, 418), (596, 434, 710, 468)]),
    "Caso-Linea47/B-Carlos-Huaman/IMG-20261121-WA0009.jpg": (82, [(748, 377, 822, 412)]),
    "Caso-Linea47/C-Pedro-Salas/20261126_064210.jpg": (92, [(828, 1346, 1026, 1416)]),
    "Caso-Linea47/C-Pedro-Salas/20261125_133512.jpg": (92, [(1408, 924, 1522, 1044)]),
}

def soft_blur(im, box, radius):
    x0, y0, x1, y1 = box
    pad = radius * 2
    X0, Y0, X1, Y1 = max(0, x0 - pad), max(0, y0 - pad), min(im.width, x1 + pad), min(im.height, y1 + pad)
    region = im.crop((X0, Y0, X1, Y1))
    blurred = region.filter(ImageFilter.GaussianBlur(radius))
    mask = Image.new("L", region.size, 0)
    ImageDraw.Draw(mask).rounded_rectangle((x0 - X0, y0 - Y0, x1 - X0, y1 - Y0), radius=6, fill=255)
    mask = mask.filter(ImageFilter.GaussianBlur(max(2, radius // 2)))
    region.paste(blurred, (0, 0), mask)
    im.paste(region, (X0, Y0))

for rel, (q, boxes) in JOBS.items():
    path = f"{BASE}/{rel}"
    src = Image.open(path)
    exif = src.info.get("exif")
    icc = src.info.get("icc_profile")
    im = src.convert("RGB")
    for b in boxes:
        r = max(5, int((b[3] - b[1]) / 4))
        soft_blur(im, b, r)
        soft_blur(im, b, r)  # second pass so lettering is not readable
    kw = {"quality": q, "optimize": True}
    if exif:
        kw["exif"] = exif
    if icc:
        kw["icc_profile"] = icc
    im.save(path, "JPEG", **kw)
    print("edited", rel, "exif" if exif else "no-exif")
