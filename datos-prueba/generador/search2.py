import json, sys, time, subprocess, urllib.parse
UA = "synthetic-test-data-builder/0.1 (research prototype)"
API = "https://commons.wikimedia.org/w/api.php"
def get(params):
    url = API + "?" + urllib.parse.urlencode(params)
    for i in range(5):
        r = subprocess.run(["curl", "-s", "--max-time", "30", "-A", UA, "-w", "\n%{http_code}", url], capture_output=True, text=True)
        body, code = r.stdout.rsplit("\n", 1)
        if code == "200":
            return json.loads(body)
        time.sleep(5 * (i + 1))
    raise SystemExit("failed %s %s" % (code, url))
titles = []
for q in sys.argv[1:]:
    d = get({"action": "query", "format": "json", "list": "search", "srsearch": q, "srnamespace": 6, "srlimit": 20})
    titles += [x["title"] for x in d["query"]["search"] if x["title"].lower().endswith((".jpg", ".jpeg", ".png"))]
    time.sleep(2)
titles = list(dict.fromkeys(titles))
out = []
for i in range(0, len(titles), 20):
    d = get({"action": "query", "format": "json", "titles": "|".join(titles[i:i+20]), "prop": "imageinfo",
             "iiprop": "url|extmetadata|size", "iiurlwidth": 640})
    for p in d["query"]["pages"].values():
        ii = p.get("imageinfo", [{}])[0]; md = ii.get("extmetadata", {})
        out.append({"title": p["title"], "w": ii.get("width"), "h": ii.get("height"), "thumb": ii.get("thumburl"),
                    "url": ii.get("url"), "page": ii.get("descriptionurl"),
                    "license": md.get("LicenseShortName", {}).get("value", ""),
                    "artist": md.get("Artist", {}).get("value", "")[:300],
                    "date": md.get("DateTimeOriginal", {}).get("value", "")[:40]})
    time.sleep(2)
prev = []
try: prev = json.load(open("results.json"))
except Exception: pass
have = {r["title"] for r in prev}
prev += [r for r in out if r["title"] not in have]
json.dump(prev, open("results.json", "w"), ensure_ascii=False, indent=1)
for r in out:
    print(r["license"][:14].ljust(14), str(r["w"]).rjust(5), r["date"][:10].ljust(10), r["title"][:95])
