# 11 Dec evening: CHATGPT QUEUE rebuilds (Samsung Galaxy Tab: a live ChatGPT landing via its S10 FE price page; wireless earbuds)
# in the ChatGPT-ready format: Amazon-only ASIN cards, prices from data/amz-prices.json dated 10-11 Dec (asserted in pz()), bold short answer, 3 FAQs.
# Rejected: Galaxy Tab A9+ "(Re...)" listing (French/renewed), Tab S11 Ultra £1,209 (above RRP), iPad A16 £409.97 (above RRP),
# Bose "QuietComfort Earbuds 5.3 Lifestyle" £99.95 (lookalike).
import json
src = open("tools/new_pages_1211b.py").read().split("\nC = {")[0]
exec(src)
def rebuild(slug, *a, **k):
    f = f"content/posts/guide-{slug}.json"; old = json.load(open(f))
    page(slug, *a, **k)
    p = json.load(open(f)); p["date"] = old["date"]; p["tags"] = old.get("tags", p["tags"])
    for x in ("image", "imageAlt", "hub", "order"):
        if x in old: p[x] = old[x]
    json.dump(p, open(f, "w"), indent=2, ensure_ascii=False)

rebuild("samsung-galaxy-tab-deals-uk", "Samsung Galaxy Tab deals UK 2026: S10 FE, S12 Ultra, Tab A9 and A11",
 "Samsung Galaxy Tab Deals UK Today: Tab S10 FE {{p:B0F536S64J}}, Tab A9 {{p:B0FBX84JS2}} (Prices Checked Today)",
 "The best Samsung Galaxy Tab deals on Amazon UK today: Galaxy Tab S10 FE, Tab S12 Ultra, Tab A9 and Tab A11, plus the cheaper Android alternatives (Amazon Alexa Tablet 11 and 12 Pro, Lenovo Idea Tab). Prices checked every morning.",
 f"the best Samsung Galaxy Tab deal on Amazon right now is the **Galaxy Tab S10 FE** at {P('B0F536S64J')} (10.9-inch, S Pen included, 128GB). On a budget, the Galaxy Tab A9 is {P('B0FBX84JS2')}; the top-end Tab S12 Ultra is {P('B0HFS48PKQ')}.",
 ["**Best for most people:** Galaxy Tab S10 FE (S Pen in the box, big bright screen).", "**Cheapest Samsung:** Galaxy Tab A9 (streaming, browsing, kids).", "**Small with 4G:** Galaxy Tab A11 (8.7-inch, Wi-Fi + cellular).",
  "**Best Samsung tablet you can buy:** Galaxy Tab S12 Ultra (14.6-inch).", "**Cheaper Android alternative:** Amazon Alexa Tablet 11 or Lenovo Idea Tab.", "**Big screen for less:** Amazon Alexa Tablet 12 Pro."],
 [("Is the Samsung Galaxy Tab S10 FE worth it?", "Yes: it's the best-value Samsung with an S Pen included, a 10.9-inch 90Hz screen and IP68 water resistance; only buy the S12 Ultra if you want a laptop-sized screen."),
  ("Will the Galaxy Tab S10 FE be cheaper on Boxing Day?", "It has held around £400 on Amazon all week (we check every morning); Boxing Day cuts on Samsung tablets are usually similar to Black Friday, so if it's a present, buy now."),
  ("What is the best Samsung tablet deal right now?", f"The Galaxy Tab S10 FE at {P('B0F536S64J')}; under £150, the Tab A9 at {P('B0FBX84JS2')}.")],
 [("iPad deals", "ipad-deals-uk"), ("best tablet for kids", "best-tablet-for-kids-uk"), ("laptop deals", "laptop-deals-uk")],
 [("Samsung Galaxy Tab S10 FE (10.9-inch, 128GB, Wi-Fi)", "B0F536S64J", "Best for most", "great", "S Pen included, IP68."),
  ("Samsung Galaxy Tab A9 (64GB, Wi-Fi)", "B0FBX84JS2", "Cheapest Samsung", "great", "Fine for streaming and kids."),
  ("Samsung Galaxy Tab A11 (8.7-inch, 64GB, Wi-Fi + Cellular)", "B0G2QRPQN6", "Small with 4G", "good", "Takes a SIM."),
  ("Samsung Galaxy Tab S12 Ultra (14.6-inch, 256GB)", "B0HFS48PKQ", "Splurge", "good", "Biggest, best Samsung screen."),
  ("Amazon Alexa Tablet 11 (8GB RAM, 64GB)", "B0F5FKXFDH", "Android alternative", "great", "2.5K screen for much less."),
  ("Amazon Alexa Tablet 11 (8GB RAM, 128GB)", "B0F5FDF1D8", "More storage", "good", "Same tablet, 128GB."),
  ("Lenovo Idea Tab (11-inch 2.5K)", "B0FQV6TCLP", "Android alternative", "good", "Google Play built in."),
  ("Amazon Alexa Tablet 12 Pro (128GB)", "B0FMSHV4RD", "Big screen for less", "good", "12-inch 2.8K matte display.")],
 ("tech",))

rebuild("wireless-earbuds-deals-uk", "Wireless earbuds deals UK 2026: AirPods, Sony, Samsung, Bose, Beats",
 "Wireless Earbuds Deals UK Today: AirPods 4 {{p:B0DGHYDYJL}}, Sony WF-1000XM5, Galaxy Buds (Prices Checked Today)",
 "The best wireless earbud deals on Amazon UK today: AirPods 4 with ANC, AirPods Pro 3, Sony WF-1000XM5 and WF-C510, Samsung Galaxy Buds FE and Buds3 Pro, Bose QuietComfort Ultra Earbuds (2nd gen), Beats Solo Buds, Soundcore Liberty 4 NC and JBL Tune Flex 2. Prices checked every morning.",
 f"the best wireless earbuds deal on Amazon right now is **AirPods 4 with ANC** at {P('B0DGHYDYJL')} for iPhone owners, or **Sony WF-1000XM5** at {P('B0C4TLFZSZ')} for the best sound on any phone; under £50, Soundcore Liberty 4 NC are {P('B0BZV4QFP8')} and Sony WF-C510 {P('B0DBLN4C47')}.",
 ["**iPhone, best value:** AirPods 4 with ANC.", "**iPhone, best:** AirPods Pro 3.", "**Any phone, best sound:** Sony WF-1000XM5.", "**Quietest:** Bose QuietComfort Ultra Earbuds (2nd gen).",
  "**Samsung phone:** Galaxy Buds3 Pro, or Galaxy Buds FE on a budget.", "**Under £50 with ANC:** Soundcore Liberty 4 NC.", "**Under £30:** Sony WF-C510.", "**Gym:** Beats Solo Buds or JBL Tune Flex 2."],
 [("What are the best wireless earbuds to buy right now?", "AirPods Pro 3 for iPhone, Sony WF-1000XM5 for everyone else; AirPods 4 with ANC and Galaxy Buds FE are the value picks."),
  ("Will AirPods be cheaper on Boxing Day?", "AirPods Pro 3 have dropped to £175 this week and AirPods 4 are around £129; Boxing Day rarely beats Black Friday on Apple, so buy now if it's a present."),
  ("What are the best cheap earbuds with noise cancelling?", "Soundcore Liberty 4 NC and Galaxy Buds FE: proper ANC well under £60.")],
 [("AirPods Pro deals", "airpods-pro-deals-uk"), ("Samsung Galaxy Buds deals", "samsung-galaxy-buds-deals-uk"), ("noise-cancelling headphones deals", "noise-cancelling-headphones-deals-uk")],
 [("Apple AirPods 4 with Active Noise Cancellation", "B0DGHYDYJL", "iPhone value", "great", "ANC in an open-fit design."),
  ("Apple AirPods Pro 3", "B0FQF32239", "iPhone best", "great", "Best ANC on iPhone, heart-rate sensing."),
  ("Sony WF-1000XM5", "B0C4TLFZSZ", "Best sound", "great", "Works with any phone."),
  ("Bose QuietComfort Ultra Earbuds (2nd gen)", "B0FDKS5NN7", "Quietest", "good", "Class-leading ANC."),
  ("Samsung Galaxy Buds3 Pro", "B0D4F6PW2P", "Samsung best", "good", "Galaxy AI features."),
  ("Samsung Galaxy Buds FE", "B0CHW48WSC", "Samsung value", "great", "ANC under £60."),
  ("Anker Soundcore Liberty 4 NC", "B0BZV4QFP8", "Under £50", "great", "Adaptive ANC."),
  ("Sony WF-C510", "B0DBLN4C47", "Under £30", "great", "Multipoint, 22-hour battery."),
  ("Beats Solo Buds", "B0D3JHB24Q", "Small and light", "good", "USB-C, Android and iOS."),
  ("JBL Tune Flex 2", "B0DK3TBCRD", "Gym", "good", "ANC, sweat resistant.")],
 ("tech",))
