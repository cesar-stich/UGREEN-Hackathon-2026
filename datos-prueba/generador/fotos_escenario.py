"""Scenario-specific photo builders for the Linea 47 dataset (all synthetic, see LEEME.md)."""
import os
from PIL import Image
import photos as P

BASE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets", "fotos-base")
MARKER = os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets", "fuentes", "PermanentMarker-Regular.ttf")


def _open(name):
    return Image.open(os.path.join(BASE, name)).convert("RGB")


def combi_A():
    """Member A's combi T3Z-847 (base: CC0 'Ruta 8720 hacia el norte')."""
    im = _open("bus_8720.jpg")
    for box, t in [((426, 176, 672, 214), 40), ((580, 328, 720, 360), 35),
                   ((328, 340, 398, 380), 35), ((732, 316, 782, 354), 35), ((135, 290, 300, 350), 22)]:
        im = P.erase_ink(im, box, thresh=t)
    im = P.paint_sign(im, (455, 137, 636, 176), "COLLIQUE - CERCADO", (232, 196, 46), seed=1)
    im = P.paint_sign(im, (480, 338, 554, 372), "47", (236, 200, 40), seed=2)
    im = P.soft_blur(im, (414, 205, 748, 300), 6)
    im = P.soft_blur(im, (222, 192, 312, 302), 7)
    return P.overlay_plate(im, [(673, 497), (738, 492), (740, 537), (675, 541)], "T3Z-847")


def coaster_C():
    """Member C's coaster B7Q-302 (base: CC0 'Ruta 8214 Salvador S.A.C. Toyota Coaster'), identifiers erased."""
    im = _open("coaster_8214.jpg")
    for box, t in [((58, 278, 268, 308), 35), ((178, 358, 238, 392), 35)]:
        im = P.erase_ink(im, box, thresh=t)
    im = P.paint_sign(im, (588, 76, 862, 124), "COLLIQUE - CERCADO", (236, 196, 52), fg=(150, 30, 30), behind_glass=0.25, seed=3)
    im = P.paint_sign(im, (757, 307, 915, 360), "LÍNEA 47", (222, 104, 58), fg=(25, 40, 110), seed=4)
    im = P.paint_sign(im, (657, 365, 716, 410), "47", (238, 204, 44), seed=5)
    im = P.soft_blur(im, (905, 165, 960, 250), 8)
    return P.overlay_plate(im, [(680, 490), (745, 487), (747, 529), (682, 533)], "B7Q-302")


def depot_photo():
    """B7: the depot yard with C's coaster, sent to B by the gang."""
    return coaster_C()


def windshield_shot():
    """C6: close photo of C's windshield after the shooting (own photo)."""
    im = coaster_C().crop((560, 40, 940, 560))
    im = P.upscale(im, 3.6)
    centers = [(470, 430), (800, 560), (1060, 330)]
    return P.windshield_impacts(im, centers, radius=150, seed=6)


def body_shot():
    """C7: bullet holes in the side panels and door of C's coaster (own photo)."""
    im = coaster_C().crop((250, 90, 620, 470))
    im = P.upscale(im, 3.6)
    holes = [(470, 820), (610, 900), (700, 760), (1050, 980), (1110, 840)]
    return P.body_holes(im, holes, size=11, seed=7)


def combi_B_tape():
    """C9: Member B's combi C2M-519 stopped on the road after the killing, warning tape, no people."""
    im = _open("combi_8718.jpg")
    for box, t in [((620, 392, 775, 420), 30), ((575, 280, 690, 335), 40),
                   ((290, 385, 360, 425), 30), ((70, 310, 240, 390), 22), ((780, 370, 845, 412), 30)]:
        im = P.erase_ink(im, box, thresh=t)
    im = P.paint_sign(im, (420, 125, 676, 182), "COLLIQUE - CERCADO", (238, 236, 228), fg=(30, 30, 90), seed=6)
    im = P.paint_sign(im, (480, 388, 580, 432), "47", (236, 120, 80), seed=7)
    im = P.soft_blur(im, (385, 190, 815, 365), 9)       # nobody visible inside
    im = P.soft_blur(im, (0, 220, 50, 400), 8)          # mototaxi at the left edge
    im = P.overlay_plate(im, [(713, 594), (800, 589), (803, 650), (716, 655)], "C2M-519")
    im = P.upscale(im, 2.0)
    im = P.add_tape(im, (-20, 1180), (1940, 1060), height=58, sag=40, seed=1)
    im = P.add_tape(im, (-20, 1420), (1940, 1380), height=60, sag=30, seed=2)
    return im


def street_B():
    """B4: night photo of B's street (base: CC BY-SA 4.0 'Calle desolada de San Juan de Lurigancho')."""
    im = _open("calle_sjl_noche.jpg")
    im = P.erase_ink(im, (345, 222, 450, 298), thresh=30)
    im = P.soft_blur(im, (30, 322, 118, 480), 16, feather=0.25)
    im = P.soft_blur(im, (104, 345, 436, 532), 18, feather=0.2)
    return P.soft_blur(im, (812, 385, 866, 470), 8)


def house_D():
    """D4: D's house (base: CC BY-SA 4.0 'Casa en construccion'), workers blurred."""
    im = _open("casa_construccion.jpg")
    for box in [(380, 218, 462, 288), (262, 420, 318, 515), (372, 410, 445, 525), (520, 425, 560, 470)]:
        im = P.soft_blur(im, box, 9)
    return im


def bus_burning():
    """B6 and C2: the gang's photo of unit 12 on fire (base: CC0 'Buses quemados dentro del caos. en Cali'), people cropped out."""
    return _open("bus_ardiendo_cali.jpg").crop((0, 0, 600, 428))


def bus_burned_morning():
    """G6: the owner's own photo of the burned unit the next morning (base: CC0 Transantiago bus under a bridge)."""
    im = _open("bus_calcinado_puente.jpg")
    for box in [(330, 70, 470, 108), (440, 38, 670, 98), (700, 0, 900, 48), (350, 128, 430, 165), (800, 10, 960, 40)]:
        im = P.erase_ink(im, box, thresh=28)
    im = P.erase_ink(im, (646, 226, 692, 264), full=True, radius=6)
    im = P.soft_blur(im, (22, 250, 70, 325), 8)
    return P.upscale(im, 2.0)


def note_B(lines):
    return P.note_photo(lines, MARKER, seed=12)


def letter_G(lines, bold=()):
    page = P.printed_letter(lines, seed=3, font_size=40, bold_lines=bold)
    return P.letter_photo(page, seed=8)
