"""Rebuild the meeting minutes PDF: incident places written in the text, metadata dated 26 Nov 2026 (Lima)."""
import sys, io
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import cm
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from pypdf import PdfReader, PdfWriter

out_path = sys.argv[1]
pdfmetrics.registerFont(TTFont("DV", "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"))
pdfmetrics.registerFont(TTFont("DVB", "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"))
buf = io.BytesIO()
c = canvas.Canvas(buf, pagesize=A4, invariant=1)
w, h = A4
y = h - 2.2 * cm

from reportlab.lib.utils import simpleSplit
MAXW = w - 4.4 * cm

def line(txt, font="DV", size=10, gap=0.55):
    global y
    indent = "  " if txt.startswith("- ") else ""
    parts = simpleSplit(txt, font, size, MAXW)
    for i, p in enumerate(parts):
        c.setFont(font, size)
        c.drawString(2.2 * cm, y, (indent + p) if i else p)
        y -= (gap if i == len(parts) - 1 else 0.5) * cm

line("EMPRESA DE TRANSPORTES LÍNEA 47 S.A.C. (empresa ficticia)", "DVB", 12, 0.7)
line("ACTA DE REUNIÓN DE CHOFERES Y COBRADORES", "DVB", 12, 0.6)
line("Lima, jueves 26 de noviembre de 2026, 7:00 p. m. Local: oficina de la empresa.", gap=0.9)
line("Asistentes: Víctor Palacios (gerente), Julio Ramos, Pedro Salas, Marco Torres y 14 choferes y cobradores más.", gap=0.5)
line("No asistieron: Luis Quispe (dejó de trabajar el 19 de noviembre).", gap=0.9)
line("1. Hechos informados", "DVB", 11, 0.6)
for s in ["- Varios grupos exigen pagos distintos a choferes, cobradores y a la gerencia.",
          "- La empresa pagó S/ 5,000 el 17 de noviembre. El 20 de noviembre quemaron la unidad 12 entre los paraderos Mercado y Puente.",
          "- El 22 de noviembre asesinaron a Kevin, hijo del cobrador Marco Torres, a la salida de su instituto.",
          "- El 25 de noviembre asesinaron al chofer Carlos Huamán en la Panamericana, entre los paraderos Hospital y Fábrica.",
          "- El 26 de noviembre dispararon contra el cúster de Pedro Salas entre los paraderos Mercado y Puente; no hubo heridos."]:
    line(s, gap=0.5)
y -= 0.4 * cm
line("2. Acuerdos", "DVB", 11, 0.6)
for s in ["- Suspender el servicio el viernes 27 y el sábado 28 de noviembre.",
          "- Cada trabajador respaldará cada noche en el NAS de la empresa los audios, capturas y fotos que reciba.",
          "- No borrar ningún mensaje, aunque lo ordenen.",
          "- La gerencia preparará un informe con las pruebas y decidirá a qué autoridad entregarlo.",
          "- No hacer nuevos pagos sin consultarlo en grupo.",
          "- Colecta para las familias de Carlos Huamán y de Kevin Torres."]:
    line(s, gap=0.5)
y -= 0.8 * cm
line("Firman en señal de conformidad los asistentes.", gap=1.6)
c.setFont("DV", 10)
c.drawString(2.2 * cm, y, "_________________________"); c.drawString(11 * cm, y, "_________________________")
y -= 0.5 * cm
c.drawString(2.2 * cm, y, "Víctor Palacios, gerente"); c.drawString(11 * cm, y, "Secretario de actas")
y -= 1.2 * cm
c.setFont("DVB", 8); c.setFillGray(0.4)
c.drawString(2.2 * cm, 1.5 * cm, "SYNTHETIC TEST - documento ficticio creado para datos de prueba")
c.showPage(); c.save()

reader = PdfReader(io.BytesIO(buf.getvalue()))
writer = PdfWriter()
for p in reader.pages:
    writer.add_page(p)
stamp = "D:20261126203000-05'00'"
writer.add_metadata({
    "/Title": "Acta de reunión de choferes y cobradores - 26 de noviembre de 2026",
    "/Author": "Gerencia Línea 47 (ficticia)",
    "/Creator": "Gerencia Línea 47 (ficticia) - SYNTHETIC TEST",
    "/Producer": "ReportLab PDF Library",
    "/CreationDate": stamp,
    "/ModDate": stamp,
})
with open(out_path, "wb") as f:
    writer.write(f)
print("written", out_path)
