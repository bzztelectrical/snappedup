# 22 Dec 16:31 pulse: sweep batch 3. (orig header:) first batch from the full autocomplete sweep (942 Google UK searches, 603 buying-intent gaps; owner 09:15 "there should be way more").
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



cmp("jbl-charge-6-vs-sony-ult-field-3-vs-marshall-emberton-iii-uk", "JBL Charge 6 vs Sony ULT Field 3 vs Marshall Emberton III (UK)",
    "JBL Charge 6 vs Sony ULT Field 3 vs Marshall Emberton III UK: From {{p:B0DZ76B7XQ}} (Checked {{checked}})",
    "JBL Charge 6 vs Sony ULT Field 3 vs Marshall Emberton III in the UK: toughness, style and today's Amazon prices side by side.",
    f"on price today the Sony ULT Field 3 ({P('B0DZ76B7XQ')}) is cheapest and built for bass; the JBL Charge 6 ({P('B0DXKNBQS6')}) is the toughest (IP68) and doubles as a power bank for your phone; the Marshall Emberton III ({P('B0DDCJMDJC')}) is the one to buy if looks matter, with a smaller, classic design (IP67)",
    [["", "JBL Charge 6", "Sony ULT Field 3", "Marshall Emberton III"], ["Water/dust (maker)", "IP68", "See the Amazon listing", "IP67"], ["Stand-out", "Charges your phone", "Big bass", "Classic Marshall design"], ["Amazon UK today", P('B0DXKNBQS6'), P('B0DZ76B7XQ'), P('B0DDCJMDJC')]],
    [("Sony ULT FIELD 3", "B0DZ76B7XQ", "Cheapest, most bass", "great", "Party speaker."), ("JBL Charge 6", "B0DXKNBQS6", "Toughest", "good", "IP68, power bank."), ("Marshall Emberton III", "B0DDCJMDJC", "Best looking", "good", "IP67, compact.")],
    [("Which is the best of the three?", "For most people the JBL Charge 6: tough, loud and it charges your phone. Pick the Sony if you want the most bass for the money, the Marshall for style."),
     ("JBL Flip 7 vs Charge 6?", "See [JBL Flip 7 vs Charge 6](/guides/jbl-flip-7-vs-charge-6-uk/).")],
    [("JBL Charge 6 deals", "jbl-charge-6-deals-uk"), ("Sony ULT Field 3 deals", "sony-ult-field-3-deals-uk"), ("Marshall Emberton III deals", "marshall-emberton-iii-deals-uk")], ("tech",))

cmp("ultimate-ears-boom-4-vs-jbl-flip-7-uk", "Ultimate Ears BOOM 4 vs JBL Flip 7 (UK): which speaker?",
    "UE BOOM 4 vs JBL Flip 7 UK: {{p:B0D3WLCJSJ}} vs {{p:B0DXKMXPXW}} (Checked {{checked}})",
    "Ultimate Ears BOOM 4 vs JBL Flip 7 in the UK: 360° sound, toughness and today's Amazon prices side by side.",
    f"they cost about the same today (BOOM 4 {P('B0D3WLCJSJ')}, Flip 7 {P('B0DXKMXPXW')}). The BOOM 4 plays 360° sound, so it's better in the middle of a group or garden, and it floats; the JBL Flip 7 points forward, has more punch and up to 16 hours of playtime with an IP68 rating",
    [["", "UE BOOM 4", "JBL Flip 7"], ["Sound", "360°", "Forward-facing, punchy bass"], ["Water/dust", "Waterproof, floats", "IP68"], ["Amazon UK today", P('B0D3WLCJSJ'), P('B0DXKMXPXW')]],
    [("Ultimate Ears BOOM 4", "B0D3WLCJSJ", "360° sound", "good", "Floats."), ("JBL Flip 7", "B0DXKMXPXW", "More punch", "great", "16 hours, IP68."), ("Ultimate Ears WONDERBOOM 4", "B0D3X3YKVF", "Smaller, cheaper", "good", "Mini 360° speaker.")],
    [("Is the UE BOOM 4 better than the JBL Flip 7?", "For sound all around you, yes; for punchy bass pointed at you, the Flip 7."),
     ("Which is better for the beach or pool?", "Both survive water; the BOOM 4 also floats.")],
    [("Ultimate Ears BOOM 4 deals", "ultimate-ears-boom-4-deals-uk"), ("JBL Flip 7 deals", "jbl-flip-7-deals-uk"), ("Bluetooth speaker deals", "bluetooth-speaker-deals-uk")], ("tech",))

lst("elemis-gift-set-deals-uk", "ELEMIS gift sets UK: today's cheapest prices",
    "ELEMIS Gift Set Deals UK: From {{p:B0DYPLGSZQ}} (Checked {{checked}})",
    "ELEMIS gift sets and Pro-Collagen bestsellers on Amazon UK today, checked every morning.",
    f"ELEMIS on Amazon UK today: the Midnight Glow gift set is {P('B0DYPLGSZQ')}, the Pro-Collagen Cleansing Balm {P('B08MJZYW8P')}, the Pro-Collagen Marine Cream {P('B06XBXHW8W')} and the Marine Cream + Eye Treatment duo {P('B0GP71Q485')}",
    [("ELEMIS Midnight Glow gift set", "B0DYPLGSZQ", "Gift set", "great", "Gift boxed."), ("ELEMIS Pro-Collagen Cleansing Balm 100g", "B08MJZYW8P", "Bestseller", "good", "Cult cleanser."),
     ("ELEMIS Pro-Collagen Marine Cream SPF30 50ml", "B06XBXHW8W", "Day cream", "good", "SPF30."), ("ELEMIS Pro-Collagen Marine Cream & Eye Treatment duo", "B0GP71Q485", "Bigger gift", "good", "Two full sizes.")],
    [("What's the best ELEMIS gift?", "The Pro-Collagen Cleansing Balm is the brand's best-known product; a gift set is the easiest present."),
     ("Is ELEMIS cheaper on Amazon?", "Often below the brand's own price; we re-check every morning.")],
    [("ELEMIS deals", "elemis-deals-uk"), ("Beauty gift sets", "beauty-gift-sets-uk"), ("Christmas gifts for women", "christmas-gifts-for-women-2026")], ("gifts", "beauty"))

lst("rituals-gift-set-for-her-uk", "Rituals gift sets for her UK: today's cheapest prices",
    "Rituals Gift Sets for Her UK: From {{p:B0HHN5815F}} (Checked {{checked}})",
    "Rituals gift sets for her on Amazon UK today: Sakura, Ayurveda and more, checked every morning.",
    f"Rituals gift sets on Amazon UK today: the Sakura small gift set is {P('B0HHN5815F')} and the large Ritual of Ayurveda bath set {P('B0FPCKYY1M')}",
    [("Rituals Sakura small gift set", "B0HHN5815F", "Best value", "great", "Travel sizes."), ("Rituals The Ritual of Ayurveda bath gift set (large)", "B0FPCKYY1M", "Bigger gift", "good", "Indian Rose.")],
    [("Which Rituals gift set is best?", "Sakura (cherry blossom) is the most popular scent; the large sets make the bigger present."),
     ("Are Rituals sets cheaper on Amazon?", "Sometimes; we re-check every morning. See also [Rituals gift set deals](/guides/rituals-gift-set-deals-uk/).")],
    [("Rituals gift set deals", "rituals-gift-set-deals-uk"), ("Beauty gift sets", "beauty-gift-sets-uk"), ("Last-minute gifts for her", "last-minute-christmas-gifts-for-her-uk")], ("gifts", "beauty"))
print(NEW)
