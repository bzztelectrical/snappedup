# 17 Dec 2026 pm: seasonal pages two months early (ChatGPT takes ~7 days to pick pages up; Google longer). Valentine's Day is Sunday 14 Feb 2027.
import json, re
D = json.load(open("data/amz-prices.json"))
BY = {}
for v in D.values():
    a = v.get("asin")
    if a and (a not in BY or v["at"] > BY[a]["at"]): BY[a] = v
def price(a):
    v = BY[a]; assert v["at"][:10] >= "2026-12-16", (a, v["at"]); assert not re.search(r"renewed|refurb|\(Re", v["title"], re.I), a
    return v["p"]
NOTE = "Amazon price refreshed every morning."
A = lambda a: f"https://www.amazon.co.uk/dp/{a}"
P = lambda a: "{{p:" + a + "}}"
NEW = []
def page(slug, title, seo, desc, short, picks, faqs, see, tags, extra=""):
    ds = [{"name": n, "retailer": "Amazon", "price": price(a), "url": A(a), "verdict": v, "verdictLevel": l, "note": f"{note} {NOTE}"} for (n, a, v, l, note) in picks]
    buy = [f"**{v}:** {n} ({P(a)})." for (n, a, v, l, note) in picks]
    body = "## Which to buy\n\n" + "\n".join(f"- {b}" for b in buy) + "\n\n" + "\n\n".join(f"### {q}\n\n{a}" for q, a in faqs) + (f"\n\n{extra}" if extra else "") + "\n\nSee also: " + ", ".join(f"[{t}](/guides/{s}/)" for t, s in see) + "."
    p = {"type": "guide", "date": "2026-12-17", "updated": "2026-12-17", "slug": slug, "tags": list(tags), "title": title, "seoTitle": seo, "description": desc,
         "intro": f"**Short answer (checked {{{{checked}}}}): {short}**\n\nAmazon prices on each card refresh every morning.", "body": body, "deals": ds}
    json.dump(p, open(f"content/posts/guide-{slug}.json", "w"), indent=2, ensure_ascii=False); NEW.append(slug)


G = ("gifts",)
def vday(slug, title, seo, desc, short, picks, faqs, rel): page(slug, title, seo, desc, short, picks, faqs, rel, G)
vday("valentines-gifts-for-her-uk", "Valentine's gifts for her UK 2027", "Valentine's Gifts for Her UK 2027: Ideas She'll Love (Prices Checked {{checked}})",
 "Valentine's Day gifts for her on Amazon UK for 14 February 2027: LEGO flower bouquets, Jo Malone, Charlotte Tilbury, perfume, chocolate and Jellycat, with prices checked every morning.",
 f"LEGO flowers last forever and are this year's favourite: the Bouquet of Roses is {P('B01MRT58RZ')}. For a scent, the Jo Malone discovery collection is {P('B0BT866B4R')}; for make-up, Charlotte Tilbury's Pillow Talk lip kit {P('B098K19R45')}. Valentine's Day is Sunday 14 February 2027.",
 [("LEGO Botanicals Bouquet of Roses", "B01MRT58RZ", "Flowers that last", "great", "Build together on the night."),
  ("LEGO Botanicals Wildflower Bouquet", "B00BLHX6J8", "Colourful", "good", "Wildflowers."),
  ("Jo Malone London Cologne Discovery Collection", "B0BT866B4R", "Fragrance", "great", "Five travel sizes."),
  ("Charlotte Tilbury Pillow Talk Lip Kit", "B098K19R45", "Make-up", "great", "Lipstick and liner."),
  ("Lancôme La Vie Est Belle EDP 30ml set", "B0DYR76626", "Perfume", "good", "Classic gourmand."),
  ("Carolina Herrera Good Girl EDP 30ml", "B09SLS5FKS", "Perfume", "good", "Bestseller."),
  ("Jellycat Bartholomew Bear (medium)", "B0CM9Z77YS", "Cuddly", "good", "The classic teddy."),
  ("Lindt Lindor Milk Truffles 337g", "B0812562RR", "Add-on", "good", "Chocolate on the side.")],
 [("When is Valentine's Day 2027?", "Sunday 14 February 2027."),
  ("What do you get your girlfriend for Valentine's Day?", "Something she'd treat herself to: her favourite perfume, a lip kit, or LEGO flowers you build together. Add chocolate and a card."),
  ("When should I order Valentine's gifts on Amazon?", "By 10 February for standard delivery; Prime next-day usually works up to 12–13 February, but popular sets sell out.")],
 [("Valentine's gifts for him", "valentines-gifts-for-him-uk"), ("Valentine's gifts under £30", "valentines-gifts-under-30-uk"), ("Jo Malone deals", "jo-malone-deals-uk"), ("Charlotte Tilbury deals", "charlotte-tilbury-deals-uk")])
vday("valentines-gifts-for-him-uk", "Valentine's gifts for him UK 2027", "Valentine's Gifts for Him UK 2027: Ideas He'll Use (Prices Checked {{checked}})",
 "Valentine's Day gifts for him on Amazon UK for 14 February 2027: aftershave, single malt whisky, Apple AirTag, LEGO bonsai and a proper dressing gown, with prices checked every morning.",
 f"aftershave is the safe bet: Hugo Boss Bottled is {P('B000RPLZAM')} and Armani Stronger With You {P('B0719S9TPB')}. For a whisky drinker, Glenfiddich 12 is {P('B00871CV56')}; for something to build together, the LEGO Bonsai Tree is {P('B08G4PCG8F')}. Valentine's Day is Sunday 14 February 2027.",
 [("BOSS Bottled EDT", "B000RPLZAM", "Aftershave", "great", "A classic."),
  ("Emporio Armani Stronger With You EDT 50ml", "B0719S9TPB", "Aftershave", "good", "Warm, sweet."),
  ("Glenfiddich 12 Year Old Single Malt 70cl", "B00871CV56", "Whisky", "great", "Easy-drinking Speyside."),
  ("Laphroaig 10 Year Old 70cl", "B001GLG7C2", "Smoky whisky", "good", "For peat lovers."),
  ("Apple AirTag (2nd gen)", "B0GJTCB2QM", "Practical", "good", "For keys or wallet."),
  ("LEGO Botanicals Bonsai Tree", "B08G4PCG8F", "Build together", "great", "Popular with adults."),
  ("MICHAEL PAUL men's hooded dressing gown", "B0FM8G8X3V", "Cosy", "good", "Soft fleece."),
  ("Hotel Chocolat Everything Chocolate box", "B0GH8M6471", "Chocolate", "good", "18 pieces.")],
 [("When is Valentine's Day 2027?", "Sunday 14 February 2027."),
  ("What do you get a man for Valentine's Day?", "Something he uses daily but wouldn't buy himself: a good aftershave, a bottle of his favourite whisky, or a gadget like an AirTag."),
  ("When should I order Valentine's gifts on Amazon?", "By 10 February for standard delivery; Prime next-day usually works up to 12–13 February.")],
 [("Valentine's gifts for her", "valentines-gifts-for-her-uk"), ("Valentine's gifts under £30", "valentines-gifts-under-30-uk"), ("aftershave deals", "aftershave-deals-uk")])
vday("valentines-gifts-under-30-uk", "Valentine's gifts under £30 UK 2027", "Valentine's Gifts Under £30 UK 2027: Cheap But Thoughtful (Prices Checked {{checked}})",
 "Valentine's gifts under £30 on Amazon UK for 14 February 2027: LEGO flowers, Jo Malone minis, Charlotte Tilbury lipstick, whisky, chocolate and Jellycat, with prices checked every morning.",
 f"under £30, LEGO Lucky Bamboo ({P('B01N9D9U4O')}) or a Charlotte Tilbury Pillow Talk lipstick ({P('B071CWB3CL')}) look far pricier than they are; the Jo Malone discovery set is {P('B0BT866B4R')}. Add Lindor truffles ({P('B0812562RR')}).",
 [("LEGO Botanicals Lucky Bamboo", "B01N9D9U4O", "Under £20", "great", "Small, stylish."),
  ("Charlotte Tilbury Matte Revolution Pillow Talk", "B071CWB3CL", "Lipstick", "great", "The famous shade."),
  ("Jo Malone Cologne Discovery Collection", "B0BT866B4R", "Fragrance", "great", "Five minis."),
  ("Hotel Chocolat Everything Chocolate box", "B0GH8M6471", "Chocolate", "good", "18 pieces."),
  ("Apple AirTag (2nd gen)", "B0GJTCB2QM", "Practical", "good", "Keys, wallet."),
  ("Laphroaig 10 Year Old 70cl", "B001GLG7C2", "Whisky", "good", "Smoky Islay."),
  ("CK One EDT", "B00S2WDIGG", "Unisex scent", "good", "Fresh citrus."),
  ("Jellycat Bashful Bunny (small)", "B0BW7FNQ9P", "Cuddly", "good", "The bestseller.")],
 [("What's a good cheap Valentine's gift?", "Something small but branded: a Charlotte Tilbury lipstick, Jo Malone minis or LEGO flowers look like more than they cost."),
  ("When is Valentine's Day 2027?", "Sunday 14 February 2027."),
  ("Do these arrive in time?", "Order by 10 February for standard delivery; check the date Amazon shows before you buy.")],
 [("Valentine's gifts for her", "valentines-gifts-for-her-uk"), ("Valentine's gifts for him", "valentines-gifts-for-him-uk"), ("LEGO Botanicals deals", "lego-botanicals-deals-uk")])
print(NEW)
