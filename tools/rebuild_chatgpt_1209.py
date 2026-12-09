# 9 Dec evening: CHATGPT QUEUE rebuilds (robot vacuums, noise-cancelling headphones) in the ChatGPT-ready format:
# Amazon-only cards with ASINs + API prices dated 8-9 Dec (asserted), bold short answer with live tokens, which-to-buy, 3 FAQs.
import json
src = open("tools/new_pages_1209c.py").read().split("\npage(")[0]
exec(src)
def rebuild(slug, *a, **k):
    f = f"content/posts/guide-{slug}.json"; old = json.load(open(f))
    page(slug, *a, **k)
    p = json.load(open(f)); p["date"] = old["date"]; p["tags"] = old.get("tags", p["tags"])
    for x in ("image", "imageAlt", "hub", "order"):
        if x in old: p[x] = old[x]
    json.dump(p, open(f, "w"), indent=2, ensure_ascii=False)

rebuild("robot-vacuum-deals-uk", "Robot vacuum deals UK 2026: Roborock, Dreame, Eufy, Shark, iRobot",
 "Robot Vacuum Deals UK Today: Dreame L40 Ultra {{p:B0FJ2FWR8B}}, Roborock Qrevo S Pro (Prices Checked Today)",
 "The best robot vacuum deals on Amazon UK today: Dreame L40 Ultra AE, Roborock Qrevo S Pro, Dreame L10s Ultra Gen 3, Eufy C10 and C28 Omni, Roborock Q7 M5, Shark PowerDetect, Roomba Plus 575 and Roborock Saros 20. Prices checked every morning.",
 f"the best robot vacuum deal on Amazon right now is the Dreame L40 Ultra AE at {P('B0FJ2FWR8B')}: it vacuums, mops, empties itself and washes its mop. The Roborock Qrevo S Pro is {P('B0GHJVJWDH')}, the cheapest self-emptying robot is the Eufy C10 at {P('B0GSDVR9P1')}, and the best splurge is the Roborock Saros 20 at {P('B0G52DYFVW')}.",
 ["**Best for most homes:** Dreame L40 Ultra AE (self-emptying, self-washing mop).", "**Close alternative:** Roborock Qrevo S Pro or Dreame L10s Ultra Gen 3.", "**Cheapest self-emptying:** Eufy C10.", "**Vacuum and mop under £200:** Roborock Q7 M5.", "**Carpets and pet hair:** Shark PowerDetect with 60-day base.", "**Best you can buy:** Roborock Saros 20 or Eufy Omni S2."],
 [("Is a robot vacuum worth it?", "Yes if you vacuum most days: a self-emptying model with a mopping dock keeps floors tidy with almost no effort. If you have lots of rugs and clutter, a cordless stick vacuum is still the better main cleaner."),
  ("Will robot vacuums be cheaper on Boxing Day?", "Most of these were at or near their Black Friday price this week; Boxing Day discounts are usually similar, not deeper, so buy now if it's a present. We re-check every card each morning."),
  ("What is the best robot vacuum deal right now?", "The Dreame L40 Ultra AE: a full self-cleaning dock at a mid-range price on Amazon today.")],
 [("Shark vs Dyson cordless", "shark-vs-dyson-cordless"), ("Dyson deals", "dyson-black-friday-deals-2026"), ("smart home gifts", "smart-home-gifts-uk")],
 [("Dreame L40 Ultra AE robot vacuum and mop", "B0FJ2FWR8B", 299, "Best for most", "great", "Self-emptying, self-washing mop, 19,000Pa."),
  ("Roborock Qrevo S Pro robot vacuum and mop", "B0GHJVJWDH", 319.99, "Alternative", "great", "18,500Pa, mop washing dock."),
  ("Dreame L10s Ultra Gen 3 robot vacuum and mop", "B0G1BFSX3M", 289, "Value dock", "great", "25,000Pa, extendable mop."),
  ("eufy Robot Vacuum C10, self-emptying", "B0GSDVR9P1", 149.99, "Cheapest self-empty", "great", "8 weeks hands-free."),
  ("roborock Q7 M5 robot vacuum with mop", "B0HN76YSJQ", 199.99, "Under £200", "good", "10,000Pa."),
  ("Shark PowerDetect robot vacuum, 60-day self-empty base", "B0D33CFDMF", 319.99, "Carpets and pets", "good", "Good on carpet and hair."),
  ("eufy C28 Omni robot vacuum with mop", "B0FPQCY9NG", 389, "Roller mop", "good", "HydroJet self-cleaning roller mop."),
  ("iRobot Roomba Plus 575 Combo", "B0HF5J5NNC", 329, "Roomba", "good", "Spinning mop, 25,000Pa."),
  ("roborock Saros 20 set robot vacuum and mop", "B0G52DYFVW", 749, "Best you can buy", "good", "36,000Pa, low profile."),
  ("eufy Omni S2 robot vacuum with mop", "B0H82ZW57Y", 849, "Splurge", "good", "30,000Pa, new for 2026.")])

rebuild("noise-cancelling-headphones-deals-uk", "Noise-cancelling headphones deals UK 2026: Sony, Bose, Sennheiser, AirPods Pro",
 "Noise-Cancelling Headphones Deals UK Today: Sony WH-1000XM5 {{p:B09Y2MYL5C}}, XM6, Bose (Prices Checked Today)",
 "The best noise-cancelling headphone deals on Amazon UK today: Sony WH-1000XM6, XM5, XM4 and WH-CH720N, Bose QuietComfort Ultra (2nd gen) and QuietComfort, Sennheiser Momentum 4, Soundcore Space One, AirPods Pro 3 and Sony WF-1000XM5. Prices checked every morning.",
 f"the best noise-cancelling headphones deal on Amazon right now is the Sony WH-1000XM5 at {P('B09Y2MYL5C')}; the newer XM6 is {P('B0F2TT8Q7M')}, the Bose QuietComfort Ultra (2nd gen) {P('B0FDKPFLFP')}, and on a budget the Soundcore Space One is {P('B0C6KFZC9Z')}. For earbuds, AirPods Pro 3 are {P('B0FQF32239')}.",
 ["**Best value flagship:** Sony WH-1000XM5.", "**Best overall:** Sony WH-1000XM6.", "**Quietest:** Bose QuietComfort Ultra (2nd gen).", "**Best battery:** Sennheiser Momentum 4 (60 hours).", "**Under £70:** Soundcore Space One or Sony WH-CH720N.", "**Earbuds:** AirPods Pro 3 (iPhone) or Sony WF-1000XM5 (Android)."],
 [("Are the Sony WH-1000XM5 still worth it in 2026?", "Yes: at well under the XM6's price they have almost the same noise cancelling and sound; the XM6 adds better calls and a folding design."),
  ("Will Sony or Bose headphones be cheaper on Boxing Day?", "They were discounted for Black Friday and most are close to those prices now; Boxing Day rarely beats Black Friday on headphones. Our cards re-check Amazon every morning."),
  ("What are the best noise-cancelling headphones under £100?", "Soundcore Space One and Sony WH-CH720N: proper ANC for around £60.")],
 [("Sony headphones deals", "sony-headphones-deals-uk"), ("Bose deals", "bose-deals-uk"), ("wireless earbuds deals", "wireless-earbuds-deals-uk")],
 [("Sony WH-1000XM5 noise-cancelling headphones", "B09Y2MYL5C", 199, "Best value flagship", "great", "Near-XM6 ANC for less."),
  ("Sony WH-1000XM6 noise-cancelling headphones", "B0F2TT8Q7M", 298, "Best overall", "great", "Best calls, folding design."),
  ("Bose QuietComfort Ultra Headphones (2nd gen)", "B0FDKPFLFP", 299.95, "Quietest", "good", "Class-leading ANC."),
  ("Bose QuietComfort headphones", "B0D4Z9C562", 179, "Bose for less", "good", "Comfortable, strong ANC."),
  ("Sennheiser MOMENTUM 4 Wireless", "B0CQ56P6W5", 179, "Best battery", "great", "60-hour battery."),
  ("Sony WH-1000XM4 noise-cancelling headphones", "B08T8PK79L", 179, "Older Sony", "good", "Still excellent; XM5 is better value at a similar price."),
  ("Anker soundcore Space One", "B0C6KFZC9Z", 59.99, "Under £70", "great", "Adaptive ANC on a budget."),
  ("Sony WH-CH720N", "B0BTDX26B2", 62.99, "Under £70", "good", "Light, proper ANC."),
  ("Apple AirPods Pro 3", "B0FQF32239", 175, "iPhone earbuds", "great", "ANC, live translation."),
  ("Sony WF-1000XM5 earbuds", "B0C4TLFZSZ", 151.61, "Android earbuds", "good", "Top ANC earbuds.")], ("tech", "headphones", "audio"))
