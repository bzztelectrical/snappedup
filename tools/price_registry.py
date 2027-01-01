# 19 Dec 2026: every /price/<slug>/ URL we have ever published must keep working (ChatGPT/OAI-SearchBot cite them;
# Cloudflare AI Crawl Control showed ~1,050 404s in 7 days, nearly all /price/ pages that vanished when a product's
# price went stale, was pruned from tracking, or its Amazon title changed). This scans the git history of
# data/amz-prices.json plus the current file and writes data/price-registry.json: {asin: {slugs: [...], last: {...}}}.
# build.mjs uses it to 301 old slugs to the live page, or keep a "last checked" page up when the price is stale.
# Usage: python3 tools/price_registry.py   (the prices workflow runs it after each refresh)
import json, re, subprocess, unicodedata, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "data/price-registry.json")
BAD = re.compile(r"refurbished|renewed|compatible with|replacement|for ps5|for playstation|case for|cover for|faceplate", re.I)
def short(t):
    s = re.split(r"\s[|–-]\s|, (?=[A-Z0-9])", str(t))[0]
    return re.sub(r"\s+", " ", s).strip()[:70]
def slug_of(t, a):
    s = unicodedata.normalize("NFKD", short(t).lower())
    s = re.sub(r"[^\w\s-]", "", s, flags=re.A)
    s = re.sub(r"[\s_-]+", "-", s).strip("-")[:60]
    return s + "-" + a.lower()
def records(d):
    for k, v in d.items():
        m = re.match(r"^asin=([A-Z0-9]{10})$", k); a = m.group(1) if m else v.get("asin")
        if not a or not v.get("title") or not isinstance(v.get("p"), (int, float)): continue
        if v.get("hv"): continue  # 1 Jan: short-lived sale items
        if BAD.search(v["title"]) and not k.startswith("asin="): continue
        if k.startswith("q="):
            toks = [w for w in re.sub(r"[^a-z0-9 ]", " ", k[2:].lower()).split() if len(w) > 2 and not re.match(r"^(the|and|for|with|inch|pack|set|uk|new|men|women|kids|gift|gifts)$", w)]
            tl = re.sub(r"[^a-z0-9 ]", " ", v["title"].lower())
            if toks and sum(w in tl for w in toks) / len(toks) < 0.6: continue
        yield a, v
try: reg = json.load(open(OUT))
except Exception: reg = {}
def add(d):
    for a, v in records(d):
        r = reg.setdefault(a, {"slugs": [], "last": {}})
        s = slug_of(v["title"], a)
        if s not in r["slugs"]: r["slugs"].append(s)
        if (v.get("at") or "") >= (r["last"].get("at") or ""):
            r["last"] = {"title": v["title"], "p": v["p"], "at": v.get("at", ""), "slug": s}
if not reg:  # first run: walk history, one commit per day
    log = subprocess.check_output(["git", "-C", ROOT, "log", "--format=%H %ad", "--date=short", "--reverse", "--", "data/amz-prices.json"]).decode().split("\n")
    byday = {}
    for line in log:
        if line.strip(): h, day = line.split(); byday[day] = h
    for day, h in sorted(byday.items()):
        try: add(json.loads(subprocess.check_output(["git", "-C", ROOT, "show", f"{h}:data/amz-prices.json"])))
        except Exception as e: print("skip", day, e)
add(json.load(open(os.path.join(ROOT, "data/amz-prices.json"))))
json.dump(reg, open(OUT, "w"), separators=(",", ":"), ensure_ascii=False)
print(len(reg), "asins,", sum(len(r["slugs"]) for r in reg.values()), "slugs")
