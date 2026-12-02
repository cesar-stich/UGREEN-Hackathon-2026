"""Synthetic voice notes and phone recorder memos (v2).

Piper TTS (local, open es_MX voices) -> per-segment pitch/tempo (rubberband) ->
optional "far" talker -> ambience generated with numpy -> phone-like processing ->
  * "opus": Ogg Opus 16 kHz mono (WhatsApp voice note style, PTT-*.opus)
  * "m4a":  AAC 48 kHz mono with creation_time metadata (phone voice recorder style)
All content is synthetic test data.
"""
import os, subprocess, tempfile, wave
import numpy as np
from piper import PiperVoice, SynthesisConfig

SR = 16000
HERE = os.path.dirname(os.path.abspath(__file__))
VOICES = {
    "ald": os.path.join(HERE, "voices", "es_MX-ald-medium.onnx"),
    "claude": os.path.join(HERE, "voices", "es_MX-claude-high.onnx"),
}
_loaded = {}


def voice(name):
    if name not in _loaded:
        _loaded[name] = PiperVoice.load(VOICES[name])
    return _loaded[name]


def tts(name, text, length_scale=1.0, noise_scale=0.667, noise_w=0.8):
    v = voice(name)
    cfg = SynthesisConfig(length_scale=length_scale, noise_scale=noise_scale, noise_w_scale=noise_w)
    with tempfile.NamedTemporaryFile(suffix=".wav", delete=False) as f:
        p = f.name
    with wave.open(p, "wb") as w:
        v.synthesize_wav(text, w, syn_config=cfg)
    x, sr = read_wav(p)
    os.unlink(p)
    return x, sr


def ff(args):
    subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y"] + args, check=True)


def write_wav(path, x, sr):
    y = np.clip(x, -1, 1)
    with wave.open(path, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr)
        w.writeframes((y * 32767).astype(np.int16).tobytes())


def read_wav(path):
    with wave.open(path) as w:
        sr = w.getframerate()
        x = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float32) / 32768
    return x, sr


def shaped_noise(n, rng, slope=0.0, lo=None, hi=None):
    X = np.fft.rfft(rng.standard_normal(n))
    f = np.fft.rfftfreq(n, 1 / SR)
    f[0] = f[1]
    X *= 1 / f ** (slope / 2)
    if lo: X[f < lo] = 0
    if hi: X[f > hi] = 0
    y = np.fft.irfft(X, n)
    return y / (np.std(y) + 1e-9)


def env_bumps(n, rng, count, width_s, depth):
    t = np.arange(n) / SR
    e = np.zeros(n)
    for _ in range(count):
        c = rng.uniform(0, n / SR); w = width_s * rng.uniform(0.6, 1.4)
        e += np.exp(-0.5 * ((t - c) / w) ** 2) * rng.uniform(0.5, 1.0)
    return 1 + depth * e


def horn(n, rng, at_s, dur=0.45, level=0.25):
    y = np.zeros(n)
    i0 = int(at_s * SR); m = min(int(dur * SR), n - i0)
    if m <= 0: return y
    t = np.arange(m) / SR
    sig = sum(np.sign(np.sin(2 * np.pi * f0 * t)) * 0.5 for f0 in (rng.uniform(380, 420), rng.uniform(480, 520)))
    fade = np.minimum(1, np.minimum(t / 0.02, (dur - t) / 0.05))
    y[i0:i0 + m] = sig * fade * level
    return y


def motorbike(n, rng, at_s, dur=3.5, level=0.35):
    y = np.zeros(n)
    i0 = int(at_s * SR); m = min(int(dur * SR), n - i0)
    if m <= 0: return y
    t = np.arange(m) / SR
    f0 = rng.uniform(55, 75) * (1 + 0.25 * t / dur)
    ph = 2 * np.pi * np.cumsum(f0) / SR
    saw = sum(np.sin(k * ph) / k for k in range(1, 18))
    sh = np.exp(-0.5 * ((t - dur / 2) / (dur / 4)) ** 2)
    y[i0:i0 + m] = saw * sh * level
    return y


def siren(n, rng, level=0.2):
    t = np.arange(n) / SR
    f = 750 + 280 * np.sin(2 * np.pi * 0.35 * t + rng.uniform(0, 6))
    ph = 2 * np.pi * np.cumsum(f) / SR
    far = env_bumps(n, rng, 1, max(1.0, n / SR / 2), 0.8) / 1.8
    return np.sin(ph) * level * far


def ambience(kind, n, rng):
    if kind == "calle":
        base = 0.55 * shaped_noise(n, rng, 2.0, 20, 600) + 0.25 * shaped_noise(n, rng, 1.0, 200, 6000)
        base *= env_bumps(n, rng, max(1, n // (SR * 4)), 1.2, 1.5)
        for _ in range(rng.integers(1, 3)):
            base += horn(n, rng, rng.uniform(0.5, max(0.6, n / SR - 1)), level=rng.uniform(0.15, 0.3))
        base += motorbike(n, rng, rng.uniform(0, max(0.1, n / SR - 3)), level=rng.uniform(0.2, 0.4))
        return base
    if kind == "bus":
        t = np.arange(n) / SR
        f0 = 38 + 3 * np.sin(2 * np.pi * 0.07 * t)
        ph = 2 * np.pi * np.cumsum(f0) / SR
        drone = sum(np.sin(k * ph) / k ** 0.8 for k in range(1, 30))
        rattle = (rng.random(n) < 0.0015) * rng.standard_normal(n) * 3
        return 0.25 * drone + 0.5 * shaped_noise(n, rng, 2.0, 20, 1500) + 0.2 * rattle
    if kind == "casa":
        t = np.arange(n) / SR
        hum = 0.05 * np.sin(2 * np.pi * 60 * t) + 0.02 * np.sin(2 * np.pi * 120 * t)
        tv = 0.12 * shaped_noise(n, rng, 0.5, 300, 3000) * env_bumps(n, rng, n // SR + 1, 0.3, 2.0)
        return 0.35 * shaped_noise(n, rng, 1.0, 50, 7000) + hum + tv
    if kind == "noche":
        dogs = np.zeros(n)
        for _ in range(rng.integers(1, 3)):
            at = int(rng.uniform(0, max(1, n - SR)))
            for b in range(int(rng.integers(2, 4))):
                i0 = at + int(b * 0.35 * SR); m = min(int(0.12 * SR), n - i0)
                if m > 0:
                    tt = np.arange(m) / SR
                    dogs[i0:i0 + m] += np.sin(2 * np.pi * 520 * tt) * np.exp(-tt / 0.05) * 0.25
        return 0.3 * shaped_noise(n, rng, 1.5, 40, 5000) + dogs + 0.3 * shaped_noise(n, rng, 2.0, 20, 300)
    if kind == "viento":
        gust = env_bumps(n, rng, n // SR + 2, 0.5, 4.0)
        return (1.2 * shaped_noise(n, rng, 2.5, 10, 900) + 0.5 * shaped_noise(n, rng, 1.0, 300, 7000)) * gust
    if kind == "fuego":
        crackle = (rng.random(n) < 0.004) * rng.standard_normal(n) * 4
        roar = shaped_noise(n, rng, 1.8, 30, 2500) * env_bumps(n, rng, n // SR + 1, 0.6, 1.0)
        return 0.7 * roar + 0.5 * crackle + siren(n, rng, 0.25)
    raise ValueError(kind)


def thump(n, rng, at, level=0.6):
    y = np.zeros(n)
    m = int(0.08 * SR); i0 = max(0, min(int(at), n - m))
    t = np.arange(m) / SR
    y[i0:i0 + m] = np.sin(2 * np.pi * 70 * t) * np.exp(-t / 0.015) * level + rng.standard_normal(m) * np.exp(-t / 0.005) * level * 0.4
    return y


def _segment(td, k, s, pitch, tempo):
    x, sr0 = tts(s.get("v", "ald"), s["t"], s.get("ls", 1.0), s.get("ns", 0.667), s.get("nw", 0.8))
    nz = np.nonzero(np.abs(x) > 0.01)[0]
    if len(nz): x = x[max(0, nz[0] - 400): nz[-1] + 800]
    raw = os.path.join(td, f"seg{k}.wav"); out = os.path.join(td, f"seg{k}_16.wav")
    write_wav(raw, x, sr0)
    p = s.get("pitch", pitch); tp = s.get("tempo", tempo)
    chain = f"rubberband=pitch={p}:tempo={tp}:formant=preserved,aresample={SR}"
    if s.get("far"):
        chain += ",lowpass=f=1900,aecho=0.8:0.6:45|80:0.35|0.25"
    ff(["-i", raw, "-af", chain, "-ac", "1", out])
    y, _ = read_wav(out)
    return y * s.get("g", 0.32 if s.get("far") else 1.0)


def build(out_path, segments, ambience_kind="calle", snr_db=12.0, seed=1, pitch=1.0, tempo=1.0,
          lead=0.5, tail=0.6, fmt="opus", creation_time=None, title=None, bitrate=None):
    """segments: [{v, t, ls, p(pause after), pitch, tempo, far, g}]"""
    rng = np.random.default_rng(seed)
    with tempfile.TemporaryDirectory() as td:
        parts = []
        for k, s in enumerate(segments):
            parts.append(_segment(td, k, s, pitch, tempo))
            parts.append(np.zeros(int(SR * s.get("p", 0.35)), dtype=np.float32))
        sp = np.concatenate(parts)
        n_sp = len(sp)
        wob = 10 ** ((2 * np.sin(2 * np.pi * rng.uniform(0.1, 0.3) * np.arange(n_sp) / SR + rng.uniform(0, 6))) / 20)
        sp = sp * wob
        L = int(lead * SR); T = int(tail * SR); n = L + n_sp + T
        track = np.zeros(n); track[L:L + n_sp] = sp
        amb = ambience(ambience_kind, n, rng)
        p_s = np.mean(sp[np.abs(sp) > 0.01] ** 2) + 1e-12; p_n = np.mean(amb ** 2) + 1e-12
        amb *= np.sqrt(p_s / (p_n * 10 ** (snr_db / 10)))
        mix = track + amb
        if fmt == "opus":
            mix = mix + thump(n, rng, 0.05 * SR) + thump(n, rng, n - 0.15 * SR, 0.4)
        mix = mix / (np.max(np.abs(mix)) + 1e-9) * 0.9
        mix = np.tanh(mix * 1.2) / np.tanh(1.2)
        mixwav = os.path.join(td, "mix.wav")
        write_wav(mixwav, mix, SR)
        meta = []
        if creation_time: meta += ["-metadata", f"creation_time={creation_time}"]
        if title: meta += ["-metadata", f"title={title}"]
        if fmt == "opus":
            chain = "highpass=f=150,lowpass=f=7000,acompressor=threshold=-20dB:ratio=3:attack=5:release=120,alimiter=limit=0.97"
            ff(["-i", mixwav, "-af", chain, "-ac", "1", "-ar", str(SR), "-c:a", "libopus", "-b:a", bitrate or "24k",
                "-application", "voip", "-map_metadata", "-1", "-f", "ogg", out_path])
        else:
            chain = "highpass=f=80,acompressor=threshold=-22dB:ratio=2.5:attack=8:release=150,alimiter=limit=0.97,aresample=48000"
            ff(["-i", mixwav, "-af", chain, "-ac", "1", "-c:a", "aac", "-b:a", bitrate or "96k", "-map_metadata", "-1"] + meta +
               ["-movflags", "+faststart", "-f", "mp4", out_path])
    return out_path
