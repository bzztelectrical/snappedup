# 16 Dec growth run, part 2: November gift guides. Cards refresh daily but the body text still quoted 19-30 Nov prices
# ("£247 at Amazon" under a £268 card). Drops the hard-coded "at a glance" lists (the live top-picks box does that job)
# and takes stale prices out of sentences; keeps budgets ("under £30") and buy-below targets.
import json, re, os, datetime
S = """best-gifts-for-10-year-olds-2026 best-toys-for-3-year-olds-2026 best-toys-for-5-year-olds-2026 best-toys-for-8-year-olds-2026 christmas-gifts-for-grandparents-uk christmas-gifts-under-20-uk christmas-gifts-under-30-uk christmas-gifts-under-100-uk gifts-for-boyfriend-christmas-2026 gifts-for-girlfriend-christmas-2026 gifts-for-coffee-lovers-uk gifts-for-people-who-love-cooking-uk gifts-for-gardeners-uk gifts-for-runners-uk gifts-for-music-lovers-uk gifts-for-book-lovers-uk gifts-for-teenage-boys-2026 gifts-for-teenage-girls-2026 stocking-fillers-for-adults-uk beauty-stocking-fillers-uk housewarming-gifts-uk smart-home-gifts-uk lego-gifts-for-adults-uk fitness-tracker-deals-uk prime-video-free-trial-uk prime-student-uk audible-vs-kindle-unlimited-uk""".split()
LIVE = "Amazon prices are re-checked every morning (last check {{checked}}); any price we couldn't re-check is dated on its card."
KILL = [r"^(Every|All) prices? below", r"^Amazon cards are re-checked every morning", r"^Trial and prices were last checked", r"^As of 29 November", r"^Yes, until the end of Monday 30 November", r"^Amazon is cheaper on every set here this weekend", r"^If you start the trial today, 25 November", r"^You'd miss free Black Friday", r"^For dates, see \[when is Black", r"^Their own free trial or the current Black"]
PRICE = r"(?:about |around |just )?£\d[\d,]*(?:\.\d\d)?"
def strip(t):
    if re.search(r"lowest price|just over|good price|worth buying at|or less|under £|over £|below £|less than £|between £|budget|a month|a year|annual|Clubcard|£0", t) or t.startswith("#") or "{{" in t: return t
    u = re.sub(rf" \(({PRICE})( at Amazon)?\)", "", t)
    u = re.sub(rf",? (at|for) ({PRICE})(?= (is|are|and|covers|includes|gives|makes)\b|[,;:)]|\.(?!\d)|$)", "", u)
    u = re.sub(rf", ({PRICE}),? (at|from) (Amazon|Argos|John Lewis|Very|Currys|SportsShoes)", "", u)
    if re.search(r"\.\d\d\b", u) and not re.search(r"£\d[\d,]*\.\d\d", u): return t
    return u
n = 0
for s in S:
    f = f"content/posts/guide-{s}.json"; p = json.load(open(f)); was = p["updated"]
    for d in p["deals"]: d.setdefault("pricedOn", was)
    body = p["body"]
    body = re.sub(r"(?m)^## [^\n]*at a glance[^\n]*\n+(?:- [^\n]*\n+)+", "", body + "\n")
    out = []
    for k in ("intro", "body"):
        txt = []
        for para in (p["intro"] if k == "intro" else body).split("\n"):
            keep = []
            for t in re.split(r"(?<=[.!?])\s+(?=[A-Z*\[£])", para):
                if any(re.search(x, t) for x in KILL) and t.count("**") % 2 == 0: n += 1; continue
                v = strip(t) if k == "body" else t
                n += v != t; keep.append(v)
            txt.append(" ".join(keep))
        out.append("\n".join(txt))
    p["intro"], body = out
    if LIVE not in p["intro"]: p["intro"] = p["intro"].strip() + "\n\n" + LIVE
    body = body.replace("From this year's Black Friday prices:", "Based on this year's Black Friday prices, good prices are:").replace("is the usual Black Friday price", "is the usual sale price")
    body = body.replace("### Are Lego Cyber Monday deals still on?", "### Will LEGO sets be cheaper on Boxing Day?\n\nSome will. Our [Boxing Day LEGO prices](/guides/boxing-day-lego-deals-uk/) list the lowest we've recorded for each set, so you can tell a real cut from a sticker.")
    body = body.replace("## Start it now for Black Friday", "## Start it before the Boxing Day sales").replace("A trial started today runs until late May 2027, covering Black Friday, Christmas, the January sales and the summer term.", "A trial started now runs until June 2027, covering Christmas, the January sales and the summer term.")
    body = body.replace(", or the full list of [Black Friday 2026 guides](/black-friday/)", "").replace("expect it to go back to about £150 after Cyber Monday", "it's usually about £150").replace("it's £74.99 at Amazon for Black Friday", "it's often around £75 at Amazon").replace("but the Black Friday prices above are usually as low as they go", "but Black Friday prices are usually as low as they go")
    body = re.sub(r"(?m)^### [^\n]+\?\n+(?=#|\Z)", "", body); body = re.sub(r"(?m)^## [^\n]+\n+(?=## |\Z)", "", body)
    p["body"] = re.sub(r"\n{3,}", "\n\n", body).strip(); p["updated"] = "2026-12-16"
    json.dump(p, open(f, "w"), indent=2, ensure_ascii=False)
print(n, "stale sentences/prices cleaned")
