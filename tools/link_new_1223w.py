# Weekly run 23 Dec: every new page -> its hub + 2-3 siblings, and siblings link back (one line at the end of the body).
import json
L = {"christmas-returns-2026-uk": ("Christmas returns deadlines 2026", ["what-to-buy-with-amazon-gift-card-uk", "how-to-redeem-amazon-gift-card-uk", "boxing-day-sales-2026-uk", "january-sales-2027-uk", "what-to-buy-with-50-amazon-gift-card-uk"]),
     "mothers-day-2027-uk": ("Mother's Day 2027 (Sunday 7 March) gift ideas", ["valentines-gifts-for-her-uk", "valentines-gifts-under-30-uk", "lego-botanicals-deals-uk", "christmas-gifts-for-mum-2026", "valentines-day-2027-uk"]),
     "valentines-day-2027-uk": ("Valentine's Day 2027: all our gift guides", ["valentines-gifts-for-her-uk", "valentines-gifts-for-him-uk", "valentines-gifts-under-30-uk", "lego-botanicals-deals-uk"])}
n = 0
for new, (txt, sibs) in L.items():
    for s in sibs:
        f = f"content/posts/guide-{s}.json"; raw = open(f).read(); p = json.loads(raw)
        if f"/guides/{new}/" in p.get("body", ""): continue
        p["body"] = p["body"].rstrip() + f"\n\nNext: [{txt}](/guides/{new}/)."; n += 1
        open(f, "w").write(json.dumps(p, ensure_ascii=False, indent=2 if raw.startswith("{\n  ") else None) + ("\n" if raw.endswith("\n") else ""))
print("links added:", n)
