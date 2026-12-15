# 15 Dec 2026 evening: CHATGPT QUEUE rebuilds (gifts-for-gamers-uk, tech-gifts-under-50-uk) + the three pages TRENDING TODAY flagged as wrong
# (ps5-black-friday-deals-2026: console bundle price stale since 4 Dec; echo-show-deals-uk: Show 8 now cheaper than Show 11; fire-tv-stick-deals-uk: Soundbar cut, search-link cards).
# Amazon ASIN cards only, 14-15 Dec API prices asserted in price(); live tokens everywhere.
import json
src = open("tools/new_pages_1215b.py").read().split("\nTECH = (")[0]
exec(src)
def rebuild(slug, *a, **k):
    f = f"content/posts/guide-{slug}.json"; old = json.load(open(f))
    page(slug, *a, **k)
    p = json.load(open(f)); p["date"] = old["date"]; p["tags"] = [t for t in old.get("tags", p["tags"]) if t != "black-friday"] or p["tags"]
    for x in ("image", "imageAlt", "hub", "order"):
        if x in old: p[x] = old[x]
    json.dump(p, open(f, "w"), indent=2, ensure_ascii=False)

rebuild("gifts-for-gamers-uk", "Gifts for gamers UK 2026: ideas under £20, £50 and £100",
 "Gifts for Gamers UK 2026: Ideas Under £20, £50 and £100",
 "The best gifts for gamers in 2026 on Amazon UK: controllers, headsets, gift cards and games for PS5, Xbox, Switch 2 and PC, prices checked every morning.",
 f"the safest gift for a gamer is a spare controller: the PS5 DualSense is {P('B094WRT8PD')} and the Xbox controller {P('B0F2NC69KK')}. Under £20, get Nintendo Switch Online for a year ({P('B07BB8L9LT')}) or a PS5 charging station ({P('B08S3FMVV7')}). For a big present, the Nintendo Switch 2 is {P('B0HPFMF49X')}.",
 [("PlayStation DualSense controller, Cosmic Red", "B094WRT8PD", "Best for PS5", "great", "A second pad means a friend can play."),
  ("Xbox Wireless Controller, Carbon Black", "B0F2NC69KK", "Best for Xbox and PC", "great", "£49.99 until 13 December."),
  ("8BitDo Ultimate 2 wireless controller", "B0DR8V899R", "Best for PC and Android", "good", "Not for PS5 or Xbox."),
  ("SteelSeries Arctis Nova 1 headset", "B0B7X7PK9S", "Headset under £40", "great", "Wired. Works with PS5, Xbox and PC."),
  ("HyperX Cloud III headset", "B0C3BV19Q3", "Comfier headset", "good", "Wired, with a clear mic."),
  ("PS5 controller charging station", "B08S3FMVV7", "PS5 stocking filler", "great", "Charges two DualSense pads."),
  ("Nintendo Switch Online, 12 months", "B07BB8L9LT", "Switch owners", "great", "Download code for online play."),
  ("PlayStation Store gift card, £20", "B00GUXZUSS", "When you don't know the game", "good", "UK PSN accounts only."),
  ("EA SPORTS FC 26 (PS5)", "B0FGKC8PKQ", "Football fans", "good", "Boxed PS5 copy."),
  ("Elgato Stream Deck MK.2", "B09738CV2G", "Streamers", "good", "15 programmable buttons for a PC."),
  ("Nintendo Switch 2 console", "B0HPFMF49X", "Big present", "great", "Plays nearly all Switch games too.")],
 [("What do you buy a gamer who has everything?", "Store credit, a second controller in a new colour or a charging dock. They get used whatever games they own."),
  ("What's a good gift for a gamer under £20?", "Nintendo Switch Online for a Switch owner, a charging station for a PS5 owner or a £20 PlayStation card."),
  ("How do I find out which console they have?", "Look at the controller. PlayStation pads have a cross, circle, square and triangle. Xbox pads have A, B, X, Y and an X logo in the middle. Switch controllers usually clip to the sides of a handheld screen."),
  ("Can I still get a PS5 for Christmas?", "It's very difficult this year. Our [PS5 stock page](/guides/ps5-stock-uk/) lists when each UK shop last had one.")],
 [("gaming gifts under £25", "gaming-gifts-under-25-uk"), ("PS5 accessories", "ps5-accessories-uk"), ("Xbox gifts", "xbox-gifts-uk"), ("Switch 2 accessories", "nintendo-switch-2-accessories-uk"), ("gaming headset deals", "gaming-headset-deals-uk")], ("gifts",),
 "## Gifts by console\n\n- **PS5:** DualSense, charging station, FC 26 or a store card\n- **Xbox:** wireless controller or headset\n- **Switch or Switch 2:** Switch Online\n- **PC:** Xbox or 8BitDo controller, headset or a Stream Deck\n- **Not sure:** the Arctis Nova 1 headset, because it plugs into almost anything with a headphone socket\n\n## Check before you buy\n\nCall of Duty and Grand Theft Auto games are rated 18. For children, look for PEGI 3, 7 or 12 on the box. Gift cards only work in the country they're sold for, so make sure the account is a UK one.")

rebuild("tech-gifts-under-50-uk", "Best tech gifts under £50 UK for Christmas 2026",
 "Tech Gifts Under £50 UK: Christmas 2026, Today's Prices",
 "The best tech gifts under £50 on Amazon UK for Christmas 2026: Fire TV Stick, AirTag, Echo Dot, Sony earbuds, JBL speaker and power banks.",
 f"the best tech gift under £50 is the Fire TV Stick 4K Select at {P('B0CN41YQKQ')}, cut from £64.99 on 11 December. For an iPhone owner, an AirTag is {P('B0GJTCB2QM')}. Sony WF-C510 earbuds are {P('B0DBLN4C47')} and the Echo Dot is {P('B0GMKJ3T9X')}.",
 [("Amazon Fire TV Stick 4K Select", "B0CN41YQKQ", "Best overall", "great", "Adds Netflix, iPlayer and more to any TV with HDMI."),
  ("Apple AirTag (2nd generation)", "B0GJTCB2QM", "iPhone owners", "great", "Finds keys and bags. iPhone only."),
  ("Sony WF-C510 wireless earbuds", "B0DBLN4C47", "Earbuds", "great", "Small, light and easy to use."),
  ("Ring Battery Video Doorbell 2K", "B0FHJ91JY5", "Homeowners", "great", "£79.99 until 10 December. No wiring."),
  ("JBL Go 4 speaker", "B0CX5BN16V", "Teenagers", "great", "Pocket-sized and waterproof."),
  ("Amazon Echo Dot (newest gen)", "B0GMKJ3T9X", "Kitchen or bedroom", "good", "Radio, timers and music by voice."),
  ("INIU 10,000mAh 45W power bank", "B0DFLNL3XM", "Commuters", "great", "Fast-charges most phones."),
  ("JBL Tune 520 BT headphones", "B0BYWMLVG1", "Headphones under £30", "good", "On-ear, long battery life."),
  ("Xbox Wireless Controller", "B0F2NC69KK", "Gamers", "good", "Works with Xbox and PC."),
  ("Nintendo Switch Online, 12 months", "B07BB8L9LT", "Switch owners", "good", "Download code, so nothing to post."),
  ("VTech KidiZoom Duo FX camera", "B0C6Q6C9C7", "Young children", "good", "Two cameras and built-in games.")],
 [("What is a good tech gift for someone who isn't techy?", "The Fire TV Stick or the Echo Dot. Set it up for them on the day and it just works."),
  ("What's the best tech gift under £25?", "The Fire TV Stick 4K Select, an AirTag for an iPhone owner or an INIU power bank."),
  ("What should I check before buying?", "Which phone they have. AirTags need an iPhone. Earbuds, speakers and power banks work with everything."),
  ("Will these be cheaper on Boxing Day?", "Some might be, but the lowest we've tracked is £21.99 for the Fire TV Stick 4K Select and £39.99 for the Ring doorbell. If they're still around those prices, buy now.")],
 [("power bank deals", "power-bank-deals-uk"), ("gifts for gamers", "gifts-for-gamers-uk"), ("smart home gifts", "smart-home-gifts-uk"), ("Christmas gifts under £30", "christmas-gifts-under-30-uk")], ("gifts", "christmas"),
 "## Which gift for whom?\n\n- **Parents and grandparents:** Fire TV Stick or Echo Dot\n- **Teenagers:** JBL Go 4, Sony earbuds or JBL headphones\n- **New homeowners:** Ring doorbell\n- **Someone who loses things:** AirTag\n- **Commuters and travellers:** INIU power bank\n- **Children aged 4 to 8:** VTech KidiZoom\n\nPrices can go above £50 after you read this, so check the Amazon page before you buy. Each card shows this morning's price.")

rebuild("ps5-black-friday-deals-2026", "PS5 deals UK, December 2026: stock, games, controllers and accessories",
 "PS5 Deals UK Today: Games From {{p:B0B9YQB919}}, Console Stock Update",
 "PS5 deals on Amazon UK today: Hogwarts Legacy, Black Ops 7, EA FC 26, DualSense controllers and PlayStation Portal, plus the latest on console stock.",
 f"the best PS5 deals are on games and controllers, because consoles were almost sold out across the UK on 15 December. Hogwarts Legacy is {P('B0B9YQB919')}, Call of Duty: Black Ops 7 is {P('B0FN4BNPVL')}, EA SPORTS FC 26 is {P('B0FGKC8PKQ')} and a DualSense controller is {P('B094WRT8PD')}.",
 [("Hogwarts Legacy (PS5)", "B0B9YQB919", "Best game deal", "great", "£21.77 until 13 December."),
  ("Call of Duty: Black Ops 7 (PS5)", "B0FN4BNPVL", "Cheap for adults", "great", "Rated 18."),
  ("EA SPORTS FC 26 (PS5)", "B0FGKC8PKQ", "Most wanted", "great", "Boxed copy."),
  ("Minecraft (PS5, disc)", "B0DCPC2N86", "Younger gamers", "good", "Suits ages 7 and up."),
  ("Astro Bot (PS5)", "B0D6BZ7HHW", "Best family game", "good", "Fun for all ages."),
  ("DualSense controller, Cosmic Red", "B094WRT8PD", "Second controller", "good", "Compare colours: prices differ."),
  ("PS5 controller charging station", "B08S3FMVV7", "Stocking filler", "great", "Charges two pads at once."),
  ("PlayStation Portal, Midnight Black", "B0DSPWD3RP", "Big gift for a PS5 owner", "good", "Needs a PS5 to work.")],
 [("What is the best PS5 deal in the UK right now?", f"Hogwarts Legacy at {P('B0B9YQB919')} on Amazon. There were no real console deals on 15 December because there was almost no stock."),
  ("Where can I buy a PS5 in the UK?", "Try Argos and Smyths for local stock, then PlayStation Direct, Currys, EE and Amazon. Our [PS5 stock page](/guides/ps5-stock-uk/) shows when each one last had consoles."),
  ("How much is a PS5 bundle on Amazon?", "The last one listed was the PS5 Disc Edition with two controllers at £609.99, out of stock on 15 December."),
  ("Will PS5s be cheaper in January?", "Don't count on it while stock is this short. Games and controllers are more likely to be reduced in the Boxing Day and January sales.")],
 [("PS5 stock", "ps5-stock-uk"), ("PS5 games deals", "ps5-games-deals-uk"), ("PS5 accessories", "ps5-accessories-uk"), ("PlayStation Portal deals", "playstation-portal-deals-uk"), ("PS5 vs Switch 2", "ps5-vs-nintendo-switch-2"), ("gifts for gamers", "gifts-for-gamers-uk")], ("gaming", "tech"),
 "## What to buy\n\n- **They have a PS5:** one big game and a charging station, or the PlayStation Portal if the TV is always in use.\n- **They're getting a PS5:** a second controller and a game they can open on the day.\n- **They're still waiting for one:** a game now and the console when stock returns. Avoid resellers: on 14 December a renewed PS5 Slim Digital was £699.99 on Amazon.\n\n## Check the edition first\n\nThe PS5 Digital Edition has no disc drive, so boxed games won't work in it unless the owner has bought the add-on drive. If you aren't sure which they have, a PlayStation Store gift card is the safe choice.")

rebuild("echo-show-deals-uk", "Echo Show deals UK: Echo Show 5, 8, 11 and 15 (Christmas 2026)",
 "Echo Show Deals UK Today: Echo Show 8 {{p:B0DTQFN969}}",
 "Amazon Echo Show prices on Amazon UK: Echo Spot, Echo Show 5, 8, 11 and 15 and Echo Hub, checked every morning, and which one to buy.",
 f"the best Echo Show deal is the Echo Show 8 at {P('B0DTQFN969')}. It was £199.99 until 13 December. The Echo Show 5 is {P('B09B2R18PG')}, the Echo Show 11 is {P('B0DTQM7MHB')} and the Echo Spot alarm clock is {P('B0C2GGRBZR')}.",
 [("Amazon Echo Show 8 (newest gen)", "B0DTQFN969", "Best deal", "great", "8.7-inch HD screen with spatial audio."),
  ("Amazon Echo Spot", "B0C2GGRBZR", "Cheapest screen", "great", "Smart alarm clock."),
  ("Amazon Echo Show 5 (newest gen)", "B09B2R18PG", "Bedside", "good", "Small screen with a camera."),
  ("Amazon Echo Show 11 (newest gen)", "B0DTQM7MHB", "Bigger kitchen screen", "good", "Full HD 11-inch display."),
  ("Amazon Echo Hub", "B0BCR3Y2C9", "Smart home panel", "good", "8-inch wall-mountable control screen."),
  ("Amazon Echo Show 15 (newest gen)", "B0C7XNR559", "Family hub", "good", "15.6-inch screen with Fire TV.")],
 [("Which Echo Show should I buy?", "The Show 8 for most kitchens while it's on offer. Choose the Show 5 for a bedside table and the Show 15 for a shared family calendar on the wall."),
  ("Is the Echo Show 11 worth it over the Show 8?", "Only if you want the bigger, sharper screen for recipes and video calls. The Show 8 does the same jobs for much less at its sale price."),
  ("Can you watch Netflix on an Echo Show?", "Yes on the Show 8, 11 and 15, plus Prime Video. The Show 5 is too small to enjoy it."),
  ("Will it be cheaper in the Boxing Day sale?", "The lowest we've tracked on the Show 8 is £114.99, from 14 December. If it's still around that price, buy now.")],
 [("Echo Dot vs Echo Show", "echo-dot-vs-echo-show-uk"), ("which Echo Show to buy", "which-echo-show-to-buy-uk"), ("Echo Dot vs Echo Dot Max", "echo-dot-vs-echo-dot-max-uk"), ("Echo Dot deals", "echo-dot-deals-uk"), ("smart home gifts", "smart-home-gifts-uk")], ("tech", "christmas"),
 "## Screen sizes compared\n\n- **Echo Spot:** a small screen for the time, weather and song titles. No video calls.\n- **Echo Show 5:** bedside clock, video calls and camera feeds\n- **Echo Show 8:** 8.7 inches, good for recipes and calls\n- **Echo Show 11:** Full HD for a larger kitchen\n- **Echo Show 15:** 15.6 inches, with Fire TV built in\n- **Echo Hub:** controls lights, plugs and cameras. Don't buy it for watching TV.\n\n## Privacy\n\nThe Show models have a camera. Each has a physical cover or switch to block it and a button to turn off the microphone.")

rebuild("fire-tv-stick-deals-uk", "Fire TV Stick deals UK for Christmas 2026: which one to buy",
 "Fire TV Stick Deals UK: 4K {{p:B0CN41YQKQ}}, HD {{p:B0DJGCX6Q2}}",
 "Fire TV Stick deals on Amazon UK today: HD, 4K Select, 4K Plus, 4K Max and the Fire TV Soundbar, checked every morning. Which to buy for Christmas.",
 f"buy the Fire TV Stick 4K Select at {P('B0CN41YQKQ')}. It was £64.99 until 10 December. The HD stick is {P('B0DJGCX6Q2')}, the 4K Plus {P('B0F7ZFCZNL')} and the 4K Max {P('B0CW4BT33G')}. The Fire TV Soundbar has now been cut too, to {P('B0CWVZRMCX')}.",
 [("Amazon Fire TV Stick 4K Select", "B0CN41YQKQ", "Best value", "great", "4K streaming; right for most TVs."),
  ("Amazon Fire TV Stick HD (newest gen)", "B0DJGCX6Q2", "Cheapest", "good", "Fine for an older HD TV."),
  ("Amazon Fire TV Stick 4K Plus", "B0F7ZFCZNL", "For Dolby Vision TVs", "great", "Adds Dolby Vision, Atmos and Wi-Fi 6."),
  ("Amazon Fire TV Stick 4K Max (newest gen)", "B0CW4BT33G", "Fastest", "good", "Wi-Fi 6E and quicker menus."),
  ("Amazon Fire TV Soundbar", "B0CWVZRMCX", "Better sound", "great", "£119.99 until 13 December.")],
 [("What is the best Fire TV Stick deal right now?", f"The 4K Select at {P('B0CN41YQKQ')}. It costs only a little more than the HD stick and works on HD TVs as well."),
  ("Is a Fire TV Stick a good Christmas present?", "Yes. It plugs into any TV with a spare HDMI socket and takes about ten minutes to set up on home Wi-Fi. It suits a grandparent with an older TV or a teenager's bedroom."),
  ("Will the Fire TV Stick be cheaper on Boxing Day?", "It's unlikely to be much cheaper. The lowest we've tracked is £21.99 for the 4K Select, so if it's still around that price, buy now."),
  ("Is the Fire TV Stick 4K Max worth it?", "Only if you have fast broadband, a good 4K TV and slow menus annoy you. Otherwise the 4K Select does the same job for less."),
  ("Which Fire TV Stick works on an older TV?", "Any of them, as long as the TV has HDMI. The 4K sticks simply play in HD on an HD TV.")],
 [("Fire TV Stick HD vs 4K vs 4K Max", "fire-tv-stick-hd-vs-4k-vs-4k-max-uk"), ("Fire TV Stick vs Roku", "fire-tv-stick-vs-roku-uk"), ("55-inch TV deals", "55-inch-tv-deals-uk"), ("Echo Dot deals", "echo-dot-deals-uk"), ("smart home gifts", "smart-home-gifts-uk")], ("amazon-devices", "streaming", "christmas"),
 "## What you can watch\n\nAll four sticks play Netflix, Prime Video, Disney+, BBC iPlayer, ITVX, Channel 4 and YouTube, and all come with an Alexa voice remote. You need a TV licence to watch live TV on any service or anything on iPlayer. Paid services still need their own subscription.\n\n## Which one for which TV?\n\n- **HD TV or a spare room:** HD or 4K Select\n- **4K TV:** 4K Select\n- **4K TV with Dolby Vision:** 4K Plus\n- **Large living-room TV and fast Wi-Fi:** 4K Max\n- **TV with weak speakers:** add the Fire TV Soundbar")
print("rebuilt", len(NEW))
