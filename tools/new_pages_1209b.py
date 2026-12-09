# 9 Dec 2026 weekly growth run: last-minute Christmas gift pages (buying-intent searches peak 14–24 Dec; published
# early so they're indexed before the peak). Prices are live tokens {{p:ASIN}}; every ASIN has a 9 Dec API price.
import json, re, sys
exec(open("tools/new_pages_1209.py").read().split("\npage(")[0])  # reuse page()/P helpers
live = json.load(open("data/amz-prices.json"))
def chk(deals):
    for d in deals:
        L = live.get("asin=" + d[1]); assert L and L["at"][:10] >= "2026-12-08", d
        assert abs(L["p"] - d[2]) < 0.01, (d, L["p"])
def pg(*a, **k):
    chk(a[8]); src = open("tools/new_pages_1209.py").read()
    page(*a[:9], **k)  # a[9] is the intro note, not tags (fixed 9 Dec evening)
    fp = f"content/posts/guide-{a[0]}.json"; p = json.load(open(fp))
    p["intro"] = p["intro"].replace("Amazon prices on each card refresh every morning.", a[9] if len(a) > 9 else "Amazon prices on each card refresh every morning.")
    open(fp, "w").write(json.dumps(p, indent=2, ensure_ascii=False))

DEL = ("Amazon prices on each card refresh every morning. Delivery dates depend on the item, your postcode and whether you have Prime, "
       "so check the delivery date shown on the Amazon page before you order. Amazon says its cut-offs are a guideline and to check the final date at checkout.")

pg("last-minute-christmas-gifts-uk", "Last-minute Christmas gifts UK 2026: 12 that still arrive in time",
 "Last Minute Christmas Gifts UK 2026: 12 Ideas on Amazon (Prices Checked Today)",
 "Last-minute Christmas gifts on Amazon UK that are usually in stock with fast delivery: Echo Dot, AirPods 5, Kindle, AirTag, LEGO, Stanley, Lindt, plus digital gifts that arrive instantly. Prices checked every morning.",
 f"the safest last-minute Christmas gifts are Amazon best sellers that usually ship fast: an Echo Dot ({P('B0GMKJ3T9X')}), AirPods 5 ({P('B0HJB781TY')}), a Kindle ({P('B0G4SHH6YH')}) or an AirTag ({P('B0GJTCB2QM')}). If it's really late, a Nintendo Switch Online 12-month code ({P('B07BB8L9LT')}) arrives by email.",
 ["**Under £10:** Lindt Lindor truffles, UNO, Baileys 1L.",
  "**Under £25:** AirTag, LEGO Back to the Future Time Machine, Switch Online 12 months (digital).",
  "**Under £50:** Echo Dot, JBL Go 4, Stanley Quencher, Owala FreeSip, LEGO Botanicals Bonsai.",
  "**Big present:** AirPods 5, Kindle 16GB, instax mini 12.",
  "**Too late for delivery?** Digital codes (Switch Online) arrive by email; for book lovers, an [Audible trial](/guides/audible-free-trial-deals-uk/) for yourself or a Kindle book gift work on Christmas morning."],
 [("What is the last day to order from Amazon for Christmas 2026?","Amazon hasn't published a single 2026 cut-off; it depends on the item and your delivery option. Each product page shows the delivery date for your postcode, and Amazon says to check the final date at checkout. Royal Mail's own last posting dates are in our [Christmas last posting dates guide](/guides/christmas-last-posting-dates-2026-uk/)."),
  ("Does Prime get Christmas presents here faster?","Prime includes free fast delivery on eligible items, and a [Prime free trial](/guides/amazon-prime-free-trial-black-friday-2026/) costs nothing for 30 days if you cancel before it renews."),
  ("What can I give if it's too late to deliver anything?","Digital gifts: a game subscription code (delivered by email), an e-gift card, or a Kindle book sent to their email. Print the code into a card."),
  ("Are these last-minute gifts good value?","Every price is Amazon's own and re-checked each morning; the card says if a price has gone up, so you can skip anything that's jumped.")],
 [("Christmas last posting dates 2026","christmas-last-posting-dates-2026-uk"),("stocking fillers for adults","stocking-fillers-for-adults-uk"),("tech gifts under £50","tech-gifts-under-50-uk"),("Christmas gifts by age","christmas-gifts-by-age-uk")],
 [("Amazon Echo Dot (newest gen)","B0GMKJ3T9X",49.99,"Under £50","great","Amazon's own device, normally in stock with fast delivery."),
  ("Apple AirPods 5","B0HJB781TY",109,"Big present","great","The gift most people actually want; check the delivery date on the page."),
  ("Amazon Kindle 16GB (newest gen)","B0G4SHH6YH",149.99,"Big present","good","Amazon's own; pair with Kindle Unlimited."),
  ("Apple AirTag (2nd generation)","B0GJTCB2QM",20.5,"Under £25","great","Small, useful, easy to wrap."),
  ("Nintendo Switch Online 12 months (download code)","B07BB8L9LT",17.99,"Digital, arrives by email","great","No delivery needed: the code is emailed."),
  ("instax mini 12 camera, Clay White","B0BV38RWKK",68.34,"Big present","good","Add a film pack."),
  ("JBL Go 4 Bluetooth speaker","B0CX5BN16V",29.99,"Under £50","great","Pocket speaker, lots of colours."),
  ("Stanley Quencher H2.0 30oz, Chili Red","B0DQY65BX6",41.28,"Under £50","good","The tumbler teens and adults ask for."),
  ("LEGO Botanicals Bonsai Tree 10281","B08G4PCG8F",34.99,"Under £50","good","Adult LEGO that ends up on display."),
  ("LEGO Speed Champions Back to the Future Time Machine 77256","B0FPXDXXYR",14.98,"Under £25","great","Kids and nostalgic adults."),
  ("Lindt Lindor milk truffles 337g","B0812562RR",8,"Under £10","great","Never a wrong answer."),
  ("Baileys Original Irish Cream 1L","B0049NYI7K",9.97,"Under £10","great","Over-18s only."),
  ("UNO card game","B005I5M2F8",4.97,"Under £10","good","Christmas Day entertainment.")],
 DEL)
