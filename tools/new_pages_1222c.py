# 22 Dec 12:31 pulse: sweep batch 2. (orig header:) first batch from the full autocomplete sweep (942 Google UK searches, 603 buying-intent gaps; owner 09:15 "there should be way more").
# Comparisons only use facts from Amazon's own listing titles, our daily prices and well-established product facts. Prices dated 21-22 Dec.
# Rejected: Meta Quest 3 vs 3S (Amazon listings £940 / £625 are marked-up resellers).
exec(open("tools/_hdr1218b.py").read())
NEW = []
def cmp(slug, title, seo, desc, short, rows, picks, faqs, see, tags):
    page(slug, title, seo, desc, short, picks, faqs, see, tags)
    p = json.load(open(f"content/posts/guide-{slug}.json"))
    tbl = "| | " + " | ".join(r[0] for r in rows[0:1]) + "\n"
    head = rows[0]; body_rows = rows[1:]
    tbl = "| " + " | ".join(head) + " |\n|" + "---|" * len(head) + "\n" + "\n".join("| " + " | ".join(r) + " |" for r in body_rows)
    p["body"] = "## Side by side\n\n" + tbl + "\n\n" + p["body"]
    p["date"] = p["updated"] = "2026-12-22"
    json.dump(p, open(f"content/posts/guide-{slug}.json", "w"), indent=2, ensure_ascii=False)
def lst(slug, title, seo, desc, short, picks, faqs, see, tags):
    page(slug, title, seo, desc, short, picks, faqs, see, tags)
    p = json.load(open(f"content/posts/guide-{slug}.json")); p["date"] = p["updated"] = "2026-12-22"
    json.dump(p, open(f"content/posts/guide-{slug}.json", "w"), indent=2, ensure_ascii=False)


cmp("apple-pencil-pro-vs-apple-pencil-usb-c-vs-2nd-gen-uk", "Apple Pencil Pro vs USB-C vs 2nd generation (UK): which one fits your iPad?",
    "Apple Pencil Pro vs USB-C vs 2nd Gen UK: From {{p:B0CL7DZXB2}} (Checked {{checked}})",
    "Apple Pencil Pro vs Apple Pencil (USB-C) vs Apple Pencil 2nd generation in the UK: features, which iPads they work with and today's Amazon prices.",
    f"check your iPad first: newer iPads work with the Apple Pencil Pro ({P('B0D3J7CKFR')}) and the Apple Pencil USB-C ({P('B0CL7DZXB2')}), older iPad Pro and Air models with the 2nd generation ({P('B0DX253H7T')}). If your iPad supports it, the Pro is the one to get: pressure sensitivity plus squeeze and barrel roll. The USB-C model is the cheapest but has no pressure sensitivity, so it's for notes rather than drawing",
    [["", "Apple Pencil Pro", "Apple Pencil (USB-C)", "Apple Pencil (2nd gen)"], ["Pressure sensitivity", "Yes", "No", "Yes"], ["Extras", "Squeeze, barrel roll, haptics, Find My", "Hover on supported iPads", "Double-tap"], ["Charging", "Magnetic, wireless", "USB-C cable", "Magnetic, wireless"], ["Amazon UK today", P('B0D3J7CKFR'), P('B0CL7DZXB2'), P('B0DX253H7T')]],
    [("Apple Pencil Pro", "B0D3J7CKFR", "Best if your iPad supports it", "great", "Squeeze, barrel roll, Find My."),
     ("Apple Pencil (USB-C)", "B0CL7DZXB2", "Cheapest", "good", "No pressure sensitivity."),
     ("Apple Pencil (2nd generation)", "B0DX253H7T", "For older iPad Pro and Air", "good", "Check compatibility."),
     ("Logitech Crayon (USB-C)", "B07W7L3HJP", "Alternative for school", "good", "Works with iPads with USB-C.")],
    [("Which Apple Pencil works with my iPad?", "It depends on the model: check Settings → General → About for your iPad's model name, then Apple's compatibility list. The Pro and USB-C models suit recent iPads; the 2nd generation suits older iPad Pro and iPad Air models."),
     ("Is the Apple Pencil USB-C good for drawing?", "Not really: without pressure sensitivity, lines don't get thicker as you press. It's fine for notes and marking up."),
     ("Is the Apple Pencil Pro worth it?", "If your iPad supports it and you draw or annotate a lot, yes. For occasional notes, the USB-C Pencil saves money.")],
    [("Apple Pencil deals", "apple-pencil-deals-uk"), ("Apple Pencil Pro deals", "apple-pencil-pro-deals-uk"), ("Apple Pencil vs Logitech Crayon", "apple-pencil-vs-logitech-crayon-uk")], ("tech",))

cmp("bose-soundlink-flex-vs-jbl-flip-7-uk", "Bose SoundLink Flex vs JBL Flip 7 (UK): which portable speaker?",
    "Bose SoundLink Flex vs JBL Flip 7 UK: {{p:B0D6WB7BV6}} vs {{p:B0DXKMXPXW}} (Checked {{checked}})",
    "Bose SoundLink Flex (2nd gen) vs JBL Flip 7 in the UK: sound, battery, toughness and today's Amazon prices side by side.",
    f"the JBL Flip 7 ({P('B0DXKMXPXW')}) is cheaper today, louder with more bass, and rated IP68 with up to 16 hours of playtime. The Bose SoundLink Flex ({P('B0D6WB7BV6')}) is smaller and lighter with clearer vocals; pick it for travel and the Flip 7 for parties",
    [["", "Bose SoundLink Flex (2nd gen)", "JBL Flip 7"], ["Water/dust", "IP67", "IP68"], ["Battery (maker)", "About 12 hours", "Up to 16 hours"], ["Best for", "Travel, clear vocals", "Louder, more bass"], ["Amazon UK today", P('B0D6WB7BV6'), P('B0DXKMXPXW')]],
    [("JBL Flip 7", "B0DXKMXPXW", "Louder, cheaper", "great", "IP68, 16 hours."), ("Bose SoundLink Flex (2nd Gen)", "B0D6WB7BV6", "Lighter, clearer", "good", "IP67, floats.")],
    [("Which is louder, Bose Flex or JBL Flip 7?", "The JBL Flip 7, with noticeably more bass."), ("Which is more waterproof?", "Both survive a dunk; the Flip 7's IP68 rating is a step above the Flex's IP67.")],
    [("Bose SoundLink Flex deals", "bose-soundlink-flex-deals-uk"), ("JBL Flip 7 deals", "jbl-flip-7-deals-uk"), ("Bluetooth speaker deals", "bluetooth-speaker-deals-uk")], ("tech",))

cmp("echo-spot-vs-echo-dot-uk", "Echo Spot vs Echo Dot vs Echo Dot Max (UK): which small Echo?",
    "Echo Spot vs Echo Dot UK: {{p:B0C2GGRBZR}} vs {{p:B0GMKJ3T9X}} (Checked {{checked}})",
    "Echo Spot vs Echo Dot vs Echo Dot Max in the UK: alarm clock screen, sound and today's Amazon prices side by side.",
    f"for a bedside table, the Echo Spot ({P('B0C2GGRBZR')}) wins: it's a smart alarm clock with a small screen for the time and weather. For music in a kitchen or living room, the Echo Dot ({P('B0GMKJ3T9X')}) or the louder Echo Dot Max ({P('B0DKLH4NPS')}). The older Echo Dot (5th gen) is the cheapest at {P('B09B96TG33')}",
    [["", "Echo Spot", "Echo Dot (newest)", "Echo Dot Max"], ["Screen", "Small screen (clock, weather)", "No", "No"], ["Best for", "Bedside", "Any room", "Room-filling sound"], ["Amazon UK today", P('B0C2GGRBZR'), P('B0GMKJ3T9X'), P('B0DKLH4NPS')]],
    [("Amazon Echo Spot", "B0C2GGRBZR", "Best bedside", "great", "Smart alarm clock."), ("Amazon Echo Dot (newest gen)", "B0GMKJ3T9X", "Best all-rounder", "good", "Compact speaker."),
     ("Amazon Echo Dot Max (newest gen)", "B0DKLH4NPS", "Best sound", "good", "Room-filling."), ("Amazon Echo Dot (5th Gen)", "B09B96TG33", "Cheapest", "good", "Previous model.")],
    [("Is the Echo Spot better than the Echo Dot?", "For a bedroom, yes, because of the clock screen. For music, the Echo Dot Max sounds better."),
     ("Echo Dot vs Echo Dot Max?", "See [Echo Dot vs Echo Dot Max](/guides/echo-dot-vs-echo-dot-max-uk/).")],
    [("Echo Spot deals", "echo-spot-deals-uk"), ("Echo Dot deals", "echo-dot-deals-uk"), ("Boxing Day Echo deals", "boxing-day-echo-deals-uk")], ("tech",))

cmp("kindle-colorsoft-vs-kindle-paperwhite-uk", "Kindle Colorsoft vs Kindle Paperwhite (UK): is colour worth it?",
    "Kindle Colorsoft vs Paperwhite UK: {{p:B0CX8MQF7R}} vs {{p:B0CFPXBJ9Y}} (Checked {{checked}})",
    "Kindle Colorsoft vs Kindle Paperwhite in the UK: colour screen, price and today's Amazon prices side by side.",
    f"for novels, the Kindle Paperwhite ({P('B0CFPXBJ9Y')}, 2024 model) is the better buy. The Kindle Colorsoft ({P('B0CX8MQF7R')}, 2024 model) is worth the extra only if you read comics, cookbooks or kids' books where colour matters; the newest-generation Colorsoft is {P('B0GV642G9D')}",
    [["", "Kindle Colorsoft (2024)", "Kindle Paperwhite (2024)"], ["Screen", "7\" colour", "7\" black and white, glare-free"], ["Storage", "16GB", "16GB"], ["Amazon UK today", P('B0CX8MQF7R'), P('B0CFPXBJ9Y')]],
    [("Amazon Kindle Paperwhite (2024, 16GB)", "B0CFPXBJ9Y", "Best for most readers", "great", "Sharp, glare-free."), ("Amazon Kindle Colorsoft (2024, 16GB)", "B0CX8MQF7R", "For comics and cookbooks", "good", "Colour screen."),
     ("Amazon Kindle Paperwhite Signature Edition (2024, 32GB)", "B0CFPN47NY", "Premium", "good", "Auto-brightness, wireless charging."), ("Amazon Kindle Colorsoft (newest gen)", "B0GV642G9D", "Newest colour Kindle", "good", "7\" colour.")],
    [("Is the Kindle Colorsoft worth it over the Paperwhite?", "Only for colour content. For text, the Paperwhite is just as good to read on and costs less."),
     ("Which Kindle should I buy?", "See [Kindle vs Kindle Paperwhite](/guides/kindle-vs-kindle-paperwhite/) and [Kindle vs Kindle Colorsoft](/guides/kindle-vs-kindle-colorsoft-uk/).")],
    [("Kindle Colorsoft deals", "kindle-colorsoft-deals-uk"), ("Kindle Paperwhite deals", "kindle-paperwhite-deals-uk"), ("Boxing Day Kindle deals", "boxing-day-kindle-deals-uk")], ("tech",))

cmp("garmin-forerunner-55-vs-165-uk", "Garmin Forerunner 55 vs 165 (UK): which running watch?",
    "Garmin Forerunner 55 vs 165 UK: {{p:B0953X73TP}} vs {{p:B0CT3SGHXL}} (Checked {{checked}})",
    "Garmin Forerunner 55 vs Forerunner 165 in the UK: screen, features and today's Amazon prices side by side.",
    f"the Forerunner 165 ({P('B0CT3SGHXL')}) is worth the extra over the Forerunner 55 ({P('B0953X73TP')}) for most runners: a bright AMOLED touchscreen and newer training features. The 55 is the budget pick: simple, with long battery life and the same core GPS running tracking",
    [["", "Forerunner 55", "Forerunner 165"], ["Screen", "Always-on colour (not AMOLED), buttons", "AMOLED touchscreen + buttons"], ["Music version", "No", "Yes (Forerunner 165 Music)"], ["Amazon UK today", P('B0953X73TP'), P('B0CT3SGHXL')]],
    [("Garmin Forerunner 165", "B0CT3SGHXL", "Best for most", "great", "AMOLED touchscreen."), ("Garmin Forerunner 55", "B0953X73TP", "Budget", "good", "Simple and light."),
     ("Garmin Forerunner 165 Music", "B0CWB662HK", "Music on your wrist", "good", "Stores music.")],
    [("Is the Forerunner 165 worth it over the 55?", "Yes if you'll use the screen and training features; the 55 is enough for simple GPS runs."),
     ("Forerunner 70 vs 165 vs 265?", "See [Garmin Forerunner 70 vs 165 vs 265](/guides/garmin-forerunner-70-vs-165-vs-265-uk/).")],
    [("Garmin Forerunner deals", "garmin-forerunner-deals-uk"), ("Garmin Forerunner 165 deals", "garmin-forerunner-165-deals-uk"), ("Garmin deals", "garmin-deals-uk")], ("tech", "fitness"))

cmp("dualsense-edge-vs-dualsense-uk", "DualSense Edge vs DualSense (UK): is the Edge worth three times the price?",
    "DualSense Edge vs DualSense UK: {{p:B0HL8TWPPR}} vs {{p:B094WLFGD3}} (Checked {{checked}})",
    "PS5 DualSense Edge vs standard DualSense in the UK: back buttons, swappable sticks and today's Amazon prices.",
    f"for most players, the standard DualSense ({P('B094WLFGD3')}) is plenty. The DualSense Edge ({P('B0HL8TWPPR')}) adds back buttons, adjustable trigger stops and replaceable stick modules, which matter if you play competitive shooters or want sticks you can replace when they drift",
    [["", "DualSense Edge", "DualSense"], ["Back buttons", "Yes (swappable)", "No"], ["Trigger stops", "Adjustable", "No"], ["Replaceable sticks", "Yes (modules)", "No"], ["Amazon UK today", P('B0HL8TWPPR'), P('B094WLFGD3')]],
    [("PlayStation DualSense Edge", "B0HL8TWPPR", "For competitive players", "good", "Back buttons, swappable sticks."), ("PlayStation DualSense (Midnight Black)", "B094WLFGD3", "Best for most", "great", "The standard pad."),
     ("PlayStation DualSense (Cosmic Red)", "B094WRT8PD", "Cheaper colour", "good", "Same controller.")],
    [("Is the DualSense Edge worth it?", "Only if you'll use the back buttons and trigger stops; otherwise the standard DualSense does everything else."),
     ("Does the DualSense Edge last longer?", "Its stick modules can be replaced, which helps if you get stick drift.")],
    [("DualSense Edge deals", "dualsense-edge-deals-uk"), ("DualSense controller deals", "dualsense-controller-deals-uk"), ("PS5 accessories", "ps5-accessories-uk")], ("gaming",))
print(NEW)
