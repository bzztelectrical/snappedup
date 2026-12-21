# 21 Dec: links.
import json, re
L = {
 "boxing-day-vs-black-friday-prices-uk": ("Boxing Day vs Black Friday: our price data", ["amazon-boxing-day-sale-2026", "boxing-day-sales-2026-uk", "january-sales-2027-uk", "black-friday-2026-live-deals-uk", "amazon-christmas-price-changes-2026-study", "boxing-day-apple-deals-uk", "boxing-day-airpods-deals-uk", "boxing-day-lego-deals-uk"]),
}
n = 0
for slug, (text, hosts) in L.items():
    for h in hosts:
        f = f"content/posts/guide-{h}.json"; p = json.load(open(f)); b = p.get("body", "")
        if f"/guides/{slug}/" in b: continue
        link = f"[{text}](/guides/{slug}/)"
        m = list(re.finditer(r"See also: (.*)$", b, re.M))
        if m:
            x = m[-1]; line = x.group(1).rstrip()
            new = (line[:-1] if line.endswith(".") else line) + f", {link}."
            b = b[:x.start(1)] + new + b[x.end(1):]
        else:
            b = b.rstrip() + f"\n\nSee also: {link}."
        p["body"] = b; open(f, "w").write(json.dumps(p, indent=2, ensure_ascii=False) + ("\n" if open(f).read().endswith("\n") else "")); n += 1
print("links added:", n)
