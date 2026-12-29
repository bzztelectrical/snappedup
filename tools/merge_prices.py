"""Merge the price bot's files into whatever is on main now (28 Dec: a clash threw away a whole price run).
Usage: merge_prices.py <dir with the bot's copies> . For each product keep the newest row; keep every key from both sides."""
import json, os, sys
bot = sys.argv[1]
def when(v): return max(str(v.get("at") or ""), str(v.get("np") or "")) if isinstance(v, dict) else ""
for name in ("amz-prices.json", "search-tried.json", "price-registry.json"):
    b, m = os.path.join(bot, name), os.path.join("data", name)
    if not os.path.exists(b): continue
    raw = open(b, encoding="utf-8").read(); B = json.loads(raw)
    M = json.load(open(m, encoding="utf-8")) if os.path.exists(m) else {}
    if isinstance(B, dict) and isinstance(M, dict):
        out = dict(M)
        for k, v in B.items():
            if k not in M or when(v) >= when(M[k]): out[k] = v
    else: out = B
    multi = raw.count("\n") > 2
    txt = json.dumps(out, ensure_ascii=False, **({"indent": 1} if multi else {"separators": (",", ":")}))
    txt = txt.encode("utf-8", "ignore").decode("utf-8")  # 29 Dec: half a cut emoji or fancy letter threw away the 15:28 run
    open(m, "w", encoding="utf-8").write(txt)
    print(name, "bot", len(B), "main", len(M), "merged", len(out))
