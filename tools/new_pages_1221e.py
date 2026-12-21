# 21 Dec 21:31 pulse. Google UK autocomplete "boxing day deals uk" → "boxing day laptop deals uk" (no page). Prices: data/amz-prices.json dated 21 Dec.
# "boxing day iphone deals uk" skipped: Amazon's iPhone listings (iPhone 16 £799) are above Apple's own price, not a deal.
exec(open("tools/_hdr1218b.py").read())
NEW = []
page("boxing-day-laptop-deals-uk", "Boxing Day laptop deals UK 2026: MacBook, Windows and Chromebook prices",
     "Boxing Day Laptop Deals UK 2026: MacBook Air from {{p:B0F5YXSLRN}} (Checked {{checked}})",
     "Boxing Day laptop deals in the UK: today's Amazon prices for the MacBook Air M4, MacBook Neo, HP, ASUS, Acer and Chromebooks, re-checked every morning through the sales.",
     f"on Amazon UK today the MacBook Air M4 (13-inch, 16GB) is {P('B0F5YXSLRN')}, the MacBook Neo {P('B0GR6DBM61')}, a 16GB HP 15 with a Ryzen 5 {P('B0HJ6CYNQX')} and a Chromebook from {P('B0GLP59KM8')}. The deal check above each pick shows whether today's price is below its recent high; we re-check every morning through Boxing Day",
     [("Apple MacBook Air M4 13-inch (16GB, 256GB)", "B0F5YXSLRN", "Best laptop for most people", "great", "All-day battery, silent, fast."),
      ("Apple MacBook Neo 13-inch (A18 Pro)", "B0GR6DBM61", "Cheapest new MacBook", "good", "Fine for school, browsing and office work."),
      ("HP 15 (Ryzen 5 7520U, 16GB, 512GB)", "B0HJ6CYNQX", "Best value Windows", "good", "16GB RAM at this price is rare."),
      ("Acer Swift Go 14 OLED (Ryzen 7, 16GB, 1TB)", "B0F4RHNJFX", "OLED screen", "good", "Light, sharp OLED display."),
      ("ASUS Vivobook 15 (Core 5, 8GB, 256GB)", "B0GYFCJN4N", "Budget Windows", "good", "Basics only; 8GB RAM."),
      ("Acer Chromebook 315 (8GB, 128GB)", "B0GLP59KM8", "For kids and browsing", "good", "Simple, cheap, long battery."),
      ("Lenovo LOQ Essential gaming laptop", "B0GQGQB2KS", "Gaming", "good", "Ryzen 7 with NVIDIA graphics.")],
     [("Are laptops cheaper on Boxing Day?", "Some are, but not by as much as people expect: in our tracking of Amazon prices, most products cost the same or more on 21 December than in Black Friday week. Laptops that drop on Boxing Day are usually last year's models and Windows laptops being cleared; MacBooks rarely go much lower than their Black Friday price. See our [Boxing Day vs Black Friday price data](/guides/boxing-day-vs-black-friday-prices-uk/)."),
      ("Which laptop should I buy in the Boxing Day sales?", "For most people, the MacBook Air M4: fast, silent and lasts all day. On Windows, look for 16GB of RAM (the HP 15 above has it) and an SSD. For children or simple browsing, a Chromebook is the cheapest sensible option."),
      ("Is 8GB of RAM enough in 2026?", "For browsing, email and documents, yes. For lots of tabs, photo editing or keeping a laptop for five years or more, get 16GB."),
      ("When does the Amazon Boxing Day sale start?", "Usually on the morning of 26 December. See our [Amazon Boxing Day sale 2026](/guides/amazon-boxing-day-sale-2026/) guide.")],
     [("Boxing Day sales 2026", "boxing-day-sales-2026-uk"), ("Amazon Boxing Day sale", "amazon-boxing-day-sale-2026"), ("Boxing Day vs Black Friday", "boxing-day-vs-black-friday-prices-uk"), ("Boxing Day Apple deals", "boxing-day-apple-deals-uk")],
     ("tech", "boxing-day"))
for s in NEW:
    p = json.load(open(f"content/posts/guide-{s}.json")); p["date"] = p["updated"] = "2026-12-21"; json.dump(p, open(f"content/posts/guide-{s}.json", "w"), indent=2, ensure_ascii=False)
print(NEW)
