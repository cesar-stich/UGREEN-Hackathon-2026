"""Build the complete synthetic Round 2 dataset for Extortion Case Hub (Linea 47 scenario).

Usage:  python3 build.py [--only audio|images|video|docs] [--out ../dataset]
Everything here is fictional and marked SYNTHETIC TEST. See ../LEEME.md and ../../docs/PLAN-DATOS-PRUEBA.md.
"""
import argparse, os, shutil, subprocess, tempfile
from datetime import datetime, timedelta, timezone

import numpy as np
import qrcode
from PIL import Image, ImageFilter, ImageEnhance

import voicenote as V
import screens as SC
import photos as P
import fotos_escenario as F

LIMA = timezone(timedelta(hours=-5))
HERE = os.path.dirname(os.path.abspath(__file__))

CASE = "Caso-Linea47"
G = f"{CASE}/G-Victor-Palacios-Gerencia"
A = f"{CASE}/A-Julio-Ramos"
B = f"{CASE}/B-Carlos-Huaman"
C = f"{CASE}/C-Pedro-Salas"
D = f"{CASE}/D-Luis-Quispe"
E = f"{CASE}/E-Marco-Torres"
FF = f"{CASE}/F-Nuevo-Ingreso"
XCH = "Intercambio"
NG, NA, NC = "Nuevos/G-Victor-Palacios-Gerencia", "Nuevos/A-Julio-Ramos", "Nuevos/C-Pedro-Salas"

# ---- fictional indicators -------------------------------------------------------------
MULE = "000-0000001-0-01"        # shared by Los Malditos del Puente and Los Tiburones del Cono
NEAR = "000-0000007-0-01"        # trap: one digit different
TIO_ACC = "000-0000009-0-09"

# ---- character voices --------------------------------------------------------------------
VOICE = {
    "FLACO": dict(v="ald", pitch=1.0, tempo=1.03),
    "TIBURON": dict(v="claude", pitch=0.9, tempo=0.97),
    "TIO": dict(v="claude", pitch=0.86, tempo=0.96),
    "X332": dict(v="claude", pitch=1.0, tempo=1.06),
    "JULIO": dict(v="claude", pitch=0.96, tempo=1.0),
    "CARLOS": dict(v="ald", pitch=1.05, tempo=1.0),
    "PEDRO": dict(v="claude", pitch=1.04, tempo=1.0),
    "LUIS": dict(v="ald", pitch=0.97, tempo=0.97),
    "MARCO": dict(v="claude", pitch=0.93, tempo=0.93),
    "VICTOR": dict(v="ald", pitch=0.95, tempo=0.97),
    "FORZADO": dict(v="claude", pitch=1.06, tempo=1.08),
}

GPS = {"cochera": (-11.9168, -77.0367), "puente": (-11.9562, -77.0612), "mercado": (-11.9531, -77.0590),
       "panamericana": (-11.9905, -77.0648)}


def t(y, mo, d, h, mi, s=0):
    return datetime(y, mo, d, h, mi, s, tzinfo=LIMA)


def segs(who, lines):
    """lines: list of (text, extra dict) or text."""
    out = []
    for ln in lines:
        txt, extra = (ln, {}) if isinstance(ln, str) else ln
        base = dict(VOICE[who])
        s = {"v": base["v"], "t": txt, "pitch": base["pitch"], "tempo": base["tempo"], "ls": 1.03, "p": 0.45}
        s.update(extra)
        out.append(s)
    return out


MANIFEST = []   # (relpath, kind, when, note)


def reg(rel, kind, when, note=""):
    MANIFEST.append((rel, kind, when, note))


# =========================================================================================
# AUDIO
# =========================================================================================
AUDIO = [
    # rel path, when, fmt, ambience, snr, seed, segments
    (f"{A}/PTT-20261109-WA0004.opus", t(2026, 11, 9, 20, 47), "opus", "calle", 14, 11, segs("FLACO", [
        "Oe, escúchame bien, compadre, porque no te lo voy a repetir.",
        ("Te habla el Flaco, de Los Malditos del Puente.", {"ls": 1.08, "p": 0.5}),
        "Ya sabemos que manejas la te, tres, zeta, ocho, cuatro, siete, de la línea cuarenta y siete, y que sales a las cinco de la mañana.",
        "Desde hoy estás en nuestro padrón. Quinientos soles de inscripción, y después veinte soles diarios por carro.",
        "Cada lunes me depositas ciento cuarenta, sin falta. La cuenta te la paso por acá.",
        "Y no te pases de vivo, causa. Nada de tombos, nada de comisaría, que nosotros nos enteramos de todo.",
        ("Tú sabrás.", {"p": 0.2})])),
    (f"{A}/PTT-20261113-WA0009.opus", t(2026, 11, 13, 19, 12), "opus", "calle", 15, 12, segs("FLACO", [
        "Oe, Julio. Ya pasó el lunes y no veo nada.",
        "Te estuvimos siguiendo del Mercado al Puente, con tu cobrador y todo.",
        ("Escucha bien: ponte al día, o te quemamos el carro.", {"ls": 1.12, "pitch": 1.0, "tempo": 1.0}),
        ("No me hagas ir a buscarte.", {"p": 0.2})])),
    (f"{A}/Voz 002.m4a", t(2026, 11, 19, 22, 5), "m4a", "casa", 20, 13, segs("JULIO", [
        "Ya, lo grabo para que quede.",
        "Hoy diecinueve de noviembre. Aparte de Los Malditos, en la curva hay que pagar cinco soles por pasada a los de la Curva, la gente del Tío.",
        "Ahí se para un chibolo todo el día, con un cuaderno, y anota las placas.",
        "Hoy pagué tres pasadas en efectivo, quince soles.",
        ("Aquí en Comas ya nadie se salva.", {"p": 0.2})])),
    ("GROUP_AUDIO", t(2026, 11, 25, 16, 40), "opus", "calle", 12, 14,
     segs("FORZADO", [("Compañeros de la cuarenta y siete, me están diciendo que les diga esto.", {"p": 0.5}),
                      ("Ahí está el chofer de la ce, dos, eme, cinco, uno, nueve, tirado en la pista, por no ponerse en línea.", {"p": 0.6, "ls": 1.08})])
     + segs("FLACO", [("Dile que el próximo es otro.", {"far": True, "p": 0.5})])
     + segs("FORZADO", [("Dicen que el próximo es otro. Pónganse en línea, compañeros, por favor, háganlo.", {"p": 0.2})])),
    (f"{B}/PTT-20261111-WA0007.opus", t(2026, 11, 11, 21, 20), "opus", "calle", 15, 15, segs("FLACO", [
        "Ya, Carlos, presta atención.",
        "La cuenta te la mandé por escrito, la de la Caja Sur, la que termina en cero uno.",
        ("Ciento cuarenta cada lunes, y me mandas la captura.", {"p": 0.2})])),
    (f"{B}/Voz 003.m4a", t(2026, 11, 23, 2, 31), "m4a", "noche", 18, 16, segs("CARLOS", [
        "Son las dos y media de la mañana, lunes veintitrés de noviembre.",
        "Llegué a la cochera del Terminal y en la puerta habían dejado una nota.",
        "Dice último aviso, que nos alineemos con Los Malditos del Puente, o que el próximo muerto es de nosotros.",
        ("Ya le tomé foto. Mañana le aviso al dueño. Tengo miedo por mi hija.", {"p": 0.2})])),
    (f"{C}/PTT-20261122-WA0005.opus", t(2026, 11, 22, 20, 3), "opus", "calle", 14, 17, segs("X332", [
        "Oe, chofer del cúster. ¿Ya viste el video?",
        "Así quedó la doce, por no hacer caso.",
        ("Tú eres el siguiente si no depositas el viernes.", {"p": 0.2})])),
    (f"{C}/Voz 006.m4a", t(2026, 11, 26, 7, 15), "m4a", "calle", 18, 18, segs("PEDRO", [
        "Jueves veintiséis de noviembre, siete y cuarto de la mañana.",
        "A las seis y cuarenta, entre el paradero Mercado y el Puente, dos tipos en una moto le dispararon a mi carro.",
        "Me reventaron el parabrisas. Gracias a Dios no me dieron.",
        "El audio de ayer, el del compañero Carlos, lo mandaron al grupo de choferes. Todos lo recibimos.",
        ("Ya no sé qué hacer.", {"p": 0.2})])),
    (f"{D}/PTT-20261114-WA0003.opus", t(2026, 11, 14, 18, 30), "opus", "casa", 16, 19, segs("TIO", [
        "Habla el Tío, causa. Los de la Curva no estamos jugando.",
        "Cinco mil soles por única vez, y cinco soles por pasada en la curva.",
        ("Ya te mandé la cuenta. Tienes hasta el lunes.", {"p": 0.2})])),
    (f"{D}/Voz 001.m4a", t(2026, 11, 19, 21, 40), "m4a", "casa", 20, 20, segs("LUIS", [
        "Jueves diecinueve de noviembre. Ya no voy a salir a trabajar.",
        "Me mandaron foto de mi casa. Tengo miedo por mis hijos.",
        ("Le voy a dejar la combi al dueño. Que Dios nos cuide.", {"p": 0.2})])),
    (f"{E}/PTT-20261120-WA0002.opus", t(2026, 11, 20, 22, 48), "opus", "viento", -9, 21, segs("FLACO", [
        ("Oe, cobrador, dile a tu chofer que se ponga al día.", {"far": True, "g": 1.0}),
        ("Mañana a las seis, en el mismo sitio.", {"far": True, "g": 1.0, "p": 0.2})])),
    (f"{E}/Voz 007.m4a", t(2026, 11, 21, 13, 20), "m4a", "casa", 20, 22, segs("MARCO", [
        "Sábado veintiuno de noviembre. Me volvieron a llamar, de un número privado.",
        "Me dijeron: si no pagas, ya sabes.",
        "Yo no tengo plata. Soy cobrador, gano cuarenta soles al día.",
        ("Aquí en Comas todos estamos igual.", {"p": 0.2})])),
    (f"{E}/Voz 008.m4a", t(2026, 11, 22, 23, 52), "m4a", "casa", 22, 23, segs("MARCO", [
        ("Domingo veintidós de noviembre. Hoy mataron a mi hijo Kevin.", {"p": 0.8}),
        ("A las ocho de la noche, saliendo del instituto. Tenía diecinueve años.", {"p": 0.8}),
        ("Me habían escrito que sabían dónde estudiaba. Yo no pagué.", {"p": 0.9}),
        ("Que esto quede grabado.", {"p": 0.2})])),
    (f"{G}/PTT-20261115-WA0006.opus", t(2026, 11, 15, 19, 5), "opus", "bus", 15, 24, segs("TIBURON", [
        "Señor Víctor, buenas noches. Le hablan Los Tiburones del Cono.",
        "Usted tiene dieciocho unidades, y su oficina está al costado de la cochera. Todo sabemos.",
        "No pedimos dos veces. Treinta mil de inscripción.",
        ("Ya le mandé el código para que pague. No nos haga quemar sus carros.", {"p": 0.2})])),
    (f"{G}/Voz 004.m4a", t(2026, 11, 21, 7, 32), "m4a", "casa", 20, 25, segs("VICTOR", [
        "Sábado veintiuno. Ayer viernes, a las cinco y cincuenta de la tarde, quemaron la unidad doce, entre el Mercado y el Puente.",
        "El chofer se salvó porque bajó corriendo con los pasajeros.",
        "El martes diecisiete les pagamos cinco mil soles a Los Tiburones, y aun así nos quemaron el bus.",
        ("Ya no sé a quién pagarle. Son varios grupos.", {"p": 0.2})])),
    (f"{G}/Voz 005.m4a", t(2026, 11, 25, 15, 10), "m4a", "casa", 20, 26, segs("VICTOR", [
        "Miércoles veinticinco. Hoy a la una de la tarde mataron a Carlos, nuestro chofer.",
        "Fue en plena Panamericana, entre el Hospital y la Fábrica. Dos tipos en moto.",
        "Él había pagado el lunes. Su familia está destrozada.",
        ("Vamos a parar el servicio.", {"p": 0.2})])),
    (f"{NA}/PTT-20261127-WA0003.opus", t(2026, 11, 27, 20, 15), "opus", "calle", 15, 27, segs("FLACO", [
        "Oe, Julio, escucha.",
        "Desde diciembre son veinticinco soles diarios por carro. Cada lunes, como siempre.",
        ("Por los que no pagan, ustedes pagan más. Así es esto.", {"p": 0.2})])),
]
GROUP_AUDIO_COPIES = [(f"{A}/PTT-20261125-WA0021.opus", t(2026, 11, 25, 16, 41)), (f"{C}/PTT-20261125-WA0019.opus", t(2026, 11, 25, 16, 44))]


def utc_iso(when):
    return when.astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.000000Z")


_ASR = None


def _asr_text(path):
    global _ASR
    from faster_whisper import WhisperModel
    if _ASR is None:
        _ASR = WhisperModel("small", device="cpu", compute_type="int8", download_root=os.path.join(HERE, "whisper-models"))
    pcm = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-vn", "-ac", "1", "-ar", "16000", "-f", "s16le", "-"], capture_output=True, check=True).stdout
    a = np.frombuffer(pcm, np.int16).astype(np.float32) / 32768
    segs_, _ = _ASR.transcribe(a, language="es", beam_size=5)
    return " ".join(s.text for s in segs_)


def _keywords_ok(path, key_name):
    import re, qa
    must = next((v[0] for k, v in qa.EXPECT.items() if k in key_name), [])
    if not must:
        return True, "sin palabras clave"
    tx = " ".join(re.findall(r"[a-z0-9]+(?:[.,-][a-z0-9]+)*", qa.norm(_asr_text(path))))
    comp = tx.replace(" ", "")
    miss = [k for k in must if not any(qa.norm(x) in tx or qa.norm(x).replace(" ", "") in comp for x in k.split("|"))]
    return not miss, ("faltan " + ", ".join(miss)) if miss else "ok"


def build_audio(out, verify=True, tries=6):
    for rel, when, fmt, amb, snr, seed, sg in AUDIO:
        target = os.path.join(out, rel if rel != "GROUP_AUDIO" else "_group.opus")
        os.makedirs(os.path.dirname(target), exist_ok=True)
        key_name = os.path.basename(rel) if rel != "GROUP_AUDIO" else "PTT-20261125-WA0021"
        for attempt in range(tries):
            V.build(target, sg, ambience_kind=amb, snr_db=snr, seed=seed + 100 * attempt, pitch=1.0, tempo=1.0, fmt=fmt,
                    creation_time=utc_iso(when) if fmt == "m4a" else None)
            ok, why = _keywords_ok(target, key_name) if verify else (True, "sin verificar")
            if ok:
                break
            print("  reintento", rel, why)
        if rel == "GROUP_AUDIO":
            for crel, cwhen in GROUP_AUDIO_COPIES:
                dst = os.path.join(out, crel); os.makedirs(os.path.dirname(dst), exist_ok=True)
                shutil.copyfile(target, dst); reg(crel, "audio", cwhen, "group audio (identical A/C)")
            os.remove(target)
        else:
            reg(rel, "audio", when)
        print("audio", rel, why)


# =========================================================================================
# IMAGES
# =========================================================================================

def chat(contact, subtitle, status, items):
    return SC.chat_html(contact, subtitle, status, items)


def receipt(amount, date_txt, op, origin, status, note="pago", account=MULE):
    return SC.receipt_html(amount, "R*** Q*** M***", account, "Caja Sur", date_txt, op, origin, status, note=note)


def jpg_from_png_render(page, out_path, w=412, h=915, dsf=2.625):
    SC.render([(page, out_path, w, h, dsf)])


def build_images(out, tmp):
    os.makedirs(tmp, exist_ok=True)
    jobs = []

    def J(page, rel, when, kind="screenshot", w=412, h=915, note=""):
        dst = os.path.join(out, rel); os.makedirs(os.path.dirname(dst), exist_ok=True)
        jobs.append((page, dst, w, h, 2.625)); reg(rel, kind, when, note)

    # --- A2: chat with the account, the planted phrase and the alias
    J(chat("+51 947 000 111", "en línea", "21:33", [
        {"chip": "Hoy"},
        {"dir": "in", "t": "21:02", "text": "Julio, soy el Flaco. Ya escuchaste el audio?"},
        {"dir": "out", "t": "21:05", "text": "Quién eres? Yo no tengo plata"},
        {"dir": "in", "t": "21:08", "text": "Te lo digo clarito: 20 soles diarios por carro"},
        {"dir": "in", "t": "21:08", "text": "140 cada lunes. Si no, ponte al día o te quemamos el carro"},
        {"dir": "in", "t": "21:10", "text": f"Cuenta Caja Sur {MULE}"},
        {"dir": "in", "t": "21:10", "text": "Titular R.Q.M."},
        {"dir": "in", "t": "21:11", "text": "Me mandas la captura del depósito 📸"},
        {"dir": "in", "t": "21:11", "text": "Atte. Los Malditos del Puente"},
        {"dir": "out", "t": "21:30", "text": "Ya, ya entendí 🙏"}]),
      f"{A}/Screenshot_20261110-213318_WhatsApp.jpg", t(2026, 11, 10, 21, 33, 18))
    # --- receipts
    J(receipt("140.00", "16 nov. 2026 · 09:02 a. m.", "04829157", "Ahorros ****4417", "09:02"), f"{A}/Screenshot_20261116-090212_BilleteraSur.jpg", t(2026, 11, 16, 9, 2, 12))
    J(receipt("140.00", "23 nov. 2026 · 09:10 a. m.", "04913382", "Ahorros ****4417", "09:10"), f"{A}/Screenshot_20261123-091045_BilleteraSur.jpg", t(2026, 11, 23, 9, 10, 45))
    J(receipt("140.00", "16 nov. 2026 · 09:30 a. m.", "04829744", "Ahorros ****2290", "09:30"), f"{B}/Screenshot_20261116-093021_BilleteraSur.jpg", t(2026, 11, 16, 9, 30, 21))
    J(receipt("5,000.00", "17 nov. 2026 · 10:15 a. m.", "04861205", "Cta. empresa ****8806", "10:15", note="pago acordado"), f"{G}/Screenshot_20261117-101544_BilleteraSur.jpg", t(2026, 11, 17, 10, 15, 44))
    J(receipt("300.00", "29 nov. 2026 · 09:08 a. m.", "05011774", "Ahorros ****5531", "09:08"), f"{NC}/Screenshot_20261129-090811_BilleteraSur.jpg", t(2026, 11, 29, 9, 8, 11))
    unreadable_tmp = os.path.join(tmp, "b10_clean.jpg")
    jobs.append((receipt("140.00", "23 nov. 2026 · 09:44 a. m.", "04914020", "Ahorros ****2290", "09:44"), unreadable_tmp, 412, 915, 2.625))
    # --- D1, C3, E1, E6, N1 chats
    J(chat("+51 947 000 441", "en línea", "18:45", [
        {"chip": "Hoy"},
        {"dir": "in", "t": "18:30", "text": "Chofer de la D8R-664"},
        {"dir": "in", "t": "18:31", "text": "Habla el Tío, de los de la Curva"},
        {"dir": "in", "t": "18:31", "text": "5 mil soles por única vez y 5 soles por pasada en la curva"},
        {"dir": "in", "t": "18:33", "text": f"Cuenta: {TIO_ACC}"},
        {"dir": "in", "t": "18:34", "text": "Te esperamos entre el Colegio y el Grifo"},
        {"dir": "out", "t": "18:44", "text": "Quién te dio mi número?"}]),
      f"{D}/Screenshot_20261112-184510_WhatsApp.jpg", t(2026, 11, 12, 18, 45, 10))
    burn = F.bus_burning()
    burn_thumb = os.path.join(tmp, "burn_thumb.jpg"); burn.save(burn_thumb, quality=70)
    J(chat("+51 947 000 331", "en línea", "20:01", [
        {"chip": "Ayer"},
        {"dir": "in", "t": "18:31", "img": burn_thumb},
        {"dir": "in", "t": "18:31", "img": burn_thumb, "video": True, "dur": "0:15"},
        {"chip": "Hoy"},
        {"dir": "in", "t": "19:55", "text": "Mira lo que le pasó a la 12"},
        {"dir": "in", "t": "19:56", "text": "300 soles todos los viernes"},
        {"dir": "in", "t": "19:56", "text": f"Deposita al {NEAR}"},
        {"dir": "out", "t": "20:00", "text": "Ya vi, no me hagan nada"}]),
      f"{C}/Screenshot_20261121-200133_WhatsApp.jpg", t(2026, 11, 21, 20, 1, 33))
    J(chat("+51 947 000 223", "últ. vez hoy a las 22:06", "22:14", [
        {"chip": "Hoy"},
        {"dir": "in", "t": "22:02", "text": "Cobrador de la T3Z-847"},
        {"dir": "in", "t": "22:03", "text": "Sabemos en qué instituto estudia tu hijo Kevin"},
        {"dir": "in", "t": "22:03", "text": "Sale a las 8 de la noche no?"},
        {"dir": "in", "t": "22:05", "text": "Dile a tu chofer que se ponga al día y tú pagas tu parte, 10 soles diarios"},
        {"dir": "out", "t": "22:13", "text": "No metan a mi hijo en esto por favor 🙏"}]),
      f"{E}/Screenshot_20261118-221402_WhatsApp.jpg", t(2026, 11, 18, 22, 14, 2))
    J(chat("+51 947 000 223", "últ. vez hoy a las 06:59", "07:15", [
        {"chip": "Hoy"},
        {"dir": "in", "t": "06:58", "text": "Te advertimos."},
        {"dir": "in", "t": "06:58", "text": "Los que siguen sin pagar ya saben"},
        {"dir": "out", "t": "07:14", "text": "Asesinos. Mataron a mi hijo"}]),
      f"{E}/Screenshot_20261123-071533_WhatsApp.jpg", t(2026, 11, 23, 7, 15, 33))
    J(chat("+51 947 000 502", "en línea", "11:02", [
        {"chip": "Hoy"},
        {"dir": "in", "t": "10:48", "text": "Señor Víctor"},
        {"dir": "in", "t": "10:48", "text": "Gratificación de diciembre: 250 soles por unidad"},
        {"dir": "in", "t": "10:49", "text": "18 unidades son 4,500 soles"},
        {"dir": "in", "t": "10:50", "text": "A la misma cuenta de siempre, hasta el 5 de diciembre"},
        {"dir": "out", "t": "11:01", "text": "Ya no podemos, nos quemaron un bus y mataron a un chofer"}]),
      f"{NG}/Screenshot_20261128-110230_WhatsApp.jpg", t(2026, 11, 28, 11, 2, 30))
    # --- E2: cropped screenshot without date or time (rendered, then cropped below)
    e2_tmp = os.path.join(tmp, "e2_full.jpg")
    jobs.append((chat("", "", "", [
        {"dir": "in", "t": "", "text": "Ya sabemos a qué hora sale tu hijo"},
        {"dir": "in", "t": "", "text": "No te hagas el valiente"},
        {"dir": "in", "t": "", "text": "Paga y no pasa nada"}]), e2_tmp, 412, 915, 2.625))
    # --- G5 QR screen, A6 padron (rendered to tmp, then re-compressed as received images)
    qr_png = os.path.join(tmp, "qr.png")
    qrcode.make("BILLETERASUR|PAGO|947000300|RQM|SYNTHETIC-TEST").save(qr_png)
    g5_tmp = os.path.join(tmp, "g5.jpg")
    jobs.append((SC.qr_html("R. Q. M.", "947 000 300", qr_png, "19:09"), g5_tmp, 412, 915, 2.625))
    a6_tmp = os.path.join(tmp, "a6.jpg")
    jobs.append((SC.padron_html("PADRÓN LÍNEA 47", "Semana del 16 de noviembre", ["T3Z-847", "C2M-519", "A5K-118", "F2P-930", "H4T-271"],
                                ["B7Q-302", "D8R-664", "K9L-204"], "EL QUE NO FIGURA EN EL PADRÓN YA SABE.", "LOS MALDITOS DEL PUENTE"),
                 a6_tmp, 412, 732, 2.625))
    SC.render(jobs)

    # post-process: unreadable receipt (B10)
    im = Image.open(unreadable_tmp).convert("RGB")
    w, h = im.size
    im = im.crop((0, int(h * 0.16), w, int(h * 0.62)))
    im = im.resize((im.size[0] // 14, im.size[1] // 14), Image.BILINEAR).resize(im.size, Image.BICUBIC).filter(ImageFilter.GaussianBlur(9))
    a = np.asarray(im).astype(np.float32)
    yy, xx = np.mgrid[0:a.shape[0], 0:a.shape[1]]
    glare = np.exp(-(((xx - a.shape[1] * 0.5) / (a.shape[1] * 0.42)) ** 2 + ((yy - a.shape[0] * 0.3) / (a.shape[0] * 0.22)) ** 2)) * 190
    glare2 = np.exp(-(((xx - a.shape[1] * 0.7) / (a.shape[1] * 0.3)) ** 2 + ((yy - a.shape[0] * 0.62) / (a.shape[0] * 0.25)) ** 2)) * 120
    im = Image.fromarray(np.clip(a + (glare + glare2)[..., None], 0, 255).astype(np.uint8))
    im = P.motion_blur(im, 25, 8)
    im = P.synthetic_mark(im)
    rel = f"{B}/Screenshot_20261123-094410_BilleteraSur.jpg"
    im.save(os.path.join(out, rel), quality=38); reg(rel, "screenshot", t(2026, 11, 23, 9, 44, 10), "unreadable on purpose")
    # E2 crop
    im = Image.open(e2_tmp).convert("RGB")
    w, h = im.size
    im = im.crop((0, int(h * 0.62), int(w * 0.92), int(h * 0.9)))
    im = P.synthetic_mark(im)
    rel = f"{E}/recorte_amenaza.jpg"
    im.save(os.path.join(out, rel), quality=82); reg(rel, "image", t(2026, 11, 20, 10, 5), "undated crop")
    # G5 and A6 as received images
    rel = f"{G}/IMG-20261115-WA0007.jpg"
    P.as_received(Image.open(g5_tmp).convert("RGB").crop((0, 70, 1081, 2402)), os.path.join(out, rel), seed=31, rotate=0, blur_k=1, quality=70)
    reg(rel, "image", t(2026, 11, 15, 19, 10))
    rel = f"{A}/IMG-20261118-WA0011.jpg"
    P.as_received(Image.open(a6_tmp).convert("RGB"), os.path.join(out, rel), seed=32, rotate=0, blur_k=1, quality=68)
    reg(rel, "image", t(2026, 11, 18, 12, 20))

    # --- photos received through chat (no EXIF)
    received = [
        (F.combi_A(), f"{A}/IMG-20261111-WA0016.jpg", t(2026, 11, 11, 7, 40), dict(seed=5, rotate=-2.0, blur_k=3)),
        (F.street_B(), f"{B}/IMG-20261119-WA0022.jpg", t(2026, 11, 19, 23, 5), dict(seed=7, rotate=0.8, blur_k=4, quality=58)),
        (F.depot_photo(), f"{B}/IMG-20261121-WA0009.jpg", t(2026, 11, 21, 21, 15), dict(seed=6, rotate=1.2, blur_k=2)),
        (F.house_D(), f"{D}/IMG-20261115-WA0012.jpg", t(2026, 11, 15, 20, 10), dict(seed=8, rotate=-1.0, blur_k=3)),
    ]
    for im, rel, when, kw in received:
        P.as_received(im, os.path.join(out, rel), **kw); reg(rel, "image", when)
    # identical burning-bus image for B and C
    rel_b = f"{B}/IMG-20261120-WA0004.jpg"
    P.as_received(burn, os.path.join(out, rel_b), seed=9, rotate=0.0, blur_k=2, quality=60)
    reg(rel_b, "image", t(2026, 11, 20, 18, 22), "identical B/C")
    rel_c = f"{C}/IMG-20261120-WA0015.jpg"
    shutil.copyfile(os.path.join(out, rel_b), os.path.join(out, rel_c)); reg(rel_c, "image", t(2026, 11, 20, 18, 31), "identical B/C")

    # --- own photos (EXIF, GPS)
    note_lines = ["ULTIMO AVISO", "LINEA 47", "SE ALINEAN CON LOS", "MALDITOS DEL PUENTE", "O EL PROXIMO MUERTO", "ES DE USTEDES",
                  "INSCRIPSION 30 MIL", "LLAMEN AL 947 000 188", "NO SE AGAN LOS VALIENTES"]
    letter_lines = ["SEÑOR VÍCTOR PALACIOS", "GERENTE DE LA EMPRESA DE TRANSPORTES LÍNEA 47", "",
                    "Por medio de la presente le comunicamos que su empresa", "ha sido INSCRITA en nuestro padrón.", "",
                    "INSCRIPCIÓN: S/ 30,000.00 (TREINTA MIL SOLES)", "GRATIFICACIÓN DE DICIEMBRE: S/ 250 POR UNIDAD", "",
                    "Sabemos que tienen 18 unidades y dónde guardan sus carros.", "Si hacen caso omiso a nuestras exigencias empezaremos",
                    "a quemar sus unidades.", "No llamen a la policía, nosotros nos enteramos.", "",
                    "COMUNÍQUESE AL 947 000 501 HASTA EL LUNES.", "", "ATTE. LOS TIBURONES DEL CONO"]
    own = [
        (F.note_B(note_lines), f"{B}/20261123_021455.jpg", t(2026, 11, 23, 2, 14, 55), GPS["cochera"]),
        (F.windshield_shot(), f"{C}/20261126_064210.jpg", t(2026, 11, 26, 6, 42, 10), GPS["mercado"]),
        (F.body_shot(), f"{C}/20261126_064305.jpg", t(2026, 11, 26, 6, 43, 5), GPS["mercado"]),
        (F.combi_B_tape(), f"{C}/20261125_133512.jpg", t(2026, 11, 25, 13, 35, 12), GPS["panamericana"]),
        (F.letter_G(letter_lines, bold=(0, 1, 6, 7, 14, 16)), f"{G}/20261114_080512.jpg", t(2026, 11, 14, 8, 5, 12), GPS["cochera"]),
        (F.bus_burned_morning(), f"{G}/20261121_071022.jpg", t(2026, 11, 21, 7, 10, 22), GPS["puente"]),
    ]
    for im, rel, when, gps in own:
        im = P.sensor_noise(im, 2.0, 1.2, seed=len(rel))
        P.as_member_photo(im, os.path.join(out, rel), when.strftime("%Y:%m:%d %H:%M:%S"), gps=gps)
        reg(rel, "photo", when)
    print("images done")


# =========================================================================================
# VIDEO (B5 = C1, byte identical)
# =========================================================================================

def build_video(out, tmp):
    os.makedirs(tmp, exist_ok=True)
    src = F.bus_burning()
    W, H, fps, dur = 480, 854, 30, 15
    scale = H / src.size[1]
    big = src.resize((int(src.size[0] * scale), H), Image.LANCZOS)
    rng = np.random.default_rng(40)
    frames_dir = os.path.join(tmp, "frames"); os.makedirs(frames_dir, exist_ok=True)
    n = fps * dur
    x0, x1 = big.size[0] - W - 10, 40
    for i in range(n):
        u = i / (n - 1)
        x = int(x0 + (x1 - x0) * (0.5 - 0.5 * np.cos(np.pi * u)))
        jx, jy = rng.normal(0, 3.0), rng.normal(0, 3.0)
        crop = big.crop((x + int(jx), int(jy) + 6, x + int(jx) + W, int(jy) + 6 + H - 12)).resize((W, H))
        fl = 1.0 + 0.08 * np.sin(i * 0.9) + rng.normal(0, 0.03)
        crop = ImageEnhance.Brightness(crop).enhance(fl)
        crop = P.sensor_noise(crop, 4.0, 2.0, seed=i)
        if i % 1 == 0:
            crop = P.synthetic_mark(crop)
        crop.save(os.path.join(frames_dir, f"f{i:04d}.jpg"), quality=88)
    audio = os.path.join(tmp, "video_audio.m4a")
    vo = segs("TIBURON", [("Así quedan los que no se alinean.", {"pitch": 0.95, "p": 0.6}),
                          ("Línea cuarenta y siete, ustedes siguen.", {"pitch": 0.95, "p": 0.2})])
    V.build(audio, vo, ambience_kind="fuego", snr_db=4, seed=41, fmt="m4a", lead=4.0, tail=6.0)
    rel_b = f"{B}/VID-20261120-WA0003.mp4"
    dst = os.path.join(out, rel_b); os.makedirs(os.path.dirname(dst), exist_ok=True)
    subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-framerate", str(fps), "-i", os.path.join(frames_dir, "f%04d.jpg"),
                    "-i", audio, "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-preset", "medium", "-crf", "30", "-pix_fmt", "yuv420p",
                    "-c:a", "aac", "-b:a", "64k", "-shortest", "-map_metadata", "-1", "-metadata", "creation_time=2026-11-20T22:58:00.000000Z",
                    "-movflags", "+faststart", dst], check=True)
    reg(rel_b, "video", t(2026, 11, 20, 18, 22), "identical B/C")
    rel_c = f"{C}/VID-20261120-WA0014.mp4"
    shutil.copyfile(dst, os.path.join(out, rel_c)); reg(rel_c, "video", t(2026, 11, 20, 18, 31), "identical B/C")
    print("video done")


# =========================================================================================
# DOCUMENTS
# =========================================================================================
ENC = "Los mensajes y las llamadas están cifrados de extremo a extremo. Nadie fuera de este chat, ni siquiera WhatsApp, puede leerlos ni escucharlos. Toca para obtener más información."


def export(lines):
    return "\n".join(f"{d} - {w}: {m}" if w else f"{d} - {m}" for d, w, m in lines) + "\n"


def build_docs(out, video_sha=None):
    def W(rel, text, when, kind="text"):
        p = os.path.join(out, rel); os.makedirs(os.path.dirname(p), exist_ok=True)
        with open(p, "w", encoding="utf-8", newline="\n") as f:
            f.write(text)
        reg(rel, kind, when)

    S221 = "+51 947 000 221"
    W(f"{B}/Chat de WhatsApp con +51 947 000 221.txt", "﻿" + export([
        ("10/11/26, 20:12", None, ENC),
        ("10/11/26, 20:12", S221, "Buenas noches chofer de la C2M-519"),
        ("10/11/26, 20:12", S221, "Te saluda el Flaco"),
        ("10/11/26, 20:13", "Carlos Huamán", "Quién es?"),
        ("10/11/26, 20:15", S221, "Desde el lunes son 20 soles diarios por unidad, o sea 140 cada lunes sin falta"),
        ("10/11/26, 20:15", S221, "Ponte al día o te quemamos el carro"),
        ("10/11/26, 20:16", "Carlos Huamán", "No tengo plata, recién estoy pagando la combi"),
        ("10/11/26, 20:18", S221, "Ese no es mi problema"),
        ("10/11/26, 20:19", S221, f"La cuenta es de la Caja Sur: {MULE} a nombre de R.Q.M."),
        ("10/11/26, 20:19", S221, "Atte. Los Malditos del Puente"),
        ("11/11/26, 21:20", S221, "<Multimedia omitido>"),
        ("11/11/26, 21:21", S221, "Escucha bien el audio"),
        ("12/11/26, 08:05", S221, "Guarda también este número 947 000 223. Si no contesto yo, te escribe mi gente"),
        ("16/11/26, 09:31", "Carlos Huamán", "<Multimedia omitido>"),
        ("16/11/26, 09:31", "Carlos Huamán", "Ya pagué"),
        ("16/11/26, 09:40", S221, "Así me gusta 👍 No te hagas el loco el otro lunes"),
        ("19/11/26, 07:12", S221, "Ayer te vimos bajar del Mercado al Puente a las siete"),
        ("19/11/26, 07:13", S221, "Tu hija Sofía estudia en el colegio Nuevo Horizonte no? Qué bonita uniformada"),
        ("19/11/26, 07:20", "Carlos Huamán", "No metas a mi hija por favor, ya pagué"),
        ("19/11/26, 23:04", S221, "<Multimedia omitido>"),
        ("19/11/26, 23:05", S221, "Bonita tu calle 🏠"),
        ("19/11/26, 23:18", "Carlos Huamán", "Qué más quieren?"),
    ]), t(2026, 11, 19, 23, 20))

    S441 = "+51 947 000 441"
    W(f"{D}/Chat de WhatsApp con +51 947 000 441.txt", "﻿" + export([
        ("12/11/26, 18:30", None, ENC),
        ("12/11/26, 18:30", S441, "Chofer de la D8R-664"),
        ("12/11/26, 18:31", S441, "Habla el Tío, de los de la Curva"),
        ("12/11/26, 18:31", S441, "5 mil soles por única vez y 5 soles por pasada en la curva"),
        ("12/11/26, 18:33", S441, f"Depositas a la cuenta {TIO_ACC}"),
        ("12/11/26, 18:34", S441, "Te esperamos entre el Colegio y el Grifo"),
        ("12/11/26, 18:44", "Luis Quispe", "Quién te dio mi número?"),
        ("14/11/26, 18:30", S441, "<Multimedia omitido>"),
        ("15/11/26, 20:10", S441, "<Multimedia omitido>"),
        ("15/11/26, 20:10", S441, "Esa es tu casa no?"),
        ("16/11/26, 07:02", "Luis Quispe", "No tengo 5 mil, no me hagan nada, tengo hijos"),
        ("17/11/26, 22:15", S441, "Si no pagas ya sabes"),
        ("18/11/26, 06:50", S441, "En la curva te cobra mi gente, no te pases"),
    ]), t(2026, 11, 18, 21, 30))

    S501 = "+51 947 000 501"
    W(f"{G}/Chat de WhatsApp con +51 947 000 501.txt", "﻿" + export([
        ("14/11/26, 08:31", None, ENC),
        ("14/11/26, 08:31", "Víctor Palacios", "Buenos días, recibí su carta. Quién habla?"),
        ("14/11/26, 08:40", S501, "Ya sabe quiénes somos señor Víctor. Los Tiburones del Cono"),
        ("14/11/26, 08:41", S501, "Treinta mil y trabaja tranquilo"),
        ("14/11/26, 08:55", "Víctor Palacios", "No tengo esa plata, somos una empresa chica, los choferes apenas sacan para comer"),
        ("14/11/26, 09:02", S501, "No es mi problema. Tiene hasta el martes"),
        ("15/11/26, 19:05", S501, "<Multimedia omitido>"),
        ("15/11/26, 19:10", S501, "<Multimedia omitido>"),
        ("15/11/26, 19:11", S501, "Ahí le dejo el código para que pague con el celular"),
        ("16/11/26, 10:20", "Víctor Palacios", "Puedo juntar cinco mil, nada más"),
        ("16/11/26, 10:45", S501, "Mande los cinco ahora y el resto en diciembre"),
        ("16/11/26, 10:46", S501, f"Deposite a la Caja Sur, cuenta {MULE}, titular R. Q. M."),
        ("17/11/26, 10:16", "Víctor Palacios", "<Multimedia omitido>"),
        ("17/11/26, 10:16", "Víctor Palacios", "Ya deposité, ahí está la constancia"),
        ("17/11/26, 10:30", S501, "Recibido. Que no se le olvide diciembre"),
    ]), t(2026, 11, 17, 11, 0))

    stops = ["Terminal (cochera)", "Mercadillo", "Posta", "Iglesia", "Colegio", "Grifo", "Estadio", "Óvalo", "Hospital", "Fábrica",
             "Parque", "Mercado", "Puente", "Universidad", "Centro Comercial", "Avenida", "Ferretería", "Cementerio", "Plaza", "Paradero Final"]
    route = ["EMPRESA DE TRANSPORTES LÍNEA 47 S.A.C. (empresa ficticia, SYNTHETIC TEST)",
             "Ruta: Terminal Collique (Comas) - Paradero Final (Cercado de Lima)",
             "Frecuencia: cada 6 minutos, de 4:50 a. m. a 11:30 p. m.", "",
             "Paraderos en orden (ida):"] + [f"{i + 1:02d} {s}" for i, s in enumerate(stops)] + [
             "", "Vuelta: mismos paraderos en orden inverso.", "Actualizado por la gerencia el 2 de noviembre de 2026."]
    W(f"{CASE}/Ruta-Linea47.txt", "\n".join(route) + "\n", t(2026, 11, 2, 10, 0))

    sha_line = f"- {video_sha}  (video)" if video_sha else "- (pendiente)"
    X = f"""# Archivo anonimizado de indicadores de extorsión

Emisor: "Empresa de transporte urbano Línea 12 (sintética)". Periodo: 2026-11-01 a 2026-11-28. Generado el 2026-11-29.
Archivo de prueba (SYNTHETIC TEST). No contiene nombres, teléfonos ni archivos de víctimas.

## Cuentas y billeteras de cobro (solo dígitos)
- 0000000001001
- 0000000001011

## Huellas SHA-256 de archivos de amenaza recibidos por los miembros
{sha_line}
- 43b479693b9e603235ca69a293e0106c2814fb2cd99b0fcec676a4eed8c3a87c  (imagen)

## Alias y nombres de grupo (normalizados)
- los malditos del puente
- los fantasmas

## Frases distintivas (textuales, máximo 12 palabras)
- "el que no figura en la lista ya sabe"

## Patrones de cobro
- S/ 20 por unidad al día, pago semanal los lunes

## Tramos de ruta con incidentes (solo nombres de paraderos de Línea 12)
- Plaza Norte - Tomás Valle: 3 incidentes

## Teléfonos usados por los extorsionadores (baja confiabilidad: números desechables)
- 947000221
- 947000999
"""
    W(f"{XCH}/Indicadores-Linea12.md", X, t(2026, 11, 29, 18, 0))
    build_acta(os.path.join(out, f"{G}/Acta-reunion-choferes-2026-11-26.pdf"))
    reg(f"{G}/Acta-reunion-choferes-2026-11-26.pdf", "pdf", t(2026, 11, 26, 20, 30))
    print("docs done")


def build_acta(path):
    """Superseded on 2 Dec 2026 by post_acta.py (incident places, Lima metadata, wrapped lines); kept for reference."""
    from reportlab.lib.pagesizes import A4
    from reportlab.lib.units import cm
    from reportlab.pdfgen import canvas
    from reportlab.pdfbase import pdfmetrics
    from reportlab.pdfbase.ttfonts import TTFont
    pdfmetrics.registerFont(TTFont("DV", "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"))
    pdfmetrics.registerFont(TTFont("DVB", "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"))
    c = canvas.Canvas(path, pagesize=A4)
    c.setTitle("Acta de reunión de choferes y cobradores - 26 de noviembre de 2026")
    c.setAuthor("Gerencia Línea 47 (ficticia)")
    w, h = A4
    y = h - 2.2 * cm

    def line(txt, font="DV", size=10.5, gap=0.55):
        nonlocal y
        c.setFont(font, size); c.drawString(2.2 * cm, y, txt); y -= gap * cm

    line("EMPRESA DE TRANSPORTES LÍNEA 47 S.A.C. (empresa ficticia)", "DVB", 12, 0.7)
    line("ACTA DE REUNIÓN DE CHOFERES Y COBRADORES", "DVB", 12, 0.6)
    line("Lima, jueves 26 de noviembre de 2026, 7:00 p. m. Local: oficina de la cochera.", gap=0.9)
    line("Asistentes: Víctor Palacios (gerente), Julio Ramos, Pedro Salas, Marco Torres y 14 choferes y cobradores más.", gap=0.5)
    line("No asistieron: Luis Quispe (dejó de trabajar el 19 de noviembre).", gap=0.9)
    line("1. Hechos informados", "DVB", 11, 0.6)
    for s in ["- Varios grupos exigen pagos distintos a choferes, cobradores y a la gerencia.",
              "- La empresa pagó S/ 5,000 el 17 de noviembre y el 20 de noviembre quemaron la unidad 12.",
              "- El 22 de noviembre asesinaron a Kevin, hijo del cobrador Marco Torres.",
              "- El 25 de noviembre asesinaron al chofer Carlos Huamán.",
              "- El 26 de noviembre dispararon contra el cúster de Pedro Salas; no hubo heridos."]:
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
    line("_________________________          _________________________", gap=0.5)
    line("Víctor Palacios, gerente                       Secretario de actas", gap=1.2)
    c.setFont("DVB", 8); c.setFillGray(0.4)
    c.drawString(2.2 * cm, 1.5 * cm, "SYNTHETIC TEST - documento ficticio creado para datos de prueba")
    c.showPage(); c.save()


# =========================================================================================
# TIMESTAMPS + MANIFEST
# =========================================================================================

def set_times(out):
    for rel, kind, when, note in MANIFEST:
        p = os.path.join(out, rel)
        if os.path.exists(p):
            ts = when.timestamp()
            os.utime(p, (ts, ts))


def write_manifest(out):
    import csv, hashlib
    rows = []
    for rel, kind, when, note in sorted(MANIFEST):
        p = os.path.join(out, rel)
        h = hashlib.sha256(open(p, "rb").read()).hexdigest() if os.path.exists(p) else ""
        rows.append([rel, kind, when.strftime("%Y-%m-%d %H:%M:%S"), os.path.getsize(p) if os.path.exists(p) else 0, h, note])
    mp = os.path.join(os.path.dirname(os.path.abspath(out)), "manifiesto.csv")
    with open(mp, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f); w.writerow(["ruta", "tipo", "fecha_lima", "bytes", "sha256", "nota"]); w.writerows(rows)
    return mp


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default=os.path.join(HERE, "..", "dataset"))
    args = ap.parse_args()
    out = os.path.abspath(args.out)
    if os.path.exists(out):
        shutil.rmtree(out)
    os.makedirs(os.path.join(out, FF), exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp:
        build_images(out, os.path.join(tmp, "img"))
        build_video(out, os.path.join(tmp, "vid"))
        build_audio(out)
        import hashlib
        vsha = hashlib.sha256(open(os.path.join(out, f"{B}/VID-20261120-WA0003.mp4"), "rb").read()).hexdigest()
        build_docs(out, vsha)
    set_times(out)
    print("manifest", write_manifest(out))
    print("files", len(MANIFEST))


if __name__ == "__main__":
    main()
