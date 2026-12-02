"""Phone screenshots rendered from HTML with Chromium (Playwright, Node).

Generic messaging and wallet UIs (no real logos or brand names), Android-like
status bar, 412x915 CSS px at DPR 2.625 (1081x2402 px, a common Android size).
Every screen carries a small "SYNTHETIC TEST" mark.
"""
import base64, html, json, os, subprocess, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
FONT = "'Inter', 'DejaVu Sans', 'Noto Color Emoji', sans-serif"


def _b64(path):
    with open(path, "rb") as f:
        return "data:image/jpeg;base64," + base64.b64encode(f.read()).decode()


def esc(s):
    return html.escape(s).replace("\n", "<br>")


STATUS_CSS = """
.sb{height:26px;display:flex;align-items:center;justify-content:space-between;padding:0 14px;font-size:13.5px;font-weight:600;color:#111}
.sb .r{display:flex;align-items:center;gap:6px}
.sig{display:flex;align-items:flex-end;gap:1.5px;height:11px}
.sig i{display:block;width:3px;background:#111;border-radius:1px}
.bat{width:22px;height:11px;border:1.6px solid #111;border-radius:3px;position:relative;padding:1px}
.bat:after{content:'';position:absolute;right:-4px;top:3px;width:2px;height:4px;background:#111;border-radius:1px}
.bat b{display:block;height:100%;background:#111;border-radius:1px}
.mark{position:fixed;right:8px;bottom:62px;font:700 9px/1 'DejaVu Sans',sans-serif;color:#fff;background:rgba(0,0,0,.42);padding:3px 5px;border-radius:3px;letter-spacing:.3px;z-index:9}
"""


def status_bar(time_txt, battery=57, net="4G"):
    bars = "".join(f"<i style='height:{h}px'></i>" for h in (4, 6, 8, 11))
    return (f"<div class='sb'><span>{time_txt}</span><span class='r'><span style='font-size:11px'>{net}</span>"
            f"<span class='sig'>{bars}</span><span style='font-size:12.5px'>{battery}%</span>"
            f"<span class='bat'><b style='width:{battery}%'></b></span></span></div>")


CHAT_CSS = STATUS_CSS + """
*{box-sizing:border-box;margin:0;padding:0}
body{width:412px;height:915px;overflow:hidden;font-family:%s;background:#efeae2}
.top{background:#fff;border-bottom:1px solid #e6e6e6}
.ab{height:58px;display:flex;align-items:center;padding:0 10px;gap:10px}
.back{font-size:22px;color:#222;width:18px}
.av{width:38px;height:38px;border-radius:50%%;background:#cfd6db;display:flex;align-items:flex-end;justify-content:center;overflow:hidden}
.av:before{content:'';width:16px;height:16px;border-radius:50%%;background:#fff;position:relative;top:-8px}
.ttl{flex:1;min-width:0}
.ttl b{display:block;font-size:16.5px;font-weight:600;color:#111;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.ttl s{display:block;text-decoration:none;font-size:12.5px;color:#667781;margin-top:1px}
.ic{display:flex;gap:20px;color:#222;font-size:19px}
.chat{position:absolute;top:85px;bottom:58px;left:0;right:0;padding:10px 9px;display:flex;flex-direction:column;justify-content:flex-end;gap:3px;
 background-color:#efeae2;background-image:radial-gradient(rgba(0,0,0,.035) 1.2px,transparent 1.3px),radial-gradient(rgba(0,0,0,.025) 1px,transparent 1.1px);
 background-size:22px 22px,13px 13px;background-position:0 0,7px 9px}
.chip{align-self:center;background:#fff;color:#54656f;font-size:12px;padding:5px 11px;border-radius:8px;margin:8px 0 6px;box-shadow:0 1px .5px rgba(0,0,0,.13);text-transform:uppercase}
.sys{align-self:center;background:#ffeecd;color:#54656f;font-size:12px;padding:6px 12px;border-radius:8px;margin:6px 18px;text-align:center;line-height:1.35}
.m{max-width:80%%;padding:6px 8px 7px 9px;border-radius:9px;font-size:15.5px;line-height:1.33;color:#111b21;box-shadow:0 1px .5px rgba(0,0,0,.13);position:relative;word-wrap:break-word}
.in{align-self:flex-start;background:#fff;border-top-left-radius:0}
.out{align-self:flex-end;background:#d9fdd3;border-top-right-radius:0}
.t{float:right;font-size:11px;color:#667781;margin:7px 0 -4px 9px;white-space:nowrap}
.tk{color:#53bdeb;margin-left:3px;letter-spacing:-3px}
.img{padding:3px;max-width:72%%}
.img img{display:block;width:100%%;border-radius:7px}
.img .t{position:absolute;right:9px;bottom:7px;margin:0;color:#fff;text-shadow:0 0 3px rgba(0,0,0,.6)}
.vid .pl{position:absolute;left:50%%;top:50%%;width:46px;height:46px;margin:-23px;border-radius:50%%;background:rgba(0,0,0,.45)}
.vid .pl:after{content:'';position:absolute;left:18px;top:13px;border-left:15px solid #fff;border-top:10px solid transparent;border-bottom:10px solid transparent}
.vid .du{position:absolute;left:10px;bottom:7px;color:#fff;font-size:11.5px;text-shadow:0 0 3px rgba(0,0,0,.6)}
.voice{display:flex;align-items:center;gap:9px;min-width:238px}
.voice .pb{width:0;height:0;border-left:13px solid #8696a0;border-top:8px solid transparent;border-bottom:8px solid transparent;margin-left:4px}
.voice .wf{flex:1;height:22px;display:flex;align-items:center;gap:2px}
.voice .wf i{display:block;width:2.4px;background:#8696a0;border-radius:2px}
.voice .ph{width:34px;height:34px;border-radius:50%%;background:#cfd6db}
.voice .du{position:absolute;left:58px;bottom:4px;font-size:11px;color:#667781}
.del{color:#8696a0;font-style:italic}
.bar{position:absolute;bottom:0;left:0;right:0;height:58px;display:flex;align-items:center;gap:7px;padding:0 6px}
.inp{flex:1;height:44px;background:#fff;border-radius:22px;display:flex;align-items:center;padding:0 14px;color:#8696a0;font-size:16px;gap:12px}
.mic{width:46px;height:46px;border-radius:50%%;background:#1d9f86;display:flex;align-items:center;justify-content:center}
.mic:before{content:'';width:9px;height:15px;border-radius:5px;background:#fff}
""" % (FONT,)


def _waveform(seed):
    import random
    r = random.Random(seed)
    return "".join(f"<i style='height:{r.randint(4, 21)}px'></i>" for _ in range(36))


def chat_html(contact, subtitle, status_time, items, battery=57, net="4G", out_html=None):
    rows = []
    for k, it in enumerate(items):
        if "chip" in it:
            rows.append(f"<div class='chip'>{esc(it['chip'])}</div>")
        elif "sys" in it:
            rows.append(f"<div class='sys'>{esc(it['sys'])}</div>")
        else:
            side = "in" if it.get("dir", "in") == "in" else "out"
            tick = "<span class='tk'>✓✓</span>" if side == "out" else ""
            t = f"<span class='t'>{it['t']}{tick}</span>"
            if it.get("img"):
                cls = "vid" if it.get("video") else ""
                extra = ("<span class='pl'></span><span class='du'>" + it.get("dur", "0:12") + "</span>") if it.get("video") else ""
                cap = f"<div style='padding:4px 5px 2px'>{esc(it['caption'])}</div>" if it.get("caption") else ""
                rows.append(f"<div class='m {side} img {cls}'><img src='{_b64(it['img'])}'>{extra}{t}{cap}</div>")
            elif it.get("voice"):
                rows.append(f"<div class='m {side}' style='padding:8px 9px 14px'><div class='voice'><span class='ph'></span><span class='pb'></span>"
                            f"<span class='wf'>{_waveform(k)}</span></div><span class='du'>{it['voice']}</span>{t}</div>")
            elif it.get("deleted"):
                rows.append(f"<div class='m {side}'><span class='del'>🚫 Se eliminó este mensaje.</span>{t}</div>")
            else:
                rows.append(f"<div class='m {side}'>{esc(it['text'])}{t}</div>")
    page = f"""<!doctype html><html><head><meta charset='utf-8'><style>{CHAT_CSS}</style></head><body>
<div class='top'>{status_bar(status_time, battery, net)}
<div class='ab'><span class='back'>←</span><span class='av'></span><span class='ttl'><b>{esc(contact)}</b><s>{esc(subtitle)}</s></span>
<span class='ic'><span>▢</span><span>✆</span><span>⋮</span></span></div></div>
<div class='chat'>{''.join(rows)}</div>
<div class='bar'><div class='inp'><span>☺</span><span style='flex:1'>Mensaje</span><span>⎘</span></div><div class='mic'></div></div>
<div class='mark'>SYNTHETIC TEST</div></body></html>"""
    return page


WALLET_CSS = STATUS_CSS + """
*{box-sizing:border-box;margin:0;padding:0}
body{width:412px;height:915px;overflow:hidden;font-family:%s;background:#f3f6f6;color:#13302f}
.hd{background:#0e6f6c;color:#fff;padding:0 0 18px}
.hd .sb{color:#fff}.hd .sig i,.hd .bat b{background:#fff}.hd .bat{border-color:#fff}.hd .bat:after{background:#fff}
.hd .row{display:flex;align-items:center;justify-content:space-between;padding:12px 18px 0;font-size:18px;font-weight:700;letter-spacing:.2px}
.card{margin:-6px 14px 0;background:#fff;border-radius:16px;box-shadow:0 2px 8px rgba(0,0,0,.08);padding:24px 20px 16px;text-align:center}
.ok{width:62px;height:62px;border-radius:50%%;background:#19a974;margin:0 auto 12px;display:flex;align-items:center;justify-content:center}
.ok:before{content:'';width:24px;height:12px;border-left:5px solid #fff;border-bottom:5px solid #fff;transform:rotate(-45deg);margin-top:-6px}
.ttl{font-size:19px;font-weight:700;margin-bottom:6px}
.amt{font-size:38px;font-weight:800;letter-spacing:-.5px;margin:8px 0 4px}
.to{font-size:15px;color:#4b6766;margin-bottom:16px}
.dl{text-align:left;border-top:1px dashed #cfdcdb;padding-top:10px}
.dl div{display:flex;justify-content:space-between;gap:10px;padding:8px 0;font-size:14.5px;border-bottom:1px solid #eef3f3}
.dl span{color:#6b8584}.dl b{font-weight:600;color:#13302f;text-align:right}
.btns{display:flex;gap:10px;margin:18px 14px 0}
.btns div{flex:1;text-align:center;padding:13px 0;border-radius:24px;font-weight:700;font-size:15px}
.b1{background:#0e6f6c;color:#fff}.b2{background:#e3efee;color:#0e6f6c}
.foot{text-align:center;font-size:11.5px;color:#7b9392;margin-top:14px;padding:0 24px;line-height:1.4}
""" % (FONT,)


def receipt_html(amount, to_name, account, bank, date_txt, op, from_acct, status_time, battery=64, note="pago"):
    return f"""<!doctype html><html><head><meta charset='utf-8'><style>{WALLET_CSS}</style></head><body>
<div class='hd'>{status_bar(status_time, battery)}<div class='row'><span>BilleteraSur</span><span style='font-size:22px'>✕</span></div></div>
<div class='card'><div class='ok'></div><div class='ttl'>¡Transferencia exitosa!</div>
<div class='amt'>S/ {amount}</div><div class='to'>Para <b>{esc(to_name)}</b></div>
<div class='dl'>
<div><span>Cuenta destino</span><b>{esc(account)}</b></div>
<div><span>Entidad destino</span><b>{esc(bank)}</b></div>
<div><span>Fecha y hora</span><b>{esc(date_txt)}</b></div>
<div><span>N.° de operación</span><b>{esc(op)}</b></div>
<div><span>Cuenta de origen</span><b>{esc(from_acct)}</b></div>
<div><span>Mensaje</span><b>{esc(note)}</b></div></div></div>
<div class='btns'><div class='b2'>Compartir</div><div class='b1'>Ir al inicio</div></div>
<div class='foot'>Guarda esta constancia como sustento de tu operación.</div>
<div class='mark'>SYNTHETIC TEST</div></body></html>"""


QR_CSS = STATUS_CSS + """
*{box-sizing:border-box;margin:0;padding:0}
body{width:412px;height:915px;overflow:hidden;font-family:%s;background:#0e6f6c;color:#fff;text-align:center}
.sb{color:#fff}.sig i,.bat b{background:#fff}.bat{border-color:#fff}.bat:after{background:#fff}
h1{font-size:20px;margin:26px 0 6px}
p{font-size:14px;opacity:.9}
.box{background:#fff;border-radius:18px;margin:26px 34px 0;padding:22px;color:#13302f}
.box img{width:100%%;display:block}
.nm{font-size:22px;font-weight:800;margin-top:14px}
.nb{font-size:18px;margin-top:4px;letter-spacing:.5px}
.sm{font-size:12.5px;opacity:.85;margin:22px 30px 0;line-height:1.4}
""" % (FONT,)


def qr_html(name, number, qr_png, status_time):
    with open(qr_png, "rb") as f:
        src = "data:image/png;base64," + base64.b64encode(f.read()).decode()
    return f"""<!doctype html><html><head><meta charset='utf-8'><style>{QR_CSS}</style></head><body>
{status_bar(status_time, 41)}<h1>Escanea para pagar</h1><p>Paga con BilleteraSur desde cualquier banco</p>
<div class='box'><img src='{src}'><div class='nm'>{esc(name)}</div><div class='nb'>{esc(number)}</div></div>
<div class='sm'>Monto libre. Comparte este código para recibir pagos.</div><div class='mark'>SYNTHETIC TEST</div></body></html>"""


NOTE_CSS = """
*{box-sizing:border-box;margin:0;padding:0}
body{width:412px;height:732px;overflow:hidden;font-family:%s;background:#fffef7;color:#1b1b1b;padding:26px 24px}
h1{font-size:22px;font-weight:800;letter-spacing:.3px}
h2{font-size:14px;color:#666;font-weight:600;margin:4px 0 18px}
h3{font-size:16px;margin:14px 0 6px}
li{list-style:none;font-size:17px;font-weight:600;padding:3px 0;letter-spacing:.6px}
.ok{color:#137a3a}.no{color:#b3261e}
.f{margin-top:18px;font-size:15px;font-weight:800}
.mark{position:fixed;right:8px;bottom:8px;font:700 9px/1 'DejaVu Sans',sans-serif;color:#fff;background:rgba(0,0,0,.42);padding:3px 5px;border-radius:3px}
""" % (FONT,)


def padron_html(title, subtitle, ok_plates, owe_plates, footer, signature):
    ok = "".join(f"<li class='ok'>✅ {p}</li>" for p in ok_plates)
    no = "".join(f"<li class='no'>❌ {p}</li>" for p in owe_plates)
    return f"""<!doctype html><html><head><meta charset='utf-8'><style>{NOTE_CSS}</style></head><body>
<h1>{esc(title)}</h1><h2>{esc(subtitle)}</h2><h3>AL DÍA</h3><ul>{ok}</ul><h3>DEBEN</h3><ul>{no}</ul>
<div class='f'>{esc(footer)}</div><div class='f'>{esc(signature)}</div><div class='mark'>SYNTHETIC TEST</div></body></html>"""


def render(jobs):
    """jobs: list of (html_text, out_jpg, width, height, dsf)."""
    with tempfile.TemporaryDirectory() as td:
        spec = []
        for i, (page, out, w, h, dsf) in enumerate(jobs):
            p = os.path.join(td, f"p{i}.html")
            with open(p, "w", encoding="utf-8") as f:
                f.write(page)
            spec.append({"html": p, "out": os.path.abspath(out), "width": w, "height": h, "dsf": dsf, "quality": 90})
        jp = os.path.join(td, "jobs.json")
        json.dump(spec, open(jp, "w"))
        subprocess.run(["node", os.path.join(HERE, "render_html.js"), jp], check=True)
