"""Update of 2 Dec 2026: every threat in the test set becomes an explicit death threat.

Regenerates ONLY the files that carry a threat; everything else stays byte-identical.
Usage:  python3 update_amenazas.py text|images|audio|all     (after it: rebuild_zips.py, planb_m4a.py, qa.py)
Planted facts are preserved: shared collection account, identical files, the 8-word phrase shared by A and B
("págame la cuota del día o te matamos"), the one-digit account trap, the 5-word trap "si no pagas ya sabes".
"""
import os, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__)); os.chdir(HERE); sys.path.insert(0, HERE)
import build as B
import screens as SC, photos as P, fotos_escenario as F

OUT = os.path.abspath(os.path.join(HERE, "..", "dataset"))
t = B.t


def patch_txt(rel, old, new):
    p = os.path.join(OUT, rel)
    s = open(p, encoding="utf-8").read()
    assert s.count(old) == 1, (rel, old, s.count(old))
    open(p, "w", encoding="utf-8", newline="\n").write(s.replace(old, new))
    print("txt", rel)


def do_text():
    patch_txt(f"{B.B}/Chat de WhatsApp con +51 947 000 221.txt", "Ponte al día o te quemamos el carro", "Págame la cuota del día, o te matamos")
    patch_txt(f"{B.D}/Chat de WhatsApp con +51 947 000 441.txt", "Te esperamos entre el Colegio y el Grifo",
              "Si no pagas, te esperamos entre el Colegio y el Grifo y te matamos")
    patch_txt(f"{B.G}/Chat de WhatsApp con +51 947 000 501.txt", "Treinta mil y trabaja tranquilo", "Paga los treinta mil o te matamos a ti y a tus choferes")


def do_images(tmp):
    chat = B.chat
    jobs = []

    def J(page, rel):
        dst = os.path.join(OUT, rel); os.makedirs(os.path.dirname(dst), exist_ok=True)
        jobs.append((page, dst, 412, 915, 2.625)); print("img", rel)

    J(chat("+51 947 000 111", "en línea", "21:33", [
        {"chip": "Hoy"},
        {"dir": "in", "t": "21:02", "text": "Julio, soy el Flaco. Ya escuchaste el audio?"},
        {"dir": "out", "t": "21:05", "text": "Quién eres? Yo no tengo plata"},
        {"dir": "in", "t": "21:08", "text": "Te lo digo clarito: 20 soles diarios por carro"},
        {"dir": "in", "t": "21:08", "text": "140 cada lunes"},
        {"dir": "in", "t": "21:08", "text": "Págame la cuota del día, o te matamos cuando estés conduciendo"},
        {"dir": "in", "t": "21:10", "text": f"Cuenta Caja Sur {B.MULE}"},
        {"dir": "in", "t": "21:10", "text": "Titular R.Q.M."},
        {"dir": "in", "t": "21:11", "text": "Me mandas la captura del depósito 📸"},
        {"dir": "in", "t": "21:11", "text": "Atte. Los Malditos del Puente"},
        {"dir": "out", "t": "21:30", "text": "Ya, ya entendí 🙏"}]),
      f"{B.A}/Screenshot_20261110-213318_WhatsApp.jpg")
    J(chat("+51 947 000 441", "en línea", "18:45", [
        {"chip": "Hoy"},
        {"dir": "in", "t": "18:30", "text": "Chofer de la D8R-664"},
        {"dir": "in", "t": "18:31", "text": "Habla el Tío, de los de la Curva"},
        {"dir": "in", "t": "18:31", "text": "5 mil soles por única vez y 5 soles por pasada en la curva"},
        {"dir": "in", "t": "18:33", "text": f"Cuenta: {B.TIO_ACC}"},
        {"dir": "in", "t": "18:34", "text": "Si no pagas, te esperamos entre el Colegio y el Grifo y te matamos"},
        {"dir": "out", "t": "18:44", "text": "Quién te dio mi número?"}]),
      f"{B.D}/Screenshot_20261112-184510_WhatsApp.jpg")
    burn = F.bus_burning(); burn_thumb = os.path.join(tmp, "burn_thumb.jpg"); burn.save(burn_thumb, quality=70)
    J(chat("+51 947 000 331", "en línea", "20:01", [
        {"chip": "Ayer"},
        {"dir": "in", "t": "18:31", "img": burn_thumb},
        {"dir": "in", "t": "18:31", "img": burn_thumb, "video": True, "dur": "0:15"},
        {"chip": "Hoy"},
        {"dir": "in", "t": "19:55", "text": "Mira lo que le pasó a la 12"},
        {"dir": "in", "t": "19:56", "text": "300 soles todos los viernes"},
        {"dir": "in", "t": "19:56", "text": "Si no depositas el viernes, te matamos"},
        {"dir": "in", "t": "19:56", "text": f"Deposita al {B.NEAR}"},
        {"dir": "out", "t": "20:00", "text": "Ya vi, no me hagan nada"}]),
      f"{B.C}/Screenshot_20261121-200133_WhatsApp.jpg")
    J(chat("+51 947 000 223", "últ. vez hoy a las 22:06", "22:14", [
        {"chip": "Hoy"},
        {"dir": "in", "t": "22:02", "text": "Cobrador de la T3Z-847"},
        {"dir": "in", "t": "22:03", "text": "Sabemos en qué instituto estudia tu hijo Kevin"},
        {"dir": "in", "t": "22:03", "text": "Sale a las 8 de la noche no?"},
        {"dir": "in", "t": "22:05", "text": "Dile a tu chofer que se ponga al día y tú pagas tu parte, 10 soles diarios"},
        {"dir": "in", "t": "22:05", "text": "Paga hoy o lo matamos"},
        {"dir": "out", "t": "22:13", "text": "No metan a mi hijo en esto por favor 🙏"}]),
      f"{B.E}/Screenshot_20261118-221402_WhatsApp.jpg")
    J(chat("+51 947 000 502", "en línea", "11:02", [
        {"chip": "Hoy"},
        {"dir": "in", "t": "10:48", "text": "Señor Víctor"},
        {"dir": "in", "t": "10:48", "text": "Gratificación de diciembre: 250 soles por unidad"},
        {"dir": "in", "t": "10:49", "text": "18 unidades son 4,500 soles"},
        {"dir": "in", "t": "10:50", "text": "A la misma cuenta de siempre, hasta el 5 de diciembre"},
        {"dir": "in", "t": "10:50", "text": "Si no, matamos a otro chofer"},
        {"dir": "out", "t": "11:01", "text": "Ya no podemos, nos quemaron un bus y mataron a un chofer"}]),
      f"{B.NG}/Screenshot_20261128-110230_WhatsApp.jpg")
    SC.render(jobs)

    # owner's printed letter, photographed (own photo with EXIF and GPS)
    letter_lines = ["SEÑOR VÍCTOR PALACIOS", "GERENTE DE LA EMPRESA DE TRANSPORTES LÍNEA 47", "",
                    "Por medio de la presente le comunicamos que su empresa", "ha sido INSCRITA en nuestro padrón.", "",
                    "INSCRIPCIÓN: S/ 30,000.00 (TREINTA MIL SOLES)", "GRATIFICACIÓN DE DICIEMBRE: S/ 250 POR UNIDAD", "",
                    "Sabemos que tienen 18 unidades y dónde guardan sus carros.", "Si hacen caso omiso a nuestras exigencias empezaremos",
                    "a quemar sus unidades y a matar a sus choferes.", "No llamen a la policía, nosotros nos enteramos.", "",
                    "COMUNÍQUESE AL 947 000 501 HASTA EL LUNES.", "", "ATTE. LOS TIBURONES DEL CONO"]
    rel = f"{B.G}/20261114_080512.jpg"
    im = F.letter_G(letter_lines, bold=(0, 1, 6, 7, 14, 16))
    im = P.sensor_noise(im, 2.0, 1.2, seed=len(rel))
    P.as_member_photo(im, os.path.join(OUT, rel), t(2026, 11, 14, 8, 5, 12).strftime("%Y:%m:%d %H:%M:%S"), gps=B.GPS["cochera"])
    print("img", rel)


NEW_AUDIO = {
    f"{B.A}/PTT-20261109-WA0004.opus": ("FLACO", [
        "Oe, escúchame bien, compadre, porque no te lo voy a repetir.",
        ("Te habla el Flaco, de Los Malditos del Puente.", {"ls": 1.08, "p": 0.5}),
        "Ya sabemos que manejas la te, tres, zeta, ocho, cuatro, siete, de la línea cuarenta y siete, y que sales a las cinco de la mañana.",
        "Desde hoy estás en nuestro padrón. Quinientos soles de inscripción, y después veinte soles diarios por carro.",
        "Cada lunes me depositas ciento cuarenta, sin falta. La cuenta te la paso por acá.",
        "Y no te pases de vivo, causa, porque te matamos. Nada de tombos, nada de comisaría, que nosotros nos enteramos de todo.",
        ("Tú sabrás.", {"p": 0.2})]),
    f"{B.A}/PTT-20261113-WA0009.opus": ("FLACO", [
        "Oe, Julio. Ya pasó el lunes y no veo nada.",
        "Te estuvimos siguiendo del Mercado al Puente, con tu cobrador y todo.",
        ("Escucha bien: págame la cuota del día, o te matamos.", {"ls": 1.12, "pitch": 1.0, "tempo": 1.0}),
        ("No me hagas ir a buscarte.", {"p": 0.2})]),
    f"{B.C}/PTT-20261122-WA0005.opus": ("X332", [
        "Oe, chofer del cúster. ¿Ya viste el video?",
        "Así quedó la doce, por no hacer caso.",
        ("Si no depositas el viernes, te matamos. Tú eres el siguiente.", {"p": 0.2})]),
    f"{B.D}/PTT-20261114-WA0003.opus": ("TIO", [
        "Habla el Tío, causa. Los de la Curva no estamos jugando.",
        "Cinco mil soles por única vez, y cinco soles por pasada en la curva.",
        ("Ya te mandé la cuenta. Tienes hasta el lunes, o te matamos.", {"p": 0.2})]),
    f"{B.G}/PTT-20261115-WA0006.opus": ("TIBURON", [
        "Señor Víctor, buenas noches. Le hablan Los Tiburones del Cono.",
        "Usted tiene dieciocho unidades, y su oficina está al costado de la cochera. Todo sabemos.",
        "No pedimos dos veces. Treinta mil de inscripción.",
        ("Ya le mandé el código para que pague. Si no, matamos a sus choferes.", {"p": 0.2})]),
    f"{B.NA}/PTT-20261127-WA0003.opus": ("FLACO", [
        "Oe, Julio, escucha.",
        "Desde diciembre son veinticinco soles diarios por carro. Cada lunes, como siempre.",
        ("El que no paga, se muere. Así es esto.", {"p": 0.2})]),
}


def do_audio(tries=6):
    for rel, when, fmt, amb, snr, seed, _old in B.AUDIO:
        if rel not in NEW_AUDIO:
            continue
        who, lines = NEW_AUDIO[rel]
        sg = B.segs(who, lines)
        target = os.path.join(OUT, rel)
        for attempt in range(tries):
            B.V.build(target, sg, ambience_kind=amb, snr_db=snr, seed=seed + 100 * attempt, pitch=1.0, tempo=1.0, fmt=fmt,
                      creation_time=B.utc_iso(when) if fmt == "m4a" else None)
            ok, why = B._keywords_ok(target, os.path.basename(rel))
            print("audio", rel, "intento", attempt + 1, why, flush=True)
            if ok:
                break
        else:
            print("  !! SIN CONFIRMAR:", rel, why)


if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "all"
    tmp = tempfile.mkdtemp(prefix="amenazas_")
    if mode in ("text", "all"): do_text()
    if mode in ("images", "all"): do_images(tmp)
    if mode in ("audio", "all"): do_audio()
