import re,json,subprocess
paras=open('/home/user/UGREEN-Hackathon-2026/submission/video/pitch-script-en.txt').read().strip().split('\n\n')
sents=[]
for pi,p in enumerate(paras):
    for s in re.split(r'(?<=[.!?])\s+',p.strip()):
        sents.append({'text':s,'para':pi})
out=subprocess.run(['ffmpeg','-hide_banner','-i','voice.mp3','-af','silencedetect=noise=-30dB:d=0.2','-f','null','-'],capture_output=True,text=True).stderr
st=[float(x) for x in re.findall(r'silence_start: ([\d.]+)',out)]
en=[float(x) for x in re.findall(r'silence_end: ([\d.]+)',out)]
sil=list(zip(st,en))
dur=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0','voice.mp3'],capture_output=True,text=True).stdout)
s0=sil[0][1] if sil[0][0]<0.05 else 0.0
s1=sil[-1][0] if sil[-1][1]>dur-0.05 else dur
cand=[(a+b)/2 for a,b in sil if a>s0+0.3 and b<s1-0.2]
pts=[s0]+cand+[s1]           # index 0 = start, last = end
N=len(sents); M=len(pts)
chars=[len(s['text']) for s in sents]
tot=sum(chars); rate=(s1-s0)/(tot+N*4)   # sec per char incl pauses
pred=[rate*(c+4) for c in chars]
INF=1e18
dp=[[INF]*M for _ in range(N+1)]; bk=[[-1]*M for _ in range(N+1)]
dp[0][0]=0
for i in range(1,N+1):
    for j in range(1,M):
        if i==N and j!=M-1: continue
        best=INF;bi=-1
        for k in range(0,j):
            if dp[i-1][k]>=INF: continue
            d=pts[j]-pts[k]
            c=dp[i-1][k]+((d-pred[i-1])/max(pred[i-1],0.8))**2
            if c<best: best=c;bi=k
        dp[i][j]=best;bk[i][j]=bi
j=M-1; idx=[j]
for i in range(N,0,-1):
    j=bk[i][j]; idx.append(j)
idx=idx[::-1]
b=[pts[k] for k in idx]
for i,s in enumerate(sents): s['t0']=round(b[i],2); s['t1']=round(b[i+1],2)
json.dump({'dur':dur,'sents':sents},open('timeline.json','w'),indent=1)
for i,s in enumerate(sents): print(i,s['para'],s['t0'],s['t1'],round(s['t1']-s['t0'],1),s['text'][:45])
