# 30 Dec 2026 evening: refresh 2 top-10 ChatGPT landers (slugs and titles unchanged; no layout change).
# airpods-black-friday-deals-2026 (#3 lander): Pro 3 rose £179 -> £189 today; AirPods 5 wireless-case fell £129 -> £119 on 28 Dec (now £10 over
#   the standard pair, so "worth it only at £99-£109" was wrong); AirPods 4 ANC £129 -> £169 on 27 Dec. Price-switched copy + ChatGPT-style FAQs.
# pokemon-tcg-black-friday-deals-2026 (#4 lander): Ascended Heroes ETB £40.49 -> £44.99 (no longer cheapest); Mega Clefable tin card is now a
#   £37.36 marketplace listing (was £19.99) -> moved to "prices to avoid"; Chaos Rising bundle £61.99; Christmas-morning/posting copy is stale;
#   Delta Reign ETB £44.99 sold by Amazon added. Prices from data/amz-prices.json dated 30 Dec (asserted).
import json, re
D = json.load(open("data/amz-prices.json"))
BY = {}
for v in D.values():
    a = v.get("asin")
    if a and v.get("p") and (a not in BY or v["at"] > BY[a]["at"]): BY[a] = v
def pr(a): v = BY[a]; assert v["at"][:10] >= "2026-12-30", (a, v["at"]); return v["p"]
TODAY = "2026-12-30"

def sync(p):
    for x in p["deals"]:
        m = re.search(r"dp/(\w+)", x["url"])
        if m and m.group(1) in BY and BY[m.group(1)]["at"][:10] >= "2026-12-29": x["price"] = BY[m.group(1)]["p"]

# ---------- AirPods ----------
f = "content/posts/guide-airpods-black-friday-deals-2026.json"; p = json.load(open(f))
assert pr("B0FQF32239") == 189 and pr("B0HJB8ZJT5") == 119 and pr("B0HJB781TY") == 109
p["intro"] = ("**Short answer (checked {{checked}}): the best AirPods for most people are the AirPods 5 at {{p:B0HJB781TY}} on Amazon UK. "
 "The AirPods 5 with the wireless charging case are {{p:B0HJB8ZJT5}}, only a little more, so get that one if you have a wireless charger. "
 "The AirPods Pro 3 are {{p:B0FQF32239}} against Apple's £219{{below:B0FQF32239:180|, back near their December price of £179.|; they were £179 for most of December and went up on 30 December, so if you can wait, wait for that price to return.}}** "
 "Buy the Pro 3 for commutes, flights and the gym. {{below:B0DGHYDYJL:105|The older AirPods 4 with noise cancelling are down to {{p:B0DGHYDYJL}}, so they're the cheapest good pair today.|Skip the AirPods 4 with noise cancelling at {{p:B0DGHYDYJL}}: the newer AirPods 5 cost less.}}"
 "\n\nAmazon prices on each card refresh every morning.")
b = p["body"]
old = "- **AirPods 5 with wireless case:** worth it at about £99–{{p:B0HJB781TY}} not at {{p:B0HJB8ZJT5}}+."
assert old in b
b = b.replace(old, "- **AirPods 5 with wireless case:** worth it when it's within about £10–£15 of the standard AirPods 5 ({{p:B0HJB781TY}}). Today it's {{p:B0HJB8ZJT5}}, down from £129 before Christmas.")
old = "- **AirPods Pro 3:** £155.98 was the Black Friday low. £175–£179 is a good price; Apple charges £219."
assert old in b
b = b.replace(old, "- **AirPods Pro 3:** £155.98 was the Black Friday low and £179 the price for most of December. £175–£179 is a good price; Apple charges £219.")
new_faq = ("### How much are AirPods in the UK right now?\n\nOn Amazon UK (checked {{checked}}): AirPods 5 {{p:B0HJB781TY}}, AirPods 5 with wireless charging case {{p:B0HJB8ZJT5}}, AirPods Pro 3 {{p:B0FQF32239}} and AirPods Max 2 {{p:B0GSS2Q1HR}}.\n\n"
 "### Are AirPods on sale after Christmas?\n\nThe AirPods 5 have held at {{p:B0HJB781TY}}, £10 under Apple's £119, and the wireless-case version dropped to {{p:B0HJB8ZJT5}} on 28 December. The Pro 3 went the other way, up from £179 to {{p:B0FQF32239}} on 30 December. We re-check every morning and this page updates by itself.\n\n"
 "### Is the AirPods 5 wireless charging case worth it?\n\nAt today's {{p:B0HJB8ZJT5}}, yes if you already have a wireless or MagSafe charger: it's only a few pounds more than the standard {{p:B0HJB781TY}} pair. Otherwise the USB-C case does the same job.\n\n"
 "### Which AirPods are the best value in 2027?\n\nThe AirPods 5 at {{p:B0HJB781TY}}: newest model, noise cancelling, and the lowest price of any current AirPods. The Pro 3 are worth the extra for noisy commutes and flights.\n\n")
anchor = "### Are AirPods cheaper on Amazon than at Apple?"
assert anchor in b
b = b.replace(anchor, new_faq + anchor, 1)
b = b.replace("Today Amazon has the Pro 3 at {{p:B0FQF32239}} against Apple's £219", "Today Amazon has the Pro 3 at {{p:B0FQF32239}} against Apple's £219")
p["body"] = b; sync(p); p["updated"] = TODAY
json.dump(p, open(f, "w"), indent=2, ensure_ascii=False)

# ---------- Pokémon TCG ----------
f = "content/posts/guide-pokemon-tcg-black-friday-deals-2026.json"; p = json.load(open(f))
assert pr("B0G3CY83L5") == 44.99 and pr("B0H8SV3WJ8") == 44.99 and pr("B0HG3MQDWP") == 44.99 and pr("B0GWKCLH6G") > 30 and pr("B0HG3RVZLW") < 25
p["intro"] = ("**Short answer (checked {{checked}}): every current Pokémon Elite Trainer Box sold by Amazon UK is {{p:B0H8SV3WJ8}} today, £5 under the £49.99 RRP: "
 "30th Celebration, the newest set Delta Reign ({{p:B0HG3MQDWP}}), Ascended Heroes, Prismatic Evolutions and Destined Rivals. For packs, the Delta Reign and Prismatic Evolutions Booster Bundles are {{p:B0HG3RVZLW}} (six packs), "
 "and the Mega Gengar Moonlit Tin is {{p:B0GWK631XY}} with four packs.**\n\n"
 "Every price is Amazon's own and refreshes each morning. Skip marketplace listings for the same boxes at two or three times RRP: today the Mega Clefable tin is {{p:B0GWKCLH6G}} from a marketplace seller against the Gengar tin's {{p:B0GWK631XY}}.")
b = p["body"]
old = "- **Cheapest ETB:** Pokémon TCG: Mega Evolution Ascended Heroes Elite Trainer Box ({{p:B0G3CY83L5}})."
assert old in b
b = b.replace(old, "- **Newest set ETB:** Pokémon TCG: Mega Evolution Delta Reign Elite Trainer Box ({{p:B0HG3MQDWP}}).\n- **Also at the same price:** Pokémon TCG: Mega Evolution Ascended Heroes Elite Trainer Box ({{p:B0G3CY83L5}}).")
old = "- **Second tin:** Pokémon TCG: Mega Moonlit Tin (Mega Clefable ex) ({{p:B0GWKCLH6G}}).\n"
assert old in b; b = b.replace(old, "")
old = "Some listings are well over RRP: a second 30th Celebration Elite Trainer Box listing is {{p:B0H78BB9TY}}, and the Chaos Rising Booster Bundle is {{p:B0HV7S4J8R}} against a usual £24.99 RRP."
assert old in b
b = b.replace(old, "Some listings are well over RRP: a second 30th Celebration Elite Trainer Box listing is {{p:B0H78BB9TY}}, the Chaos Rising Booster Bundle is {{p:B0HV7S4J8R}} against a usual £24.99 RRP, and the Mega Clefable Moonlit Tin is {{p:B0GWKCLH6G}} (the Gengar tin is {{p:B0GWK631XY}}).")
b = b.replace("- **Delta Reign** (6 November 2026): the newest set.", "- **Delta Reign** (6 November 2026): the newest set. The next, Flowing Fists, is due on 5 February 2027.")
old = "Anything at or below these is a fair price. Independent shops and marketplace sellers often charge £60 or more for new ETBs, so don't pay over RRP for a box that's going to be opened on Christmas morning."
assert old in b
b = b.replace(old, "Anything at or below these is a fair price. Independent shops and marketplace sellers often charge £60 or more for new ETBs, so don't pay over RRP: Amazon restocks main-set boxes every few weeks.")
old = "Many Amazon Christmas prices come with free fast delivery for [Prime](https://www.amazon.co.uk/amazonprime) members, so a free trial is worth it if you're ordering close to Christmas. Check our [Christmas last posting dates](/guides/christmas-last-posting-dates-2026-uk/) too."
assert old in b
b = b.replace(old, "Spending Christmas money or an Amazon gift card? Boxes sold by Amazon at RRP are the safest use of it; [Prime](https://www.amazon.co.uk/amazonprime) members get free fast delivery.")
b = b.replace("[today's live Christmas deals](/guides/black-friday-2026-live-deals-uk/) and all our [Christmas gift guides](/christmas-gifts/)", "[January sales 2027](/guides/january-sales-2027-uk/) and [today's deals](/guides/black-friday-2026-live-deals-uk/)")
old = "### What is the cheapest Pokémon Elite Trainer Box in the UK?\n\nAscended Heroes at {{p:B0G3CY83L5}} on Amazon today. 30th Celebration, Prismatic Evolutions and Destined Rivals are all {{p:B0H8SV3WJ8}} or close to it."
assert old in b
b = b.replace(old, "### What is the cheapest Pokémon Elite Trainer Box in the UK?\n\nOn Amazon UK today the ETBs it sells itself are all {{p:B0H8SV3WJ8}}: 30th Celebration, Delta Reign ({{p:B0HG3MQDWP}}), Ascended Heroes ({{p:B0G3CY83L5}}), Prismatic Evolutions ({{p:B0DLPL7LC5}}) and Destined Rivals. Ascended Heroes dipped to £40.49 before Christmas.\n\n"
 "### Are Pokémon cards on sale in the January sales?\n\nNew-set boxes rarely go below RRP, and none has since Christmas: Amazon's ETBs have sat at {{p:B0H8SV3WJ8}} and booster bundles at {{p:B0HG3RVZLW}}. That's already under RRP, so there's little to gain by waiting.\n\n"
 "### When is the next Pokémon TCG set?\n\nFlowing Fists, the first set of 2027, is due on 5 February 2027. Pre-orders at RRP tend to sell out, so request Amazon invitations as soon as listings appear.\n\n"
 "### What should I buy with Pokémon Christmas money?\n\nAn Elite Trainer Box ({{p:B0H8SV3WJ8}}) for a collector, a booster bundle ({{p:B0HG3RVZLW}}) for the most packs per pound, or Battle Academy ({{p:B09S3ZC9QH}}) for a child who wants to learn to play.")
b = b.replace("### Will Pokémon cards be cheaper in the January sales?\n\nNew sets almost never drop below RRP. Older tins and collection boxes are the ones that get cut, so buy new-set boxes when you see them at RRP.\n\n", "")
p["body"] = b
# Delta Reign ETB card after the 30th Celebration card; Clefable tin card gone (now marketplace-only)
p["deals"] = [d for d in p["deals"] if "B0GWKCLH6G" not in d["url"]]
if not any("B0HG3MQDWP" in d["url"] for d in p["deals"]):
    p["deals"].insert(1, {"name": "Pokémon TCG: Mega Evolution Delta Reign Elite Trainer Box", "retailer": "Amazon", "price": pr("B0HG3MQDWP"),
        "url": "https://www.amazon.co.uk/dp/B0HG3MQDWP", "verdict": "Newest set", "verdictLevel": "great", "note": "Sold by Amazon, under the £49.99 RRP. Amazon price refreshed every morning."})
for d in p["deals"]:
    if "B0G3CY83L5" in d["url"] and "heapest" in d.get("verdict", ""): d["verdict"] = "Same price"
for d in p["deals"]:
    if d["verdict"] == "Best stocking filler": d["verdict"] = "Cheapest way to 4 packs"
p["body"] = p["body"].replace("- **Best stocking filler:** Pokémon TCG: Mega Moonlit Tin", "- **Cheapest way to 4 packs:** Pokémon TCG: Mega Moonlit Tin")
sync(p); p["updated"] = TODAY
json.dump(p, open(f, "w"), indent=2, ensure_ascii=False)
print("ok")
