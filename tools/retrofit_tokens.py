"""Retrofit live price tokens into older guides (growth run 9 Dec 2026).

Leak: ~115 guides hard-code prices in title/seoTitle/description/intro ("£199 at Amazon today (4 December)").
The cards refresh every morning from data/amz-prices.json, so the text above them drifts out of date and
contradicts the card. This swaps each hard-coded price for {{d:N}} (deal N's price after the daily refresh,
resolved in build.mjs) when it matches exactly one live-tracked Amazon card, and swaps "checked <date>" for
{{checked}} only when EVERY price in that field was tokenised and every priced card is live-tracked (so the
date claim stays true). Anything ambiguous is left alone. Safe to re-run (idempotent).
Usage: python3 tools/retrofit_tokens.py [--dry]
"""
import json, os, re, sys
from datetime import datetime, timedelta, timezone
from urllib.parse import urlparse, parse_qs

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
live = json.load(open(os.path.join(ROOT, "data/amz-prices.json")))
fresh = (datetime.now(timezone.utc) - timedelta(days=2)).isoformat()
DRY = "--dry" in sys.argv

def key(d):
    u = str(d.get("url", ""))
    if "amazon.co.uk" not in u and str(d.get("retailer", "")).lower() != "amazon":
        return None
    m = re.search(r"/(?:dp|gp/product)/([A-Z0-9]{10})", u, re.I)
    if m:
        return "asin=" + m.group(1).upper()
    q = ""
    try:
        q = parse_qs(urlparse(u).query).get("k", [""])[0]
    except Exception:
        pass
    if not q:
        q = re.sub(r"\([^)]*\)", " ", str(d.get("name", "")))
    q = re.sub(r"\s+", " ", q.replace("+", " ")).strip()
    return "q=" + q if q else None

def is_live(d):
    k = key(d)
    L = k and live.get(k)
    if not L or not L.get("p") or not (L.get("at", "") > fresh):
        return False
    r = L["p"] / d["price"]
    return 0.4 < r < 4

GENERIC = set("the and for with amazon new set pack inch wireless edition gen generation black white grey uk".split())
PRICE = re.compile(r"£(\d{1,3}(?:,\d{3})*|\d+)(?:\.(\d\d))?(?![\d%])")
DATE = re.compile(r"((?:checked|Checked)(?: on Amazon UK on| on Amazon UK| at Amazon on| on)?) (?:(?:Mon|Tues|Wednes|Thurs|Fri|Satur|Sun)day )?\d{1,2} (?:November|December|Nov|Dec)(?: 2026)?\b")
TODAY = re.compile(r"\b(at Amazon|on Amazon|on Amazon UK) today \((?:(?:Mon|Tues|Wednes|Thurs|Fri|Satur|Sun)day )?\d{1,2} (?:November|December)(?: 2026)?\)")

tot_p = tot_d = pages = 0
for f in sorted(os.listdir(os.path.join(ROOT, "content/posts"))):
    fp = os.path.join(ROOT, "content/posts", f)
    p = json.load(open(fp))
    if p.get("type") != "guide":
        continue
    deals = p.get("deals") or []
    priced = [(i, d) for i, d in enumerate(deals) if isinstance(d.get("price"), (int, float)) and not d.get("soldOut")]
    livemap = {i: d for i, d in priced if is_live(d)}
    all_live = priced and len(livemap) == len(priced)
    changed = False
    for fld in ["title", "seoTitle", "description", "intro"]:
        s = p.get(fld)
        if not isinstance(s, str) or "£" not in s and "checked" not in s.lower():
            continue
        def sub(m):
            global tot_p
            v = float(m.group(1).replace(",", "") + "." + (m.group(2) or "00"))
            # skip "under £50"-style budget words
            pre = s[max(0, m.start() - 12):m.start()].lower()
            if re.search(r"(under|over|below|above|than|to|from|up to|budget|around|about|-|–)\s*$", pre):
                return m.group(0)
            if re.search(r"(record|lowest|all-time|ever|half[- ]price|was|reduced|down to)[^.£]{0,25}$", s[max(0, m.start() - 40):m.start()].lower()):
                return m.group(0)  # a dated claim about that price, not just the price: leave it
            post = s[m.end():m.end() + 12].lower()
            if re.match(r"\s*(off|less|cheaper|saving|more|above|below)", post):
                return m.group(0)
            hits = [i for i, d in priced if abs(d["price"] - v) < 0.005]
            if len(hits) == 1 and hits[0] in livemap:
                tot_p += 1
                return "{{d:%d}}" % hits[0]
            if not hits:
                # stale intro price: match by product name in the text just before the price (same line/clause)
                seg = re.split(r"[\n;]|\*\*|(?<=\.)\s|\}\}|£", s[max(0, m.start() - 90):m.start()])[-1].lower()
                segw = set(re.findall(r"[a-z0-9]+", seg))
                best, top = [], 0
                for i, d in priced:
                    toks = {t for t in re.findall(r"[a-z0-9]+", re.sub(r"\([^)]*\)", " ", d["name"].lower())) if len(t) >= 3 and t not in GENERIC}
                    sc = sum(2 if re.search(r"\d", t) and re.search(r"[a-z]", t) else 1 for t in toks if t in segw)
                    if sc > top: best, top = [i], sc
                    elif sc == top and sc: best.append(i)
                if top >= 2 and len(best) == 1 and best[0] in livemap:
                    tot_p += 1
                    return "{{d:%d}}" % best[0]
            nonlocal_missed[0] += 1
            return m.group(0)
        nonlocal_missed = [0]
        s2 = PRICE.sub(sub, s)
        if nonlocal_missed[0] == 0 and all_live:
            s3 = DATE.sub(lambda m: m.group(1) + " {{checked}}", s2)
            s3 = TODAY.sub(lambda m: m.group(1) + " today ({{checked}})", s3)
            if s3 != s2:
                tot_d += 1
            s2 = s3
        if s2 != s:
            p[fld] = s2
            changed = True
    if changed:
        pages += 1
        if not DRY:
            open(fp, "w").write(json.dumps(p, ensure_ascii=False, indent=2))
print(f"{'DRY ' if DRY else ''}tokenised {tot_p} prices and {tot_d} date phrases on {pages} guides")
