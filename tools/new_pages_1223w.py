# Weekly growth run 23 Dec 2026: pages for the next three buying peaks, built from evidence, not volume.
# - christmas-returns-2026-uk: autocomplete "amazon returns uk/policy" (22 Dec log); peaks 26 Dec - 31 Jan. Dates from
#   hotukdeals' Christmas returns round-up (retrieved 22 Dec 2026), each retailer's own policy page is linked by name only.
# - mothers-day-2027-uk: Mothering Sunday is Sunday 7 March 2027 (officeholidays.com). Copilot cites us for "when is" date
#   questions (STRATEGY.md OTHER AIs), so the date answer comes first, then gifts at today's Amazon prices.
# - valentines-day-2027-uk: hub for the three Valentine's pages (17 Dec) with the date answer (Sunday 14 February 2027).
# Prices: data/amz-prices.json checked 22-23 Dec; cards and {{p:}} tokens refresh every morning.
exec(open("tools/_hdr1218b.py").read())
import datetime
def card(n, a, v, l, note):
    return {"name": n, "retailer": "Amazon", "price": price(a), "url": A(a), "verdict": v, "verdictLevel": l, "note": f"{note} {NOTE}", "pricedOn": BY[a]["at"][:10]}
def write(p):
    p.update({"type": "guide", "date": "2026-12-23", "updated": "2026-12-23"})
    json.dump(p, open(f"content/posts/guide-{p['slug']}.json", "w"), indent=2, ensure_ascii=False); NEW.append(p["slug"])

# 1. Christmas returns
RET = [("Amazon UK", "1 Nov - 25 Dec 2026", "31 January 2027 (or 30 days from delivery if later); Marketplace sellers included"),
       ("Argos", "23 Sep - 25 Dec 2026", "31 January 2027 (unused, original packaging, proof of purchase)"),
       ("Dunelm", "12 Oct - 24 Dec 2026", "31 January 2027"),
       ("John Lewis", "1 Oct - 24 Dec 2026", "23 January 2027"),
       ("Currys", "28 Oct - 24 Dec 2026", "23 January 2027 (eligible products only)"),
       ("JD Sports", "from 1 Nov 2026", "22 January 2027"),
       ("ASOS", "16 Nov - 18 Dec 2026", "18 January 2027"),
       ("Marks & Spencer", "from 22 Oct 2026", "17 January 2027 (full-price items)"),
       ("H&M", "1 Nov - 16 Dec 2026", "17 January 2027"),
       ("Very", "1 Oct - 10 Dec 2026", "8 January 2027"),
       ("Next", "23 Oct - 25 Dec 2026", "5 January 2027 (not Outlet, Clearance or Christmas decorations)"),
       ("boohoo", "from 29 Oct 2026", "5 January 2027"),
       ("Debenhams", "30 Oct - 15 Dec 2026", "must arrive back by 5 January 2027"),
       ("Selfridges", "5 Nov - 19 Dec 2026", "2 January 2027")]
table = "| Shop | Bought between | Return by |\n|---|---|---|\n" + "\n".join(f"| {a} | {b} | {c} |" for a, b, c in RET)
write({"slug": "christmas-returns-2026-uk", "tags": ["sales"],
  "title": "Christmas returns 2026 UK: Amazon and every big shop's deadline",
  "seoTitle": "Christmas Returns 2026 UK: Amazon Deadline 31 Jan + Every Shop",
  "description": "Christmas 2026 return deadlines for Amazon UK (31 January 2027), Argos, John Lewis, Currys, Next, M&S and more, plus how to return a gift on Amazon.",
  "intro": "**Short answer: Amazon UK items bought between 1 November and 25 December 2026 can be returned until 31 January 2027, or within 30 days of delivery if that is later. Argos and Dunelm also run to 31 January; John Lewis and Currys to 23 January; Next ends soonest, on 5 January.**\n\nThe deadlines for 14 shops are in the table below. Swapping a present for something else? Today's Amazon prices on popular picks are on the cards, checked {{checked}}.",
  "body": "## Christmas 2026 return deadlines by shop\n\n" + table +
  "\n\nDates come from each shop's published Christmas returns policy, as gathered by HotUKDeals on 22 December 2026. Conditions vary (most want the item unused and in its packaging), so check the shop's own returns page before you send anything back.\n\n"
  "## How to return a Christmas present on Amazon UK\n\n1. **If you bought it:** go to Your Orders, choose the item and select Return or replace items. The return date for that item is shown there, and on the product page.\n2. **If it was a gift to you:** Amazon has a gift returns option in its Returns Support Centre. You need the order number from the gift receipt or packing slip. Refunds for gifts are normally issued as Amazon gift card balance, so the person who bought it isn't refunded.\n3. **Marketplace sellers** are included in Amazon's extended returns this year; the seller's return address may differ, so follow the label Amazon gives you.\n\n"
  "## Spending the refund\n\nA gift refund usually lands as Amazon balance. Our guides to [what to buy with an Amazon gift card](/guides/what-to-buy-with-amazon-gift-card-uk/) and [how to redeem an Amazon gift card](/guides/how-to-redeem-amazon-gift-card-uk/) cover the next step, and the [Boxing Day sales](/guides/boxing-day-sales-2026-uk/) and [January sales 2027](/guides/january-sales-2027-uk/) pages show what's cheaper now. Things at their [lowest tracked price today](/lowest-prices-today/) are worth a look before you spend it.\n\n"
  "## FAQs\n\n### What is Amazon's Christmas return policy 2026?\n\nItems bought from Amazon UK between 1 November and 25 December 2026 can be returned until 31 January 2027, or within 30 days of delivery if that's later. Marketplace sellers are included.\n\n### Can I return a gift on Amazon without the buyer knowing?\n\nYes, through Amazon's gift returns option. You need the order number from the gift receipt or packing slip, and the refund normally goes to you as Amazon gift card balance.\n\n### When is the last day to return Christmas presents to Argos?\n\n31 January 2027, for items bought between 23 September and 25 December 2026 that are unused and in their original packaging, with proof of purchase.\n\n### Which shop has the shortest Christmas returns window?\n\nOf the big shops we list, Selfridges (2 January), then Next, boohoo and Debenhams (5 January). Return those first.\n\n### Can I return something I bought in the Black Friday sale?\n\nAt Amazon UK, yes: Black Friday Week (19 to 30 November) falls inside the 1 November to 25 December window, so the 31 January deadline applies.\n\n"
  "See also: [what to buy with an Amazon gift card](/guides/what-to-buy-with-amazon-gift-card-uk/), [January sales 2027](/guides/january-sales-2027-uk/), [Boxing Day sales 2026](/guides/boxing-day-sales-2026-uk/), [when is the next Amazon sale](/guides/when-is-the-next-amazon-sale-uk/).",
  "deals": [card("Amazon Fire TV Stick 4K Select", "B0CN41YQKQ", "Popular under £25", "good", "4K streaming stick with Alexa Voice Remote."),
            card("Amazon Echo Dot (newest gen)", "B0GMKJ3T9X", "Popular under £50", "good", "Compact Alexa smart speaker."),
            card("Amazon Kindle (2024 release, 16GB)", "B0CP31VPZ1", "Cheapest Kindle", "good", "6-inch glare-free screen."),
            card("Apple AirPods 4", "B0DGHWD7CT", "Popular under £100", "good", "The version without noise cancellation.")]})

# 2. Mother's Day 2027
write({"slug": "mothers-day-2027-uk", "tags": ["gifts"],
  "title": "Mother's Day 2027 UK: Sunday 7 March, and gift ideas at today's prices",
  "seoTitle": "When Is Mother's Day 2027 UK? Sunday 7 March + Gift Ideas",
  "description": "Mother's Day (Mothering Sunday) 2027 in the UK is Sunday 7 March. Gift ideas on Amazon UK, from LEGO flowers to Kindle and Le Creuset, with prices checked every morning.",
  "intro": "**Short answer: Mother's Day 2027 in the UK is Sunday 7 March (Mothering Sunday is the fourth Sunday of Lent, three weeks before Easter Sunday on 28 March). Popular gifts on Amazon today (checked {{checked}}): LEGO Botanicals Orchid {{p:B09BNV2Q49}}, Charlotte Tilbury Pillow Talk lip kit {{p:B098K19R45}}, Kindle Paperwhite {{p:B0CFPXBJ9Y}}.**\n\nThe US Mother's Day is different: Sunday 9 May 2027. Amazon prices on each card are re-checked every morning between now and March.",
  "body": "## Which to buy\n\n- **Flowers that last:** LEGO Botanicals Orchid ({{p:B09BNV2Q49}}) or Bouquet of Roses ({{p:B01MRT58RZ}}).\n- **Make-up:** Charlotte Tilbury Pillow Talk Lip Kit ({{p:B098K19R45}}).\n- **For a reader:** Kindle Paperwhite 16GB ({{p:B0CFPXBJ9Y}}).\n- **For the kitchen:** Le Creuset set of 4 stoneware mugs ({{p:B0H9SP7NJQ}}).\n- **Under £20:** Sol de Janeiro Cheirosa 62 hair and body mist ({{p:B09W18N3GT}}).\n\n"
  "## Key dates\n\n- **Mother's Day UK 2027:** Sunday 7 March.\n- **Pancake Day:** Tuesday 9 February; **Valentine's Day:** Sunday 14 February ([Valentine's Day 2027 guide](/guides/valentines-day-2027-uk/)).\n- **Easter Sunday:** 28 March 2027.\n- **Order by:** Amazon shows a delivery date on every listing; Prime members usually get next-day delivery, so ordering by Thursday 4 March leaves a margin.\n\n"
  "## FAQs\n\n### When is Mother's Day 2027 in the UK?\n\nSunday 7 March 2027. Mothering Sunday falls on the fourth Sunday of Lent, three weeks before Easter Sunday, so the date changes every year.\n\n### Is Mother's Day the same in the UK and the US?\n\nNo. The US, Canada and Australia celebrate on the second Sunday in May (9 May in 2027).\n\n### What is a good Mother's Day gift under £30?\n\nThe Charlotte Tilbury Pillow Talk lip kit, a Sol de Janeiro mist or a small LEGO Botanicals set are all under £30 on Amazon today; see the cards for the live price.\n\n### Will Mother's Day gifts be cheaper nearer the day?\n\nUsually not: flowers and gift sets tend to rise in the last fortnight. We track these prices daily, so you can see on each product's price page whether today is a good day to buy.\n\n### How did you choose these?\n\nBy today's Amazon UK price and how popular the products are as gifts on our other pages. We haven't tested them; we check the prices every morning.\n\n"
  "See also: [gifts for mum](/guides/last-minute-christmas-gifts-for-mother-in-law-uk/), [LEGO Botanicals deals](/guides/lego-botanicals-deals-uk/), [Jo Malone deals](/guides/jo-malone-deals-uk/), [Charlotte Tilbury deals](/guides/charlotte-tilbury-deals-uk/).",
  "deals": [card("LEGO Botanicals Orchid 10311", "B09BNV2Q49", "Flowers that last", "great", "Artificial orchid build for adults."),
            card("Charlotte Tilbury Pillow Talk Lip Kit", "B098K19R45", "Make-up favourite", "great", "Matte Revolution lipstick and lip liner."),
            card("Amazon Kindle Paperwhite (16GB)", "B0CFPXBJ9Y", "For a reader", "good", "7-inch glare-free screen, waterproof."),
            card("LEGO Botanicals Bouquet of Roses 10328", "B01MRT58RZ", "Classic", "good", "12 roses that never wilt."),
            card("Le Creuset Set of 4 Stoneware Mugs 380ml", "B0H9SP7NJQ", "For the kitchen", "good", "Cream stoneware mugs."),
            card("Sol de Janeiro Cheirosa 62 Hair & Body Mist 90ml", "B09W18N3GT", "Under £20", "good", "The Bum Bum Cream scent.")]})

# 3. Valentine's Day 2027 hub
write({"slug": "valentines-day-2027-uk", "tags": ["gifts"],
  "title": "Valentine's Day 2027 UK: Sunday 14 February, and the best gifts",
  "seoTitle": "Valentine's Day 2027 UK: Sunday 14 Feb + Gifts (Prices Today)",
  "description": "Valentine's Day 2027 is Sunday 14 February. The best Valentine's gifts for her and him on Amazon UK, under £30 and up, with prices checked every morning.",
  "intro": "**Short answer: Valentine's Day 2027 is Sunday 14 February. Top gifts on Amazon today (checked {{checked}}): LEGO Bouquet of Roses {{p:B01MRT58RZ}}, Charlotte Tilbury Pillow Talk lipstick {{p:B071CWB3CL}}, AirPods 4 {{p:B0DGHWD7CT}}.**\n\nBy who it's for: [Valentine's gifts for her](/guides/valentines-gifts-for-her-uk/), [Valentine's gifts for him](/guides/valentines-gifts-for-him-uk/) and [Valentine's gifts under £30](/guides/valentines-gifts-under-30-uk/).",
  "body": "## Which to buy\n\n- **Flowers that last:** LEGO Botanicals Bouquet of Roses ({{p:B01MRT58RZ}}) or Sunflower Bouquet ({{p:B0FPXGD4DQ}}).\n- **Make-up:** Charlotte Tilbury Matte Revolution lipstick in Pillow Talk ({{p:B071CWB3CL}}).\n- **Tech for either of you:** Apple AirPods 4 ({{p:B0DGHWD7CT}}).\n- **Scent:** Jo Malone Peony & Blush Suede hand cream ({{p:B07YSJ8FQJ}}).\n- **Under £25:** Sol de Janeiro Jet Set Cheirosa '40 ({{p:B0CZMNGCSB}}).\n\n"
  "## Every Valentine's guide\n\n- [Valentine's gifts for her UK 2027](/guides/valentines-gifts-for-her-uk/)\n- [Valentine's gifts for him UK 2027](/guides/valentines-gifts-for-him-uk/)\n- [Valentine's gifts under £30](/guides/valentines-gifts-under-30-uk/)\n- Next: [Mother's Day 2027 (Sunday 7 March)](/guides/mothers-day-2027-uk/)\n\n"
  "## FAQs\n\n### What day is Valentine's Day 2027?\n\nSunday 14 February 2027. Because it's a Sunday, restaurants book up for the Saturday night as well, so plan early.\n\n### When should I order a Valentine's gift on Amazon?\n\nAmazon shows a delivery date on each listing. With Prime, ordering by Thursday 11 February usually leaves a day or two in hand; without Prime, allow about a week.\n\n### Do Valentine's gifts go on sale before 14 February?\n\nChocolate and flowers rarely do. LEGO Botanicals and fragrance sometimes dip in January, which is why we re-check the prices on this page every morning.\n\n### How did you choose these?\n\nBy today's Amazon UK price and how popular they are on our gift pages. We haven't tested them.\n\n"
  "See also: [LEGO Botanicals deals](/guides/lego-botanicals-deals-uk/), [Charlotte Tilbury deals](/guides/charlotte-tilbury-deals-uk/), [Jo Malone deals](/guides/jo-malone-deals-uk/), [AirPods 4 deals](/guides/airpods-4-deals-uk/).",
  "deals": [card("LEGO Botanicals Bouquet of Roses 10328", "B01MRT58RZ", "Flowers that last", "great", "12 roses to build together."),
            card("Charlotte Tilbury Matte Revolution Lipstick, Pillow Talk", "B071CWB3CL", "Best-known lipstick", "great", "The bestselling nude shade."),
            card("Apple AirPods 4", "B0DGHWD7CT", "Tech gift", "good", "Without noise cancellation; the ANC version is dearer."),
            card("LEGO Botanicals Sunflower Bouquet 11502", "B0FPXGD4DQ", "Cheerful alternative", "good", "Artificial sunflowers."),
            card("Jo Malone Peony & Blush Suede Hand Cream 50ml", "B07YSJ8FQJ", "Jo Malone for less", "good", "Smaller Jo Malone gift."),
            card("Sol de Janeiro Jet Set Cheirosa '40", "B0CZMNGCSB", "Under £25", "good", "Travel-size set.")]})

# 4. Pancake Day (Tue 9 Feb 2027): we track no pancake pans or crêpe makers yet, so queue them for the price bot; page next week.
t = json.load(open("data/track.json"))
Q = ["Tefal crepe pan 25cm", "Tefal pancake pan", "Ninja ZEROSTICK crepe pan", "Salter crepe maker", "Le Creuset crepe pan", "Tower crepe maker", "pancake pan non stick 24cm", "Judge crepe pan"]
t["queries"] += [q for q in Q if q not in t["queries"]]
json.dump(t, open("data/track.json", "w"), indent=1, ensure_ascii=False)
print("new:", NEW)
