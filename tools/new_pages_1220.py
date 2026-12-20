# 20 Dec 2026 morning review. Demand research (Google UK autocomplete 20 Dec): "christmas eve gifts for kids / adults / teens /
# men / her", "boxing day deals nintendo switch 2"; plus 10 model pages (ChatGPT format). Prices dated 19 Dec.
exec(open("tools/_hdr1218b.py").read())
def deals(slug, model, lead, picks, short, faqs, rel):
    page(slug, f"{model} deals UK: today's cheapest prices",
         f"{model} Deals UK: Cheapest Price Today {{{{p:{lead}}}}} (Checked {{{{checked}}}})",
         f"{model} deals in the UK: today's Amazon price, the alternatives, and whether to buy now or wait for Boxing Day. Checked every morning.",
         short, picks, faqs, rel, ("tech",))
BD = ("Will it be cheaper on Boxing Day?", "Sometimes: Amazon's Boxing Day sale starts on 26 December and some prices drop, but many match today's. This page is re-checked every morning.")
GIFT = ("Will it arrive before Christmas?", "Check the delivery date Amazon shows on the listing before you order; Prime usually gets the fastest dates.")
SEE_CE = [("Christmas Eve box ideas", "christmas-eve-box-ideas-uk"), ("Gifts that arrive before Christmas", "gifts-that-arrive-before-christmas-uk"), ("Last minute Christmas gifts", "last-minute-christmas-gifts-uk")]
def ce(slug, who, tw, picks, short):
    page(slug, f"Christmas Eve gifts for {who} UK 2026: box fillers that still arrive",
         f"Christmas Eve Gifts for {tw} UK 2026: Box Ideas From {{{{p:{min(picks, key=lambda x: price(x[1]))[1]}}}}} (Checked {{{{checked}}}})",
         f"Christmas Eve gift ideas for {who} in the UK: pyjamas, treats and small gifts for a Christmas Eve box, with today's Amazon prices.",
         short, picks,
         [("What goes in a Christmas Eve box?", "Usually new pyjamas, a hot chocolate or sweet treat, something cosy (socks or slippers) and a small gift or book to open before bed."), GIFT],
         SEE_CE, ("gifts", "christmas"))
ce("christmas-eve-gifts-for-kids-uk", "kids", "Kids",
 [("Kids' Christmas pyjamas set", "B0CKXGH3LN", "Pyjamas", "great", "Check sizes on the listing."),
  ("Squishmallows 7.5-inch", "B0GTQ368VW", "Cuddly", "great", "Every kid knows them."),
  ("Hot chocolate Christmas Eve treat", "B0BN8SPKLW", "Treat", "good", "Stocking-filler size."),
  ("Lindt Lindor truffles 337g", "B0812562RR", "To share", "good", "For the family.")],
 f"for a kids' Christmas Eve box: Christmas pyjamas ({P('B0CKXGH3LN')}), a Squishmallow ({P('B0GTQ368VW')}) and a hot chocolate treat ({P('B0BN8SPKLW')}).")
ce("christmas-eve-gifts-for-adults-uk", "adults", "Adults",
 [("Hotel Chocolat Milky hot chocolate sachets", "B08B9HTZKB", "Luxury treat", "great", "Proper hot chocolate."),
  ("Couple's Christmas pyjamas", "B0FQBSZZ7T", "Matching PJs", "good", "Check sizes."),
  ("Yankee Candle Christmas votives set", "B0FH63DNM8", "Cosy", "good", "Festive scents."),
  ("Lindt Lindor truffles 337g", "B0812562RR", "Chocolate", "good", "Always welcome.")],
 f"for grown-ups: Hotel Chocolat hot chocolate ({P('B08B9HTZKB')}), matching Christmas pyjamas ({P('B0FQBSZZ7T')}) and a Yankee Candle votive set ({P('B0FH63DNM8')}).")
ce("christmas-eve-gifts-for-teens-uk", "teens", "Teens",
 [("Fluffy socks gift box", "B0HGL8JBBH", "Cosy", "good", "Gift-boxed."),
  ("Squishmallows 12-inch", "B0GTQ55CY4", "Still loved", "good", "Big and soft."),
  ("JBL GO 4 speaker", "B0CX5BN16V", "Bigger treat", "great", "Pocket speaker."),
  ("Adult reindeer onesie", "B0H7SQLSY4", "Fun", "good", "For Christmas morning photos.")],
 f"for teens: fluffy socks ({P('B0HGL8JBBH')}), a Squishmallow ({P('B0GTQ55CY4')}), a reindeer onesie ({P('B0H7SQLSY4')}) or, as a bigger treat, a JBL GO 4 ({P('B0CX5BN16V')}).")
ce("christmas-eve-gifts-for-men-uk", "men", "Men",
 [("Dunlop Winston II slippers", "B00QS9TZ76", "Cosy", "great", "Warm, cheap, loved."),
  ("Jameson Irish whiskey 1L", "B002E2K2E6", "A drink", "good", "For the evening."),
  ("Family Christmas pyjamas (men's)", "B0HM7S49T3", "Pyjamas", "good", "Check sizes."),
  ("Lindt Lindor truffles 337g", "B0812562RR", "Chocolate", "good", "To share.")],
 f"for men: Dunlop slippers ({P('B00QS9TZ76')}), a bottle of Jameson ({P('B002E2K2E6')}) and Christmas pyjamas ({P('B0HM7S49T3')}).")
ce("christmas-eve-gifts-for-her-uk", "her", "Her",
 [("isotoner popcorn mule slippers", "B075JF76PY", "Cosy", "great", "Soft and warm."),
  ("Hotel Chocolat Milky hot chocolate sachets", "B08B9HTZKB", "Treat", "good", "Luxury hot chocolate."),
  ("Yankee Candle Christmas votives set", "B0FH63DNM8", "Candles", "good", "Festive scents."),
  ("Fluffy socks gift box", "B0HGL8JBBH", "Stocking filler", "good", "Gift-boxed.")],
 f"for her: isotoner slippers ({P('B075JF76PY')}), Hotel Chocolat hot chocolate ({P('B08B9HTZKB')}) and Yankee Candle votives ({P('B0FH63DNM8')}).")
page("boxing-day-nintendo-switch-2-deals-uk", "Boxing Day Nintendo Switch 2 deals UK 2026: today's price and what to expect",
 "Boxing Day Nintendo Switch 2 Deals UK 2026: From {{p:B0HPFMF49X}} Today (Checked {{checked}})",
 "Boxing Day 2026 Nintendo Switch 2 deals in the UK: today's Amazon console and bundle prices, re-checked every morning through the sales.",
 f"the Nintendo Switch 2 console is {P('B0HPFMF49X')} on Amazon UK today and the Mario Kart World bundle {P('B0HLP9TSYK')}. The bundle is usually the better value if you want Mario Kart. Prices are re-checked every morning through the Boxing Day sales.",
 [("Nintendo Switch 2 console", "B0HPFMF49X", "Console only", "good", "Add a game."),
  ("Nintendo Switch 2 + Mario Kart World bundle", "B0HLP9TSYK", "Best value bundle", "great", "Game included."),
  ("Nintendo Switch 2 Pro Controller", "B0F3JR79YY", "Accessory", "good", "Better for long sessions.")],
 [("Will the Switch 2 be cheaper on Boxing Day?", "Console discounts are usually small; bundles are where the value is. Check this page on 26 December."), ("Bundle or console only?", "If you'd buy Mario Kart World anyway, the bundle saves money."), GIFT],
 [("Nintendo Switch 2 deals", "nintendo-switch-2-console-deals-uk"), ("Switch 2 accessories", "nintendo-switch-2-accessories-uk"), ("Boxing Day sales 2026", "boxing-day-sales-2026-uk")], ("tech", "boxing-day"))
deals("ninja-woodfire-deals-uk", "Ninja Woodfire", "B0BS753P4H",
 [("Ninja Woodfire 7-in-1 BBQ Grill & Smoker (OG701UK)", "B0BS753P4H", "Best value", "great", "Electric, real wood smoke."),
  ("Ninja Woodfire Pro XL (OG850UK)", "B0CJCL25XY", "Bigger", "good", "XL grill + thermometer.")],
 f"the Ninja Woodfire OG701 is {P('B0BS753P4H')} on Amazon UK today; the Pro XL is {P('B0CJCL25XY')}.",
 [("Can it be used outdoors only?", "Yes: it's an outdoor electric grill and smoker, weather-resistant but best stored covered."), GIFT, BD],
 [("Ninja air fryer deals", "ninja-air-fryer-deals-uk"), ("Ninja deals", "ninja-black-friday-deals-2026")])
deals("dyson-v12-detect-slim-deals-uk", "Dyson V12 Detect Slim", "B0B1PCD8SN",
 [("Dyson V12 Detect Slim Absolute", "B0B1PCD8SN", "Laser dust detection", "good", "Light, powerful."),
  ("Dyson V10 Konical", "B0GR6CYS31", "Cheaper", "great", "150AW, tangle-free.")],
 f"the Dyson V12 Detect Slim Absolute is {P('B0B1PCD8SN')} on Amazon UK today; the cheaper V10 Konical is {P('B0GR6CYS31')}.",
 [("V12 or V15?", "The V15 is more powerful with a bigger bin; the V12 is lighter and great for flats."), GIFT, BD],
 [("Dyson V15 vs V12 vs V8", "dyson-v15-vs-v12-vs-v8-uk"), ("Dyson V15 deals", "dyson-v15-deals-uk"), ("Boxing Day vacuum deals", "boxing-day-vacuum-deals-uk")])
deals("jbl-charge-6-deals-uk", "JBL Charge 6", "B0DXKNBQS6",
 [("JBL Charge 6", "B0DXKNBQS6", "Bigger sound", "great", "IP68, power bank."),
  ("JBL Flip 7", "B0DXKMYW24", "Smaller", "good", "Lighter."),
  ("JBL GO 4", "B0CX5BN16V", "Pocket", "good", "Cheapest.")],
 f"the JBL Charge 6 is {P('B0DXKNBQS6')} on Amazon UK today; the Flip 7 is {P('B0DXKMYW24')}.",
 [("Charge 6 or Flip 7?", "The Charge 6 is louder, lasts longer and charges your phone; the Flip 7 is smaller."), GIFT, BD],
 [("JBL Flip 7 vs Charge 6", "jbl-flip-7-vs-charge-6-uk"), ("JBL speaker deals", "jbl-speaker-deals-uk"), ("JBL Flip 7 deals", "jbl-flip-7-deals-uk")])
deals("marshall-emberton-iii-deals-uk", "Marshall Emberton III", "B0DDCJMDJC",
 [("Marshall Emberton III", "B0DDCJMDJC", "Style + sound", "great", "IP67, 32h battery."),
  ("Bose SoundLink Flex (2nd Gen)", "B0D6WD2QSQ", "Alternative", "good", "Rugged, clear sound."),
  ("JBL Flip 7", "B0DXKMYW24", "Cheaper", "good", "Waterproof.")],
 f"the Marshall Emberton III is {P('B0DDCJMDJC')} on Amazon UK today; alternatives: Bose SoundLink Flex {P('B0D6WD2QSQ')}, JBL Flip 7 {P('B0DXKMYW24')}.",
 [("Is it waterproof?", "Yes, IP67."), GIFT, BD], [("JBL speaker deals", "jbl-speaker-deals-uk"), ("Bose SoundLink Flex deals", "bose-soundlink-flex-deals-uk")])
deals("bose-soundlink-flex-deals-uk", "Bose SoundLink Flex", "B0D6WD2QSQ",
 [("Bose SoundLink Flex (2nd Gen)", "B0D6WD2QSQ", "Best small Bose", "great", "Rugged, floats."),
  ("Marshall Emberton III", "B0DDCJMDJC", "Alternative", "good", "Longer battery."),
  ("JBL Flip 7", "B0DXKMYW24", "Cheaper", "good", "Louder bass.")],
 f"the Bose SoundLink Flex (2nd Gen) is {P('B0D6WD2QSQ')} on Amazon UK today.",
 [("Is it waterproof?", "Yes, IP67, and it floats."), GIFT, BD], [("Bose headphones deals", "bose-headphones-deals-uk"), ("Marshall Emberton III deals", "marshall-emberton-iii-deals-uk")])
deals("echo-show-15-deals-uk", "Amazon Echo Show 15", "B0C7XNR559",
 [("Echo Show 15 (newest gen)", "B0C7XNR559", "Family hub", "good", "15.6-inch, wall or stand."),
  ("Echo Show 8 (newest gen)", "B0DTQFN969", "Smaller", "great", "Kitchen size.")],
 f"the Echo Show 15 is {P('B0C7XNR559')} on Amazon UK today; the Echo Show 8 is {P('B0DTQFN969')}.",
 [("Does it come with a stand?", "It's designed for wall mounting; check the listing for a stand bundle."), GIFT, BD],
 [("Echo Show 8 deals", "echo-show-8-deals-uk"), ("Which Echo Show to buy", "which-echo-show-to-buy-uk")])
deals("kindle-paperwhite-signature-edition-deals-uk", "Kindle Paperwhite Signature Edition", "B0CFPN47NY",
 [("Kindle Paperwhite Signature Edition (2024) 32GB", "B0CFPN47NY", "Best value", "great", "Wireless charging, auto light."),
  ("Kindle Paperwhite Signature Edition (newest gen)", "B0GV6CHW6V", "Newest", "good", "Latest model.")],
 f"the 2024 Kindle Paperwhite Signature Edition is {P('B0CFPN47NY')} on Amazon UK today, well below the newest one at {P('B0GV6CHW6V')}.",
 [("Signature Edition or standard Paperwhite?", "The Signature adds 32GB, wireless charging and an auto-adjusting light."), GIFT, BD],
 [("Kindle Paperwhite vs Signature Edition", "kindle-paperwhite-vs-signature-edition-uk"), ("Kindle Paperwhite deals", "kindle-paperwhite-deals-uk"), ("Kindle deals", "kindle-deals-uk")])
deals("apple-pencil-pro-deals-uk", "Apple Pencil Pro", "B0D3J7CKFR",
 [("Apple Pencil Pro", "B0D3J7CKFR", "For new iPads", "great", "Squeeze, barrel roll, Find My.")],
 f"the Apple Pencil Pro is {P('B0D3J7CKFR')} on Amazon UK today. Check compatibility: it works with iPad Pro (M4/M5), iPad Air (M2 and later) and iPad mini (A17 Pro).",
 [("Does it work with the basic iPad?", "No: the standard iPad uses Apple Pencil (USB-C)."), GIFT, BD],
 [("iPad accessories", "ipad-accessories-uk"), ("Apple Pencil vs Logitech Crayon", "apple-pencil-vs-logitech-crayon-uk"), ("iPad Air deals", "ipad-air-deals-uk")])
deals("dualsense-edge-deals-uk", "PlayStation DualSense Edge", "B0HL8TWPPR",
 [("PlayStation DualSense Edge", "B0HL8TWPPR", "Pro controller", "good", "Back buttons, swappable sticks.")],
 f"the DualSense Edge is {P('B0HL8TWPPR')} on Amazon UK today.",
 [("Is it worth it over a normal DualSense?", "For competitive players, yes; for casual play, the standard controller is fine."), GIFT, BD],
 [("PS5 accessories", "ps5-accessories-uk"), ("PS5 deals", "ps5-black-friday-deals-2026")])
deals("nintendo-switch-2-mario-kart-bundle-deals-uk", "Nintendo Switch 2 Mario Kart World bundle", "B0HLP9TSYK",
 [("Nintendo Switch 2 + Mario Kart World", "B0HLP9TSYK", "Best value bundle", "great", "Game included."),
  ("Nintendo Switch 2 console", "B0HPFMF49X", "Console only", "good", "If you don't want Mario Kart.")],
 f"the Switch 2 Mario Kart World bundle is {P('B0HLP9TSYK')} on Amazon UK today; the console alone is {P('B0HPFMF49X')}.",
 [("Is the game a download?", "Check the listing: most bundles include a download code for Mario Kart World."), GIFT, BD],
 [("Nintendo Switch 2 deals", "nintendo-switch-2-console-deals-uk"), ("Boxing Day Switch 2 deals", "boxing-day-nintendo-switch-2-deals-uk"), ("Switch 2 accessories", "nintendo-switch-2-accessories-uk")])
print(len(NEW), NEW)
