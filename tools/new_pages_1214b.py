# 14 Dec 2026 evening (generator copied from 1213b): 13 new pages, 12 evergreen + 1 Christmas (STRATEGY risk 1: evergreen first; from 17 Dec evergreen only).
# Hot list: winner cloning around top ChatGPT landers (iPad, Kindle, Ninja, Switch 2, Stanley, coffee machines, electric toothbrushes) as accessory and X-vs-Y pages;
# January intent (home gym / New Year fitness, massage guns) so pages are aged by the 1 Jan peak; last-minute kids' gifts (reel 19 Dec, autocomplete "last minute gifts for kids").
# No browser this run: every card price is a 13–14 Dec API price from data/amz-prices.json, asserted below (also rejects Renewed/refurbished). Text uses live {{p:ASIN}} tokens.
import json, re
D = json.load(open("data/amz-prices.json"))
BY = {}
for v in D.values():
    a = v.get("asin")
    if a and (a not in BY or v["at"] > BY[a]["at"]): BY[a] = v
def price(a):
    v = BY[a]; assert v["at"][:10] >= "2026-12-13", (a, v["at"]); assert not re.search(r"renewed|refurb|\(Re", v["title"], re.I), a
    return v["p"]
NOTE = "Amazon price refreshed every morning."
A = lambda a: f"https://www.amazon.co.uk/dp/{a}"
P = lambda a: "{{p:" + a + "}}"
NEW = []
def page(slug, title, seo, desc, short, picks, faqs, see, tags, extra=""):
    ds = [{"name": n, "retailer": "Amazon", "price": price(a), "url": A(a), "verdict": v, "verdictLevel": l, "note": f"{note} {NOTE}"} for (n, a, v, l, note) in picks]
    buy = [f"**{v}:** {n} ({P(a)})." for (n, a, v, l, note) in picks]
    body = "## Which to buy\n\n" + "\n".join(f"- {b}" for b in buy) + "\n\n" + "\n\n".join(f"### {q}\n\n{a}" for q, a in faqs) + (f"\n\n{extra}" if extra else "") + "\n\nSee also: " + ", ".join(f"[{t}](/guides/{s}/)" for t, s in see) + "."
    p = {"type": "guide", "date": "2026-12-14", "updated": "2026-12-14", "slug": slug, "tags": list(tags), "title": title, "seoTitle": seo, "description": desc,
         "intro": f"**Short answer (checked {{{{checked}}}}): {short}**\n\nAmazon prices on each card refresh every morning.", "body": body, "deals": ds}
    json.dump(p, open(f"content/posts/guide-{slug}.json", "w"), indent=2, ensure_ascii=False); NEW.append(slug)

TECH = ("tech",); HOME = ("home",); GAME = ("tech", "gaming"); FIT = ("fitness",); XMAS = ("christmas",)

# 1 iPad accessories (winner clone: iPad pages land ChatGPT traffic)
s = [("Vobafe case for iPad A16 / 10th gen", "B0BXX7MMZH", "Under £10", "great", "Trifold stand case, auto sleep/wake."),
     ("ESR keyboard case for iPad A16 / 10th gen", "B0FLJS7R9Q", "Keyboard on a budget", "great", "Detachable magnetic keyboard."),
     ("USB-C stylus pen for iPad (2018–2026)", "B0DRF83KYR", "Cheap stylus", "good", "Palm rejection, tilt; no pressure sensitivity."),
     ("Apple Pencil (USB-C)", "B0CL7DZXB2", "Official pencil for A16", "great", "Works with iPad A16 and 10th gen."),
     ("Apple Pencil Pro", "B0D3J7CKFR", "iPad Air M4 / Pro / mini", "good", "Squeeze, barrel roll, haptics."),
     ("Apple Magic Keyboard Folio for iPad", "B0BJM7VF6C", "Apple's own keyboard", "good", "Two-piece with function row.")]
page("ipad-accessories-uk", "Best iPad accessories UK 2026: cases, keyboards and Apple Pencil",
 "Best iPad Accessories UK 2026: Cases From {{p:B0BXX7MMZH}}, Apple Pencil {{p:B0CL7DZXB2}} (Prices Checked {{checked}})",
 "The iPad accessories worth buying on Amazon UK: cheap cases, ESR keyboard case, Apple Pencil USB-C and Pro, and which pencil fits which iPad. Prices checked every morning.",
 f"start with a case: a trifold case for the iPad A16 is {P('B0BXX7MMZH')}. For typing, the ESR keyboard case ({P('B0FLJS7R9Q')}) does most of what Apple's Magic Keyboard Folio ({P('B0BJM7VF6C')}) does. For drawing or notes, the Apple Pencil USB-C is {P('B0CL7DZXB2')}; a generic stylus is {P('B0DRF83KYR')}.",
 s, [("Which Apple Pencil works with the iPad A16?", "The Apple Pencil (USB-C), and the older 1st-generation Pencil with an adapter. The Apple Pencil Pro and 2nd generation do not work with the A16."),
     ("Is a cheap stylus as good as an Apple Pencil?", "For handwriting and tapping, close enough. Artists should buy the Apple Pencil: cheap styluses have no pressure sensitivity."),
     ("What's the best iPad case?", "A trifold stand case covers most people. If you type a lot, a keyboard case is better value than a separate keyboard.")],
 [("iPad deals", "ipad-deals-uk"), ("Apple Pencil deals", "apple-pencil-deals-uk"), ("iPad vs iPad Air", "ipad-vs-ipad-air-uk"), ("Apple deals today", "apple-deals-uk")], TECH)

# 2 Kindle accessories
s = [("MoKo case for 6\" Kindle (2024/2022)", "B0CPXQ7YZN", "Basic Kindle case", "great", "Auto sleep/wake."),
     ("TNP stand case for Kindle Paperwhite 12th gen / Colorsoft", "B0F2STYNRS", "Paperwhite / Colorsoft case", "good", "Hand strap and stand."),
     ("Glocusent clip-on book light", "B09ZPDMMRW", "For paper books too", "great", "Warm light, rechargeable."),
     ("Amazon Kindle 16GB (newest gen)", "B0G4SM81G1", "The Kindle itself", "great", "Thinner and faster, 6-inch.")]
page("kindle-accessories-uk", "Best Kindle accessories UK 2026: cases, covers and lights",
 "Best Kindle Accessories UK 2026: Cases From {{p:B0CPXQ7YZN}} (Prices Checked {{checked}})",
 "Kindle accessories on Amazon UK: cases for the basic Kindle, Paperwhite and Colorsoft, and a clip-on reading light. Prices checked every morning.",
 f"a case for the 6-inch Kindle is {P('B0CPXQ7YZN')} and a stand case for the Paperwhite or Colorsoft is {P('B0F2STYNRS')}. Buy the case that matches your Kindle's generation: they are not interchangeable.",
 s, [("How do I know which Kindle I have?", "Go to Settings → Device Options → Device Info. Match the generation (for example 11th gen 2024) to the case listing."),
     ("Do Kindle cases turn the Kindle off when closed?", "Most do (auto sleep/wake with a magnet); check the listing says so."),
     ("Is Kindle Unlimited worth adding?", "If you read more than one or two books a month, usually yes; there's often a free trial.")],
 [("Kindle vs Kindle Paperwhite", "kindle-vs-kindle-paperwhite"), ("Kindle vs Kindle Colorsoft", "kindle-vs-kindle-colorsoft-uk"), ("Kindle Unlimited free trial", "kindle-unlimited-free-trial-uk"), ("gifts for book lovers", "gifts-for-book-lovers-uk")], TECH)

# 3 Kindle vs Kindle Colorsoft
s = [("Amazon Kindle 16GB (newest gen)", "B0G4SM81G1", "Best value", "great", "Black and white, 6-inch."),
     ("Amazon Kindle Colorsoft 16GB (newest gen)", "B0GV642G9D", "Colour", "good", "7-inch colour e-ink for comics and covers."),
     ("Amazon Kids Kindle 16GB (newest gen)", "B0GP6R4X8R", "For children", "great", "Case, 2-year guarantee, Kids+ included."),
     ("Amazon Kids Kindle Colorsoft 16GB (newest gen)", "B0GV69P8ZM", "Colour for children", "good", "Great for comics and picture books.")]
page("kindle-vs-kindle-colorsoft-uk", "Kindle vs Kindle Colorsoft: is colour worth it? (UK 2026)",
 "Kindle vs Kindle Colorsoft UK: {{p:B0G4SM81G1}} vs {{p:B0GV642G9D}} — Is Colour Worth It? (Checked {{checked}})",
 "Amazon Kindle vs Kindle Colorsoft compared: screen, size, battery and today's Amazon UK prices, plus the Kids versions.",
 f"the basic Kindle is {P('B0G4SM81G1')} and the Kindle Colorsoft {P('B0GV642G9D')}. For novels, buy the Kindle: text looks the same and it's much cheaper. Pay for the Colorsoft only if you read comics, manga, cookbooks or kids' picture books.",
 s, [("Is the Kindle Colorsoft worth it?", "For comics, graphic novels and illustrated books, yes. For plain novels, no: colour adds nothing and the battery life is shorter."),
     ("Is the Colorsoft screen as sharp as the Kindle?", "Text is sharp in black-and-white mode; colour images are lower resolution and look softer than on a tablet."),
     ("Should I buy the Kids Kindle?", "Yes for a child: it adds a case, a 2-year worry-free guarantee and a year of Amazon Kids+ books.")],
 [("Kindle vs Kindle Paperwhite", "kindle-vs-kindle-paperwhite"), ("Kindle Paperwhite vs Signature Edition", "kindle-paperwhite-vs-signature-edition-uk"), ("Kindle accessories", "kindle-accessories-uk"), ("Kindle vs Kobo", "kindle-vs-kobo-uk")], TECH)

# 4 Oral-B vs Philips Sonicare
s = [("Oral-B iO2 electric toothbrush", "B0DNG35BVM", "Cheapest iO", "great", "Magnetic iO motor, pressure sensor."),
     ("Philips Sonicare 3100 Series", "B0G7K2VGSJ", "Cheapest Sonicare", "great", "Pressure sensor, 2-min timer."),
     ("Oral-B iO 3 electric toothbrush", "B0D5QV14TK", "Best mid-range", "great", "3 modes, travel case."),
     ("Philips Sonicare DiamondClean 9000", "B0B1MKQDPJ", "Premium Sonicare", "good", "App, 4 modes, charging glass."),
     ("Oral-B Pro Kids (Spider-Man)", "B0C142MV9W", "For kids", "good", "Extra-soft head, stickers.")]
page("oral-b-vs-philips-sonicare-uk", "Oral-B vs Philips Sonicare: which electric toothbrush? (UK 2026)",
 "Oral-B vs Philips Sonicare UK: iO2 {{p:B0DNG35BVM}} vs Sonicare 3100 {{p:B0G7K2VGSJ}} (Prices Checked {{checked}})",
 "Oral-B (rotating) vs Philips Sonicare (sonic) electric toothbrushes compared, with today's Amazon UK prices from the iO2 and Sonicare 3100 up.",
 f"both clean well; it's mostly feel. Oral-B's round rotating head (iO2 {P('B0DNG35BVM')}) feels like a dentist polish; Sonicare's sonic brush (3100 {P('B0G7K2VGSJ')}) is gentler and quieter. Mid-range, the Oral-B iO 3 at {P('B0D5QV14TK')} is the best value.",
 s, [("Is Oral-B or Sonicare better?", "Studies show both beat a manual brush; there's no clear winner. Pick Oral-B for the small round head and Sonicare if you have sensitive gums or prefer a quieter brush."),
     ("Are expensive electric toothbrushes worth it?", "Not for cleaning: the pressure sensor and timer matter most, and the cheap models have them. You pay more for app tracking, modes and charging cases."),
     ("Which is cheaper to run?", "Check replacement heads: iO heads cost more than Oral-B's older heads; Sonicare heads are mid-priced. Multipacks on Amazon are the cheapest way.")],
 [("electric toothbrush deals", "electric-toothbrush-deals-uk"), ("Oral-B deals", "oral-b-black-friday-deals-2026"), ("stocking fillers for adults", "stocking-fillers-for-adults-uk")], ("home", "beauty"))

# 5 Ninja vs Cosori air fryer
s = [("Ninja Foodi Dual Zone 7.6L (AF300UK)", "B08CN3G4N9", "The classic", "great", "Two drawers, sync finish."),
     ("Ninja Double Stack 7.6L (SL300UK)", "B0D3V52R7T", "Saves counter space", "great", "Stacked drawers, half the width."),
     ("Cosori Double Stack 8.6L Turbo Tower", "B0GMWCC8M6", "Cheaper stacked", "great", "Cosori's answer to the Double Stack."),
     ("Cosori Dual Blaze 10L smart", "B0DG8FRFXW", "Biggest", "good", "App control, family size."),
     ("Ninja CRISPi 3.8L glass air fryer", "B0DK253CM2", "Glass, for 1–2", "good", "See your food cook.")]
page("ninja-vs-cosori-air-fryer-uk", "Ninja vs Cosori air fryer: which to buy? (UK 2026)",
 "Ninja vs Cosori Air Fryer UK: Double Stack {{p:B0D3V52R7T}} vs Cosori {{p:B0GMWCC8M6}} (Prices Checked {{checked}})",
 "Ninja vs Cosori air fryers compared: Ninja Dual Zone and Double Stack vs Cosori Turbo Tower and Dual Blaze, with today's Amazon UK prices.",
 f"the Cosori Double Stack 8.6L is {P('B0GMWCC8M6')} against {P('B0D3V52R7T')} for the Ninja Double Stack: Cosori is cheaper for similar capacity, Ninja has the better-proven drawers and sync cooking. The Ninja Dual Zone AF300 ({P('B08CN3G4N9')}) is still the safe family pick.",
 s, [("Is Cosori as good as Ninja?", "For everyday air frying, yes: both cook evenly. Ninja's sync/match features and wider recipe ecosystem are the difference."),
     ("Which air fryer is best for a family of four?", "A 7.6L+ two-drawer model: Ninja Dual Zone, Ninja Double Stack or the Cosori Double Stack."),
     ("Will air fryers be cheaper in the January sales?", "Ninja usually drops 15–25% on Boxing Day and in January; our price pages show today's price against the lowest we've tracked.")],
 [("air fryer deals", "air-fryer-deals-uk"), ("Ninja Double Stack deals", "ninja-double-stack-deals-uk"), ("Ninja CRISPi deals", "ninja-crispi-deals-uk")], HOME)

# 6 Ninja CRISPi
s = [("Ninja CRISPi 3.8L 4-in-1 glass air fryer (Cyberspace Blue)", "B0DK253CM2", "Original", "great", "Glass container goes oven/fridge/table."),
     ("Ninja CRISPi 3.8L (Sage)", "B0DK258XN4", "Sage colour", "good", "Same model in sage."),
     ("Ninja CRISPi PRO XL glass air fryer", "B0G8K46DDM", "Bigger", "great", "XL glass dish, 5 presets."),
     ("Ninja CRISPi DualZone 2-basket glass air fryer", "B0HFP3WMHX", "Two baskets", "good", "Two glass drawers, 8 functions.")]
page("ninja-crispi-deals-uk", "Ninja CRISPi deals UK 2026: glass air fryer prices today",
 "Ninja CRISPi Deals UK: From {{p:B0DK253CM2}} Today (Prices Checked {{checked}})",
 "Ninja CRISPi glass air fryer prices on Amazon UK: the 3.8L original, CRISPi PRO XL and the new CRISPi DualZone, checked every morning.",
 f"the Ninja CRISPi 3.8L is {P('B0DK253CM2')} today, the CRISPi PRO XL {P('B0G8K46DDM')} and the CRISPi DualZone {P('B0HFP3WMHX')}. The 3.8L suits one or two people; families should look at the DualZone or a Ninja Double Stack.",
 s, [("What is the Ninja CRISPi?", "An air fryer that cooks in glass containers: you cook, serve and store leftovers (with the lid) in the same dish, and you can see the food."),
     ("Is the Ninja CRISPi worth it?", "If you hate scrubbing non-stick baskets or want no PFAS coating, yes. For bigger batches a basket fryer is cheaper per litre."),
     ("Ninja CRISPi vs Double Stack?", "CRISPi for glass and smaller portions; Double Stack for capacity (7.6L, two drawers).")],
 [("Ninja vs Cosori air fryer", "ninja-vs-cosori-air-fryer-uk"), ("air fryer deals", "air-fryer-deals-uk"), ("Ninja Double Stack deals", "ninja-double-stack-deals-uk")], HOME)

# 7 Stanley vs Owala
s = [("Owala FreeSip 710ml (Black Cherry)", "B0FJN3BTPV", "Best for drinking on the go", "great", "Straw or swig, leak-proof lid."),
     ("Stanley Quencher H2.0 1.18L (Azure)", "B0F8C5XZLK", "The trend cup", "great", "Handle, straw, fits cup holders."),
     ("Owala FreeSip Sway 1.18L", "B0FK1C3GDW", "Big Owala", "good", "Handle, 40oz."),
     ("Stanley IceFlow Flip 0.7L", "B0FPX8M7LT", "Leak-proof Stanley", "good", "Bag-safe flip straw."),
     ("Stanley Quencher H2.0 887ml", "B0DR9PNXX3", "Smaller Quencher", "good", "30oz.")]
page("stanley-vs-owala-uk", "Stanley vs Owala: which bottle should you buy? (UK 2026)",
 "Stanley vs Owala UK: Quencher {{p:B0F8C5XZLK}} vs FreeSip {{p:B0FJN3BTPV}} (Prices Checked {{checked}})",
 "Stanley Quencher vs Owala FreeSip compared: leaks, size, cleaning and today's Amazon UK prices.",
 f"the Stanley Quencher 1.18L is {P('B0F8C5XZLK')} and the Owala FreeSip 710ml {P('B0FJN3BTPV')}. Buy the Owala if it goes in a bag (it doesn't leak); buy the Stanley if it lives on a desk or in a car cup holder.",
 s, [("Does the Stanley Quencher leak?", "The standard Quencher lid isn't leak-proof when tipped over; the IceFlow Flip and Owala FreeSip are."),
     ("Which keeps drinks colder?", "Both are double-wall steel and keep ice for most of a day; Stanley claims longer in the bigger sizes."),
     ("Which is better for kids or school?", "The Owala FreeSip: lighter, leak-proof lid with a lockable spout.")],
 [("Stanley cup deals", "stanley-cup-deals-uk"), ("stocking fillers for teenage girls", "stocking-fillers-for-teenage-girls-uk"), ("gifts for runners", "gifts-for-runners-uk")], HOME)

# 8 Home gym / New Year fitness
s = [("Gritin resistance bands, set of 5", "B07L9WLKZQ", "Under £10", "great", "Five strengths for warm-ups and strength."),
     ("OZE Sports extra-thick yoga mat", "B0BMGCKQT4", "Mat", "great", "Non-slip NBR foam."),
     ("Straame 2-in-1 adjustable dumbbells/barbell 20kg", "B0FRN736GB", "Weights", "good", "Dumbbells convert to a barbell."),
     ("Phoenix Fitness vinyl kettlebell", "B01MSARQ9J", "Kettlebell", "good", "Full-body workouts."),
     ("TriggerPoint GRID foam roller", "B00K06I222", "Recovery", "great", "The firm, long-lasting roller."),
     ("YPOO magnetic exercise bike", "B0GVJK81PM", "Cardio", "good", "Quiet magnetic resistance."),
     ("Walking pad treadmill with foldable handle", "B0GXJY7F6W", "Under-desk walking", "good", "Folds away.")]
page("home-gym-equipment-deals-uk", "Home gym equipment deals UK: New Year fitness kit 2027",
 "Home Gym Equipment Deals UK 2027: Bands {{p:B07L9WLKZQ}}, Dumbbells {{p:B0FRN736GB}} (Prices Checked {{checked}})",
 "New Year home gym kit on Amazon UK: resistance bands, yoga mat, adjustable dumbbells, kettlebell, foam roller, exercise bike and walking pad. Prices checked every morning.",
 f"a starter home gym costs under £50: resistance bands ({P('B07L9WLKZQ')}), a thick yoga mat ({P('B0BMGCKQT4')}) and 20kg adjustable dumbbells ({P('B0FRN736GB')}). Add an exercise bike ({P('B0GVJK81PM')}) or a walking pad ({P('B0GXJY7F6W')}) for cardio.",
 s, [("What equipment do I need for a home gym?", "Start with bands, a mat and adjustable dumbbells; add a kettlebell and a bench as you progress. That covers almost every exercise."),
     ("Is a walking pad worth it?", "If you sit all day, yes: 30–60 minutes at 3–5 km/h under a desk adds thousands of steps. It's not for running."),
     ("When is the cheapest time to buy fitness equipment?", "Prices often rise in early January as demand peaks; buying in late December is usually cheaper.")],
 [("treadmill deals", "treadmill-deals-uk"), ("fitness tracker deals", "fitness-tracker-deals-uk"), ("massage gun deals", "massage-gun-deals-uk"), ("January sales 2027", "january-sales-2027-uk")], FIT)

# 9 Massage guns
s = [("RENPHO massage gun", "B085NTR26K", "Best value", "great", "5 speeds, 5 heads."),
     ("Hyperice Hypervolt Go 3", "B0G82W9ZZK", "Light and portable", "great", "With carry case."),
     ("Theragun Mini (3rd gen)", "B0DX2HDRJS", "Premium mini", "good", "Quiet, pocket-sized."),
     ("TriggerPoint GRID foam roller", "B00K06I222", "No-battery option", "good", "Firm roller for recovery.")]
page("massage-gun-deals-uk", "Massage gun deals UK 2026: Theragun, Hypervolt, RENPHO",
 "Massage Gun Deals UK: RENPHO {{p:B085NTR26K}}, Theragun Mini {{p:B0DX2HDRJS}} (Prices Checked {{checked}})",
 "Massage gun prices on Amazon UK: RENPHO, Hyperice Hypervolt Go 3 and Theragun Mini compared, checked every morning.",
 f"the RENPHO massage gun ({P('B085NTR26K')}) does the job for most people. The Hypervolt Go 3 ({P('B0G82W9ZZK')}) is lighter and quieter, and the Theragun Mini ({P('B0DX2HDRJS')}) is the premium pocket option.",
 s, [("Are cheap massage guns any good?", "For post-gym soreness, yes. Premium brands are quieter, last longer and hit deeper."),
     ("Theragun vs Hypervolt?", "Theragun hits harder (deeper stroke); Hypervolt is quieter. Both are solid; buy on price."),
     ("Is a massage gun a good gift?", "One of the most popular gifts for runners and gym-goers; check the delivery date before you order.")],
 [("gifts for runners", "gifts-for-runners-uk"), ("home gym equipment deals", "home-gym-equipment-deals-uk"), ("gifts for men who have everything", "gifts-for-men-who-have-everything-uk")], FIT)

# 10 Sage Bambino vs De'Longhi Dedica
s = [("De'Longhi Stilosa pump espresso machine", "B013GDE0SU", "Cheapest", "good", "Manual steam wand."),
     ("De'Longhi Dedica Style", "B06WGTZ874", "Best value", "great", "Slim, 15-bar, steam wand."),
     ("Sage Bambino", "B09ZVJTNXS", "Better espresso", "great", "3-second heat-up, 54mm portafilter."),
     ("Sage Bambino Plus", "B07Q2LS4XK", "Auto milk", "great", "Automatic milk texturing."),
     ("Ninja Luxe Café Mini", "B0H3VVMC1G", "With grinder", "good", "Espresso and filter, built-in grinder.")]
page("sage-bambino-vs-delonghi-dedica-uk", "Sage Bambino vs De'Longhi Dedica: which to buy? (UK 2026)",
 "Sage Bambino vs De'Longhi Dedica UK: {{p:B09ZVJTNXS}} vs {{p:B06WGTZ874}} (Prices Checked {{checked}})",
 "Sage Bambino vs De'Longhi Dedica Style compared: espresso quality, milk, heat-up and today's Amazon UK prices, plus the Bambino Plus.",
 f"the De'Longhi Dedica Style is {P('B06WGTZ874')} and the Sage Bambino {P('B09ZVJTNXS')}. The Bambino makes noticeably better espresso and heats in seconds; the Dedica is the best start under £150. Want milk done for you? The Bambino Plus is {P('B07Q2LS4XK')}.",
 s, [("Is the Sage Bambino worth the extra over the Dedica?", "Yes if you care about espresso: better temperature control, a proper 54mm portafilter and a stronger steam wand."),
     ("Do I need a grinder?", "For the best results, yes: both machines work far better with freshly ground beans. Pre-ground works with the pressurised baskets."),
     ("Which is best for lattes?", "The Bambino Plus: its automatic milk wand textures milk with no skill.")],
 [("bean to cup coffee machine deals", "bean-to-cup-coffee-machine-deals-uk"), ("Nespresso deals", "nespresso-deals-uk"), ("gifts for coffee lovers", "gifts-for-coffee-lovers-uk")], HOME)

# 11 Nespresso Vertuo Pop vs Next
s = [("Nespresso Vertuo Pop", "B0BB7KK5Y6", "Cheapest Vertuo", "great", "Compact, 4 cup sizes."),
     ("Nespresso Vertuo Pop + Aeroccino bundle", "B0D1KSJQVZ", "Pop with milk", "great", "Frother included."),
     ("Nespresso Vertuo Next", "B092W97RH8", "Bigger tank", "good", "1.1L tank, more cup sizes."),
     ("Nespresso Vertuo Next + Aeroccino", "B093HG9C12", "Next with milk", "good", "Frother included."),
     ("Nespresso Vertuo starter pack, 20 pods", "B0FR8WVBV9", "Pods", "good", "Try the range.")]
page("nespresso-vertuo-pop-vs-next-uk", "Nespresso Vertuo Pop vs Vertuo Next: which to buy? (UK 2026)",
 "Nespresso Vertuo Pop vs Next UK: {{p:B0BB7KK5Y6}} vs {{p:B092W97RH8}} (Prices Checked {{checked}})",
 "Nespresso Vertuo Pop vs Vertuo Next compared: size, tank, cup sizes, milk bundles and today's Amazon UK prices.",
 f"the Vertuo Pop is {P('B0BB7KK5Y6')} and the Vertuo Next {P('B092W97RH8')}. They make the same coffee from the same pods; the Pop is smaller with a smaller tank. Buy the Pop unless you make lots of mugs a day. With a milk frother, the Pop bundle is {P('B0D1KSJQVZ')}.",
 s, [("Is the Vertuo Pop the same coffee as the Next?", "Yes: same pods, same brewing. The Pop has a 0.56L tank and no 'alto' carafe size; the Next has a 1.1L tank."),
     ("Is the Aeroccino worth getting?", "If you drink lattes or cappuccinos, yes: the bundle costs less than buying it separately."),
     ("Are Vertuo pods expensive?", "More than Original pods, roughly 50–80p each; buy sleeves in bulk or subscribe.")],
 [("Nespresso deals", "nespresso-deals-uk"), ("Sage Bambino vs De'Longhi Dedica", "sage-bambino-vs-delonghi-dedica-uk"), ("gifts for coffee lovers", "gifts-for-coffee-lovers-uk")], HOME)

# 12 Switch 2 vs Switch OLED
s = [("Nintendo Switch 2 console", "B0HPFMF49X", "Newest", "great", "Bigger 1080p screen, 4K docked."),
     ("Nintendo Switch OLED (Neon)", "B098TNW7NM", "Cheaper", "good", "7-inch OLED, huge game library."),
     ("Mario Kart World (Switch 2, download)", "B0F9C71XMY", "The must-have game", "great", "Switch 2 only."),
     ("SanDisk microSD Express 256GB", "B0DFQGVLYF", "Storage", "good", "Switch 2 needs microSD Express."),
     ("Nintendo Switch 2 Pro Controller", "B0F3JR79YY", "Controller", "good", "Best for long sessions.")]
page("nintendo-switch-2-vs-switch-oled-uk", "Nintendo Switch 2 vs Switch OLED: which to buy? (UK 2026)",
 "Switch 2 vs Switch OLED UK: {{p:B0HPFMF49X}} vs {{p:B098TNW7NM}} — Is the Upgrade Worth It? (Checked {{checked}})",
 "Nintendo Switch 2 vs Switch OLED compared: screen, power, games, backwards compatibility and today's Amazon UK prices.",
 f"the Switch 2 is {P('B0HPFMF49X')} and the Switch OLED {P('B098TNW7NM')}. Buy the Switch 2: it plays almost every Switch game plus the new ones (Mario Kart World, Donkey Kong Bananza). The OLED only makes sense for a young child on a tight budget.",
 s, [("Does the Switch 2 play Switch 1 games?", "Yes, almost all of them, physical and digital; some run better on Switch 2."),
     ("Is the Switch OLED screen better than the Switch 2?", "The OLED has deeper blacks; the Switch 2's LCD is bigger (7.9-inch), sharper (1080p) and supports HDR and 120Hz."),
     ("Do Switch 2 games work on the OLED?", "No: Switch 2 exclusives like Mario Kart World need a Switch 2.")],
 [("Nintendo Switch 2 accessories", "nintendo-switch-2-accessories-uk"), ("Switch 2 games deals", "nintendo-switch-2-games-deals-uk"), ("PS5 vs Switch 2", "ps5-vs-nintendo-switch-2")], GAME)

# 13 Last-minute kids (Christmas)
s = [("LEGO City Police Prisoner Transport Van 60479", "B0FPXDHCX5", "Under £10", "great", "Ages 6+."),
     ("LEGO Friends Nature Glamping Cabin 42682", "B0FPXFTCCG", "Under £15", "great", "Ages 6+."),
     ("Original Squishmallows 12-inch", "B0GTQ55CY4", "Cuddly", "great", "Soft and huggable."),
     ("Hot Wheels Mario Kart Circuit Slam track", "B09BW5JRMT", "Car fans", "good", "Mario Kart crossover."),
     ("Pokémon TCG Prismatic Evolutions booster bundle", "B0DN98RVZM", "Pokémon fans", "good", "6 booster packs."),
     ("LEGO DUPLO Number Train", "B08W5FV9GN", "Toddlers", "great", "Ages 1.5+.")]
page("last-minute-christmas-gifts-for-kids-uk", "Last-minute Christmas gifts for kids UK 2026",
 "Last-Minute Christmas Gifts for Kids UK 2026: Fast Prime Delivery From {{p:B0FPXDHCX5}}",
 "Last-minute Christmas gifts for kids on Amazon UK with fast Prime delivery: LEGO City and Friends, Squishmallows, Hot Wheels Mario Kart, Pokémon cards, LEGO DUPLO. Prices checked every morning.",
 f"quick wins kids love: a LEGO City set ({P('B0FPXDHCX5')}), a 12-inch Squishmallow ({P('B0GTQ55CY4')}) or a Pokémon booster bundle ({P('B0DN98RVZM')}). Check the delivery date on Amazon before you order.",
 s, [("What if it won't arrive in time?", "An Amazon e-gift card or a digital game code arrives by email instantly; print it and put it in a card."),
     ("What's the last day to order from Amazon for Christmas?", "Amazon shows the delivery date before you pay; Prime items usually arrive next day until a day or two before Christmas.")],
 [("last-minute Christmas gifts", "last-minute-christmas-gifts-uk"), ("Christmas gifts by age", "christmas-gifts-by-age-uk"), ("digital Christmas gifts", "digital-christmas-gifts-uk")], XMAS)

print(len(NEW), "pages:", " ".join(NEW))
json.dump(NEW, open("/tmp/claude-0/new_1214b.json", "w"))
