"""Builds the Round 1 proposal PDF. Usage: python3 build.py [--entrant "Full Name"]"""
import argparse, os, subprocess, tempfile
from reportlab.lib.pagesizes import letter
from reportlab.lib.units import inch
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_LEFT
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas
from reportlab.platypus import (SimpleDocTemplate, Paragraph, Spacer, Image,
                                KeepTogether, PageBreak)
from answers import ANSWERS

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "Extortion-Case-Hub_Round1-Proposal.pdf")
F = "/usr/share/fonts/truetype/liberation/LiberationSans-"
pdfmetrics.registerFont(TTFont("LS", F + "Regular.ttf"))
pdfmetrics.registerFont(TTFont("LS-B", F + "Bold.ttf"))
pdfmetrics.registerFont(TTFont("LS-I", F + "Italic.ttf"))
pdfmetrics.registerFontFamily("LS", normal="LS", bold="LS-B", italic="LS-I", boldItalic="LS-B")

INK = colors.HexColor("#16202E")
MUTED = colors.HexColor("#5B6676")
LINE = colors.HexColor("#C9D1DB")
PANEL = colors.HexColor("#F3F5F8")
TEAL = colors.HexColor("#0B6E78")
TEAL_L = colors.HexColor("#DDEFF1")
RED = colors.HexColor("#B4372B")
RED_L = colors.HexColor("#F7E1DE")
AMBER = colors.HexColor("#A86A00")
WHITE = colors.white


def box(c, x, y, w, h, fill=WHITE, stroke=LINE, r=5, lw=0.8):
    c.setLineWidth(lw); c.setStrokeColor(stroke); c.setFillColor(fill)
    c.roundRect(x, y, w, h, r, stroke=1, fill=1)


def text(c, x, y, s, size=8, font="LS", color=INK, align="l"):
    c.setFont(font, size); c.setFillColor(color)
    {"l": c.drawString, "c": c.drawCentredString, "r": c.drawRightString}[align](x, y, s)


def arrow(c, x1, y1, x2, y2, color=TEAL, lw=1.4):
    import math
    c.setStrokeColor(color); c.setFillColor(color); c.setLineWidth(lw)
    c.line(x1, y1, x2, y2)
    a = math.atan2(y2 - y1, x2 - x1); L = 6
    p = c.beginPath(); p.moveTo(x2, y2)
    p.lineTo(x2 - L * math.cos(a - 0.45), y2 - L * math.sin(a - 0.45))
    p.lineTo(x2 - L * math.cos(a + 0.45), y2 - L * math.sin(a + 0.45)); p.close()
    c.drawPath(p, stroke=0, fill=1)


def fig_flow(path):
    W, H = 7.0 * inch, 2.75 * inch
    c = canvas.Canvas(path, pagesize=(W, H))
    # column 1: members
    x1, w1 = 0, 1.62 * inch
    box(c, x1, 34, w1, H - 34, fill=PANEL)
    text(c, x1 + 8, H - 16, "Drivers and fare collectors", 8, "LS-B")
    text(c, x1 + 8, H - 28, "already on their phones", 6.5, "LS", MUTED)
    items = ["WhatsApp voice notes", "Chat screenshots", "Photos and notes received",
             "Payment captures", "Exported chats", "Voice memo after a call"]
    for i, s in enumerate(items):
        yy = H - 50 - i * 19.5
        box(c, x1 + 8, yy - 5, w1 - 16, 16, r=3)
        text(c, x1 + 14, yy, s, 7.2)
    # arrow 1
    ax = x1 + w1
    arrow(c, ax + 4, H / 2 + 14, ax + 46, H / 2 + 14)
    text(c, ax + 24, H / 2 + 34, "phone backup", 6.2, "LS", TEAL, "c")
    text(c, ax + 24, H / 2 + 25, "over depot Wi-Fi", 6.2, "LS", TEAL, "c")
    # column 2: NAS
    x2, w2 = ax + 50, 2.4 * inch
    box(c, x2, 34, w2, H - 34, fill=WHITE, stroke=TEAL, lw=1.3)
    text(c, x2 + 8, H - 16, "Company UGREEN AI NAS", 8.5, "LS-B", TEAL)
    text(c, x2 + 8, H - 28, "local AI model, private folder per member", 6.5, "LS", MUTED)
    box(c, x2 + 8, H - 54, w2 - 16, 18, fill=TEAL_L, stroke=TEAL_L, r=3)
    text(c, x2 + w2 / 2, H - 48, "The Skill delegates to five NAS experts", 7, "LS-B", TEAL, "c")
    experts = [("file-agent", "inventory, duplicates, SHA-256"),
               ("photo-agent", "OCR, neutral image description"),
               ("knowledge-agent", "Spanish transcription, save"),
               ("document-agent", "chat extraction, formal draft"),
               ("security-monitor-agent", "cameras (optional)")]
    for i, (a, d) in enumerate(experts):
        yy = H - 73 - i * 19.5
        box(c, x2 + 8, yy - 6, w2 - 16, 17, fill=PANEL, r=3)
        text(c, x2 + 14, yy, a, 7, "LS-B")
        text(c, x2 + w2 - 14, yy, d, 6.4, "LS", MUTED, "r")
    # arrow 2
    bx = x2 + w2
    arrow(c, bx + 4, H / 2 + 14, bx + 26, H / 2 + 14)
    # column 3: outputs
    x3 = bx + 30; w3 = W - x3 - 0.5
    box(c, x3, 34, w3, H - 34, fill=PANEL)
    text(c, x3 + 8, H - 16, "Hash-verified outputs", 8.5, "LS-B")
    outs = [("Driver report", ["timeline, verbatim threats,", "indicators, evidence index"]),
            ("Company report", ["cross-member matches, escalation,", "cupos paid, route segments"]),
            ("Indicator file", ["anonymized; other companies", "cross-check it on their NAS"])]
    for i, (t, ls) in enumerate(outs):
        yy = H - 54 - i * 42
        box(c, x3 + 8, yy - 19, w3 - 16, 38, r=3)
        text(c, x3 + 14, yy + 8, t, 7.6, "LS-B", TEAL)
        for j, l in enumerate(ls):
            text(c, x3 + 14, yy - 2 - j * 8.5, l, 6.4, "LS", MUTED)
    # footer strip
    box(c, 0, 0, W, 26, fill=INK, stroke=INK, r=4)
    text(c, W / 2, 9, "Nothing leaves the NAS. The Skill reports verifiable coincidences; "
                      "people decide what to hand to the police or to other companies.",
         7.4, "LS-B", WHITE, "c")
    c.showPage(); c.save(); return W, H


def fig_report(path):
    W, H = 7.0 * inch, 3.2 * inch
    c = canvas.Canvas(path, pagesize=(W, H))
    box(c, 0.5, 0.5, W - 1, H - 1, fill=WHITE)
    text(c, 12, H - 18, "Company report, Line 47", 9.5, "LS-B")
    text(c, W - 12, H - 18, "SYNTHETIC ILLUSTRATION, NOT A DEVICE OUTPUT", 6.5, "LS-B", AMBER, "r")
    c.setStrokeColor(LINE); c.setLineWidth(0.6); c.line(12, H - 26, W - 12, H - 26)
    # stat tiles
    tiles = [("33 files", "5 member folders"), ("16", "incidents"), ("8 / 2", "phone numbers / collection accounts"),
             ("S/ 420", "cupos paid, 3 readable captures")]
    tw = (W - 24 - 3 * 8) / 4
    for i, (v, l) in enumerate(tiles):
        x = 12 + i * (tw + 8)
        box(c, x, H - 68, tw, 34, fill=PANEL, stroke=PANEL, r=4)
        text(c, x + 8, H - 49, v, 11, "LS-B")
        text(c, x + 8, H - 61, l, 6.2, "LS", MUTED)
    # match map
    mx, my, mw, mh = 12, 12, 3.25 * inch, H - 92
    box(c, mx, my, mw, mh, r=4)
    text(c, mx + 8, my + mh - 14, "Cross-member matches", 8, "LS-B")
    nodes = {"A": (mx + 42, my + 74), "B": (mx + 122, my + 74), "C": (mx + 202, my + 74),
             "D": (mx + 62, my + 24), "E": (mx + 162, my + 24)}
    c.setStrokeColor(RED); c.setLineWidth(2.2)
    c.line(nodes["A"][0] + 12, nodes["A"][1], nodes["B"][0] - 12, nodes["B"][1])
    c.line(nodes["B"][0] + 12, nodes["B"][1], nodes["C"][0] - 12, nodes["C"][1])
    text(c, (nodes["A"][0] + nodes["B"][0]) / 2, nodes["A"][1] + 19, "same collection", 6.2, "LS-B", RED, "c")
    text(c, (nodes["A"][0] + nodes["B"][0]) / 2, nodes["A"][1] + 11, "account", 6.2, "LS-B", RED, "c")
    text(c, (nodes["B"][0] + nodes["C"][0]) / 2, nodes["B"][1] + 19, "identical file", 6.2, "LS-B", RED, "c")
    text(c, (nodes["B"][0] + nodes["C"][0]) / 2, nodes["B"][1] + 11, "(same SHA-256)", 6.2, "LS-B", RED, "c")
    for k, (x, y) in nodes.items():
        linked = k in "ABC"
        c.setFillColor(RED_L if linked else PANEL); c.setStrokeColor(RED if linked else LINE)
        c.setLineWidth(1.2); c.circle(x, y, 12, stroke=1, fill=1)
        text(c, x, y - 3, k, 9, "LS-B", RED if linked else MUTED, "c")
    text(c, nodes["D"][0] + 17, nodes["D"][1] - 3, "no match", 6.2, "LS", MUTED)
    text(c, nodes["E"][0] + 17, nodes["E"][1] - 3, "no match", 6.2, "LS", MUTED)
    text(c, mx + 8, my + mh - 25, "Different phone numbers in every case", 6.4, "LS", MUTED)
    # right panel: route + escalation
    rx = mx + mw + 8; rw = W - rx - 12
    rh1 = 58
    box(c, rx, my + mh - rh1, rw, rh1, r=4)
    text(c, rx + 8, my + mh - 14, "Incidents per route segment", 8, "LS-B")
    stops = ["11", "12", "13", "14", "15"]
    sx0, sx1, sy = rx + 22, rx + rw - 22, my + mh - 38
    c.setStrokeColor(LINE); c.setLineWidth(3); c.line(sx0, sy, sx1, sy)
    step = (sx1 - sx0) / (len(stops) - 1)
    c.setStrokeColor(RED); c.setLineWidth(5); c.line(sx0 + step, sy, sx0 + 2 * step, sy)
    for i, s in enumerate(stops):
        x = sx0 + i * step
        c.setFillColor(WHITE); c.setStrokeColor(INK); c.setLineWidth(1); c.circle(x, sy, 4, stroke=1, fill=1)
        text(c, x, sy - 14, "Stop " + s, 6, "LS", MUTED, "c")
    text(c, sx0 + 1.5 * step, sy + 8, "4 of 7 located incidents", 6.4, "LS-B", RED, "c")
    # escalation board
    eh = mh - rh1 - 6
    box(c, rx, my, rw, eh, r=4)
    text(c, rx + 8, my + eh - 14, "Escalation board (each level cites its evidence)", 8, "LS-B")
    rows = [("Member B", 4, "note left at the depot gate"), ("Member A", 3, "voice note: threat to burn the bus"),
            ("Member C", 3, "received photo of ammunition"), ("Members D, E", 1, "demand only")]
    for i, (m, lv, why) in enumerate(rows):
        yy = my + eh - 31 - i * 13
        text(c, rx + 8, yy, m, 6.6, "LS-B")
        for k in range(4):
            c.setFillColor(RED if k < lv else colors.HexColor("#E3E7EC")); c.setStrokeColor(WHITE)
            c.rect(rx + 62 + k * 9, yy - 1.5, 7.5, 7, stroke=0, fill=1)
        text(c, rx + 104, yy, why, 6.2, "LS", MUTED)
    c.showPage(); c.save(); return W, H


def rasterize(pdf, dpi=240):
    base = pdf[:-4]
    subprocess.run(["pdftoppm", "-r", str(dpi), "-png", "-singlefile", pdf, base], check=True)
    return base + ".png"


def build(entrant):
    tmp = tempfile.mkdtemp()
    w1, h1 = fig_flow(os.path.join(tmp, "fig1.pdf")); p1 = rasterize(os.path.join(tmp, "fig1.pdf"))
    w2, h2 = fig_report(os.path.join(tmp, "fig2.pdf")); p2 = rasterize(os.path.join(tmp, "fig2.pdf"))

    st = lambda name, **kw: ParagraphStyle(name, fontName=kw.pop("fontName", "LS"), textColor=kw.pop("textColor", INK),
                                           alignment=TA_LEFT, **kw)
    title = st("title", fontName="LS-B", fontSize=22, leading=26)
    sub = st("sub", fontSize=10.5, leading=14, textColor=MUTED)
    meta = st("meta", fontSize=8.5, leading=12, textColor=MUTED)
    q = st("q", fontName="LS-B", fontSize=9.8, leading=12.5, textColor=TEAL, spaceBefore=6, spaceAfter=1.5)
    a = st("a", fontSize=9.4, leading=12.6)
    cap = st("cap", fontSize=7.8, leading=10, textColor=MUTED, spaceBefore=3)
    h = st("h", fontName="LS-B", fontSize=9.6, leading=12.5, spaceBefore=8, spaceAfter=2)
    small = st("small", fontSize=7.9, leading=10.4)

    doc = SimpleDocTemplate(OUT, pagesize=letter, leftMargin=0.75 * inch, rightMargin=0.75 * inch,
                            topMargin=0.6 * inch, bottomMargin=0.65 * inch,
                            title="Extortion Case Hub - Round 1 Proposal",
                            author=entrant or "Extortion Case Hub entrant",
                            subject="UGREEN Hackathon 2026 on AI NAS")
    S = []
    S.append(Paragraph("Extortion Case Hub", title))
    S.append(Paragraph("A UGREEN AI NAS Skill that turns scattered extortion threats into verifiable, connected case reports", sub))
    S.append(Spacer(1, 4))
    who = f"Entrant: {entrant} (individual entry)" if entrant else "Individual entry"
    S.append(Paragraph(f"Round 1 proposal &nbsp;|&nbsp; "
                       f"Track: Open Innovation &nbsp;|&nbsp; Skill name: extortion-case-hub &nbsp;|&nbsp; {who}", meta))
    S.append(Spacer(1, 6))
    S.append(Image(p1, width=w1, height=h1))
    S.append(Paragraph("Figure 1. Workflow: from the phones of drivers to hash-verified reports, entirely on the company NAS.", cap))
    S.append(Spacer(1, 2))
    for i, (qq, aa) in enumerate(ANSWERS):
        S.append(KeepTogether([Paragraph(qq, q), Paragraph(aa, a)]))
    S.append(Spacer(1, 8))
    S.append(KeepTogether([Image(p2, width=w2, height=h2),
                           Paragraph("Figure 2. Mock-up of the company report built from the synthetic example included "
                                     "in the Skill package (references/synthetic-example.md).", cap)]))
    S.append(Paragraph("Third-party components, licenses and data flows", h))
    S.append(Paragraph(
        "The Skill package contains only original Markdown files (SKILL.md and six files under references/). "
        "It includes no third-party code, SDKs, APIs, models, media or datasets. At run time it uses only the "
        "registered UGREEN AI NAS experts and the NAS local AI model. External services: none. Data flows outside "
        "the NAS: none; reports and copies stay on the NAS until a person decides to hand them over. "
        "Development tools: the official UGREEN Skill Developer Package (Uliya Skill Kit 0.7.7) with its static "
        "checker, and an AI coding assistant for drafting. All example data in the package is synthetic.", small))
    S.append(Paragraph("Sources for the figures cited in answer 2", h))
    for s in [
        "INEI, with National Police data: 26,585 extortion complaints in Peru in 2025 (22,361 in 2024). Reported by "
        "Exitosa Noticias: exitosanoticias.pe/actualidad/jefe-inei-2025-registraron-mas-26-mil-denuncias-extorsion-n167302",
        "Martin Ojeda, general manager of the interprovincial transport association, broadcast interview: about 400 urban transport companies "
        "in Lima and Callao, about 80% subject to extortion, more than half by one or two extortion groups and some by "
        "four or five. youtube.com/watch?v=Ahr0m3FadFI",
        "Hector Vargas, president of the Coordinadora de Empresas de Transporte Urbano, interview on Exitosa: transport "
        "companies in Lima and Callao extorted by two or three gangs at once. youtube.com/watch?v=E5_o4FhE3AA",
        "The problem description is based on these official statistics and published interviews with transport "
        "association leaders and drivers. No interviews were conducted by the entrant for Round 1.",
    ]:
        S.append(Paragraph("&bull;&nbsp; " + s, small))

    def footer(c, d):
        c.setFont("LS", 7.5); c.setFillColor(MUTED)
        c.drawString(0.75 * inch, 0.45 * inch, "Extortion Case Hub | UGREEN Hackathon 2026 on AI NAS | Round 1")
        c.drawRightString(letter[0] - 0.75 * inch, 0.45 * inch, f"Page {d.page}")
    doc.build(S, onFirstPage=footer, onLaterPages=footer)
    print("wrote", os.path.abspath(OUT))


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--entrant", default="")
    build(ap.parse_args().entrant)
