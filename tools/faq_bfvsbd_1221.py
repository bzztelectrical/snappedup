# 21 Dec pulse: Google UK autocomplete shows "boxing day vs black friday" questions; ChatGPT/Perplexity answer FAQ-style.
# Add a dated, data-backed FAQ (### question → FAQPage schema) to the top ChatGPT landers, citing our own comparison page.
import json, re
L = {"ipad-deals-uk": "iPad", "apple-watch-deals-uk": "Apple Watch", "airpods-pro-deals-uk": "AirPods Pro", "airpods-4-deals-uk": "AirPods 4",
     "ps5-black-friday-deals-2026": "PS5", "oral-b-black-friday-deals-2026": "Oral-B electric toothbrush", "airtag-deals-uk": "AirTag",
     "meta-quest-3s-deals-uk": "Meta Quest 3S", "fire-tv-stick-deals-uk": "Fire TV Stick", "pokemon-tcg-deals-uk": "Pokémon TCG",
     "instant-pot-deals-uk": "Instant Pot", "robot-vacuum-deals-uk": "robot vacuum", "samsung-galaxy-tab-deals-uk": "Samsung Galaxy Tab",
     "nintendo-switch-2-black-friday-deals-2026": "Nintendo Switch 2", "lego-black-friday-deals-2026": "LEGO"}
n = 0
for s, nm in L.items():
    f = f"content/posts/guide-{s}.json"
    try: p = json.load(open(f))
    except FileNotFoundError: print("missing", s); continue
    if "cheaper on Boxing Day than Black Friday" in p["body"]: continue
    q = f"### Will the {nm} be cheaper on Boxing Day than Black Friday?\n\nProbably not by much. When we compared 33 Amazon UK products we listed in Black Friday week with their prices on 21 December 2026, 58% cost more, 18% were the same and only 24% were cheaper. Toys rose most (several LEGO Duplo sets, Yoto and Magna-Tiles were 25-58% dearer); some AirPods were cheaper. The deal check at the top of this page shows whether today's price is below its recent high; see the full [Boxing Day vs Black Friday price data](/guides/boxing-day-vs-black-friday-prices-uk/), updated with Boxing Day prices on 26-27 December."
    m = re.search(r"\n(See also:|## )", p["body"][::-1] and p["body"])
    i = p["body"].rfind("\nSee also:")
    p["body"] = (p["body"][:i] + "\n\n" + q + "\n" + p["body"][i:]) if i > 0 else p["body"] + "\n\n" + q
    p["updated"] = "2026-12-21"
    json.dump(p, open(f, "w"), indent=2, ensure_ascii=False); n += 1
print("faqs added", n)
