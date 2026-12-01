"""Synthetic evidence photos (prototype v2).

- erase company names / route signs with inpainting (looks like a clean surface, not a blur box),
- soft-edged blur for faces behind windshields,
- FICTIONAL licence plate overlay (auto-fit text),
- received-through-chat look (re-compressed, no EXIF) or member phone photo (EXIF, GPS),
- handwritten note on a torn notebook page, photographed on a concrete floor at night.
Every output carries a small "SYNTHETIC TEST" mark.
"""
import math, os, random
import numpy as np
import cv2
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageEnhance

HERE = os.path.dirname(os.path.abspath(__file__))
DEJAVU_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def _font(path, size):
    try:
        return ImageFont.truetype(path, size)
    except OSError:
        return ImageFont.load_default()


def _np(im):
    return np.asarray(im.convert("RGB")).copy()


def fractal_noise(h, w, rng, octaves=5, base=4):
    out = np.zeros((h, w), np.float32); amp = 1.0; tot = 0
    for o in range(octaves):
        gh, gw = base * 2 ** o, int(base * 2 ** o * w / h) + 1
        g = rng.standard_normal((gh, gw)).astype(np.float32)
        out += amp * cv2.resize(g, (w, h), interpolation=cv2.INTER_CUBIC)
        tot += amp; amp *= 0.55
    return out / tot


def erase_ink(im, box, thresh=38, dilate=3, radius=6, full=False, seed=0):
    """Inpaint text/graphics inside box so the surface looks clean."""
    a = _np(im)
    x0, y0, x1, y1 = box
    roi = a[y0:y1, x0:x1]
    if full:
        m = np.full(roi.shape[:2], 255, np.uint8)
    else:
        bg = cv2.medianBlur(roi, 31 if min(roi.shape[:2]) > 31 else 3)
        diff = np.abs(roi.astype(np.int16) - bg.astype(np.int16)).max(axis=2)
        m = (diff > thresh).astype(np.uint8) * 255
        m = cv2.dilate(m, np.ones((dilate * 2 + 1, dilate * 2 + 1), np.uint8))
    mask = np.zeros(a.shape[:2], np.uint8)
    mask[y0:y1, x0:x1] = m
    bgr = cv2.cvtColor(a, cv2.COLOR_RGB2BGR)
    out = cv2.inpaint(bgr, mask, radius, cv2.INPAINT_TELEA)
    out = cv2.cvtColor(out, cv2.COLOR_BGR2RGB).astype(np.float32)
    rng = np.random.default_rng(seed)
    noise = rng.normal(0, 4, out.shape).astype(np.float32)
    sel = mask[..., None] > 0
    out = np.where(sel, np.clip(out + noise, 0, 255), out)
    return Image.fromarray(out.astype(np.uint8))


def soft_blur(im, box, radius=8, feather=0.35):
    a = _np(im).astype(np.float32)
    x0, y0, x1, y1 = box
    k = int(radius * 3) | 1
    blurred = cv2.GaussianBlur(a, (k, k), radius)
    h, w = a.shape[:2]
    mask = np.zeros((h, w), np.float32)
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    rx, ry = (x1 - x0) / 2, (y1 - y0) / 2
    yy, xx = np.mgrid[0:h, 0:w]
    d = np.sqrt(((xx - cx) / max(rx, 1)) ** 2 + ((yy - cy) / max(ry, 1)) ** 2)
    mask = np.clip((1.0 + feather - d) / feather, 0, 1)[..., None]
    out = a * (1 - mask) + blurred * mask
    return Image.fromarray(np.clip(out, 0, 255).astype(np.uint8))


def perspective_coeffs(src, dst):
    m = []
    for (x, y), (u, v) in zip(dst, src):
        m.append([x, y, 1, 0, 0, 0, -u * x, -u * y])
        m.append([0, 0, 0, x, y, 1, -v * x, -v * y])
    A = np.array(m, dtype=float); B = np.array(src, dtype=float).reshape(8)
    return np.linalg.lstsq(A, B, rcond=None)[0].tolist()


def plate_image(text, w=520, h=260, band=(214, 236, 206)):
    p = Image.new("RGB", (w, h), (236, 236, 230))
    d = ImageDraw.Draw(p)
    d.rectangle([0, 0, w - 1, h - 1], outline=(40, 40, 40), width=8)
    d.rectangle([8, 8, w - 9, 62], fill=band)
    d.text((w // 2, 36), "PERÚ", font=_font(DEJAVU_B, 38), fill=(30, 30, 30), anchor="mm")
    size = 130
    while size > 40:
        f = _font(DEJAVU_B, size)
        if d.textlength(text, font=f) <= w * 0.88: break
        size -= 4
    d.text((w // 2, 162), text, font=f, fill=(15, 15, 15), anchor="mm")
    return p


def overlay_plate(im, quad, text):
    pl = plate_image(text); w, h = pl.size
    coeffs = perspective_coeffs([(0, 0), (w, 0), (w, h), (0, h)], quad)
    warped = pl.transform(im.size, Image.PERSPECTIVE, coeffs, Image.BICUBIC)
    mask = Image.new("L", (w, h), 255).transform(im.size, Image.PERSPECTIVE, coeffs, Image.BICUBIC)
    warped = ImageEnhance.Brightness(warped).enhance(0.84).filter(ImageFilter.GaussianBlur(0.8))
    im = im.copy(); im.paste(warped, (0, 0), mask.filter(ImageFilter.GaussianBlur(0.7)))
    return im


def motion_blur(im, k=5, angle=0.0):
    if k <= 1: return im
    kern = np.zeros((k, k), np.float32); kern[k // 2, :] = 1.0 / k
    M = cv2.getRotationMatrix2D((k / 2 - 0.5, k / 2 - 0.5), angle, 1.0)
    kern = cv2.warpAffine(kern, M, (k, k)); kern /= kern.sum()
    return Image.fromarray(cv2.filter2D(_np(im), -1, kern))


def sensor_noise(im, luma=3.0, chroma=2.0, seed=0):
    rng = np.random.default_rng(seed)
    a = _np(im).astype(np.float32)
    h, w = a.shape[:2]
    a += rng.normal(0, luma, (h, w, 1))
    a += rng.normal(0, chroma, (h, w, 3))
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))


def synthetic_mark(im, alpha=120):
    im = im.convert("RGBA")
    layer = Image.new("RGBA", im.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    f = _font(DEJAVU_B, max(12, im.size[0] // 60))
    txt = "SYNTHETIC TEST"
    tw, th = d.textbbox((0, 0), txt, font=f)[2:]
    x, y = im.size[0] - tw - 12, im.size[1] - th - 12
    d.rectangle([x - 5, y - 3, x + tw + 5, y + th + 5], fill=(0, 0, 0, alpha // 2))
    d.text((x, y), txt, font=f, fill=(255, 255, 255, min(255, alpha + 70)))
    return Image.alpha_composite(im, layer).convert("RGB")


def as_received(im, out_path, seed=1, rotate=-1.5, blur_k=3, quality=62, max_side=1600):
    rnd = random.Random(seed)
    w, h = im.size
    im = im.rotate(rotate, resample=Image.BICUBIC)
    cx, cy = int(w * 0.035), int(h * 0.035)
    im = im.crop((cx, cy, w - cx, h - cy))
    im = motion_blur(im, blur_k, rnd.uniform(-12, 12))
    im = sensor_noise(im, 2.5, 1.5, seed)
    s = max_side / max(im.size)
    if s < 1:
        im = im.resize((int(im.size[0] * s), int(im.size[1] * s)), Image.LANCZOS)
    im = synthetic_mark(im)
    im.save(out_path, "JPEG", quality=quality, subsampling=2, optimize=True)
    return out_path


def as_member_photo(im, out_path, when, make="samsung", model="SM-A146M", gps=None, quality=86, seed=2):
    im = synthetic_mark(im)
    exif = Image.Exif()
    exif[0x010F] = make; exif[0x0110] = model; exif[0x0131] = "A146MUBS4CXK1"; exif[0x0132] = when
    ifd = exif.get_ifd(0x8769)
    ifd[0x9003] = when; ifd[0x9004] = when; ifd[0x9010] = "-05:00"; ifd[0x9011] = "-05:00"
    ifd[0x8827] = 1600; ifd[0x9209] = 25  # ISO, flash fired
    if gps:
        lat, lon = gps
        g = exif.get_ifd(0x8825)

        def dms(v):
            v = abs(v); d = int(v); m = int((v - d) * 60); s = round(((v - d) * 60 - m) * 60, 2)
            return (float(d), float(m), float(s))
        g[1] = "S" if lat < 0 else "N"; g[2] = dms(lat); g[3] = "W" if lon < 0 else "E"; g[4] = dms(lon)
    im.save(out_path, "JPEG", quality=quality, exif=exif.tobytes())
    return out_path


# ---------------- handwritten note ----------------

def notebook_page(w, h, rng):
    shade = fractal_noise(h, w, rng, octaves=6, base=3)
    base = np.stack([np.full((h, w), 238.0), np.full((h, w), 236.0), np.full((h, w), 226.0)], -1)
    base *= (1 + 0.05 * shade)[..., None]
    img = Image.fromarray(np.clip(base, 0, 255).astype(np.uint8))
    d = ImageDraw.Draw(img)
    for y in range(170, h - 40, 62):
        d.line([(0, y), (w, y + rng.integers(-2, 3))], fill=(150, 180, 215), width=3)
    d.line([(150, 0), (150, h)], fill=(225, 120, 120), width=4)
    a = np.asarray(img).astype(np.float32)
    # creases from crumpling: random lines darker on one side, lighter on the other
    for _ in range(9):
        x0, y0 = rng.uniform(0, w), rng.uniform(0, h)
        ang = rng.uniform(0, math.pi); L = rng.uniform(0.4, 1.0) * max(w, h)
        dx, dy = math.cos(ang), math.sin(ang)
        yy, xx = np.mgrid[0:h, 0:w]
        dist = (xx - x0) * dy - (yy - y0) * dx
        along = (xx - x0) * dx + (yy - y0) * dy
        band = np.exp(-(dist / rng.uniform(4, 9)) ** 2) * (np.abs(along) < L / 2)
        a *= (1 - 0.07 * band * np.sign(dist + 1e-6)[...])[..., None]
    img = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
    # torn top edge (page ripped out of a notebook)
    mask = Image.new("L", (w, h), 255)
    md = ImageDraw.Draw(mask)
    pts = [(0, 0)]
    x = 0
    while x < w:
        pts.append((x, int(abs(rng.normal(0, 9)) + 6)))
        x += int(rng.uniform(8, 22))
    pts += [(w, 0)]
    md.polygon(pts, fill=0)
    return img, mask


def write_marker(page, lines, font_path, rng, margin=(185, 60), top=190, ink=(22, 24, 40)):
    w, h = page.size
    d = ImageDraw.Draw(page)
    avail = w - margin[0] - margin[1]
    y = top
    for line in lines:
        size = int(rng.uniform(96, 112))
        while size > 30:
            f = _font(font_path, size)
            if d.textlength(line, font=f) <= avail * rng.uniform(0.86, 0.98): break
            size -= 3
        layer = Image.new("L", (w, int(size * 1.8)), 0)
        ld = ImageDraw.Draw(layer)
        x = margin[0] + rng.uniform(-12, 18)
        for ch in line:
            cs = int(size * rng.uniform(0.93, 1.07))
            fc = _font(font_path, cs)
            ld.text((x, int(size * 0.3) + rng.integers(-3, 4)), ch, font=fc, fill=255)
            x += ld.textlength(ch, font=fc) * rng.uniform(0.96, 1.04)
        layer = layer.rotate(rng.uniform(-2.2, 1.6), resample=Image.BICUBIC, center=(margin[0], layer.size[1] // 2))
        layer = layer.filter(ImageFilter.MaxFilter(3)).filter(ImageFilter.GaussianBlur(1.1))  # marker bleed
        page.paste(Image.new("RGB", layer.size, ink), (0, y - int(size * 0.3)), layer)
        y += int(size * rng.uniform(1.55, 1.75))
    return page


def concrete_floor(W, H, rng):
    low = fractal_noise(H, W, rng, octaves=4, base=2)
    mid = fractal_noise(H, W, rng, octaves=8, base=6)
    g = 104 + 26 * low + 16 * mid
    grain = rng.normal(0, 9, (H, W)).astype(np.float32)
    g = g + cv2.GaussianBlur(grain, (3, 3), 0)
    speck = (rng.random((H, W)) < 0.006) * rng.normal(0, 55, (H, W))
    g = g + cv2.GaussianBlur(speck.astype(np.float32), (5, 5), 0) * 2
    stains = np.zeros((H, W), np.float32)
    for _ in range(14):
        cx, cy = rng.uniform(0, W), rng.uniform(0, H); r = rng.uniform(60, 380)
        cv2.circle(stains, (int(cx), int(cy)), int(r), float(rng.uniform(8, 26)), -1)
    stains = cv2.GaussianBlur(stains, (0, 0), 60)
    g = g - stains
    rgb = np.stack([g * 1.0, g * 0.96, g * 0.9], -1)
    gate_h = int(H * 0.2)
    xx = np.arange(W)
    ribs = 0.5 + 0.5 * np.sin(2 * np.pi * xx / 46.0)
    gate = (62 + 48 * ribs)[None, :].repeat(gate_h, 0)
    rust = fractal_noise(gate_h, W, rng, 6, 3)
    gate_rgb = np.stack([gate * (1.0 + 0.25 * rust), gate * (0.9 + 0.12 * rust), gate * 0.8], -1)
    rgb[:gate_h] = gate_rgb
    rgb[gate_h:gate_h + 18] *= 0.3
    return Image.fromarray(np.clip(rgb, 0, 255).astype(np.uint8))


def note_photo(lines, font_path, seed=3, W=3000, H=4000):
    rng = np.random.default_rng(seed)
    pw, ph = 1700, 2200
    page, tear = notebook_page(pw, ph, rng)
    page = write_marker(page, lines, font_path, rng)
    floor = concrete_floor(W, H, rng)
    # place the page: camera looking down at an angle, page slightly rotated
    ox, oy = int(W * 0.12), int(H * 0.30)
    sx, sy = 2100, 2650
    quad = [(ox + 230, oy + 60), (ox + sx - 170, oy + 140), (ox + sx + 90, oy + sy - 20), (ox - 70, oy + sy + 50)]
    coeffs = perspective_coeffs([(0, 0), (pw, 0), (pw, ph), (0, ph)], quad)
    warped = page.transform((W, H), Image.PERSPECTIVE, coeffs, Image.BICUBIC)
    mask = tear.transform((W, H), Image.PERSPECTIVE, coeffs, Image.BICUBIC)
    shadow = mask.filter(ImageFilter.GaussianBlur(18))
    floor.paste((15, 15, 15), (14, 20), shadow.point(lambda v: int(v * 0.55)))
    floor.paste(warped, (0, 0), mask)
    a = np.asarray(floor).astype(np.float32)
    yy, xx = np.mgrid[0:H, 0:W]
    r = np.sqrt(((xx - W * 0.5) / W) ** 2 + ((yy - H * 0.55) / H) ** 2)
    a *= np.clip(1.3 - 1.9 * r, 0.18, 1.2)[..., None]   # phone flash falloff
    img = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
    img = motion_blur(img, 5, rng.uniform(0, 180))       # hand shake
    img = sensor_noise(img, 6.0, 4.0, seed)              # night ISO noise
    return img
