# 22 Dec review: Google UK autocomplete "boxing day ninja" → slushie, creami, air fryer, coffee machine (no page). Prices dated 21-22 Dec.
exec(open("tools/_hdr1218b.py").read())
NEW = []
page("boxing-day-ninja-deals-uk", "Boxing Day Ninja deals UK 2026: SLUSHi, CREAMi, air fryers and coffee machines",
     "Boxing Day Ninja Deals UK 2026: SLUSHi, CREAMi & Air Fryer Prices (Checked {{checked}})",
     "Boxing Day Ninja deals in the UK: today's Amazon prices for the Ninja SLUSHi, CREAMi, Dual Zone and Double Stack air fryers, Luxe Café coffee machine and kettle, re-checked every morning.",
     f"Ninja prices on Amazon UK today: SLUSHi {P('B0FQPLTRTV')}, CREAMi {P('B09BZS5RCD')}, Foodi Dual Zone 7.6L air fryer {P('B08CN3G4N9')}, Double Stack 7.6L {P('B0D3V52R7T')} and the Luxe Café Mini coffee machine {P('B0H3VVMC1G')}. The SLUSHi and Dual Zone are dearer than earlier this month, so they're the ones to watch on Boxing Day; the deal check above each pick shows which are below their recent high today",
     [("Ninja SLUSHi frozen drinks maker (FS301, Stone Gold)", "B0FQPLTRTV", "Wait if you can", "wait", "It was £199.99 on 7 December in our tracking."),
      ("Ninja CREAMi ice cream maker (NC300)", "B09BZS5RCD", "Below its recent high", "good", "7 programmes, 2 tubs."),
      ("Ninja CREAMi Deluxe (NC501, Silver)", "B0CRTL6WQ6", "Bigger tubs", "good", "Also makes frozen drinks."),
      ("Ninja Foodi Dual Zone 7.6L air fryer (AF300)", "B08CN3G4N9", "Watch on Boxing Day", "wait", "We listed it at £119.99 in Black Friday week."),
      ("Ninja Double Stack 7.6L 2-drawer air fryer", "B0D3V52R7T", "Space-saving", "good", "Two drawers stacked, not side by side."),
      ("Ninja Air Fryer Pro 4.7L (AF140)", "B0CYH88L3D", "Budget air fryer", "good", "Single drawer."),
      ("Ninja Luxe Café Mini espresso and filter (with grinder)", "B0H3VVMC1G", "Coffee", "good", "Built-in grinder."),
      ("Ninja Perfect Temperature kettle (KT200)", "B09KM4H1VL", "Below its recent high", "great", "Has been £99 recently.")],
     [("Will Ninja be cheaper in the Boxing Day sale?", "Probably for some models. In our tracking the Ninja SLUSHi went from £199.99 on 7 December to over £300, and the Foodi Dual Zone air fryer is well above the £119.99 we listed in Black Friday week; those are the most likely to drop back in the Boxing Day or January sales. Ninja's kettles and the CREAMi were already below their recent highs on 22 December."),
      ("Is the Ninja SLUSHi worth it?", "If you'll use it often, yes: it makes slushies and frozen cocktails in about 15 minutes. At its current price it's dearer than it was earlier in December, so wait for a drop if it isn't urgent."),
      ("Which Ninja air fryer should I buy?", "For families, a two-drawer model: the Foodi Dual Zone 7.6L (side by side) or the Double Stack (stacked, narrower). For one or two people, the 4.7L Air Fryer Pro is enough."),
      ("When does the Amazon Boxing Day sale start?", "Usually on the morning of 26 December. See our [Amazon Boxing Day sale 2026](/guides/amazon-boxing-day-sale-2026/) guide and our [Boxing Day vs Black Friday price data](/guides/boxing-day-vs-black-friday-prices-uk/).")],
     [("Boxing Day sales 2026", "boxing-day-sales-2026-uk"), ("Boxing Day air fryer deals", "boxing-day-air-fryer-deals-uk"), ("Ninja air fryer deals", "ninja-dual-zone-air-fryer-deals-uk"), ("Boxing Day vs Black Friday", "boxing-day-vs-black-friday-prices-uk")],
     ("home", "boxing-day"))
for s in NEW:
    p = json.load(open(f"content/posts/guide-{s}.json")); p["date"] = p["updated"] = "2026-12-22"; json.dump(p, open(f"content/posts/guide-{s}.json", "w"), indent=2, ensure_ascii=False)
print(NEW)
