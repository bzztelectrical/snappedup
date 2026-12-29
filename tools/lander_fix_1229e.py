# 29 Dec 2026 evening: refresh 2 top-10 ChatGPT landers (slugs and titles unchanged; WINNER FREEZE: no layout change).
# meta-quest-3s-deals-uk: 128GB went £286.99 -> £319 on 25 Dec and has held; 256GB is ~£467 on Amazon (was £359.99 mid-Dec).
# oral-b-black-friday-deals-2026: iO Kids Stitch £30.56 -> £45, iO3 £50 -> £55; stale deal prices; Boxing Day wording; new FAQs.
# Prices from data/amz-prices.json dated 29 Dec (asserted).
import json, re
D = json.load(open("data/amz-prices.json"))
BY = {}
for v in D.values():
    a = v.get("asin")
    if a and v.get("p") and (a not in BY or v["at"] > BY[a]["at"]): BY[a] = v
def pr(a): v = BY[a]; assert v["at"][:10] >= "2026-12-29", (a, v["at"]); return v["p"]
TODAY = "2026-12-29"

f = "content/posts/guide-meta-quest-3s-deals-uk.json"; p = json.load(open(f))
assert pr("B09MJRCXHN") == 319, pr("B09MJRCXHN")
p["intro"] = ("**Short answer (checked {{checked}}): the Meta Quest 3S 128GB is {{p:B09MJRCXHN}} on Amazon UK with Resident Evil 4 included, and it's the one to buy. "
 "{{below:B09MJRCXHN:300|That's back near its pre-Christmas low of £286.99, so it's a good time to buy.|It was £286.99 for the week before Christmas and went up on Christmas Day, so if you're not in a hurry it's worth waiting for the January sales to bring it back down.}} "
 "The 256GB is {{p:B09MJSXLQ1}}, far more than the £359.99 it cost in mid-December, so skip it unless the price falls.**\n\nAmazon prices on each card refresh every morning.")
b = p["body"]
b = b.replace("- **Lots of games or videos:** Quest 3S 256GB, {{p:B09MJSXLQ1}}. It was £359.99 in the middle of December, so don't rush.",
              "- **Lots of games or videos:** Quest 3S 256GB, {{p:B09MJSXLQ1}}. It was £359.99 in the middle of December; at today's price the 128GB plus the Elite Strap is better value.")
b = b.replace("### Will the Quest 3S be cheaper in the January sales?\n\nIt may well be. The 128GB was £286.99 for the week before Christmas and went up afterwards, so a return to that price is realistic, though not certain.",
              "### Will the Quest 3S be cheaper in the January sales?\n\nIt may well be. The 128GB was £286.99 for the week before Christmas and has been {{p:B09MJRCXHN}} since Christmas Day, so a return to under £290 is realistic, though not certain.")
new_faq = ("### How much is the Meta Quest 3S in the UK right now?\n\nOn Amazon UK, {{p:B09MJRCXHN}} for the 128GB and {{p:B09MJSXLQ1}} for the 256GB (checked {{checked}}). Both include Resident Evil 4.\n\n"
 "### Is the Meta Quest 3S on sale after Christmas?\n\nNot yet: the 128GB rose from £286.99 to {{p:B09MJRCXHN}} on Christmas Day. We re-check it every morning, and this page updates as soon as it drops.\n\n"
 "### Meta Quest 3S or Quest 3?\n\nThe Quest 3S plays all the same games and apps. The Quest 3 has sharper pancake lenses and a higher-resolution screen; pay the extra only if you'll use it a lot and notice the clarity.\n\n"
 "### What should I buy with a Meta Quest 3S?\n\nThe Elite Strap ({{p:B0CD15C641}}) for comfort in longer sessions; a carry case if it'll travel. See our [Meta Quest 3S accessories](/guides/meta-quest-3s-accessories-uk/) guide.\n\n")
assert "### What is the best Meta Quest 3S deal right now?" in b
b = b.replace("### What is the best Meta Quest 3S deal right now?", new_faq + "### What is the best Meta Quest 3S deal right now?", 1)
p["body"] = b
for x in p["deals"]:
    a = re.search(r"dp/(\w+)", x["url"]).group(1); x["price"] = pr(a)
p["updated"] = TODAY; json.dump(p, open(f, "w"), indent=2, ensure_ascii=False)

f = "content/posts/guide-oral-b-black-friday-deals-2026.json"; p = json.load(open(f))
assert pr("B0F24ZVQSL") <= 35 and pr("B0FND987SC") == 45
p["intro"] = ("**Short answer (checked {{checked}}): the best Oral-B deal on Amazon UK today is the iO2 with travel case at {{p:B0F24ZVQSL}}, less than it cost last Black Friday (about £35). "
 "The iO3 is {{p:B0D5QV14TK}}, the iO5 {{p:B0B18SR5V4}}, the iO6 {{p:B094VJN482}} and the iO9 Christmas edition with 4 heads {{p:B0HH9YN7R4}}. The cheapest Oral-B rechargeable is the Vitality Pro at {{p:B0B18V92KS}}. "
 "For children, the iO Kids Stitch is {{p:B0FND987SC}} (it was £30.56 before Christmas), so the Pro Kids at {{p:B0C142MV9W}} is the better buy today.**\n\n"
 "The iO2 is enough for most people. Oral-B's 'was' prices are high and rarely charged, so we judge each deal against what it has really sold for, and re-check every price each morning.")
b = p["body"]
b = b.replace("| iO3 | {{p:B0D5QV14TK}} | More cleaning modes |", "| iO3 | {{p:B0D5QV14TK}} | More cleaning modes |\n| iO5 | {{p:B0B18SR5V4}} | The app, for less |\n| iO6 | {{p:B094VJN482}} | App and more modes |")
b = b.replace("### Will Oral-B toothbrushes be cheaper in the January sales?\n\nThe iO2 and iO3 are already at or below last Black Friday's prices, so there's little to gain by waiting. The top models are more likely to move.",
 "### Will Oral-B toothbrushes be cheaper in the January sales?\n\nThe iO2 is already below last Black Friday's price, so there's little to gain by waiting. The iO3 and iO Kids went up after Christmas ({{p:B0D5QV14TK}} and {{p:B0FND987SC}}), so those are worth waiting for if you're not in a hurry.")
new_faq = ("### Which Oral-B iO should I buy?\n\nThe iO2 ({{p:B0F24ZVQSL}}) for most people: it has the pressure sensor and timer. Choose the iO5 ({{p:B0B18SR5V4}}) if you want the app that shows missed areas, and the iO9 only as a present or for the screen.\n\n"
 "### What's the difference between the Oral-B iO2 and iO3?\n\nThe iO3 adds more cleaning modes; both use the same iO heads and magnetic motor. At today's prices ({{p:B0F24ZVQSL}} vs {{p:B0D5QV14TK}}) the iO2 is the better value.\n\n"
 "### How much do Oral-B iO brush heads cost?\n\nA 4-pack of genuine iO Ultimate Clean heads is {{p:B0976Z94V2}} on Amazon UK today, and a 6-pack {{p:B0F6CWVKLP}}. Change the head every three months.\n\n")
assert "### Is the Oral-B iO2 good enough?" in b
b = b.replace("### Is the Oral-B iO2 good enough?", new_faq + "### Is the Oral-B iO2 good enough?", 1)
p["body"] = b
for x in p["deals"]:
    a = re.search(r"dp/(\w+)", x["url"]).group(1); x["price"] = pr(a)
p["updated"] = TODAY; json.dump(p, open(f, "w"), indent=2, ensure_ascii=False)
print("refreshed 2 landers")
