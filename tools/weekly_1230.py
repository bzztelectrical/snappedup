# Weekly growth run 30 Dec 2026: leak fixes found by tools/leak_audit.py --full (wrong listings and frozen prices on cards).
# NOTE: parts 1-5 are not idempotent (already applied 30 Dec); part 6 skips links that exist.
# Every price used here is from data/amz-prices.json dated 30 Dec 2026 (asserted below).
import json
D = json.load(open("data/amz-prices.json"))
def live(a):
    v = D[f"asin={a}"]; assert v["at"].startswith("2026-12-30") and v["p"] > 0, a; return v["p"]
def load(s): return json.load(open(f"content/posts/guide-{s}.json"))
def save(s, p): json.dump(p, open(f"content/posts/guide-{s}.json", "w"), ensure_ascii=False, indent=2); open(f"content/posts/guide-{s}.json", "a").write("\n")
def card(s, match, **kw):
    p = load(s); n = 0
    for d in p["deals"]:
        if match in d["name"] or match in d["url"]:
            d.update(kw); n += 1
    assert n, (s, match); p["updated"] = "2026-12-30"; save(s, p); return p

# 1 KitchenAid Artisan 5KSM175: the search link's top result is a £9.98 replacement knob, so the card kept a 4 Dec price. Exact listing: 5KSM175BJP.
K = "B0DJTCX7G6"; kp = live(K)
card("gifts-for-people-who-love-cooking-uk", "KitchenAid Artisan 5KSM175", url=f"https://www.amazon.co.uk/dp/{K}", price=kp,
     note="Our splurge pick for a baker: the Artisan with tilt head, two bowls (4.7L and 3L) and a decade-long life. Sold on Amazon by a department store, not Amazon itself. See our [KitchenAid guide](/guides/kitchenaid-black-friday-deals-2026/) for the cheaper 5KSM125.")
card("kitchenaid-black-friday-deals-2026", "5KSM175", url=f"https://www.amazon.co.uk/dp/{K}", price=kp, name="KitchenAid Artisan stand mixer with two bowls (5KSM175)",
     note="Comes with a 4.7L and a 3L bowl. It costs about £80 more than the 5KSM125, so only buy it if you want the second bowl. Sold on Amazon by a department store.")

# 2 Paco Rabanne 1 Million: B07GNWJSY9 now returns an unrelated listing ("Semi Zanahoria Cilindro"). Same scent, Parfum 100ml listing.
P = "B08GPDH3BS"; p = load("aftershave-deals-uk")
for d in p["deals"]:
    if "1 Million" in d["name"]:
        d.update(name="Paco Rabanne 1 Million Parfum 100ml", url=f"https://www.amazon.co.uk/dp/{P}", price=live(P), note="Sweet, spicy, the gold bar bottle. The Parfum is the stronger version of the original.")
for f in ("title", "seoTitle", "description", "intro", "body"): p[f] = p[f].replace("B07GNWJSY9", P).replace("1 Million Eau de Toilette 100ml", "1 Million Parfum 100ml")
p["updated"] = "2026-12-30"; save("aftershave-deals-uk", p)

# 3 Fire TV Stick 4K search cards stuck at £79.99 with "wait for a drop unless you need it for Christmas": the 4K Select is £21.99 today.
F = "B0CN41YQKQ"; fp = live(F)
for s in ("christmas-gifts-for-grandparents-uk", "christmas-gifts-under-100-uk", "stocking-fillers-for-adults-uk"):
    card(s, "s?k=Fire+TV+Stick+4K", name="Amazon Fire TV Stick 4K Select", url=f"https://www.amazon.co.uk/dp/{F}", price=fp,
         note="Makes an older TV smart and streams in 4K, with an Alexa voice remote. The 4K Plus adds Dolby Vision and Wi-Fi 6 for about £60 more.")

# 4 MX Master 3S page had one card, so no top-picks box above the fold: add the newer MX Master 4 as the step-up.
p = load("logitech-mx-master-3s-deals-uk")
if not any("B0FHHSZ8WM" in d["url"] for d in p["deals"]):
    p["deals"].append({"name": "Logitech MX Master 4", "retailer": "Amazon", "price": live("B0FHHSZ8WM"), "url": "https://www.amazon.co.uk/dp/B0FHHSZ8WM",
                       "verdict": "Newer model", "verdictLevel": "good", "note": "The 2025 successor, with a haptic thumb panel. Worth the extra only if you want the newest model; the 3S does the same everyday job."})
p["updated"] = "2026-12-30"; save("logitech-mx-master-3s-deals-uk", p)

# 5 Google title over 70 characters.
p = load("last-minute-christmas-gifts-for-mother-in-law-uk"); p["seoTitleOld"] = p["seoTitle"]
p["seoTitle"] = "Gifts for Mother-in-Law UK: From {{p:B0CW1W968T}} (Checked {{checked}})"; save("last-minute-christmas-gifts-for-mother-in-law-uk", p)
print("ok")

# 6 Internal links (30 Dec): 38 live guides had fewer than 2 links from other guides. Each gets links from 2 related pages ("See also"), sibling to sibling.
def link(page, target, label):
    p = load(page); b = p["body"]
    if f"/guides/{target}/" in b: return 0
    i = b.rfind("See also:")
    p["body"] = (b[:i + 9] + f" [{label}](/guides/{target}/)," + b[i + 9:]) if i >= 0 else b.rstrip() + f"\n\nSee also: [{label}](/guides/{target}/)."
    save(page, p); return 1
L = [("lenovo-ideapad-deals-uk", "Lenovo IdeaPad deals", ["laptop-deals-uk", "best-budget-laptop-uk"]),
     ("hedge-trimmer-deals-uk", "hedge trimmer deals", ["gifts-for-gardeners-uk", "ryobi-deals-uk", "lawn-mower-deals-uk"]),
     ("grass-trimmer-deals-uk", "grass trimmer deals", ["lawn-mower-deals-uk", "ryobi-deals-uk", "hedge-trimmer-deals-uk"]),
     ("lawn-mower-deals-uk", "lawn mower deals", ["gifts-for-gardeners-uk", "best-garden-furniture-uk", "grass-trimmer-deals-uk"]),
     ("upright-vacuum-deals-uk", "upright vacuum deals", ["vax-deals-uk", "cordless-vacuum-deals-uk"]),
     ("salter-deals-uk", "Salter deals", ["morphy-richards-deals-uk", "breville-deals-uk"]),
     ("breville-deals-uk", "Breville deals", ["morphy-richards-deals-uk", "dualit-deals-uk"]),
     ("dualit-deals-uk", "Dualit deals", ["morphy-richards-deals-uk", "salter-deals-uk"]),
     ("brita-deals-uk", "BRITA deals", ["best-water-filter-jug-uk", "morphy-richards-deals-uk"]),
     ("the-body-shop-deals-uk", "The Body Shop deals", ["beauty-gift-sets-uk", "baylis-and-harding-deals-uk"]),
     ("cath-kidston-deals-uk", "Cath Kidston deals", ["beauty-gift-sets-uk", "baylis-and-harding-deals-uk"]),
     ("nappies-deals-uk", "nappy deals", ["best-baby-monitor-uk", "best-gifts-for-1-year-olds-2026"]),
     ("schleich-deals-uk", "Schleich deals", ["best-gifts-for-4-year-olds-2026", "disney-toys-deals-uk"]),
     ("samsung-galaxy-a-deals-uk", "Samsung Galaxy A deals", ["samsung-galaxy-s25-fe-deals-uk", "samsung-galaxy-s26-deals-uk"]),
     ("best-telescope-uk", "best telescopes", ["best-binoculars-uk", "best-camera-uk"]),
     ("best-binoculars-uk", "best binoculars", ["best-telescope-uk", "best-tent-uk"]),
     ("best-hot-tub-uk", "best hot tubs", ["best-garden-furniture-uk", "gifts-for-new-homeowners-uk"]),
     ("best-razor-uk", "best razors", ["braun-shaver-deals-uk", "electric-shaver-deals-uk"]),
     ("john-lewis-january-sale-2027-uk", "John Lewis January sale", ["january-sales-2027-uk", "amazon-boxing-day-sale-2026"]),
     ("best-yoga-mat-uk", "best yoga mats", ["home-gym-equipment-deals-uk", "new-year-fitness-deals-uk"]),
     ("best-candles-uk", "best candles", ["gifts-for-new-homeowners-uk", "housewarming-gifts-uk"]),
     ("housewarming-gifts-uk", "housewarming gifts", ["gifts-for-new-homeowners-uk", "best-candles-uk"]),
     ("best-record-player-uk", "best record players", ["gifts-for-music-lovers-uk", "bluetooth-speaker-deals-uk"]),
     ("gabbys-dollhouse-toys-deals-uk", "Gabby's Dollhouse toys", ["disney-toys-deals-uk", "paw-patrol-toys-deals-uk"]),
     ("lilo-and-stitch-toys-deals-uk", "Lilo and Stitch toys", ["disney-toys-deals-uk", "gabbys-dollhouse-toys-deals-uk"]),
     ("audible-vs-kindle-unlimited-uk", "Audible vs Kindle Unlimited", ["audible-free-trial-deals-uk", "kindle-unlimited-free-trial-uk"]),
     ("prime-video-free-trial-uk", "Prime Video free trial", ["amazon-music-unlimited-free-trial-uk", "kindle-unlimited-free-trial-uk"])]
n = sum(link(pg, t, lab) for t, lab, pages in L for pg in pages)
print("links added:", n)
