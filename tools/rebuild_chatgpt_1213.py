# 13 Dec 2026 evening: CHATGPT QUEUE rebuilds (laptop-deals-uk, smartwatch-deals-uk) in the ChatGPT-ready format:
# Amazon-only ASIN cards (search-link cards and the Argos card removed), prices from data/amz-prices.json dated 12–13 Dec (asserted in price()),
# bold short answer with live tokens, which-to-buy list, 3 ChatGPT-style FAQs.
# Laptops: MacBook Neo and MacBook Air M5 dropped (no Amazon price since 6 Dec); M4 Air and M2 Air are the Mac picks today.
# Smartwatches: Samsung Galaxy Watch 8/Classic dropped (not priced today); Galaxy Watch Ultra (LTE) kept.
import json
src = open("tools/new_pages_1213b.py").read().split("\nTECH = (")[0]
exec(src)
def rebuild(slug, *a, **k):
    f = f"content/posts/guide-{slug}.json"; old = json.load(open(f))
    page(slug, *a, **k)
    p = json.load(open(f)); p["date"] = old["date"]; p["tags"] = old.get("tags", p["tags"])
    for x in ("image", "imageAlt", "hub", "order"):
        if x in old: p[x] = old[x]
    json.dump(p, open(f, "w"), indent=2, ensure_ascii=False)

rebuild("laptop-deals-uk", "Laptop deals UK 2026: best laptops under £300, £500 and £1,000",
 "Laptop Deals UK Today: Chromebooks From {{p:B0DQ8LL4BP}}, MacBook Air M4 {{p:B0F5ZMPCV4}} (Prices Checked {{checked}})",
 "The best laptop deals on Amazon UK today: Chromebooks from under £300, Windows laptops under £500 (ASUS Vivobook, HP 15, Lenovo IdeaPad Slim 3x), MacBook Air M2 and M4, Acer Nitro V16 gaming and MacBook Pro M6. Prices checked every morning.",
 f"the best laptop deal for most people is the **MacBook Air M4 (13-inch, 16GB)** at {P('B0F5ZMPCV4')}; the cheapest Mac is the MacBook Air M2 at {P('B0C7RCT4BM')}. Under £300, the **ASUS Chromebook Plus CX1505** is {P('B0DQ8LL4BP')}, and the best Windows laptop under £500 is the Lenovo IdeaPad Slim 3x at {P('B0HTGKLD7W')}.",
 [("ASUS Chromebook Plus CX1505 (Core 3, 8GB, 256GB)", "B0DQ8LL4BP", "Best under £300", "great", "15.6-inch, Chromebook Plus."),
  ("Acer Chromebook 315 (8GB, 128GB)", "B0GLP59KM8", "School / browsing", "good", "Long battery."),
  ("Acer Aspire Go 15 (Snapdragon, 8GB, 128GB)", "B0H6JLJ89Z", "Cheapest Windows", "good", "Basic use only: small storage."),
  ("ASUS Vivobook 15 (Core 5, 8GB, 256GB SSD)", "B0GYFCJN4N", "Windows under £400", "good", "Full HD 15.6-inch."),
  ("Lenovo Chromebook Plus 2-in-1 Gen 10 (14-inch touch)", "B0H6Z9CWVG", "Best 2-in-1", "great", "Folds into a tablet."),
  ("HP 15 (Core i3, 8GB, 512GB SSD)", "B0HJ67L4P2", "Most storage under £450", "good", "512GB SSD."),
  ("Lenovo IdeaPad Slim 3x Gen 10 (Snapdragon X)", "B0HTGKLD7W", "Best under £500", "great", "All-day battery."),
  ("Apple MacBook Air M2 (13-inch, 8GB, 256GB)", "B0C7RCT4BM", "Cheapest Mac", "good", "Still quick for everyday work."),
  ("Apple MacBook Air M4 (13-inch, 16GB)", "B0F5ZMPCV4", "Best for most", "great", "16GB memory as standard."),
  ("Apple MacBook Air M4 (15-inch, 16GB)", "B0F5Z5TCCB", "Bigger screen", "good", "15.3-inch, six speakers."),
  ("Acer Nitro V16 (Ryzen 7, RTX 5070, 16GB)", "B089KB12LW", "Gaming", "good", "RTX 5070 graphics."),
  ("Apple MacBook Pro 14-inch M6 (16GB, 1TB)", "B0HPGNWFFF", "Best splurge", "good", "For video and pro apps.")],
 [("What is the best laptop deal right now?", f"The MacBook Air M4 (13-inch, 16GB) at {P('B0F5ZMPCV4')} for most people; on a budget, the ASUS Chromebook Plus CX1505 at {P('B0DQ8LL4BP')}."),
  ("Is 8GB of RAM enough in 2026?", "For browsing, email, school work and Chromebooks, yes. For Windows with lots of tabs or photo editing, get 16GB, which every M4 MacBook Air has."),
  ("Will laptops be cheaper on Boxing Day?", "Windows laptops and older MacBooks are often cut in the Boxing Day and January sales; our price pages show each model's lowest tracked price so you can tell if today's is good.")],
 [("MacBook and Apple deals", "apple-deals-uk"), ("gaming monitor deals", "gaming-monitor-deals-uk"), ("tech gifts under £50", "tech-gifts-under-50-uk")], ("tech",))

rebuild("smartwatch-deals-uk", "Smartwatch deals UK 2026: Apple Watch, Garmin, Samsung, Pixel, Amazfit",
 "Smartwatch Deals UK Today: Apple Watch SE 3 {{p:B0HJ9VKGVW}}, Garmin Forerunner 165 {{p:B0CT3SGHXL}} (Checked {{checked}})",
 "The best smartwatch deals on Amazon UK today: Apple Watch SE 3, Series 11, Series 12 and Ultra 3, Garmin Forerunner 165 and Venu 4, Samsung Galaxy Watch Ultra, Google Pixel Watch 4, Fitbit Versa 4 and Amazfit. Prices checked every morning.",
 f"for iPhone users the best smartwatch deal is the **Apple Watch Series 11 (46mm)** at {P('B0GDP7PK9N')}, or the SE 3 at {P('B0HJ9VKGVW')}; for Android, the **Google Pixel Watch 4** is {P('B0FJFW5WZV')}. For runners, the Garmin Forerunner 165 is {P('B0CT3SGHXL')}, and under £100 the Amazfit Bip 6 is {P('B0DYP9R6YT')}.",
 [("Amazfit Bip 6 (46mm)", "B0DYP9R6YT", "Under £100", "great", "14-day battery, GPS."),
  ("Fitbit Versa 4", "B0B6WRPZCM", "Fitness first", "good", "Built-in GPS, 6-day battery."),
  ("Amazfit Active 3 Premium", "B0GK246NH3", "Runners on a budget", "good", "12-day battery, NFC."),
  ("Garmin Forerunner 165", "B0CT3SGHXL", "Best for running", "great", "AMOLED, about 11 days."),
  ("Apple Watch SE 3 GPS 40mm", "B0HJ9VKGVW", "Cheapest Apple Watch", "great", "Always-on screen."),
  ("Samsung Galaxy Watch Ultra LTE 47mm", "B0DTKSKDH9", "Samsung phones", "good", "Titanium, LTE."),
  ("Apple Watch Series 11 GPS 46mm", "B0GDP7PK9N", "Best for iPhone", "great", "Last year's model, discounted."),
  ("Garmin Venu 4 41mm", "B0FRGDGRXY", "Garmin all-rounder", "good", "Health tracking, long battery."),
  ("Google Pixel Watch 4 45mm", "B0FJFW5WZV", "Best for Android", "great", "Domed display, Fitbit health."),
  ("Apple Watch Series 12 GPS 42mm", "B0HJBD17FW", "Newest Apple", "good", "Longest Apple battery."),
  ("Apple Watch Ultra 3 GPS + Cellular 49mm", "B0FTXSJW18", "Outdoors", "good", "Titanium, cellular.")],
 [("What is the best smartwatch deal right now?", f"For iPhone, the Apple Watch Series 11 at {P('B0GDP7PK9N')}; for Android, the Pixel Watch 4 at {P('B0FJFW5WZV')}; under £100, the Amazfit Bip 6 at {P('B0DYP9R6YT')}."),
  ("Is the Apple Watch Series 12 worth it?", "Only if battery life is the priority; the discounted Series 11 does almost everything else for less. See our [Series 11 vs Series 12](/guides/apple-watch-series-11-vs-series-12-uk/) comparison."),
  ("Will smartwatches be cheaper on Boxing Day?", "Garmin, Samsung and older Apple Watches are usually cut again in the Boxing Day sale; the newest Apple Watch rarely is.")],
 [("Apple Watch deals", "apple-watch-deals-uk"), ("Garmin vs Apple Watch", "garmin-vs-apple-watch-uk"), ("Garmin deals", "garmin-deals-uk")], ("tech",))
print("rebuilt 2")
