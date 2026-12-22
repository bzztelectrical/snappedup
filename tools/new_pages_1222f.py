# 22 Dec 21:31 pulse. Google Trends UK: "weather tomorrow" 100K+ (snow), "uk snow forecast" 5K+. Prices: /api/amz 22 Dec 21:40.
exec(open("tools/_hdr1218b.py").read())
NEW = []
for a, p, t in [("B0DLW47S8Y", 17.99, "Large Capacity Snow Shovel 48.5-inch"), ("B0BCQ8VYCS", 12.99, "LYVANAS Car Ice Scraper with Glove"), ("B0FT3HHT2R", 15.48, "CarPlan Blue Star Aerosol De-Icer 600ml, 6 pack"),
                ("B0FSQ3FS3H", 7.99, "BYIECLD 33-inch 2-in-1 Snow Brush and Ice Scraper"), ("B0BHQWBFGC", 8.88, "Car Front Windscreen Frost Cover"), ("B08L9PT374", 6.78, "Anti-Slip Shoe Ice Grippers, 1 pair"),
                ("B0CG98CH4D", 16.99, "Lepwings Rechargeable Hand Warmers, 2 pack"), ("B0H1W2D8MT", 35.99, "Youtelit Rechargeable Heated Gloves"), ("B0FDQRQXP3", 7.99, "Niofind Thick Thermal Socks")]:
    BY[a] = {"p": p, "at": "2026-12-22T21:40", "title": t, "asin": a}
page("snow-essentials-uk", "Snow and ice essentials UK: what to buy before the snow",
     "Snow Essentials UK: Ice Scrapers, De-Icer, Snow Shovels & Ice Grips (Prices Checked {{checked}})",
     "Snow and ice essentials on Amazon UK today: de-icer, ice scrapers, windscreen covers, snow shovels, shoe ice grips and heated gloves, with today's prices.",
     f"with snow forecast, the essentials on Amazon UK today are a 6-pack of de-icer ({P('B0FT3HHT2R')}), an ice scraper with a glove ({P('B0BCQ8VYCS')}), a windscreen frost cover ({P('B0BHQWBFGC')}), a snow shovel ({P('B0DLW47S8Y')}) and shoe ice grips ({P('B08L9PT374')}). Check the delivery date on Amazon before you order if you need it before the snow arrives",
     [("CarPlan Blue Star de-icer, 6 x 600ml", "B0FT3HHT2R", "Best value de-icer", "great", "Six cans."), ("LYVANAS ice scraper with glove", "B0BCQ8VYCS", "Warm hands", "good", "Built-in glove."),
      ("2-in-1 snow brush and ice scraper (33-inch)", "B0FSQ3FS3H", "For snow on the car", "good", "Extendable."), ("Car windscreen frost cover", "B0BHQWBFGC", "Skip the scraping", "good", "Fits over the windscreen."),
      ("Snow shovel (48.5-inch)", "B0DLW47S8Y", "Drives and paths", "good", "Large blade."), ("Anti-slip shoe ice grippers", "B08L9PT374", "Stop slips", "great", "Slip over shoes and boots."),
      ("Rechargeable hand warmers, 2 pack", "B0CG98CH4D", "Keep warm", "good", "Also a power bank."), ("Rechargeable heated gloves", "B0H1W2D8MT", "Coldest days", "good", "Battery heated."), ("Thick thermal socks", "B0FDQRQXP3", "Cheap and cheerful", "good", "Cushioned.")],
     [("What should I buy before it snows?", "For the car: de-icer, an ice scraper and a windscreen cover. For the house: a snow shovel and grit (from a DIY shop or your council's grit bin). For walking: shoe ice grips."),
      ("Is a windscreen cover better than de-icer?", "It saves time on frosty mornings; keep de-icer for side windows and mirrors."),
      ("Do shoe ice grips work?", "Yes on packed snow and ice; take them off indoors and on smooth floors."),
      ("Will it arrive before the snow?", "Check the delivery estimate on Amazon for your postcode before ordering; Prime members often get next-day delivery.")],
     [("Cheapest heater to run", "cheapest-heater-to-run-uk"), ("Electric blanket deals", "electric-blanket-deals-uk"), ("Cheapest way to keep warm", "cheapest-way-to-keep-warm-uk"), ("Heated throw deals", "heated-throw-deals-uk")],
     ("home", "winter"))
for s in NEW:
    q = json.load(open(f"content/posts/guide-{s}.json")); q["date"] = q["updated"] = "2026-12-22"; json.dump(q, open(f"content/posts/guide-{s}.json", "w"), indent=2, ensure_ascii=False)
print(NEW)
