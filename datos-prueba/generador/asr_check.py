import sys, subprocess, numpy as np
from faster_whisper import WhisperModel
m = WhisperModel("small", device="cpu", compute_type="int8", download_root="whisper-models")
for f in sys.argv[1:]:
    pcm = subprocess.run(["ffmpeg","-v","error","-i",f,"-ac","1","-ar","16000","-f","s16le","-"],capture_output=True,check=True).stdout
    a = np.frombuffer(pcm, np.int16).astype(np.float32)/32768
    segs, info = m.transcribe(a, language="es", beam_size=5)
    print("=====", f, "dur=%.1f" % info.duration)
    for s in segs:
        print("[%5.1f] (lp=%.2f nsp=%.2f) %s" % (s.start, s.avg_logprob, s.no_speech_prob, s.text.strip()))
