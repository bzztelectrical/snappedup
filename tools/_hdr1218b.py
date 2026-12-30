# 18 Dec 2026 morning review, Track 1 (ChatGPT volume): scale the winning single-product "<model> deals UK" format.
# airpods-4-deals-uk (built 17 Dec) was already the #4 landing path within 24h. 18 more model pages here.
# Prices: data/amz-prices.json dated 17 Dec + today's /api/amz (API below). Only Amazon, only fresh prices.
# Rejected today: Galaxy Tab S11 (Renewed), Tab S10 FE (import), iPhone 17/17 Pro ("SIM Global"/Renewed), Pixel 10/10 Pro (implausible vs RRP),
# Meta Quest 3 512GB £940 (reseller), Fire TV Stick 4K Max listing at £99.99 (old listing; newest gen used), Xbox query returned a stand.
import json, re, datetime
TODAY = datetime.date.today().isoformat()  # 30 Dec: was fixed at 18 Dec, so every later page said "Updated 18 December"
D = json.load(open("data/amz-prices.json"))
BY = {}
for v in D.values():
    a = v.get("asin")
    if a and (a not in BY or v["at"] > BY[a]["at"]): BY[a] = v
API = {}
def price(a):
    v = BY[a]; assert v["at"][:10] >= "2026-12-17", (a, v["at"]); assert not re.search(r"renewed|refurb|\(Re", v["title"], re.I), a
    return v["p"]
NOTE = "Amazon price refreshed every morning."
A = lambda a: f"https://www.amazon.co.uk/dp/{a}"
P = lambda a: "{{p:" + a + "}}"
NEW = []
def page(slug, title, seo, desc, short, picks, faqs, see, tags):
    ds = [{"name": n, "retailer": "Amazon", "price": price(a), "url": A(a), "verdict": v, "verdictLevel": l, "note": f"{note} {NOTE}"} for (n, a, v, l, note) in picks]
    buy = [f"**{v}:** {n} ({P(a)})." for (n, a, v, l, note) in picks]
    body = "## Which to buy\n\n" + "\n".join(f"- {b}" for b in buy) + "\n\n" + "\n\n".join(f"### {q}\n\n{a}" for q, a in faqs) + "\n\nSee also: " + ", ".join(f"[{t}](/guides/{s}/)" for t, s in see) + "."
    p = {"type": "guide", "date": TODAY, "updated": TODAY, "slug": slug, "tags": list(tags), "title": title, "seoTitle": seo, "description": desc,
         "intro": f"**Short answer (checked {{{{checked}}}}): {short}**\n\nAmazon prices on each card refresh every morning.", "body": body, "deals": ds}
    json.dump(p, open(f"content/posts/guide-{slug}.json", "w"), indent=2, ensure_ascii=False); NEW.append(slug)
def deals(slug, model, lead, picks, short, faqs, rel):
    page(slug, f"{model} deals UK: today's cheapest prices",
         f"{model} Deals UK: Cheapest Price Today {{{{p:{lead}}}}} (Checked {{{{checked}}}})",
         f"{model} deals in the UK: today's Amazon price, the cheaper alternatives, and whether to buy now or wait. Checked every morning.",
         short, picks, faqs, rel, ("tech",))
SALES = "Amazon usually cuts it in the Boxing Day, Prime Day and Black Friday sales; the price at the top of this page is re-checked every morning so you can see if today is a good day."

