# 21 Dec review: Christmas Day / gift-card-spend demand ("what to buy with $25/$50/$100 amazon gift card" autocomplete,
# UK versions) + new-device setup pages, live before 25 Dec. Prices dated 20 Dec.
exec(open("tools/_hdr1218b.py").read())
def gc(amount, picks, short):
    slug = f"what-to-buy-with-{amount}-amazon-gift-card-uk"
    page(slug, f"What to buy with a £{amount} Amazon gift card (UK, 2026)",
         f"What to Buy With a £{amount} Amazon Gift Card UK: Best Buys Today (Checked {{{{checked}}}})",
         f"The best things to buy with a £{amount} Amazon gift card in the UK, with today's prices: tech, gadgets and treats that fit the balance.",
         short, picks,
         [("How do I add an Amazon gift card to my account?", "Go to Your Account → Gift cards → Redeem a gift card, and enter the claim code. The balance is used automatically at checkout."),
          ("Should I wait for the Boxing Day sale?", "If what you want isn't urgent, yes: Amazon's sale starts on 26 December and gift-card balance doesn't expire for years. Prices on this page are re-checked every morning."),
          ("Can I top it up?", "Yes: if something costs a little more, the rest goes on your card.")],
         [("What to buy with an Amazon gift card", "what-to-buy-with-amazon-gift-card-uk"), ("Amazon Boxing Day sale", "amazon-boxing-day-sale-2026"), ("Boxing Day sales 2026", "boxing-day-sales-2026-uk")], ("gifts", "christmas"))
gc(25, [("Fire TV Stick 4K Select", "B0CN41YQKQ", "Upgrade your TV", "great", "4K streaming."),
        ("Apple AirTag (2nd generation)", "B0GJTCB2QM", "Never lose keys", "great", "For iPhone users."),
        ("Nintendo eShop £25 code", "B07VGTDH4G", "For Switch owners", "good", "Instant."),
        ("Minecraft (PS5)", "B0DCPC2N86", "For PS5", "good", "Disc version.")],
   f"with £25 on Amazon UK today: a Fire TV Stick 4K Select ({P('B0CN41YQKQ')}), an AirTag ({P('B0GJTCB2QM')}) or Minecraft for PS5 ({P('B0DCPC2N86')}).")
gc(50, [("Amazon Echo Dot (newest gen)", "B0GMKJ3T9X", "Smart speaker", "great", "Alexa, music, timers."),
        ("Echo Spot", "B0C2GGRBZR", "Bedside", "good", "Smart alarm clock."),
        ("Fire TV Stick 4K Plus", "B0F7ZFCZNL", "TV upgrade", "good", "Dolby Vision."),
        ("JBL GO 4", "B0CX5BN16V", "Speaker", "good", "Pocket-size.")],
   f"with £50 on Amazon UK today: an Echo Dot ({P('B0GMKJ3T9X')}), an Echo Spot ({P('B0C2GGRBZR')}), a Fire TV Stick 4K Plus ({P('B0F7ZFCZNL')}) or a JBL GO 4 ({P('B0CX5BN16V')}).")
gc(100, [("Apple AirPods 4", "B0DGHWD7CT", "Earbuds", "great", "Open fit."),
         ("Sony ULT Wear", "B0CX1TJXKV", "Headphones", "great", "Noise cancelling."),
         ("Logitech MX Master 3S", "B0FHHV6YR5", "Work upgrade", "good", "Best mouse."),
         ("Amazon Kindle 16GB (newest gen)", "B0G4SM81G1", "Reading", "good", "Just over £100.")],
   f"with £100 on Amazon UK today: AirPods 4 ({P('B0DGHWD7CT')}), Sony ULT Wear headphones ({P('B0CX1TJXKV')}), a Logitech MX Master 3S ({P('B0FHHV6YR5')}), or top up a little for a Kindle ({P('B0G4SM81G1')}).")
page("new-ipad-what-to-do-first-uk", "Got a new iPad for Christmas? What to do first (UK)",
 "New iPad? What to Do First + Best Accessories UK (Checked {{checked}})",
 "Set up your new iPad: the first things to do, and the accessories worth buying with today's Amazon UK prices.",
 f"update iPadOS, set up Face ID or Touch ID and iCloud backup, then protect it: a case and screen protector first. For drawing or notes, the Apple Pencil Pro is {P('B0D3J7CKFR')} (newer iPad Air/Pro/mini only).",
 [("Apple Pencil Pro", "B0D3J7CKFR", "For notes and drawing", "good", "Check your iPad model."),
  ("Apple AirTag (2nd generation)", "B0GJTCB2QM", "Small extra", "good", "For the iPad bag.")],
 [("What should I do first with a new iPad?", "Charge it, update iPadOS (Settings → General → Software Update), sign in with your Apple ID, turn on iCloud Backup and Find My, then add a case."),
  ("Which Apple Pencil works with my iPad?", "Apple Pencil Pro works with recent iPad Air, iPad Pro and iPad mini; the standard iPad uses Apple Pencil (USB-C). See our iPad accessories guide.")],
 [("iPad accessories", "ipad-accessories-uk"), ("iPad deals", "ipad-deals-uk"), ("Apple Pencil Pro deals", "apple-pencil-pro-deals-uk")], ("tech", "christmas"))
page("new-nintendo-switch-2-what-to-do-first-uk", "Got a Nintendo Switch 2 for Christmas? What to do first (UK)",
 "New Switch 2? What to Do First + Best Accessories UK (Checked {{checked}})",
 "Set up your new Nintendo Switch 2: update it, transfer data, and the accessories and games worth buying with today's Amazon UK prices.",
 f"charge it, connect to Wi-Fi and run the system update before Christmas morning if you can, link a Nintendo Account and transfer data from an old Switch. Worth adding: a Pro Controller ({P('B0F3JR79YY')}) and an eShop code ({P('B07VGTDH4G')}) for games.",
 [("Nintendo Switch 2 Pro Controller", "B0F3JR79YY", "Best controller", "great", "Long sessions."),
  ("Nintendo eShop £25 code", "B07VGTDH4G", "Games money", "good", "Instant code.")],
 [("How do I transfer from my old Switch?", "Keep both consoles near each other, then on the Switch 2 choose System Transfer during setup (Settings → System → System Transfer later). Both need power and Wi-Fi."),
  ("Do I need Nintendo Switch Online?", "For online play and cloud saves, yes; see our Switch Online deals.")],
 [("Switch 2 accessories", "nintendo-switch-2-accessories-uk"), ("Switch 2 deals", "nintendo-switch-2-console-deals-uk"), ("Nintendo Switch Online deals", "nintendo-switch-online-deals-uk")], ("tech", "christmas"))
page("new-airpods-what-to-do-first-uk", "Got new AirPods for Christmas? What to do first (UK)",
 "New AirPods? What to Do First + Best Accessories UK (Checked {{checked}})",
 "Set up new AirPods 4 or AirPods Pro 3: pairing, fit test, Find My and the accessories worth having, with today's Amazon UK prices.",
 f"open the case next to your iPhone to pair, run the Ear Tip Fit Test (AirPods Pro), turn on Find My and update the firmware by charging near your iPhone. If they're not what you wanted: AirPods 4 are {P('B0DGHWD7CT')} and AirPods Pro 3 {P('B0FQF32239')} today.",
 [("Apple AirPods 4", "B0DGHWD7CT", "Open fit", "good", "Cheaper."),
  ("Apple AirPods Pro 3", "B0FQF32239", "Best AirPods", "great", "ANC, heart-rate.")],
 [("How do I pair AirPods with Android?", "Hold the button on the case until the light flashes white, then pair in Bluetooth settings."),
  ("How do I find lost AirPods?", "Use the Find My app; AirPods Pro 3 cases can play a sound.")],
 [("AirPods accessories", "airpods-accessories-uk"), ("AirPods 4 deals", "airpods-4-deals-uk"), ("Boxing Day AirPods deals", "boxing-day-airpods-deals-uk")], ("tech", "christmas"))
print(NEW)
