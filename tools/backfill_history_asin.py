# One-off (16 Dec growth run): h[] rows were [day, price] with no product ID, so a search key ("q=…") whose top result
# changed mixed two products' prices into one "lowest we've tracked". Rebuilds [day, price, asin] from git history.
import json, subprocess
P = "data/amz-prices.json"
D = json.load(open(P))
seen = {}
for c in reversed(subprocess.check_output(["git", "log", "--format=%H", "--", P], text=True).split()):
    try: snap = json.loads(subprocess.check_output(["git", "show", f"{c}:{P}"], stderr=subprocess.DEVNULL))
    except Exception: continue
    for k, v in snap.items():
        if v.get("asin") and v.get("at") and v.get("p") is not None:
            seen.setdefault((k, v["at"][:10]), {})[v["p"]] = v["asin"]
            if v.get("h"): seen.setdefault((k, v["h"][-1][0]), {})[v["h"][-1][1]] = v["asin"]
ok = miss = 0
for k, v in D.items():
    for r in v.get("h") or []:
        a = k[5:] if k.startswith("asin=") else seen.get((k, r[0]), {}).get(r[1])
        del r[2:]
        if a: r.append(a); ok += 1
        else: miss += 1
json.dump(D, open(P, "w"), ensure_ascii=False, separators=(",", ":"))
print("rows with product ID", ok, "unknown", miss)
