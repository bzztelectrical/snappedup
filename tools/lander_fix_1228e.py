# 28 Dec 2026 evening run, CHATGPT QUEUE: refresh 2 top-10 landers (slugs and titles unchanged).
# ipad-deals-uk: intro said the Air was "£80 under Apple's £749" (it's £699 since 27 Dec, so £50) and quoted 16-17 Dec prices;
#   a duplicated FAQ heading ("January sales or January sales"); "buy now or wait" pointed at Boxing Day. Adds the cheaper
#   other-colour A16 listing (£404.97 vs £409) and ChatGPT-style FAQs.
# airtag-deals-uk: AirTag went £20.50 -> £29 and the 4-pack £77 -> £99 on 27-28 Dec; the page still said "wait until 26 December".
#   Wording now switches by price ({{below}}), so it stays right whichever way the price moves. Adds SmartTag2 for Android.
import json, re
d = json.load(open("data/amz-prices.json"))
BY = {}
for v in d.values():
    a = v.get("asin")
    if a and v.get("p") and (a not in BY or v["at"] > BY[a]["at"]): BY[a] = v
def fresh(a): assert BY[a]["at"][:10] >= "2026-12-27", a; return BY[a]["p"]
TODAY = "2026-12-28"

# ---- iPad ----
f = "content/posts/guide-ipad-deals-uk.json"; p = json.load(open(f))
p["intro"] = ("**Short answer (checked {{checked}}): the best iPad deal for most people on Amazon UK is the 11-inch iPad (A16, 128GB) at {{p:B0DZ76CW2K}} to {{p:B0DZ77X9FQ}} depending on colour, against £429 at Apple. "
              "For drawing or laptop-style work, the iPad Air 11-inch (M4, 128GB) is {{p:B0GQVR53CK}} against Apple's £749. "
              "{{below:B0GQVR53CK:680|The Air is close to the £669 it cost for most of December.|The Air went back up from £669 to £699 on 27 December, so if it isn't urgent, it's worth waiting for that price to return.}}**\n\n"
              "For streaming, homework and browsing, buy the iPad. Buy the Air if you'll draw with the Apple Pencil Pro, type on it all day or want it to stay fast for longer. Every colour is the same iPad, so buy whichever is cheapest today.")
b = p["body"]
b = b.replace("The basic iPad was £372.37 at its lowest in December, so if today's price is well above that and you're not in a hurry, wait. Our [Boxing Day Apple prices](/guides/boxing-day-apple-deals-uk/) page has the figures to beat.",
              "The basic iPad's lowest price on our checks was £372.37 (15 December). {{below:B0DZ77X9FQ:390|Today's price is close to that, so it's a good time to buy.|Today's price is above that, but Apple charges £429, so Amazon is still the cheaper place. If you're not in a hurry, wait for the next cut; our [January sales](/guides/january-sales-2027-uk/) page lists the Apple deals that are live.}}")
b = b.replace("### Will iPads be cheaper in the January sales or January sales?", "### Will iPads be cheaper in the January sales?")
assert "January sales or January sales" not in b and "£372.37 (15 December)" in b
faq = ("\n\n### Is now a good time to buy an iPad?\n\n{{below:B0DZ77X9FQ:415|Yes for the basic iPad: at {{p:B0DZ77X9FQ}} it's under Apple's £429 and near the bottom of what it has cost on our checks.|The basic iPad is {{p:B0DZ77X9FQ}} today, a little under Apple's £429. It has been cheaper, so wait if you can.}} The lowest prices usually come in Prime Day (July) and Black Friday."
       "\n\n### Which iPad is the best value in 2027?\n\nThe 11-inch iPad (A16, 128GB). It does everything most people use an iPad for, works with the Apple Pencil (USB-C) and costs about half as much as the Air. Pay for the Air only if you'll draw or type on it every day."
       "\n\n### Are the different iPad colours different prices?\n\nOften, yes: Amazon prices each colour separately, so the same iPad can be a few pounds cheaper in one colour. Today the 128GB A16 is {{p:B0DZ76CW2K}} in one colour and {{p:B0DZ77X9FQ}} in another. They're otherwise identical.")
b = b.replace("\n\nMore: [iPad vs iPad mini]", faq + "\n\nMore: [iPad vs iPad mini]", 1)
assert "Is now a good time to buy an iPad?" in b
p["body"] = b
if not any("B0DZ76CW2K" in x["url"] for x in p["deals"]):
    p["deals"].insert(1, {"name": "Apple iPad 11-inch (A16, 128GB, Wi-Fi), other colour", "retailer": "Amazon", "price": fresh("B0DZ76CW2K"), "url": "https://www.amazon.co.uk/dp/B0DZ76CW2K",
                          "verdict": "Same iPad, different colour", "verdictLevel": "great", "note": "Amazon prices each colour separately: buy the cheapest. Amazon price refreshed every morning."})
for x in p["deals"]:
    m = re.search(r"/dp/([A-Z0-9]{10})", x["url"])
    if m and m.group(1) in BY and BY[m.group(1)]["at"][:10] >= "2026-12-27": x["price"] = BY[m.group(1)]["p"]
p["updated"] = TODAY
json.dump(p, open(f, "w"), indent=2, ensure_ascii=False)

# ---- AirTag ----
f = "content/posts/guide-airtag-deals-uk.json"; p = json.load(open(f))
p["intro"] = ("**Short answer (checked {{checked}}): a single Apple AirTag (2nd generation) is {{p:B0GJTCB2QM}} on Amazon UK and the 4-pack is {{p:B0GJTMMWRS}}. "
              "{{below:B0GJTCB2QM:24|That's close to the £20.50 a single cost for most of December, so it's a fair time to buy.|Both went up after Christmas (a single was £20.50 and the 4-pack £77 for most of December), so if it isn't urgent, wait a few days for the price to come back.}} "
              "Buy the 4-pack if you'll use at least three. On an Android phone, get the Samsung Galaxy SmartTag2 ({{p:B0CG76P1K7}}) instead: AirTags only work with an iPhone or iPad.**\n\nAmazon prices on each card refresh every morning.")
b = p["body"]
b = b.replace("Divide the 4-pack price by four and compare it with a single. The saving per tag is small at the moment, so buy the number you'll use.",
              "Four singles would cost four times {{p:B0GJTCB2QM}}; the 4-pack is {{p:B0GJTMMWRS}}. It's worth it if you'll use at least three tags (keys, wallet, bag, suitcase). For one or two, buy singles.")
b = b.replace("The price hasn't moved on our December checks. If it's a present, buy now; if it isn't, there's little risk in waiting until 26 December.",
              "Our checks: a single has been {{range:B0GJTCB2QM}} and the 4-pack {{range:B0GJTMMWRS}}. Both rose on 27-28 December. Apple rarely cuts the AirTag itself, but Amazon's price moves often, so the card at the top shows whether today's price is near the low.")
assert "26 December" not in b and "four times" in b
faq = ("### Should I buy an AirTag or a Samsung SmartTag2?\n\nIt depends on your phone. AirTags only work with an iPhone or iPad and use Apple's Find My network. The Galaxy SmartTag2 ({{p:B0CG76P1K7}}, or {{p:B0CG77NW4M}} for four) works with Samsung Galaxy phones. Neither works properly with the other brand's phones.\n\n"
       "### Why did the AirTag price go up?\n\nAmazon changes its prices often, and many Apple products went back up after Christmas. A single AirTag was £20.50 for most of December and the 4-pack £77. We re-check every morning, so the price at the top of this page is today's.\n\n"
       "### How many AirTags do I need?\n\nOne per thing you'd hate to lose: usually keys, wallet or bag, and a suitcase when you travel. Three or more makes the 4-pack the better buy.\n\n")
b = b.replace("### What is the cheapest AirTag price in the UK today?", faq + "### What is the cheapest AirTag price in the UK today?", 1)
b = b.replace("See also: [AirTag accessories](/guides/airtag-accessories-uk/),", "See also: [AirTag accessories](/guides/airtag-accessories-uk/), [Apple Watch deals](/guides/apple-watch-deals-uk/), [iPad deals](/guides/ipad-deals-uk/),", 1)
p["body"] = b
if not any("B0CG76P1K7" in x["url"] for x in p["deals"]):
    p["deals"].append({"name": "Samsung Galaxy SmartTag2 (for Samsung phones)", "retailer": "Amazon", "price": fresh("B0CG76P1K7"), "url": "https://www.amazon.co.uk/dp/B0CG76P1K7",
                       "verdict": "For Android (Samsung)", "verdictLevel": "good", "note": "AirTags need an iPhone; this is the Samsung equivalent. Amazon price refreshed every morning."})
for x in p["deals"]:
    m = re.search(r"/dp/([A-Z0-9]{10})", x["url"])
    if m and m.group(1) in BY and BY[m.group(1)]["at"][:10] >= "2026-12-27": x["price"] = BY[m.group(1)]["p"]
p["updated"] = TODAY
json.dump(p, open(f, "w"), indent=2, ensure_ascii=False)
print("refreshed ipad-deals-uk, airtag-deals-uk")
