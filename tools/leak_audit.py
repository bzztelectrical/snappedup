# Weekly leak audit (16 Dec growth run). Run after `node build.mjs`: python3 tools/leak_audit.py [--full]
# Reports links that can't earn, stale/unpriced cards, mismatched Amazon listings, expired promo copy, empty price
# tokens and over-long Google titles. Read-only.
import json, re, glob, sys, html, datetime, collections, os
from urllib.parse import urlparse, parse_qs
FULL = "--full" in sys.argv
D = json.load(open("data/amz-prices.json"))
today = datetime.date.today()
def age(iso): return (today - datetime.date.fromisoformat(iso[:10])).days
R = collections.OrderedDict()
def add(k, v): R.setdefault(k, []).append(v)
def key(d):
    u = d.get("url", ""); m = re.search(r"/(?:dp|gp/product)/([A-Z0-9]{10})", u)
    if m: return "asin=" + m.group(1)
    if "amazon.co.uk" not in u: return None
    q = parse_qs(urlparse(u).query).get("k", [""])[0] or re.sub(r"\([^)]*\)", " ", d["name"])
    return "q=" + re.sub(r"\s+", " ", q.replace("+", " ")).strip()
STOP = set("the and for with new amazon apple set pack edition black white uk gen 2nd 1st 3rd generation series men women kids inch".split())
W = lambda s: {w for w in re.sub(r"[^a-z0-9 ]", " ", s.lower()).split() if len(w) > 2 and w not in STOP}
for f in sorted(glob.glob("content/posts/guide-*.json") + glob.glob("content/posts/*.json")):
    p = json.load(open(f))
    if p.get("type") != "guide" or p.get("draft") or f in R.setdefault("_seen", []): continue
    R["_seen"].append(f); s = p["slug"]; ds = p.get("deals") or []
    amz = [d for d in ds if "amazon.co.uk" in d.get("url", "")]
    non = [d for d in ds if d not in amz]
    if ds and not amz: add("guide with no Amazon card", s)
    if not ds: add("guide with no cards", s)
    for d in non: add("non-Amazon card", f"{s}: {d['name'][:45]} [{d.get('retailer')}]")
    for d in amz:
        k = key(d); L = D.get(k)
        if not k.startswith("asin"): add("search-link card (no product page)", f"{s}: {d['name'][:50]}")
        if d.get("price") == 0 or d.get("soldOut"): continue
        if not L: add("card never priced by the bot", f"{s}: {d['name'][:45]} £{d.get('price')}  {k}"); continue
        if age(L["at"]) > 3: add("card price older than 3 days", f"{s}: {d['name'][:45]} £{d.get('price')} ({L['at'][:10]}) {k}")
        t = L.get("title", "")
        if re.search(r"renewed|refurb|\(Re", t, re.I) and not re.search("renewed|refurb", d["name"], re.I): add("card points to a Renewed listing", f"{s}: {d['name'][:40]} -> {t}")
        a, b = W(d["name"]), W(t)
        if a and len(a & b) / len(a) < 0.34: add("listing title does not match card", f"{s}: {d['name'][:50]} -> {t[:70]}")
        r = L["p"] / d["price"] if d.get("price") else 1
        if r <= .4 or r >= 4: add("card price frozen (live price outside guard)", f"{s}: {d['name'][:40]} £{d['price']} vs live £{L['p']}")
del R["_seen"]
# built pages
for f in sorted(glob.glob("dist/**/index.html", recursive=True)):
    u = f[4:-10]
    if u.startswith("/src/"): continue
    h = open(f).read()
    for m in re.finditer(r'href="(https?://[^"]+)"', h):
        x = html.unescape(m.group(1)); H = urlparse(x).hostname or ""
        if H.endswith("amazon.co.uk") and "tag=snappedup-21" not in x: add("Amazon link without our tag", f"{u} {x}")
        if "audible.co.uk" in H: add("audible.co.uk link (earns nothing)", u)
    t = html.unescape(re.search(r"<title>(.*?)</title>", h, re.S).group(1))
    if u.startswith("/guides/"):
        if len(t) > 70: add("Google title over 70 characters", f"{u} {len(t)}")
        main = h[h.find("<h1"):]
        txt = html.unescape(re.sub(r"<script.*?</script>|<[^>]+>", " ", main[:main.find("More buying guides")], flags=re.S))
        if re.search(r"\(\s*\)|\bis\s+(today|against|and)\b|£\s|\bat\s+[.,]|from\s*\(|\(\s*vs|vs\s*\)", txt + t): add("possible empty price token", f"{u} {re.search(r'.{30}(?:\(\s*\)|is +(?:today|against|and)|£ |at +[.,]|from *\(|\( *vs|vs *\)).{20}', (txt+t).replace(chr(10),' ')).group(0) if re.search(r'.{30}(?:\(\s*\)|is +(?:today|against|and)|£ |at +[.,]|from *\(|\( *vs|vs *\)).{20}', (txt+t).replace(chr(10),' ')) else ''}")
        for m in re.finditer(r"[^.]{0,70}(wait for black friday|black friday (?:is|starts|week)|this weekend|ends (?:today|tomorrow|cyber monday|30 nov)|until 30 nov|tomorrow)[^.]{0,50}", txt, re.I): add("time-sensitive copy to check", f"{u} …{m.group(0).strip()}…")
        i = main.find("amazon.co.uk")
        if i < 0 or "quick-picks" not in main[:6000]: add("no top-picks box", u)
for k, v in R.items():
    print(f"\n## {k}: {len(v)}")
    for x in (v if FULL else v[:12]): print("  ", x)
