# 22 Dec 21:31 pulse: sweep batch 4. (orig header:) first batch from the full autocomplete sweep (942 Google UK searches, 603 buying-intent gaps; owner 09:15 "there should be way more").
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




cmp("fire-tv-stick-4k-plus-vs-4k-max-uk", "Fire TV Stick 4K Plus vs 4K Max (UK): is the Max worth £20 more?",
    "Fire TV Stick 4K Plus vs 4K Max UK: {{p:B0F7ZFCZNL}} vs {{p:B0CW4BT33G}} (Checked {{checked}})",
    "Amazon Fire TV Stick 4K Plus vs 4K Max in the UK: picture, speed and today's Amazon prices side by side.",
    f"both stream in 4K with Dolby Vision and Dolby Atmos. The 4K Plus ({P('B0F7ZFCZNL')}) is the better value for most TVs; the 4K Max ({P('B0CW4BT33G')}) is faster with Wi-Fi 6E, so it's worth it if your Wi-Fi is busy or you want the snappiest menus. The cheapest 4K option is the 4K Select at {P('B0CN41YQKQ')}",
    [["", "Fire TV Stick 4K Plus", "Fire TV Stick 4K Max"], ["4K, Dolby Vision, Atmos", "Yes", "Yes"], ["Wi-Fi", "See the Amazon listing", "Wi-Fi 6E"], ["Amazon UK today", P('B0F7ZFCZNL'), P('B0CW4BT33G')]],
    [("Amazon Fire TV Stick 4K Plus", "B0F7ZFCZNL", "Best value", "great", "Dolby Vision and Atmos."), ("Amazon Fire TV Stick 4K Max (newest gen)", "B0CW4BT33G", "Fastest", "good", "Wi-Fi 6E."), ("Amazon Fire TV Stick 4K Select", "B0CN41YQKQ", "Cheapest 4K", "good", "Basic 4K.")],
    [("Which Fire TV Stick should I buy?", "The 4K Plus for most people; the 4K Max if you want the fastest one. See also [Fire TV Stick HD vs 4K vs 4K Max](/guides/fire-tv-stick-hd-vs-4k-vs-4k-max-uk/)."),
     ("Is the Fire TV Cube better?", "See [Fire TV Cube vs Fire TV Stick 4K Max](/guides/fire-tv-cube-vs-fire-tv-stick-4k-max-uk/).")],
    [("Fire TV Stick deals", "fire-tv-stick-deals-uk"), ("Fire TV Stick 4K Max deals", "fire-tv-stick-4k-max-deals-uk"), ("Boxing Day Fire TV Stick deals", "boxing-day-fire-tv-stick-deals-uk")], ("tech",))

cmp("powerbeats-pro-2-vs-airpods-pro-3-uk", "Powerbeats Pro 2 vs AirPods Pro 3 (UK): which for running and the gym?",
    "Powerbeats Pro 2 vs AirPods Pro 3 UK: {{p:B0DT4W6GGL}} vs {{p:B0FQF32239}} (Checked {{checked}})",
    "Beats Powerbeats Pro 2 vs Apple AirPods Pro 3 in the UK: fit, battery, heart-rate and today's Amazon prices side by side.",
    f"for running and the gym, the Powerbeats Pro 2 ({P('B0DT4W6GGL')}) win: ear hooks keep them in, there's a heart-rate monitor and up to 45 hours of battery with the case. For everyday use, travel and the best noise cancelling, the AirPods Pro 3 ({P('B0FQF32239')}) are smaller and more comfortable",
    [["", "Powerbeats Pro 2", "AirPods Pro 3"], ["Fit", "Ear hooks", "In-ear tips"], ["Heart-rate", "Yes", "Yes"], ["Battery (maker, with case)", "Up to 45 hours", "See listing"], ["Amazon UK today", P('B0DT4W6GGL'), P('B0FQF32239')]],
    [("Beats Powerbeats Pro 2", "B0DT4W6GGL", "Best for workouts", "great", "Ear hooks, 45h with case."), ("Apple AirPods Pro 3", "B0FQF32239", "Best everyday", "good", "Best noise cancelling.")],
    [("Are Powerbeats Pro 2 better than AirPods Pro 3 for running?", "Yes for most runners: the ear hooks stop them falling out."), ("Which has better noise cancelling?", "The AirPods Pro 3.")],
    [("Powerbeats Pro 2 deals", "powerbeats-pro-2-deals-uk"), ("AirPods Pro deals", "airpods-pro-deals-uk"), ("Gifts for runners", "gifts-for-runners-uk")], ("tech", "fitness"))

cmp("mario-kart-world-vs-mario-kart-8-deluxe-uk", "Mario Kart World vs Mario Kart 8 Deluxe (UK): which should you buy?",
    "Mario Kart World vs Mario Kart 8 Deluxe UK: {{p:B0F9C71XMY}} vs {{p:B01N1037CV}} (Checked {{checked}})",
    "Mario Kart World vs Mario Kart 8 Deluxe in the UK: which Switch they work on and today's Amazon prices.",
    f"if you have a Switch 2, get Mario Kart World ({P('B0F9C71XMY')}, download code): it's the new game, built for Switch 2, with bigger races and an open world to drive around. Mario Kart 8 Deluxe ({P('B01N1037CV')}) is the one for an original Switch (it also plays on Switch 2) and is still a great family party game. A Switch 2 + Mario Kart World bundle is {P('B0HLP9TSYK')}",
    [["", "Mario Kart World", "Mario Kart 8 Deluxe"], ["Console", "Switch 2 only", "Switch and Switch 2"], ["Amazon UK today", P('B0F9C71XMY'), P('B01N1037CV')]],
    [("Mario Kart World (Switch 2, download code)", "B0F9C71XMY", "For Switch 2", "great", "The new one."), ("Mario Kart 8 Deluxe (Switch)", "B01N1037CV", "For original Switch", "good", "Also runs on Switch 2."), ("Nintendo Switch 2 + Mario Kart World bundle", "B0HLP9TSYK", "Console bundle", "good", "Check the price history.")],
    [("Does Mario Kart World work on the original Switch?", "No, it's a Switch 2 game."), ("Is Mario Kart 8 Deluxe worth it in 2026?", "Yes if you have an original Switch or want a cheaper party game.")],
    [("Mario Kart World deals", "mario-kart-world-deals-uk"), ("Switch 2 Mario Kart bundle", "nintendo-switch-2-mario-kart-bundle-deals-uk"), ("Nintendo Switch 2 games", "nintendo-switch-2-games-deals-uk")], ("gaming",))

lst("toniebox-2-starter-set-deals-uk", "Toniebox 2 starter sets UK: today's cheapest prices",
    "Toniebox 2 Starter Set Deals UK: From {{p:B0H9Z4K785}} (Checked {{checked}})",
    "Toniebox 2 starter and play sets on Amazon UK today, including Bluey and Pokémon sets and the cheaper Toniebox Lite, checked every morning.",
    f"Toniebox 2 starter sets on Amazon UK today: the Pokémon Pikachu set is {P('B0H9Z4K785')}, the Bluey Sky Blue starter set {P('B0HBCWBZ28')} and the Bluey play set {P('B0H9Z5HP62')}. The cheaper Toniebox Lite set is {P('B0HHFFWFSS')}",
    [("tonies Toniebox 2 Starter Set with Pokémon Pikachu", "B0H9Z4K785", "Cheapest Toniebox 2 set", "great", "Includes a figure."), ("Toniebox 2 Sky Blue Starter Set (Bluey)", "B0HBCWBZ28", "Bluey fans", "good", "Starter set."),
     ("tonies Sky Blue Toniebox 2 Play Set (Bluey)", "B0H9Z5HP62", "Play set", "good", "Bluey."), ("Toniebox 2 Classic Set (Blue)", "B0GTRWKGKR", "Classic", "good", "Starter set."), ("tonies Toniebox Lite My Story Set", "B0HHFFWFSS", "Budget", "good", "Lite version.")],
    [("What's in a Toniebox 2 starter set?", "The Toniebox 2 speaker plus at least one character figure (check each listing for what's included)."),
     ("Toniebox or Yoto?", "See [Yoto vs Toniebox](/guides/yoto-vs-toniebox-uk/).")],
    [("Toniebox 2 deals", "toniebox-2-deals-uk"), ("Tonies deals", "tonies-deals-uk"), ("Yoto vs Toniebox", "yoto-vs-toniebox-uk")], ("toys", "kids"))
print(NEW)
