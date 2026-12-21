# 21 Dec: Boxing Day pages for the remaining top ChatGPT products (owner: fix it asap).
exec(open("tools/_hdr1218b.py").read())
def bd(slug, prod, lead, picks, short, tips, see):
    page(slug, f"Boxing Day {prod} deals UK 2026: today's price and what to expect",
         f"Boxing Day {prod} Deals UK 2026: From {{{{p:{lead}}}}} Today (Checked {{{{checked}}}})",
         f"Boxing Day 2026 {prod} deals in the UK: today's Amazon prices, re-checked every morning through the sales, plus which model to buy and whether to wait.",
         short, picks,
         [(f"Will {prod} be cheaper on Boxing Day 2026?", f"Sometimes, but not always: Amazon's Boxing Day sale usually starts on 26 December and many prices match what you can already get. The prices on this page are re-checked every morning, so you can compare today's price with the sale price on the day."),
          ("When does the Amazon Boxing Day sale start?", "Amazon UK's Boxing Day deals usually go live early on 26 December and run into early January. See our Amazon Boxing Day sale guide for dates."),
          ("Buy now or wait?", tips)],
         see, ("tech", "boxing-day"))
SEE = ("Amazon Boxing Day sale 2026", "amazon-boxing-day-sale-2026")
bd("boxing-day-apple-watch-deals-uk", "Apple Watch", "B0HJ9VKGVW",
 [("Apple Watch SE 3 (GPS, 40mm)", "B0HJ9VKGVW", "Cheapest", "great", "Most features for less."),
  ("Apple Watch Series 11 (GPS, 42mm)", "B0FQFNPWC8", "Best value", "great", "Brighter screen, more sensors."),
  ("Apple Watch Series 12 (GPS, 42mm)", "B0HJBD17FW", "Newest", "good", "Latest model.")],
 f"the Apple Watch SE 3 is {P('B0HJ9VKGVW')} on Amazon UK today, the Series 11 {P('B0FQFNPWC8')} and the Series 12 {P('B0HJBD17FW')}. We re-check every morning through the Boxing Day sale.",
 "Last year's model (Series 11) usually gives the best Boxing Day value; the newest model rarely drops much. If it's a Christmas present, buy now.",
 [SEE, ("Apple Watch deals", "apple-watch-deals-uk"), ("Apple Watch Series 11 deals", "apple-watch-series-11-deals-uk"), ("Boxing Day Apple deals", "boxing-day-apple-deals-uk")])
bd("boxing-day-ps5-deals-uk", "PS5", "B094WRT8PD",
 [("PlayStation DualSense controller", "B094WRT8PD", "Controller", "good", "Colours vary in price."),
  ("Astro Bot (PS5)", "B0D6BZ7HHW", "Best family game", "great", "Game of the Year winner."),
  ("Call of Duty: Black Ops 7 (PS5)", "B0FN4BNPVL", "Big discount", "great", "Well below launch price."),
  ("Minecraft (PS5)", "B0DCPC2N86", "For kids", "good", "Disc version.")],
 f"on Amazon UK today: DualSense {P('B094WRT8PD')}, Astro Bot {P('B0D6BZ7HHW')}, Black Ops 7 {P('B0FN4BNPVL')}, Minecraft {P('B0DCPC2N86')}. Games and controllers are where PS5 Boxing Day savings usually are.",
 "Console prices rarely move much on Boxing Day; games and controllers do. If it's for Christmas, buy now.",
 [SEE, ("PS5 deals", "ps5-black-friday-deals-2026"), ("PS5 accessories", "ps5-accessories-uk"), ("DualSense Edge deals", "dualsense-edge-deals-uk")])
bd("boxing-day-airtag-deals-uk", "AirTag", "B0GJTCB2QM",
 [("Apple AirTag (2nd generation)", "B0GJTCB2QM", "Single", "great", "For keys or a bag."),
  ("Apple AirTag 4-pack (2nd generation)", "B0GJTMMWRS", "Best value per tag", "great", "For the whole family.")],
 f"one AirTag is {P('B0GJTCB2QM')} on Amazon UK today and the 4-pack {P('B0GJTMMWRS')}.",
 "AirTags are already near their lowest price; the 4-pack is the best value per tag.",
 [SEE, ("AirTag deals", "airtag-deals-uk"), ("AirTag accessories", "airtag-accessories-uk")])
bd("boxing-day-oral-b-deals-uk", "Oral-B", "B0B18V92KS",
 [("Oral-B Vitality Pro", "B0B18V92KS", "Cheapest", "good", "Basic rotating brush."),
  ("Oral-B iO2 with travel case", "B0F24ZVQSL", "Best value iO", "great", "iO brush for less."),
  ("Oral-B iO3 with travel case", "B0D5QV14TK", "Step up", "good", "Pressure sensor."),
  ("Oral-B iO9 Christmas edition", "B0HH9YN7R4", "Top model", "good", "4 heads.")],
 f"Oral-B on Amazon UK today: Vitality Pro {P('B0B18V92KS')}, iO2 {P('B0F24ZVQSL')}, iO3 {P('B0D5QV14TK')}, iO9 {P('B0HH9YN7R4')}.",
 "Oral-B prices swing a lot; the iO2 and iO3 are often at their lowest in the Boxing Day and January sales.",
 [SEE, ("Oral-B deals", "oral-b-black-friday-deals-2026")])
bd("boxing-day-robot-vacuum-deals-uk", "robot vacuum", "B0GSDVR9P1",
 [("eufy Robot Vacuum C10, self-emptying", "B0GSDVR9P1", "Budget", "great", "Self-emptying for less."),
  ("roborock Q7 M5", "B0HN76YSJQ", "Mid-range", "good", "Vacuum + mop."),
  ("Dreame L40 Ultra AE", "B0FJ2FWR8B", "Best value flagship", "great", "Mop washing dock."),
  ("Roborock Qrevo S Pro", "B0GHJVJWDH", "Alternative", "good", "All-in-one dock.")],
 f"robot vacuums on Amazon UK today: eufy C10 {P('B0GSDVR9P1')}, roborock Q7 M5 {P('B0HN76YSJQ')}, Dreame L40 Ultra AE {P('B0FJ2FWR8B')}, Roborock Qrevo S Pro {P('B0GHJVJWDH')}.",
 "Robot vacuums are among the categories that drop most in the Boxing Day and January sales; if it's not a gift, it's worth waiting.",
 [SEE, ("Robot vacuum deals", "robot-vacuum-deals-uk"), ("Boxing Day vacuum deals", "boxing-day-vacuum-deals-uk")])
bd("boxing-day-echo-deals-uk", "Amazon Echo", "B0C2GGRBZR",
 [("Echo Spot", "B0C2GGRBZR", "Bedside", "great", "Smart alarm clock."),
  ("Echo Show 5 (newest gen)", "B09B2R18PG", "Small screen", "good", "Video calls."),
  ("Echo Show 11 (newest gen)", "B0DTQM7MHB", "Big screen", "good", "Full HD."),
  ("Echo Show 15 (newest gen)", "B0C7XNR559", "Family hub", "good", "15.6-inch.")],
 f"Echo devices on Amazon UK today: Echo Spot {P('B0C2GGRBZR')}, Echo Show 5 {P('B09B2R18PG')}, Show 11 {P('B0DTQM7MHB')}, Show 15 {P('B0C7XNR559')}.",
 "Our price tracking shows Amazon's own devices are already near their lowest prices of the month.",
 [SEE, ("Echo Show deals", "echo-show-deals-uk"), ("Which Echo Show to buy", "which-echo-show-to-buy-uk")])
bd("boxing-day-samsung-tablet-deals-uk", "Samsung Galaxy Tab", "B0G2QRPQN6",
 [("Samsung Galaxy Tab A11 (64GB)", "B0G2QRPQN6", "Cheapest", "great", "Basic tablet."),
  ("Samsung Galaxy Tab S10 FE (128GB)", "B0F536S64J", "Best value", "great", "S Pen included."),
  ("Samsung Galaxy Tab S12 Ultra (256GB)", "B0HFS48PKQ", "Top model", "good", "14.6-inch.")],
 f"Samsung tablets on Amazon UK today: Tab A11 {P('B0G2QRPQN6')}, Tab S10 FE {P('B0F536S64J')}, Tab S12 Ultra {P('B0HFS48PKQ')}.",
 "Tablets are one of the categories that often drop on Boxing Day; if it's not a gift, waiting may pay.",
 [SEE, ("Samsung Galaxy Tab deals", "samsung-galaxy-tab-deals-uk"), ("Boxing Day iPad deals", "boxing-day-ipad-deals-uk")])
print(NEW)
