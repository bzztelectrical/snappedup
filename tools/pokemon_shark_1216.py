# 16 Dec: ETB page had no product cards at all although Pokémon is our #2 landing topic; Shark vs Dyson led with shops that don't pay us.
# Also archives (noindex, out of sitemap) expired Black Friday pages for shops we have no programme with.
import json, re
D = json.load(open("data/amz-prices.json")); BY = {}
for v in D.values():
    a = v.get("asin")
    if a and (a not in BY or v["at"] > BY[a]["at"]): BY[a] = v
P = lambda a: "{{p:" + a + "}}"; R = lambda a: "{{range:" + a + "}}"
def card(n, a, v, l, note):
    assert BY[a]["at"][:10] >= "2026-12-15", a
    return {"name": n, "retailer": "Amazon", "price": BY[a]["p"], "url": f"https://www.amazon.co.uk/dp/{a}", "verdict": v, "verdictLevel": l, "note": note + " Amazon price refreshed every morning."}
def load(s): f = f"content/posts/guide-{s}.json"; return f, json.load(open(f))
def dump(f, p): assert len(p["seoTitle"]) <= 65 and 70 <= len(p["description"]) <= 160, (len(p["seoTitle"]), len(p["description"])); json.dump(p, open(f, "w"), indent=2, ensure_ascii=False)

f, p = load("pokemon-elite-trainer-box-deals-uk"); b = p["body"]
b = re.sub(r"### Will there be Pokémon ETB deals on Black Friday\?.*?(?=\*\*More guides)", "### Will Pokémon ETBs be cheaper after Christmas?\n\nSets people still want rarely drop, and they can sell out. Newer main sets sometimes dip a few pounds in January. If a box is at or below £49.99 from Amazon itself, that's already a fair price.\n\n### Which Elite Trainer Box is the best present?\n\nThe 30th Celebration box for a fan of any age, or Prismatic Evolutions for someone who loves Eevee and its evolutions. If they just want packs to open, a [booster bundle](/guides/pokemon-etb-vs-booster-bundle-uk/) costs less.\n\n", b, flags=re.S)
b = b.replace("anniversary sets go even higher.", "anniversary sets go even higher.\n\nFor comparison, Amazon's prices at our daily checks: 30th Celebration has been " + R("B0H8SV3WJ8") + ".")
b = b.replace("is rolling out in waves through November", "rolled out in waves through November").replace("is sending Delta Reign invites before release", "sent Delta Reign invites before release")
p.update(updated="2026-12-16", body=b, seoTitle="Pokémon Elite Trainer Box UK: ETBs in Stock at RRP Today", title="Pokémon Elite Trainer Box deals UK: ETBs at or below RRP today",
 description="Pokémon Elite Trainer Boxes at or under RRP on Amazon UK: Prismatic Evolutions, 30th Celebration and Ascended Heroes, with prices checked every morning.",
 intro=f"**Short answer (checked {{{{checked}}}}): three Elite Trainer Boxes are listed on Amazon at or below the £49.99 RRP: Prismatic Evolutions at {P('B0DLPL7LC5')}, the 30th Celebration box at {P('B0H8SV3WJ8')} and Ascended Heroes at {P('B0G3CY83L5')}.** Buy only if the page says dispatched from and sold by Amazon, because marketplace sellers often charge two or three times as much.\n\nA standard box should cost £40 to £55 in the UK. Delta Reign, the newest main set, came out on 6 November 2026 with an RRP of £49.99. Stock changes by the hour before Christmas, so check the delivery date too.",
 deals=[card("Pokémon TCG 30th Celebration Elite Trainer Box", "B0H8SV3WJ8", "Best present", "great", "9 packs, a full-art promo card, sleeves and dice from the anniversary set."),
  card("Pokémon TCG Prismatic Evolutions Elite Trainer Box", "B0DLPL7LC5", "Most wanted", "great", "The Eevee set everyone chases. Often sold well above RRP elsewhere."),
  card("Pokémon TCG Ascended Heroes Elite Trainer Box", "B0G3CY83L5", "Newer set", "great", "9 packs and a full-art promo from the Mega Evolution series."),
  card("Pokémon TCG Delta Reign Booster Bundle (6 packs)", "B0HG3RVZLW", "Cheaper per pack", "good", "Just the packs, from the newest main set."),
  card("Pokémon TCG Mega Moonlit Tin, Mega Gengar ex", "B0GWK631XY", "Under £25", "good", "Four packs and a foil promo in a tin.")])
dump(f, p)

f, p = load("shark-vs-dyson-cordless"); b = p["body"]
b = re.sub(r"## Price: what to pay.*?(?=### Is Shark as good as Dyson\?)", f"""## Price: what to pay

Shark is usually cheaper and discounted more often, but check the history before you trust a 'deal' on either. What each has cost on Amazon at our daily checks:

- **Dyson V8 Origin:** {R('B0C144B7XQ')}
- **Dyson V10 Konical with auto-empty dock:** {R('B0GR5PGML1')}
- **Dyson V12 Detect Slim Absolute:** {R('B0B1PCD8SN')}. Argos had it at £349.99 in November, so don't pay over £400.
- **Shark Stratos IZ400UK:** {R('B0B42KZTH2')}
- **Shark PowerPro Pet:** {R('B0DSQZ6T9M')}

For more prices, see our [Dyson deals](/guides/dyson-black-friday-deals-2026/) and [Shark deals](/guides/shark-black-friday-deals-2026/) guides, or the [Boxing Day vacuum prices to beat](/guides/boxing-day-vacuum-deals-uk/).

""", b, flags=re.S)
b = re.sub(r"### Should I wait for Black Friday\?\n\n[^\n]*", f"### Should I wait for the Boxing Day sales?\n\nFor a Dyson V12 or the V10 with the dock, yes: both are well above what they cost a few weeks ago. The Dyson V8 Origin at {P('B0C144B7XQ')} and Shark PowerPro Pet at {P('B0DSQZ6T9M')} are already close to their lowest, so there's little to gain.", b)
p.update(updated="2026-12-16", body=b, description="Shark vs Dyson cordless vacuums compared on weight, pet hair, battery, warranty and price, with today's Amazon UK price for each model worth buying.",
 intro=f"**Short answer (checked {{{{checked}}}}): buy a Shark if you have pets or long hair, or want a longer warranty; buy a Dyson if light weight matters most. The best-value Shark on Amazon is the PowerPro Pet at {P('B0DSQZ6T9M')}, and the cheapest Dyson is the V8 Origin at {P('B0C144B7XQ')}.**\n\nBoth brands clean about as well as each other at the same price. The real differences are weight, pet hair handling, extras and how often they're discounted.",
 deals=[card("Shark PowerPro Pet cordless vacuum IZ380UKT", "B0DSQZ6T9M", "Best value Shark", "great", "Anti hair wrap and a flexible wand for less than any Dyson."),
  card("Dyson V8 Origin cordless vacuum", "B0C144B7XQ", "Cheapest Dyson", "great", "Light and simple, with up to 40 minutes' running time. Best for flats and small homes."),
  card("Dyson V10 Konical cordless vacuum", "B0GR6CYS31", "Best value Dyson", "great", "More suction than the V8 without paying for the dock."),
  card("Shark Stratos cordless vacuum IZ400UK", "B0B42KZTH2", "Best for carpets", "great", "Strong suction and odour control, but heavy at about 4.1kg."),
  card("Shark PowerDetect Clean and Empty IA3241UKT", "B0GNSQTYHY", "Empties itself", "good", "Comes with a dock that empties the bin for you."),
  card("Dyson V12 Detect Slim Absolute", "B0B1PCD8SN", "Wait for a sale", "wait", "Our favourite light Dyson, but far above its November price.")])
dump(f, p)

for s in ["argos-black-friday-2026", "boots-black-friday-2026", "currys-black-friday-2026", "very-black-friday-2026", "hamleys-black-friday-2026", "edifier-black-friday-deals-2026-uk", "sim-only-black-friday-deals-2026", "mattress-black-friday-deals-2026", "smeg-black-friday-deals-2026", "beauty-advent-calendars-2026", "cult-beauty-advent-calendar-2026"]:
    f, p = load(s); p["archived"] = "2026-12-16"; json.dump(p, open(f, "w"), indent=2, ensure_ascii=False)

# leftover stale sentences found by tools/leak_audit.py
def fix(s, pairs):
    f, p = load(s)
    for a, b in pairs:
        hit = False
        for k in ("title", "seoTitle", "description", "intro", "body"):
            if isinstance(p.get(k), str) and a in p[k]: p[k] = p[k].replace(a, b); hit = True
        for d in p.get("deals", []):
            if a in d.get("note", ""): d["note"] = d["note"].replace(a, b); hit = True
        assert hit, (s, a)
    json.dump(p, open(f, "w"), indent=2, ensure_ascii=False)
fix("audible-vs-kindle-unlimited-uk", [(" and you'll also get Black Friday Week member prices", " for faster delivery and Prime Video too")])
fix("best-toys-for-3-year-olds-2026", [("; Amazon's Black Friday price runs until 30 November", "")]) 
fix("best-toys-for-8-year-olds-2026", [("; Amazon's sale price runs until 30 November", "")])
fix("gifts-for-music-lovers-uk", [(" All prices below were reported by TechRadar and T3 on 30 November 2026 (Cyber Monday), the last day of the Black Friday sale, so some may rise from tomorrow.", ""), ("AirPods Pro 3 are at a record-low £155.98", "AirPods Pro 3 have the strongest noise cancelling of any AirPods earbuds")])
fix("lego-gifts-for-adults-uk", [("The biggest percentage cut on an adult set this weekend, about £65 off", "One of the bigger cuts we've seen on an adult set")])
