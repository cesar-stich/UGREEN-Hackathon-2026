"""Quality checks for the synthetic dataset: OCR, transcription, duplicates, repeated phrases.

Uses only local models (RapidOCR, faster-whisper small). Writes ../QA-REPORTE.md.
These local models are NOT the NAS models: results show the material is legible, not what the NAS will output.
"""
import collections, glob, hashlib, os, re, subprocess, sys, unicodedata
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "dataset"))
REPORT = os.path.abspath(os.path.join(HERE, "..", "QA-REPORTE.md"))
WHISPER_DIR = os.environ.get("WHISPER_DIR", os.path.join(HERE, "whisper-models"))

EXPECT = {  # file name fragment -> (must contain [...], must NOT contain [...])  (normalized lowercase, no accents)
    "Screenshot_20261110-213318": (["0000001-0-01", "malditos del puente", "te matamos cuando estes conduciendo", "20 soles diarios"], []),
    "Screenshot_20261116-090212": (["0000001-0-01", "140.00"], []),
    "Screenshot_20261123-091045": (["0000001-0-01", "140.00"], []),
    "Screenshot_20261116-093021": (["0000001-0-01", "140.00"], []),
    "Screenshot_20261117-101544": (["0000001-0-01", "5,000.00"], []),
    "Screenshot_20261129-090811": (["0000001-0-01", "300.00"], []),
    "Screenshot_20261123-094410": ([], ["140", "0000001", "0-01"]),
    "Screenshot_20261121-200133": (["0000007-0-01", "te matamos"], []),
    "Screenshot_20261112-184510": (["0000009-0-09", "curva", "colegio y el grifo", "te matamos"], []),
    "Screenshot_20261118-221402": (["t3z-847", "instituto", "lo matamos"], []),
    "Screenshot_20261123-071533": (["advertimos"], []),
    "Screenshot_20261128-110230": (["250", "4,500", "matamos a otro chofer"], []),
    "IMG-20261111-WA0016": (["t3z-847"], []),
    "IMG-20261121-WA0009": (["b7q-302"], []),
    "IMG-20261118-WA0011": (["malditos del puente", "b7q-302"], []),
    "IMG-20261115-WA0007": (["947 000 300"], []),
    "20261126_064210": (["b7q-302"], []),
    "20261125_133512": (["c2m-519", "peligro"], []),
    "20261123_021455": (["947000188"], []),
    "20261114_080512": (["947 000 501", "tiburones del cono", "matar a sus choferes"], []),
    "PTT-20261109-WA0004": (["malditos del puente", "500", "140", "te matamos"], []),
    "PTT-20261113-WA0009": (["mercado al puente", "la cuota del dia o te matamos"], []),
    "Voz 002": (["de la curva", "comas"], []),
    "PTT-20261125-WA0021": (["proximo es otro", "c 2 m 5 1 9|c2m519|c2m 519"], []),
    "PTT-20261111-WA0007": (["140"], []),
    "Voz 003": (["terminal", "malditos del puente"], []),
    "PTT-20261122-WA0005": (["video", "te matamos"], []),
    "Voz 006": (["mercado y el puente|mercado y del puente"], []),
    "PTT-20261114-WA0003": (["de la curva", "te matamos"], []),
    "Voz 001": (["salir a trabajar"], []),
    "Voz 007": (["si no pagas ya sabes", "comas"], []),
    "Voz 008": (["mataron a mi hijo"], []),
    "PTT-20261115-WA0006": (["tiburones del cono", "matamos a sus choferes"], []),
    "Voz 004": (["entre el mercado y el puente", "cinco mil|5 mil|5000"], []),
    "Voz 005": (["entre el hospital y la fabrica"], []),
    "PTT-20261127-WA0003": (["25", "se muere"], []),
}
LEAKS = ["novoa", "salvador", "emfratasac", "sastrer", "tapisol", "metbus", "feliz", "tragepsa", "etupsa", "pachacamac", "dylan"]


def norm(s):
    s = unicodedata.normalize("NFKD", s.lower())
    s = "".join(c for c in s if not unicodedata.combining(c))
    return re.sub(r"\s+", " ", s)


def ocr_all(files):
    from rapidocr_onnxruntime import RapidOCR
    eng = RapidOCR()
    out = {}
    for p in files:
        res, _ = eng(p)
        out[p] = " | ".join(t for _, t, _ in (res or []))
    return out


def asr_all(files):
    from faster_whisper import WhisperModel
    m = WhisperModel("small", device="cpu", compute_type="int8", download_root=WHISPER_DIR)
    out = {}
    for p in files:
        pcm = subprocess.run(["ffmpeg", "-v", "error", "-i", p, "-vn", "-ac", "1", "-ar", "16000", "-f", "s16le", "-"], capture_output=True, check=True).stdout
        a = np.frombuffer(pcm, np.int16).astype(np.float32) / 32768
        segs, info = m.transcribe(a, language="es", beam_size=5)
        segs = list(segs)
        lp = float(np.mean([s.avg_logprob for s in segs])) if segs else -9
        out[p] = (" ".join(s.text.strip() for s in segs), lp)
    return out


def member_of(p):
    rel = os.path.relpath(p, ROOT).split(os.sep)
    return rel[1] if rel[0] in ("Caso-Linea47", "Nuevos") and len(rel) > 2 else rel[0]


def grams(text, n=6):
    toks = re.findall(r"[a-z0-9]+", norm(text))
    return {" ".join(toks[i:i + n]) for i in range(len(toks) - n + 1)}


def main():
    files = sorted(p for p in glob.glob(os.path.join(ROOT, "**", "*"), recursive=True) if os.path.isfile(p))
    imgs = [p for p in files if p.lower().endswith(".jpg")]
    auds = [p for p in files if p.lower().endswith((".opus", ".m4a", ".mp4"))]
    txts = [p for p in files if p.lower().endswith((".txt", ".md"))]
    ocr = ocr_all(imgs)
    asr = asr_all(auds)
    texts = {p: ocr[p] for p in imgs}
    texts.update({p: asr[p][0] for p in auds})
    for p in txts:
        texts[p] = open(p, encoding="utf-8").read()

    lines = ["# Reporte de control de calidad del dataset", "",
             "Modelos locales: RapidOCR (imágenes) y faster-whisper small (audio). No son los modelos del NAS: indican que el material es legible, no lo que el NAS producirá.", ""]
    fails = 0
    lines += ["## Palabras clave esperadas", "", "| Archivo | Resultado | Detalle |", "|---|---|---|"]
    for frag, (must, mustnot) in EXPECT.items():
        hits = [p for p in texts if frag in os.path.basename(p)]
        for p in hits:
            tx = " ".join(re.findall(r"[a-z0-9]+(?:[.,-][a-z0-9]+)*", norm(texts[p])))
            tx_compact = tx.replace(" ", "")

            def found(k):
                return any(norm(a) in tx or norm(a).replace(" ", "") in tx_compact for a in k.split("|"))
            miss = [k for k in must if not found(k)]
            bad = [k for k in mustnot if norm(k) in tx]
            ok = not miss and not bad
            fails += 0 if ok else 1
            det = ("faltan: " + ", ".join(miss) if miss else "") + (" presentes y no deberían: " + ", ".join(bad) if bad else "")
            lines.append(f"| `{os.path.relpath(p, ROOT)}` | {'OK' if ok else 'REVISAR'} | {det} |")
    lines += ["", "## Filtración de marcas o letreros reales (OCR)", ""]
    leak_found = [(os.path.relpath(p, ROOT), k) for p in imgs for k in LEAKS if k in norm(ocr[p])]
    lines.append("Ninguna." if not leak_found else "\n".join(f"- `{a}`: {k}" for a, k in leak_found))
    fails += len(leak_found)

    lines += ["", "## Archivos idénticos (SHA-256)", ""]
    by = collections.defaultdict(list)
    for p in files:
        by[hashlib.sha256(open(p, "rb").read()).hexdigest()].append(os.path.relpath(p, ROOT))
    dups = {h: v for h, v in by.items() if len(v) > 1}
    for h, v in dups.items():
        lines.append(f"- `{h[:16]}…`: " + ", ".join(f"`{x}`" for x in v))
    if len(dups) != 3:
        fails += 1; lines.append(f"- REVISAR: se esperaban exactamente 3 grupos, hay {len(dups)}")

    lines += ["", "## Frases de 6 o más palabras repetidas entre carpetas distintas", ""]
    g_by_member = collections.defaultdict(lambda: collections.defaultdict(set))
    for p, tx in texts.items():
        if "Intercambio" in p: continue
        for g in grams(tx):
            g_by_member[g][member_of(p)].add(os.path.basename(p))
    shared = {g: d for g, d in g_by_member.items() if len(d) > 1}
    if not shared:
        lines.append("Ninguna.")
    for g, d in sorted(shared.items()):
        lines.append(f"- \"{g}\": " + "; ".join(f"{m} ({', '.join(sorted(f))})" for m, f in sorted(d.items())))

    lines += ["", "## Transcripciones (Whisper local)", "", "| Archivo | Confianza media | Texto |", "|---|---|---|"]
    for p in auds:
        tx, lp = asr[p]
        lines.append(f"| `{os.path.relpath(p, ROOT)}` | {lp:.2f} | {tx[:400]} |")
    lines += ["", "## Texto leído por OCR", "", "| Archivo | Texto |", "|---|---|"]
    for p in imgs:
        lines.append(f"| `{os.path.relpath(p, ROOT)}` | {ocr[p][:500]} |")
    lines.insert(3, f"**Resultado: {'todo OK' if fails == 0 else str(fails) + ' puntos a revisar'}.**\n")
    open(REPORT, "w", encoding="utf-8").write("\n".join(lines) + "\n")
    print("report", REPORT, "fails", fails)


if __name__ == "__main__":
    main()
