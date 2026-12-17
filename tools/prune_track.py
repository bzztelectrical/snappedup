# 17 Dec 2026: keep the morning price run inside its 60 minutes (~3,500 keys). Re-run after adding pages.
# 1. A search query whose last 3 answers were all one product that we also price by ID is a duplicate call: drop the query
#    and keep the ID in "asins", so the product stays tracked even if a page stops listing it.
# 2. Queries tracked since DEAD_BEFORE that have never returned a price are dropped.
# 3. Two queries that keep returning the same product: keep one.
import json, re, glob, subprocess
DEAD_BEFORE = "2026-12-15"
T = json.load(open("data/track.json")); D = json.load(open("data/amz-prices.json"))
days = sorted({h[0] for v in D.values() for h in v.get("h", [])})[-3:]
rev = subprocess.run(["git", "rev-list", "-1", f"--before={DEAD_BEFORE}", "HEAD", "--", "data/track.json"], capture_output=True, text=True).stdout.strip()
old = set(json.loads(subprocess.run(["git", "show", f"{rev}:data/track.json"], capture_output=True, text=True).stdout)["queries"]) if rev else set()
keep, asins, dup, dead, seen = [], set(T.get("asins", [])), [], [], set()
for q in T["queries"]:
    v = D.get("q=" + q); h = (v or {}).get("h", [])
    if not h:
        if q in old: dead.append(q)
        else: keep.append(q)
        continue
    last = {x[2] if len(x) > 2 else "" for x in h[-3:]}; a = v.get("asin")
    byid = D.get("asin=" + a, {}).get("h", []) if a else []
    if len(h) >= 3 and last == {a} and len(byid) >= 2 and byid[-1][0] >= days[-2]: dup.append(q); asins.add(a)
    elif len(h) >= 3 and last == {a} and a in seen: dup.append(q)  # another query already returns this exact product
    else:
        keep.append(q)
        if len(h) >= 3 and last == {a}: seen.add(a)
T["queries"] = keep; T["asins"] = sorted(asins)
json.dump(T, open("data/track.json", "w"), indent=1, ensure_ascii=False)
print(f"duplicates {len(dup)}, dead {len(dead)}, queries left {len(keep)}, ids {len(asins)}"); print("dead:", dead)
