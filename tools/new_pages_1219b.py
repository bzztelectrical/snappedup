# 19 Dec morning review, Track 1: 15 more single-model "<model> deals UK" pages (the format ChatGPT lands people on:
# apple-watch-series-11-deals-uk was the #1 lander on 18-19 Dec). Prices from data/amz-prices.json dated 18 Dec.
exec(open("tools/_hdr1218b.py").read())
def deals(slug, model, lead, picks, short, faqs, rel):
    page(slug, f"{model} deals UK: today's cheapest prices",
         f"{model} Deals UK: Cheapest Price Today {{{{p:{lead}}}}} (Checked {{{{checked}}}})",
         f"{model} deals in the UK: today's Amazon price, the cheaper alternatives, and whether to buy now or wait for Boxing Day. Checked every morning.",
         short, picks, faqs, rel, ("tech",))
BD = "Will it be cheaper on Boxing Day?"
BDA = "Sometimes: Amazon's Boxing Day sale starts on 26 December and some prices drop, but many match today's. The price at the top of this page is re-checked every morning, so you can compare."
GIFT = ("Will it arrive before Christmas?", "Check the delivery date Amazon shows on the listing before you order; Prime usually gets the fastest dates.")
deals("kindle-deals-uk", "Amazon Kindle", "B0G4SM81G1",
 [("Amazon Kindle 16GB (newest gen)", "B0G4SM81G1", "Cheapest Kindle", "great", "Light, glare-free, USB-C."),
  ("Amazon Kids Kindle (newest gen)", "B0GP6R4X8R", "For kids", "good", "Cover, 2-year guarantee, Kids+."),
  ("Kindle (2024 release) 16GB", "B0CP31T5M6", "Previous model", "good", "Only if cheaper than the new one.")],
 f"the newest Kindle 16GB is {P('B0G4SM81G1')} on Amazon UK today, the Kids Kindle {P('B0GP6R4X8R')}. For a bigger, waterproof screen, see Kindle Paperwhite deals.",
 [("What's the cheapest Kindle in the UK?", "The basic Kindle 16GB; today's price is at the top of this page."), ("Kindle or Kindle Paperwhite?", "The Paperwhite has a bigger 7-inch screen, is waterproof and lasts longer; the basic Kindle is lighter and cheaper."), GIFT, (BD, BDA)],
 [("Kindle Paperwhite deals", "kindle-paperwhite-deals-uk"), ("Kindle vs Paperwhite", "kindle-vs-kindle-paperwhite"), ("Kindle Colorsoft deals", "kindle-colorsoft-deals-uk"), ("Boxing Day Kindle deals", "boxing-day-kindle-deals-uk")])
deals("echo-show-8-deals-uk", "Amazon Echo Show 8", "B0DTQFN969",
 [("Echo Show 8 (newest gen)", "B0DTQFN969", "Best kitchen display", "great", "8.7-inch, spatial audio."),
  ("Echo Show 5 (newest gen)", "B09B2R18PG", "Smaller", "good", "For a bedside."),
  ("Echo Show 11 (newest gen)", "B0DTQM7MHB", "Bigger", "good", "Full HD 11-inch.")],
 f"the Echo Show 8 is {P('B0DTQFN969')} on Amazon UK today; the Echo Show 5 is {P('B09B2R18PG')} and the Echo Show 11 {P('B0DTQM7MHB')}.",
 [("Echo Show 8 or Echo Show 11?", "The 8 suits most kitchens; the 11 is better for video calls and watching."), GIFT, (BD, BDA)],
 [("Echo Show deals", "echo-show-deals-uk"), ("Which Echo Show to buy", "which-echo-show-to-buy-uk"), ("Echo Show 5 deals", "echo-show-5-deals-uk")])
deals("sony-ult-wear-deals-uk", "Sony ULT Wear", "B0CX1TJXKV",
 [("Sony ULT Wear", "B0CX1TJXKV", "Bass-heavy ANC", "great", "Big bass, good ANC."),
  ("Sony WH-1000XM4", "B08C7KG5LP", "Better ANC", "good", "Classic all-rounder."),
  ("Sony WH-1000XM5", "B09Y2MYL5C", "Step up", "good", "Top-tier ANC.")],
 f"the Sony ULT Wear are {P('B0CX1TJXKV')} on Amazon UK today, a lot of noise-cancelling headphone for the money. The WH-1000XM4 are {P('B08C7KG5LP')} and the XM5 {P('B09Y2MYL5C')}.",
 [("ULT Wear or WH-1000XM5?", "The ULT Wear have more bass and cost much less; the XM5 have better noise cancelling and calls."), GIFT, (BD, BDA)],
 [("Sony headphones deals", "sony-headphones-deals-uk"), ("Sony WH-1000XM5 deals", "sony-wh-1000xm5-deals-uk"), ("noise cancelling headphones", "noise-cancelling-headphones-deals-uk")])
deals("sony-wh-1000xm4-deals-uk", "Sony WH-1000XM4", "B08C7KG5LP",
 [("Sony WH-1000XM4", "B08C7KG5LP", "Folding classic", "good", "Still excellent ANC."),
  ("Sony WH-1000XM5", "B09Y2MYL5C", "Newer", "great", "Better calls and ANC."),
  ("Sony ULT Wear", "B0CX1TJXKV", "Cheaper", "good", "More bass.")],
 f"the Sony WH-1000XM4 are {P('B08C7KG5LP')} on Amazon UK today. The newer XM5 are {P('B09Y2MYL5C')}: if the gap is small, buy the XM5. On a budget, the ULT Wear are {P('B0CX1TJXKV')}.",
 [("Are the XM4 still worth buying?", "Yes if they're well below the XM5; they fold, which the XM5 don't."), GIFT, (BD, BDA)],
 [("Sony WH-1000XM deals", "sony-wh-1000xm-deals-uk"), ("Sony WH-1000XM5 deals", "sony-wh-1000xm5-deals-uk"), ("Sony WH-1000XM6 deals", "sony-wh-1000xm6-deals-uk")])
deals("ultimate-ears-boom-4-deals-uk", "Ultimate Ears BOOM 4", "B0D3WLCJSJ",
 [("Ultimate Ears BOOM 4", "B0D3WLCJSJ", "360° sound", "great", "Waterproof, floats."),
  ("Sony ULT Field 3", "B0DZ76B7XQ", "Alternative", "good", "Big bass."),
  ("JBL GO 4", "B0CX5BN16V", "Pocket-size", "good", "Cheap and tiny.")],
 f"the UE BOOM 4 is {P('B0D3WLCJSJ')} on Amazon UK today. Alternatives: Sony ULT Field 3 {P('B0DZ76B7XQ')}, or the tiny JBL GO 4 {P('B0CX5BN16V')}.",
 [("Is the BOOM 4 waterproof?", "Yes, IP67: waterproof, dustproof and it floats."), GIFT, (BD, BDA)],
 [("JBL speaker deals", "jbl-speaker-deals-uk"), ("Sony ULT Field 3 deals", "sony-ult-field-3-deals-uk"), ("JBL GO 4 deals", "jbl-go-4-deals-uk")])
deals("sony-ult-field-3-deals-uk", "Sony ULT Field 3", "B0DZ76B7XQ",
 [("Sony ULT Field 3", "B0DZ76B7XQ", "Big bass", "great", "Rugged, 24h battery."),
  ("Ultimate Ears BOOM 4", "B0D3WLCJSJ", "360° sound", "good", "Floats."),
  ("JBL GO 4", "B0CX5BN16V", "Cheaper", "good", "Pocket-size.")],
 f"the Sony ULT Field 3 is {P('B0DZ76B7XQ')} on Amazon UK today; the UE BOOM 4 is {P('B0D3WLCJSJ')}.",
 [("ULT Field 3 or BOOM 4?", "Sony for bass and battery; UE for 360° sound and floating."), GIFT, (BD, BDA)],
 [("JBL speaker deals", "jbl-speaker-deals-uk"), ("UE BOOM 4 deals", "ultimate-ears-boom-4-deals-uk")])
deals("jbl-go-4-deals-uk", "JBL GO 4", "B0CX5BN16V",
 [("JBL GO 4", "B0CX5BN16V", "Stocking filler", "great", "Tiny, loud, waterproof."),
  ("Sony ULT Field 3", "B0DZ76B7XQ", "Bigger", "good", "Much more bass."),
  ("Ultimate Ears BOOM 4", "B0D3WLCJSJ", "Bigger", "good", "360° sound.")],
 f"the JBL GO 4 is {P('B0CX5BN16V')} on Amazon UK today: one of the best small speakers for the money.",
 [("Is the JBL GO 4 waterproof?", "Yes, IP67 waterproof and dustproof."), GIFT, (BD, BDA)],
 [("JBL speaker deals", "jbl-speaker-deals-uk"), ("JBL Flip 7 vs Charge 6", "jbl-flip-7-vs-charge-6-uk"), ("stocking fillers", "last-minute-christmas-gifts-uk")])
deals("ninja-combi-deals-uk", "Ninja Combi", "B0CYLS4SHB",
 [("Ninja Combi 12-in-1 (SFP700UK)", "B0CYLS4SHB", "Meals in one", "good", "Cooks pasta, rice and mains together."),
  ("Ninja Speedi 12-in-1", "B0FLYMMYQR", "Alternative", "good", "Rapid cooker + air fryer."),
  ("Ninja Foodi 11-in-1 SmartLid 6L", "B09C874YNC", "Pressure cooker", "good", "Pressure + air fry.")],
 f"the Ninja Combi is {P('B0CYLS4SHB')} on Amazon UK today; the Speedi is {P('B0FLYMMYQR')} and the Foodi SmartLid {P('B09C874YNC')}.",
 [("Ninja Combi or Speedi?", "The Combi is a mini oven that cooks whole meals; the Speedi is a faster pot with a lid that steams and crisps."), GIFT, (BD, BDA)],
 [("Ninja air fryer deals", "ninja-air-fryer-deals-uk"), ("Ninja Speedi deals", "ninja-speedi-deals-uk"), ("Boxing Day air fryer deals", "boxing-day-air-fryer-deals-uk")])
deals("ninja-speedi-deals-uk", "Ninja Speedi", "B0FLYMMYQR",
 [("Ninja Speedi 12-in-1", "B0FLYMMYQR", "Rapid meals", "good", "Air fryer + slow cooker."),
  ("Ninja Foodi 11-in-1 SmartLid 6L", "B09C874YNC", "Cheaper", "great", "Pressure + air fry."),
  ("Ninja Combi 12-in-1", "B0CYLS4SHB", "Oven style", "good", "Whole meals.")],
 f"the Ninja Speedi is {P('B0FLYMMYQR')} on Amazon UK today; the Foodi SmartLid is {P('B09C874YNC')}.",
 [("Does the Speedi pressure cook?", "No; it steams and air fries. For pressure cooking, the Foodi SmartLid."), GIFT, (BD, BDA)],
 [("Ninja air fryer deals", "ninja-air-fryer-deals-uk"), ("Ninja Combi deals", "ninja-combi-deals-uk")])
deals("dyson-supersonic-deals-uk", "Dyson Supersonic", "B0FK5BWGGK",
 [("Dyson Supersonic Hair Dryer", "B0FK5BWGGK", "Best gift", "great", "Fast, quiet."),
  ("ghd Helios Hair Dryer", "B084GMQT1X", "Cheaper", "good", "Excellent alternative."),
  ("ghd Speed Ionic Hair Dryer", "B0GBZ2VPVP", "Newest ghd", "good", "Ultra-fast drying.")],
 f"the Dyson Supersonic is {P('B0FK5BWGGK')} on Amazon UK today, well under its usual price. The ghd Helios is {P('B084GMQT1X')}.",
 [("Is the Supersonic worth it?", "If you dry your hair daily, yes: it's fast, light and quiet. The ghd Helios is the best cheaper alternative."), GIFT, (BD, BDA)],
 [("Dyson hair care deals", "dyson-hair-care-deals-uk"), ("Dyson Airwrap deals", "dyson-airwrap-deals-uk"), ("ghd deals", "ghd-deals-uk"), ("Boxing Day Dyson deals", "boxing-day-dyson-deals-uk")])
deals("ghd-helios-deals-uk", "ghd Helios", "B084GMQT1X",
 [("ghd Helios Hair Dryer", "B084GMQT1X", "Best value", "great", "Shine and speed."),
  ("ghd Original Straightener", "B0CCW5862B", "Pair it", "good", "The classic."),
  ("Dyson Supersonic", "B0FK5BWGGK", "Step up", "good", "Lighter, quieter.")],
 f"the ghd Helios is {P('B084GMQT1X')} on Amazon UK today (prices vary by colour); the ghd Original straightener is {P('B0CCW5862B')}.",
 [("ghd Helios or Dyson Supersonic?", "The Dyson is lighter and quieter; the ghd is cheaper and dries just as well."), GIFT, (BD, BDA)],
 [("ghd deals", "ghd-deals-uk"), ("Dyson Supersonic deals", "dyson-supersonic-deals-uk")])
deals("logitech-mx-master-3s-deals-uk", "Logitech MX Master 3S", "B0FHHV6YR5",
 [("Logitech MX Master 3S", "B0FHHV6YR5", "Best work mouse", "great", "Quiet clicks, MagSpeed wheel.")],
 f"the Logitech MX Master 3S is {P('B0FHHV6YR5')} on Amazon UK today.",
 [("Does it work with Mac and iPad?", "Yes: Bluetooth or the Bolt receiver, and it switches between three devices."), GIFT, (BD, BDA)],
 [("Logitech mouse deals", "logitech-mouse-deals-uk"), ("Logitech keyboard deals", "logitech-keyboard-deals-uk")])
deals("instax-mini-12-deals-uk", "instax mini 12", "B0BV38RWKK",
 [("instax mini 12 (Clay White)", "B0BV38RWKK", "Cheapest colour", "great", "Auto exposure, selfie mirror."),
  ("instax mini 12 (Mint Green)", "B0BV6JGPTG", "Other colour", "good", "Same camera.")],
 f"the instax mini 12 is from {P('B0BV38RWKK')} on Amazon UK today; prices vary by colour. Remember film: it isn't included beyond a starter pack, if any.",
 [("Does it come with film?", "Check the listing: most bundles don't include much film, so add a 2-pack."), GIFT, (BD, BDA)],
 [("instax deals", "instax-mini-camera-deals-uk"), ("Last minute gifts for teens", "last-minute-christmas-gifts-for-teens-uk")])
deals("garmin-forerunner-55-deals-uk", "Garmin Forerunner 55", "B0953X73TP",
 [("Garmin Forerunner 55", "B0953X73TP", "Cheapest Garmin runner", "great", "GPS, coaching."),
  ("Garmin Forerunner 70", "B0H1FBRQD9", "Newer", "good", "AMOLED."),
  ("Garmin Forerunner 165", "B0CT3SGHXL", "Step up", "good", "AMOLED, more data.")],
 f"the Garmin Forerunner 55 is {P('B0953X73TP')} on Amazon UK today: the cheapest way into Garmin's running coaching. The Forerunner 70 is {P('B0H1FBRQD9')} and the 165 {P('B0CT3SGHXL')}.",
 [("Forerunner 55 or 165?", "The 165 has a much nicer AMOLED screen; the 55 does the essentials for less."), GIFT, (BD, BDA)],
 [("Garmin Forerunner deals", "garmin-forerunner-deals-uk"), ("Forerunner 165 deals", "garmin-forerunner-165-deals-uk")])
deals("ninja-foodi-smartlid-deals-uk", "Ninja Foodi SmartLid", "B09C874YNC",
 [("Ninja Foodi 11-in-1 SmartLid 6L", "B09C874YNC", "Pressure + air fry", "great", "One lid does both."),
  ("Ninja Speedi 12-in-1", "B0FLYMMYQR", "Faster meals", "good", "No pressure."),
  ("Ninja Combi 12-in-1", "B0CYLS4SHB", "Oven style", "good", "Whole meals.")],
 f"the Ninja Foodi SmartLid 6L is {P('B09C874YNC')} on Amazon UK today.",
 [("Is it a pressure cooker?", "Yes: pressure cook, air fry, slow cook and more, switched with one lid."), GIFT, (BD, BDA)],
 [("Ninja air fryer deals", "ninja-air-fryer-deals-uk"), ("Ninja Speedi deals", "ninja-speedi-deals-uk")])
print(len(NEW), NEW)
