# 21 Dec 2026 (owner 10:13: "look into what's trending… what people are searching on Google… align to that… move rapidly").
# Google UK autocomplete today: "boxing day sales vs black friday", "boxing day sales better than black friday",
# "amazon boxing day vs black friday", "january sales vs black friday". We answer it with our own data: the Amazon price we
# listed for each product in our guides during Black Friday week (git history of content/posts, 26 Nov – 1 Dec; lowest
# listed that week) vs today's price from data/amz-prices.json (dated 20-21 Dec). Phone/AirPods cases excluded (accessories).
# Re-run on 26-27 Dec with Boxing Day prices (the page says so).
import json, subprocess, re
exec(open("tools/_hdr1218b.py").read())
NEW = []
log = subprocess.check_output(["git", "log", "--since=2026-11-26", "--until=2026-12-01 23:59", "--format=%H %ad", "--date=short", "--", "content/posts"]).decode().split("\n")
commits = {}
for l in log:
    if l.strip(): c, d = l.split(); commits.setdefault(d, c)
bf = {}
for day, h in sorted(commits.items()):
    for f in subprocess.check_output(["git", "ls-tree", "--name-only", h, "content/posts/"]).decode().split():
        try: p = json.loads(subprocess.check_output(["git", "show", f"{h}:{f}"]))
        except Exception: continue
        for d in p.get("deals", []) or []:
            u = d.get("url", ""); m = re.search(r"/dp/([A-Z0-9]{10})", u)
            if m and "amazon.co.uk" in u and isinstance(d.get("price"), (int, float)):
                a = m.group(1); bf[a] = min(bf.get(a, 9e9), d["price"])
rows = []
for a, b in bf.items():
    v = BY.get(a)
    if not v or v["at"][:10] < "2026-12-20" or re.search(r"renewed|refurb|\bcase\b|cover", v["title"], re.I): continue
    if not 0.5 < v["p"] / b < 2: continue
    rows.append((a, re.split(r"\s[|–-]\s|, (?=[A-Z0-9])", v["title"])[0][:60], b, v["p"]))
rows.sort(key=lambda r: r[3] / r[2])
n = len(rows); ch = [r for r in rows if r[3] < r[2] - 0.005]; dr = [r for r in rows if r[3] > r[2] + 0.005]; same = n - len(ch) - len(dr)
pct = lambda k: round(100 * k / n)
avg_up = round(100 * sum(r[3] / r[2] - 1 for r in dr) / len(dr)) if dr else 0
print(n, len(ch), same, len(dr), avg_up)
tbl = "| Product | Black Friday week | Today (checked {{checked}}) | Change |\n|---|---|---|---|\n" + "\n".join(
    f"| [{nm}](https://www.amazon.co.uk/dp/{a}) | £{b:,.2f} | {P(a)} | {'−' if p < b - 0.005 else '+' if p > b + 0.005 else ''}{'same' if abs(p - b) <= 0.005 else f'£{abs(p - b):,.2f}'} |" for a, nm, b, p in rows)
short = (f"not so far. Of {n} Amazon UK products we listed during Black Friday week, {len(ch)} ({pct(len(ch))}%) are cheaper today, {same} ({pct(same)}%) are the same price and "
         f"{len(dr)} ({pct(len(dr))}%) cost more, on average {avg_up}% more. If something on your list is back at or below its Black Friday price, that's a real deal; otherwise Boxing Day (26 Dec) is when to check again")
picks = [(nm, a, "Cheaper than Black Friday" if p < b - 0.005 else "Same as Black Friday", "great" if p < b - 0.005 else "good", f"We listed it at £{b:,.2f} in Black Friday week.") for a, nm, b, p in rows if p <= b + 0.005][:8]
faqs = [("Is Boxing Day cheaper than Black Friday?", f"Usually not for the same product. In our data {pct(len(dr))}% of products cost more on 21 December than in Black Friday week and only {pct(len(ch))}% were cheaper. Boxing Day sales tend to repeat Black Friday prices on some items (often Amazon's own devices and big brands) rather than beat them. We'll update this page with Boxing Day prices on 26-27 December."),
        ("Is the Amazon Boxing Day sale better than Black Friday?", "Amazon's Boxing Day sale is smaller than its Black Friday event: fewer Lightning-style deals and more clearance of Christmas stock. The best approach is to compare today's price with the Black Friday price, which is what the table on this page does."),
        ("Are the January sales better than Black Friday?", "For tech and toys, rarely: January sales mostly clear Christmas stock and winter clothing. Toys that went up before Christmas (LEGO, Yoto, Magna-Tiles in our data) often drop back in January."),
        ("When does the Amazon Boxing Day sale start?", "Amazon UK's Boxing Day deals usually go live on 26 December, sometimes from Christmas Day evening. See our [Amazon Boxing Day sale 2026](/guides/amazon-boxing-day-sale-2026/) guide."),
        ("How did you work this out?", f"We took the Amazon UK price we listed for each product in our guides during Black Friday week (26 November to 1 December 2026; the lowest if it changed that week) and compared it with the price from our daily Amazon check today. {n} products had both; phone and earbud cases were left out. More in our [price change study](/guides/amazon-christmas-price-changes-2026-study/).")]
page("boxing-day-vs-black-friday-prices-uk", "Boxing Day vs Black Friday 2026: is Boxing Day cheaper? (Amazon UK price data)",
     "Boxing Day vs Black Friday 2026 UK: Is It Cheaper? Our Amazon Price Data (Checked {{checked}})",
     f"Is Boxing Day cheaper than Black Friday? We compared {n} Amazon UK products: {pct(len(ch))}% are cheaper now, {pct(len(dr))}% cost more. Full table, updated with Boxing Day prices.",
     short, picks, faqs,
     [("Amazon Boxing Day sale 2026", "amazon-boxing-day-sale-2026"), ("Boxing Day sales 2026 UK", "boxing-day-sales-2026-uk"), ("January sales 2027", "january-sales-2027-uk"), ("Christmas price change study", "amazon-christmas-price-changes-2026-study")],
     ("deals", "boxing-day"))
p = json.load(open("content/posts/guide-boxing-day-vs-black-friday-prices-uk.json"))
p["body"] = f"## Black Friday price vs today: all {n} products\n\n{tbl}\n\n" + p["body"]
p["date"] = p["updated"] = "2026-12-21"
json.dump(p, open("content/posts/guide-boxing-day-vs-black-friday-prices-uk.json", "w"), indent=2, ensure_ascii=False)
print(NEW)
