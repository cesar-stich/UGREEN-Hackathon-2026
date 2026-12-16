#!/usr/bin/env python3
"""Fail if a relative link or image in a Markdown/HTML file points to a missing file. Usage: python3 tools/ci/check_links.py ."""
import re,os,sys,urllib.parse
root=sys.argv[1]; bad=[]
for dp,dn,fs in os.walk(root):
    if '.git' in dp or 'uliya-skill-kit' in dp or 'datos-prueba/dataset' in dp: continue
    for f in fs:
        if not f.endswith(('.md','.html')): continue
        p=os.path.join(dp,f); t=open(p,encoding='utf-8',errors='ignore').read()
        links=re.findall(r'\]\(([^)\s]+)(?:\s+"[^"]*")?\)',t)+re.findall(r'(?:src|href)="([^"]+)"',t)
        for l in links:
            if re.match(r'^(https?:|mailto:|#|data:)',l): continue
            q=urllib.parse.unquote(l.split('#')[0].split('?')[0])
            if not q: continue
            tgt=os.path.normpath(os.path.join(dp,q))
            if not os.path.exists(tgt): bad.append((os.path.relpath(p,root),l))
for b in bad: print(*b)
print("missing",len(bad)); sys.exit(1 if bad else 0)
