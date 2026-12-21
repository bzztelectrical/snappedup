# 21 Dec: links.
import json, re
L = {
 "what-to-buy-with-25-amazon-gift-card-uk": ("£25 Amazon gift card ideas", ["what-to-buy-with-amazon-gift-card-uk", "gift-cards-christmas-uk", "amazon-boxing-day-sale-2026"]),
 "what-to-buy-with-50-amazon-gift-card-uk": ("£50 Amazon gift card ideas", ["what-to-buy-with-amazon-gift-card-uk", "gift-cards-christmas-uk", "amazon-boxing-day-sale-2026"]),
 "what-to-buy-with-100-amazon-gift-card-uk": ("£100 Amazon gift card ideas", ["what-to-buy-with-amazon-gift-card-uk", "gift-cards-christmas-uk", "amazon-boxing-day-sale-2026"]),
 "new-ipad-what-to-do-first-uk": ("New iPad: what to do first", ["ipad-accessories-uk", "ipad-deals-uk", "boxing-day-ipad-deals-uk"]),
 "new-nintendo-switch-2-what-to-do-first-uk": ("New Switch 2: what to do first", ["nintendo-switch-2-accessories-uk", "nintendo-switch-2-console-deals-uk", "boxing-day-nintendo-switch-2-deals-uk"]),
 "new-airpods-what-to-do-first-uk": ("New AirPods: what to do first", ["airpods-accessories-uk", "airpods-4-deals-uk", "airpods-pro-deals-uk"]),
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
