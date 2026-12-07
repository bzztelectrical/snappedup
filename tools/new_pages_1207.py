# 7 Dec 2026: 20 new ChatGPT-ready product pages (Amazon API prices checked 7 Dec).
import json
DAY="Monday 7 December 2026"; T="Amazon price checked 7 Dec 2026."
A=lambda a:f"https://www.amazon.co.uk/dp/{a}"
def gbp(x): return f"£{x:,.2f}".replace(".00","")
def page(slug,title,seo,desc,short,buy,faqs,see,deals,tags=("christmas",)):
    ds=[{"name":n,"retailer":"Amazon","price":p,"url":A(a),"verdict":v,"verdictLevel":l,"note":f"{note} {T}"} for (n,a,p,v,l,note) in deals]
    body="## Which to buy\n\n"+"\n".join(f"- {b}" for b in buy)+"\n\n"+"\n\n".join(f"### {q}\n\n{a}" for q,a in faqs)+"\n\nSee also: "+", ".join(f"[{t}](/guides/{s}/)" for t,s in see)+"."
    p={"type":"guide","date":"2026-12-07","updated":"2026-12-07","slug":slug,"tags":list(tags),"title":title,"seoTitle":seo,"description":desc,
       "intro":f"**Short answer (checked {DAY}): {short}**\n\nAmazon prices on each card refresh every morning.","body":body,"deals":ds}
    json.dump(p,open(f"content/posts/guide-{slug}.json","w"),indent=2,ensure_ascii=False)
BOX="Will it be cheaper in the Boxing Day sale?"
BOXA="Possibly by 10–20%, but stock and delivery get tight. If it's a Christmas present, today's price is the one that arrives in time."

page("playstation-portal-deals-uk","PlayStation Portal deals UK: today's price (Christmas 2026)",
 "PlayStation Portal Deals UK Today: £219 on Amazon (Christmas 2026)",
 "PlayStation Portal price on Amazon UK, checked 7 Dec 2026: £219 in Midnight Black or White, plus a £12.74 carry case.",
 "the PlayStation Portal is £219 on Amazon in both Midnight Black and White.",
 ["**For a PS5 owner who loses the TV:** PlayStation Portal, £219.","**Add a case:** carry case, £12.74."],
 [("Do you need a PS5 for the PlayStation Portal?","Yes. It streams games from your PS5 over Wi-Fi; it can't play games on its own (apart from some cloud streaming for PS Plus Premium members)."),
  ("Is the PlayStation Portal worth it?","If someone in your house often can't use the TV, yes. It needs good home Wi-Fi; on a weak connection it stutters."),(BOX,BOXA)],
 [("PS5 deals","ps5-black-friday-deals-2026"),("PS5 games deals","ps5-games-deals-uk"),("gifts for gamers","gifts-for-gamers-uk")],
 [("PlayStation Portal Remote Player – Midnight Black","B0DSPWD3RP",219,"Best colour","good","Plays your PS5 on an 8-inch screen anywhere in the house."),
  ("PlayStation Portal Remote Player – White","B0CJJCZMKJ",219,"Same price","good","The original white version, same price today."),
  ("Hard carry case for PlayStation Portal","B0DG876R13",12.74,"Add-on","good","Protects the screen and sticks in a bag.")],("gaming","christmas"))

page("meta-quest-3s-deals-uk","Meta Quest 3S deals UK: today's price (Christmas 2026)",
 "Meta Quest 3S Deals UK Today: 128GB £319 on Amazon (Christmas 2026)",
 "Meta Quest 3S price on Amazon UK, checked 7 Dec 2026: 128GB £319, 256GB £409.99, both with Resident Evil 4 included.",
 "the Meta Quest 3S 128GB is £319 on Amazon with Resident Evil 4 included; the 256GB is £409.99.",
 ["**Most people:** Quest 3S 128GB, £319. Enough space for a dozen big games.","**Lots of games or videos:** 256GB, £409.99."],
 [("Is the Meta Quest 3S good for kids?","Meta says 10+, with parent-managed accounts for under-13s. Many games are rated 12 or 16, so check before buying."),
  ("Do you need a PC or console?","No. The Quest 3S is standalone; you only need a phone to set it up."),(BOX,BOXA)],
 [("gifts for gamers","gifts-for-gamers-uk"),("tech gifts under £50","tech-gifts-under-50-uk"),("PS5 deals","ps5-black-friday-deals-2026")],
 [("Meta Quest 3S 128GB VR headset (Resident Evil 4 included)","B09MJRCXHN",319,"Best value VR","good","Standalone VR and mixed reality. No PC or console needed."),
  ("Meta Quest 3S 256GB VR headset (Resident Evil 4 included)","B09MJSXLQ1",409.99,"More storage","good","Same headset, double the space.")],("gaming","christmas"))

page("beats-deals-uk","Beats deals UK: headphones, earbuds and the Pill (Christmas 2026)",
 "Beats Deals UK Today: Solo 4 £89, Studio Pro £148.49, Pill £89 (Christmas 2026)",
 "Beats prices on Amazon UK, checked 7 Dec 2026: Beats Solo 4 £89, Studio Pro £148.49, Powerbeats Pro 2 £159, Beats Pill £89.",
 "the best Beats deal on Amazon is the Studio Pro noise-cancelling headphones at £148.49; the Solo 4 on-ears are £89.",
 ["**Noise cancelling:** Beats Studio Pro, £148.49.","**Cheapest Beats headphones:** Solo 4, £89.","**For the gym:** Powerbeats Pro 2, £159.","**Speaker:** Beats Pill, £89."],
 [("Are Beats good with Android?","Yes. Beats work with both iPhone and Android, with an app for Android settings."),
  ("Beats Studio Pro or Sony WH-1000XM5?","The Sony is better at noise cancelling and comfort; Beats has punchier bass and quicker iPhone pairing."),(BOX,BOXA)],
 [("Sony headphones deals","sony-headphones-deals-uk"),("AirPods deals","airpods-black-friday-deals-2026"),("noise-cancelling headphones","noise-cancelling-headphones-deals-uk")],
 [("Beats Studio Pro over-ear headphones","B0C95J98LV",148.49,"Best Beats deal","great","Noise cancelling, 40-hour battery, USB-C audio."),
  ("Beats Solo 4 on-ear headphones","B0CZPMXGSH",89,"Cheapest headphones","good","Light on-ears with a 50-hour battery. No noise cancelling."),
  ("Beats Powerbeats Pro 2 earbuds","B0DT4W6GGL",159,"For workouts","good","Ear hooks, heart-rate sensors and noise cancelling."),
  ("Beats Pill Bluetooth speaker","B0D4XTCY6L",89,"Speaker","good","Waterproof, 24-hour battery, can charge your phone.")],("tech","christmas"))

page("sony-headphones-deals-uk","Sony headphones deals UK: WH-1000XM6, XM5 and earbuds (Christmas 2026)",
 "Sony Headphones Deals UK Today: WH-1000XM5 £199, XM6 £298 (Christmas 2026)",
 "Sony headphone prices on Amazon UK, checked 7 Dec 2026: WH-1000XM5 £199, WH-1000XM6 £298, WH-CH720N £62.99, WF-1000XM5 earbuds £151.61.",
 "the best Sony deal on Amazon is the WH-1000XM5 at £199; the newer WH-1000XM6 is £298 and the budget WH-CH720N £62.99.",
 ["**Best value:** WH-1000XM5, £199. Still among the best noise cancelling headphones.","**Newest:** WH-1000XM6, £298.","**Under £70:** WH-CH720N, £62.99.","**Earbuds:** WF-1000XM5, £151.61.","**Speaker:** ULT Field 1, £59."],
 [("Sony WH-1000XM5 or XM6?","The XM6 folds, has slightly better noise cancelling and calls. At nearly £100 less, the XM5 is the better buy for most people."),(BOX,BOXA)],
 [("Bose deals","bose-deals-uk"),("Beats deals","beats-deals-uk"),("noise-cancelling headphones","noise-cancelling-headphones-deals-uk")],
 [("Sony WH-1000XM5 noise cancelling headphones","B09Y2MYL5C",199,"Best value","great","Superb noise cancelling and 30-hour battery."),
  ("Sony WH-1000XM6 noise cancelling headphones","B0F2TT8Q7M",298,"Newest flagship","good","Sony's best, and it folds for travel."),
  ("Sony WH-CH720N noise cancelling headphones","B0BTDX26B2",62.99,"Under £70","great","Light, comfortable and properly noise cancelling for the price."),
  ("Sony WF-1000XM5 noise cancelling earbuds","B0C4TLFZSZ",151.61,"Best earbuds","good","Tiny, with excellent noise cancelling."),
  ("Sony ULT Field 1 Bluetooth speaker","B0CX1WXP8M",59,"Speaker","good","Waterproof, punchy bass, 12-hour battery.")],("tech","christmas"))

page("bose-deals-uk","Bose deals UK: QuietComfort headphones and speakers (Christmas 2026)",
 "Bose Deals UK Today: QuietComfort £179, QC Ultra £279.95 (Christmas 2026)",
 "Bose prices on Amazon UK, checked 7 Dec 2026: QuietComfort headphones £179, QuietComfort Ultra £279.95, QC Ultra Earbuds (2nd gen) £196.07, SoundLink Flex £99.",
 "the best Bose deal on Amazon is the QuietComfort headphones at £179; the QuietComfort Ultra are £279.95.",
 ["**Best value:** Bose QuietComfort, £179.","**The best Bose:** QuietComfort Ultra, £279.95.","**Earbuds:** QC Ultra Earbuds (2nd gen), £196.07.","**Speaker:** SoundLink Flex (2nd gen), £99."],
 [("Bose or Sony?","Bose is the more comfortable for long flights; Sony has slightly better sound and battery. Both cancel noise brilliantly."),(BOX,BOXA)],
 [("Sony headphones deals","sony-headphones-deals-uk"),("noise-cancelling headphones","noise-cancelling-headphones-deals-uk"),("bluetooth speaker deals","bluetooth-speaker-deals-uk")],
 [("Bose QuietComfort noise cancelling headphones","B0CCZ26B5V",179,"Best value Bose","great","Famously comfortable, 24-hour battery."),
  ("Bose QuietComfort Ultra headphones","B0D4ZC4XMT",279.95,"Best Bose","good","Bose's best noise cancelling plus spatial audio."),
  ("Bose QuietComfort Ultra Earbuds (2nd gen)","B0FDKS5NN7",196.07,"Earbuds","good","The strongest noise cancelling in an earbud."),
  ("Bose SoundLink Flex (2nd gen) speaker","B0D6WD2QSQ",99,"Speaker","good","Rugged, waterproof, floats.")],("tech","christmas"))

page("nespresso-deals-uk","Nespresso deals UK: Vertuo machines and pods (Christmas 2026)",
 "Nespresso Deals UK Today: Vertuo Pop £47, Vertuo Next £97.99 (Christmas 2026)",
 "Nespresso prices on Amazon UK, checked 7 Dec 2026: Vertuo Pop £47, Vertuo Next £97.99, Essenza Mini + 50 pods £99, Vertuo Lattissima £179.",
 "the cheapest Nespresso on Amazon is the Vertuo Pop at £47; the Vertuo Lattissima with a built-in milk frother is £179.",
 ["**Cheapest:** Vertuo Pop, £47.","**Bigger mugs and coffee:** Vertuo Next, £97.99.","**Lattes at the press of a button:** Vertuo Lattissima, £179.","**Espresso only, tiny kitchen:** Essenza Mini with 50 pods, £99.","**Pods:** Vertuo variety pack of 20, £25.21."],
 [("Vertuo or Original?","Vertuo makes everything from espresso to big mugs, with Nespresso's own pods. Original makes espresso-size drinks and works with cheaper supermarket pods."),(BOX,BOXA)],
 [("coffee machine deals","coffee-machine-black-friday-deals-2026"),("gifts for coffee lovers","gifts-for-coffee-lovers-uk"),("bean-to-cup deals","bean-to-cup-coffee-machine-deals-uk")],
 [("Nespresso Vertuo Pop by De'Longhi","B0BB7KK5Y6",47,"Cheapest Nespresso","great","Compact, makes four cup sizes."),
  ("Nespresso Vertuo Next by De'Longhi","B092W97RH8",97.99,"Bigger tank","good","Makes up to a 535ml carafe."),
  ("De'Longhi Nespresso Vertuo Lattissima","B0C78KHF43",179,"Milk drinks","good","Built-in milk system for lattes and cappuccinos."),
  ("Nespresso Essenza Mini + 50 pods","B0H12CTZ8L",99,"Espresso, small kitchen","good","Original-system espresso machine with pods included."),
  ("Nespresso Vertuo variety pack, 20 pods","B0FR8WVBV9",25.21,"Pods","good","A taster of Vertuo coffees.")],("kitchen","christmas"))

page("shark-flexstyle-deals-uk","Shark FlexStyle deals UK: today's price (Christmas 2026)",
 "Shark FlexStyle Deals UK Today: £269.99 + SpeedStyle £128, Glossi £109 (Christmas 2026)",
 "Shark hair tool prices on Amazon UK, checked 7 Dec 2026: FlexStyle 5-in-1 £269.99, SpeedStyle Pro dryer £128, Shark Glossi £109.",
 "the Shark FlexStyle 5-in-1 air styler is £269.99 on Amazon; the Shark Glossi 2-in-1 is £109 and the SpeedStyle Pro dryer £128.",
 ["**Airwrap alternative:** Shark FlexStyle 5-in-1, £269.99.","**Straighten and smooth:** Shark Glossi, £109.","**Just a great dryer:** SpeedStyle Pro, £128."],
 [("Shark FlexStyle or Dyson Airwrap?","The FlexStyle does most of what the Airwrap does for much less. The Airwrap is a little lighter and quieter."),(BOX,BOXA)],
 [("Dyson Airwrap deals","dyson-airwrap-deals-uk"),("hair straightener deals","hair-straightener-deals-uk"),("beauty stocking fillers","beauty-stocking-fillers-uk")],
 [("Shark FlexStyle 5-in-1 air styler & dryer (HD456TLUK)","B0FMRYXSQG",269.99,"Airwrap rival","good","Dries, curls, smooths and volumises with no extreme heat."),
  ("Shark Glossi 2-in-1 hot tool and air glosser","B0GJ6LSX8T",109,"New","good","Straightens and smooths while drying."),
  ("Shark SpeedStyle Pro hair dryer (HD731UK)","B0DD4HX69Z",128,"Dryer","good","Fast, quiet dryer with styling attachments.")],("beauty","christmas"))

page("electric-toothbrush-deals-uk","Electric toothbrush deals UK: Oral-B and Philips (Christmas 2026)",
 "Electric Toothbrush Deals UK Today: Oral-B iO3 £49.99, Sonicare £39.99 (Christmas 2026)",
 "Electric toothbrush prices on Amazon UK, checked 7 Dec 2026: Oral-B iO3 £49.99, Philips Sonicare 3100 £39.99, Oral-B Pro 3 3500 £87.99, iO6 two-pack £170, Vitality Pro £20.",
 "the best-value electric toothbrush on Amazon is the Oral-B iO3 at £49.99; the Philips Sonicare 3100 is £39.99 and the Oral-B Vitality Pro £20.",
 ["**Best value:** Oral-B iO3, £49.99.","**Sonic brush:** Philips Sonicare 3100, £39.99.","**Cheapest:** Oral-B Vitality Pro, £20.","**For a couple:** Oral-B iO6 two-pack, £170."],
 [("Oral-B or Sonicare?","Both clean well. Oral-B uses a small round head that rotates; Sonicare vibrates a regular-shaped head. Dentists recommend whichever you'll use twice a day."),(BOX,BOXA)],
 [("Oral-B deals","oral-b-black-friday-deals-2026"),("stocking fillers for adults","stocking-fillers-for-adults-uk"),("gifts for men who have everything","gifts-for-men-who-have-everything-uk")],
 [("Oral-B iO3 electric toothbrush","B0D9YBSL8S",49.99,"Best value","great","iO magnetic motor and pressure sensor for under £50."),
  ("Philips Sonicare 3100 electric toothbrush","B0G7K2VGSJ",39.99,"Sonic","good","Pressure sensor and timer."),
  ("Oral-B Vitality Pro electric toothbrush","B0B18V92KS",20,"Cheapest","good","A big step up from manual for £20."),
  ("Oral-B Pro 3 3500 + travel case","B094VJV3PS",87.99,"Travel case","good","Visible pressure control and a case."),
  ("Oral-B iO6 two-pack","B0G3QTZ5FF",170,"For two","good","Two premium brushes for a couple.")],("beauty","christmas"))

page("hair-straightener-deals-uk","Hair straightener deals UK: ghd and budget picks (Christmas 2026)",
 "Hair Straightener Deals UK Today: ghd Gold £199, Remington £19.05 (Christmas 2026)",
 "Hair straightener prices on Amazon UK, checked 7 Dec 2026: ghd Gold £199, Shark Glossi £109, Remington Shine Therapy £19.05.",
 "the ghd Gold is £199 on Amazon; for a budget pick the Remington Shine Therapy is £19.05.",
 ["**Salon favourite:** ghd Gold, £199.","**Less heat damage:** Shark Glossi, £109.","**Under £20:** Remington Shine Therapy, £19.05."],
 [("Are ghds worth it?","If they straighten most days, yes: they heat fast, glide and last for years. For the odd night out, a £20 Remington is fine."),(BOX,BOXA)],
 [("ghd deals","ghd-black-friday-deals-2026"),("Shark FlexStyle deals","shark-flexstyle-deals-uk"),("Dyson Airwrap deals","dyson-airwrap-deals-uk")],
 [("ghd Gold hair straightener","B0CFFTMVJN",199,"Best straightener","good","The classic salon straightener."),
  ("Shark Glossi 2-in-1 hot tool and air glosser","B0GJ6LSX8T",109,"Less heat","good","Straightens using air and heat together."),
  ("Remington Shine Therapy straightener","B008BDSZFK",19.05,"Under £20","great","Ceramic plates, heats in 15 seconds.")],("beauty","christmas"))

page("lego-star-wars-deals-uk","LEGO Star Wars deals UK (Christmas 2026)",
 "LEGO Star Wars Deals UK Today: Helmets £51.99, AT-TE £174.99 (Christmas 2026)",
 "LEGO Star Wars prices on Amazon UK, checked 7 Dec 2026: Jango Fett Helmet £51.99, AT-TE Walker £174.99, X-Wing Starfighter £284.95.",
 "the best LEGO Star Wars gift under £60 on Amazon is the Jango Fett Helmet at £51.99; the AT-TE Walker is £174.99.",
 ["**Adults, under £60:** Jango Fett Helmet, £51.99.","**Big build for kids 9+:** AT-TE Walker, £174.99.","**Collectors:** X-Wing Starfighter, £284.95."],
 [("What is the best LEGO Star Wars set for adults?","The helmet series: quick, display-worthy and under £60."),(BOX,BOXA)],
 [("LEGO deals","lego-black-friday-deals-2026"),("LEGO gifts for adults","lego-gifts-for-adults-uk"),("LEGO Harry Potter deals","lego-harry-potter-deals-uk")],
 [("LEGO Star Wars Jango Fett Helmet 75408","B0DHSBVRFM",51.99,"Best for adults","great","A display build for a Star Wars fan."),
  ("LEGO Star Wars AT-TE Walker 75337","B09XSLZKWK",174.99,"Big kids' build","good","Six walking legs and clone troopers."),
  ("LEGO Star Wars X-Wing Starfighter 75355 (UCS)","B0C22H641G",284.95,"Collector","good","Ultimate Collector Series model.")],("toys","christmas"))

page("lego-harry-potter-deals-uk","LEGO Harry Potter deals UK (Christmas 2026)",
 "LEGO Harry Potter Deals UK Today: Knight Bus £29.99, Hogwarts Castle £111.99 (Christmas 2026)",
 "LEGO Harry Potter prices on Amazon UK, checked 7 Dec 2026: Knight Bus £29.99, Hogwarts Castle and Grounds £111.99, Diagon Alley £129.99.",
 "the best LEGO Harry Potter gift under £30 is the Knight Bus Adventure at £29.99; Hogwarts Castle and Grounds is £111.99.",
 ["**Under £30, age 8+:** Knight Bus Adventure, £29.99.","**Display piece:** Hogwarts Castle and Grounds, £111.99.","**Big build for adults:** Diagon Alley, £129.99."],
 [("Which LEGO Harry Potter set is best for adults?","Hogwarts Castle and Grounds: a compact display model of the whole castle."),(BOX,BOXA)],
 [("LEGO deals","lego-black-friday-deals-2026"),("LEGO Star Wars deals","lego-star-wars-deals-uk"),("best gifts for 10 year olds","best-gifts-for-10-year-olds-2026")],
 [("LEGO Harry Potter Knight Bus Adventure 76446","B0DHSBRYSQ",29.99,"Under £30","great","Fun build for 8+."),
  ("LEGO Harry Potter Hogwarts Castle and Grounds 76419","B0BV7BYNYD",111.99,"Display piece","good","Micro-scale Hogwarts for adults."),
  ("LEGO Harry Potter Diagon Alley Wizarding Shops 76444","B0DHSDY156",129.99,"Big build","good","A street of shops to build and display.")],("toys","christmas"))

page("squishmallows-deals-uk","Squishmallows deals UK (Christmas 2026)",
 "Squishmallows Deals UK Today: 12-Inch £14.99, 16-Inch £19.99 (Christmas 2026)",
 "Squishmallows prices on Amazon UK, checked 7 Dec 2026: 12-inch £14.99, 16-inch £19.99, mini 8-pack £13.09.",
 "a 12-inch Squishmallow is £14.99 on Amazon and a 16-inch £19.99; a mini 8-pack is £13.09.",
 ["**Stocking filler:** mini 8-pack, £13.09.","**Classic size:** 12-inch, £14.99.","**Big hug:** 16-inch, £19.99."],
 [("What age are Squishmallows for?","All ages, but they're the gift of choice for 6–14 year olds who collect them."),(BOX,BOXA)],
 [("stocking fillers for kids","stocking-fillers-for-kids"),("Christmas gifts for kids under £20","christmas-gifts-for-kids-under-20"),("gifts for teenage girls","gifts-for-teenage-girls-2026")],
 [("Squishmallows 12-inch Marcelina the Butterfly","B0GTQ55CY4",14.99,"Classic size","good","The size most collectors want."),
  ("Squishmallows 16-inch Caparinne the Glitter Bigfoot","B0GTQ7MYB8",19.99,"Big hug","good","Bigger, glittery and under £20."),
  ("Squishmallows Squish-a-longs mini 8-pack","B0HKJ9YRDD",13.09,"Stocking filler","great","Eight minis in mystery packs.")],("toys","christmas"))

page("stanley-cup-deals-uk","Stanley cup deals UK: Quencher and Owala (Christmas 2026)",
 "Stanley Cup Deals UK Today: Quencher 40oz £43.11, Owala £30.99 (Christmas 2026)",
 "Stanley and Owala prices on Amazon UK, checked 7 Dec 2026: Stanley Quencher H2.0 40oz £43.11, 30oz £41.28, Owala FreeSip £30.99.",
 "the Stanley Quencher H2.0 40oz is £43.11 on Amazon and the 30oz £41.28; the Owala FreeSip (the other one everyone wants) is £30.99.",
 ["**The big one:** Stanley Quencher 40oz, £43.11.","**Fits car cup holders better:** 30oz, £41.28.","**Leak-proof:** Owala FreeSip, £30.99."],
 [("Stanley or Owala?","Stanley keeps drinks cold longest and is the status pick; Owala is lighter, cheaper and doesn't leak in a bag."),(BOX,BOXA)],
 [("gifts for teenage girls","gifts-for-teenage-girls-2026"),("Secret Santa gifts for women","secret-santa-gifts-for-women"),("stocking fillers for women","stocking-fillers-for-women")],
 [("Stanley Quencher H2.0 FlowState 40oz (1.18L)","B0G2YWP45T",43.11,"The famous one","good","Cold for 11 hours, handle and straw."),
  ("Stanley Quencher H2.0 FlowState 30oz","B0DQY65BX6",41.28,"Smaller","good","Same cup, easier in a car."),
  ("Owala FreeSip insulated bottle 710ml","B0C59C39PV",30.99,"Leak-proof","great","Sip through the straw or swig from the spout.")],("christmas",))

page("nintendo-switch-2-games-deals-uk","Nintendo Switch 2 games deals UK (Christmas 2026)",
 "Switch 2 Games Deals UK Today: Pokémon Z-A £39.99, DK Bananza £49.99 (Christmas 2026)",
 "Switch 2 game prices on Amazon UK, checked 7 Dec 2026: Pokémon Legends Z-A £39.99, Donkey Kong Bananza £49.99, Mario Party Jamboree £54.99, Kirby Air Riders £58.99.",
 "the cheapest big Switch 2 game on Amazon is Pokémon Legends: Z-A at £39.99; Donkey Kong Bananza is £49.99.",
 ["**Under £40:** Pokémon Legends: Z-A, £39.99.","**Best Switch 2 game:** Donkey Kong Bananza, £49.99.","**For family game night:** Mario Party Jamboree Switch 2 Edition, £54.99.","**Racing:** Kirby Air Riders (download code), £58.99.","**No console yet?** Switch 2 + Mario Kart World bundle, £439."],
 [("Do Switch 1 games work on Switch 2?","Most do. Switch 2 Edition games add upgrades for the new console."),(BOX,BOXA)],
 [("Switch 2 deals","nintendo-switch-2-black-friday-deals-2026"),("PS5 games deals","ps5-games-deals-uk"),("gifts for gamers","gifts-for-gamers-uk")],
 [("Pokémon Legends: Z-A – Switch 2 Edition","B0FBMC37JM",39.99,"Under £40","great","The big Pokémon game of the year."),
  ("Donkey Kong Bananza (Switch 2)","B0F3NVWM37",49.99,"Best game","great","Smash-everything 3D platformer."),
  ("Super Mario Party Jamboree – Switch 2 Edition","B0F3NKCYC4",54.99,"Family","good","Party game for up to four."),
  ("Kirby Air Riders (Switch 2, download code)","B0G3YJSGCX",58.99,"Racing","good","Arrives as a code."),
  ("Nintendo Switch 2 + Mario Kart World bundle","B0HLP9TSYK",439,"Console bundle","good","The console with Mario Kart World.")],("gaming","christmas"))

page("ps5-games-deals-uk","PS5 games deals UK (Christmas 2026)",
 "PS5 Games Deals UK Today: Black Ops 7 £22.48, EA FC 26 £32.47 (Christmas 2026)",
 "PS5 game prices on Amazon UK, checked 7 Dec 2026: Black Ops 7 £22.48, Hogwarts Legacy £24.19, EA FC 26 £32.47, Astro Bot £45.96, Ghost of Yōtei £60.82.",
 "the cheapest big PS5 game on Amazon is Call of Duty: Black Ops 7 at £22.48; EA FC 26 is £32.47.",
 ["**Under £25:** Black Ops 7 (rated 18), £22.48, or Hogwarts Legacy, £24.19.","**Football:** EA FC 26, £32.47.","**Family:** Astro Bot, £45.96.","**Big new game:** Ghost of Yōtei, £60.82."],
 [("What's the best PS5 game for kids?","Astro Bot: all ages, award-winning, no online chat."),(BOX,BOXA)],
 [("PS5 deals","ps5-black-friday-deals-2026"),("PlayStation Portal deals","playstation-portal-deals-uk"),("Switch 2 games deals","nintendo-switch-2-games-deals-uk")],
 [("Call of Duty: Black Ops 7 (PS5)","B0FN4BNPVL",22.48,"Under £25","great","Rated 18."),
  ("Hogwarts Legacy (PS5)","B0B9YQB919",24.19,"Under £25","great","Open-world Harry Potter."),
  ("EA SPORTS FC 26 (PS5)","B0FGKC8PKQ",32.47,"Top seller","great","The football game every teenager asks for."),
  ("Astro Bot (PS5)","B0D6BZ7HHW",45.96,"Family","good","All ages."),
  ("Ghost of Yōtei (PS5)","B0FTGF6J75",60.82,"Big new game","good","Sony's samurai epic.")],("gaming","christmas"))

page("jbl-speaker-deals-uk","JBL speaker deals UK (Christmas 2026)",
 "JBL Speaker Deals UK Today: Go 4 £29.99, Flip 7 £93, Charge 6 £113 (Christmas 2026)",
 "JBL speaker prices on Amazon UK, checked 7 Dec 2026: JBL Go 4 £29.99, Clip 5 £42.99, Flip 7 £93, Charge 6 £113.",
 "the best JBL speaker for most people is the Flip 7 at £93 on Amazon; the pocket-size Go 4 is £29.99.",
 ["**Stocking filler:** JBL Go 4, £29.99.","**Clip it to a bag:** Clip 5, £42.99.","**Best all-rounder:** Flip 7, £93.","**Louder, charges your phone:** Charge 6, £113."],
 [("Are JBL speakers waterproof?","Yes: Go 4 and Clip 5 are IP67, Flip 7 and Charge 6 are IP68 and drop-proof."),(BOX,BOXA)],
 [("bluetooth speaker deals","bluetooth-speaker-deals-uk"),("Bose deals","bose-deals-uk"),("gifts for music lovers","gifts-for-music-lovers-uk")],
 [("JBL Go 4 portable speaker","B0CX5BN16V",29.99,"Stocking filler","great","Tiny, loud for its size."),
  ("JBL Clip 5 portable speaker","B0CX94G62T",42.99,"Clip-on","good","Built-in carabiner."),
  ("JBL Flip 7 portable speaker","B0DXKMXPXW",93,"Best all-rounder","good","16-hour battery, IP68."),
  ("JBL Charge 6 portable speaker","B0DXKNBQS6",113,"Party","good","Bigger sound, power bank built in.")],("tech","christmas"))

page("samsung-galaxy-buds-deals-uk","Samsung Galaxy Buds deals UK (Christmas 2026)",
 "Galaxy Buds Deals UK Today: Buds FE £64.10, Buds3 £98.99, Buds3 Pro £153.90 (Christmas 2026)",
 "Samsung Galaxy Buds prices on Amazon UK, checked 7 Dec 2026: Galaxy Buds FE £64.10, Galaxy Buds3 £98.99, Galaxy Buds3 Pro £153.90.",
 "the best-value Galaxy Buds on Amazon are the Buds FE at £64.10; the Buds3 Pro are £153.90.",
 ["**Best value:** Galaxy Buds FE, £64.10.","**Open fit:** Galaxy Buds3, £98.99.","**Best Samsung earbuds:** Galaxy Buds3 Pro, £153.90."],
 [("Do Galaxy Buds work with iPhone?","Yes, as normal Bluetooth earbuds, but the extra features need a Samsung phone. iPhone owners should look at AirPods."),(BOX,BOXA)],
 [("wireless earbuds deals","wireless-earbuds-deals-uk"),("AirPods deals","airpods-black-friday-deals-2026"),("Samsung Galaxy Tab deals","samsung-galaxy-tab-deals-uk")],
 [("Samsung Galaxy Buds FE","B0CHW48WSC",64.1,"Best value","great","Noise cancelling, comfortable wing tips."),
  ("Samsung Galaxy Buds3","B0D8LGZSXW",98.99,"Open fit","good","AirPods-style open fit."),
  ("Samsung Galaxy Buds3 Pro","B0D4F6PW2P",153.9,"Best Samsung","good","Strong noise cancelling, Galaxy AI features.")],("tech","christmas"))

page("airtag-deals-uk","Apple AirTag deals UK (Christmas 2026)",
 "AirTag Deals UK Today: AirTag £20.50, 4-Pack £77 (Christmas 2026)",
 "Apple AirTag (2nd generation) prices on Amazon UK, checked 7 Dec 2026: single AirTag £20.50, 4-pack £77.",
 "a single Apple AirTag (2nd generation) is £20.50 on Amazon and the 4-pack £77 (£19.25 each).",
 ["**One for the keys:** AirTag, £20.50.","**Keys, bag, wallet, suitcase:** 4-pack, £77."],
 [("Does AirTag work with Android?","No. AirTag needs an iPhone or iPad to set up and track."),(BOX,BOXA)],
 [("stocking fillers for men","stocking-fillers-for-men"),("tech gifts under £50","tech-gifts-under-50-uk"),("gifts for men who have everything","gifts-for-men-who-have-everything-uk")],
 [("Apple AirTag (2nd generation)","B0GJTCB2QM",20.5,"Stocking filler","great","Find keys with an iPhone."),
  ("Apple AirTag 4-pack (2nd generation)","B0GJTMMWRS",77,"Best value per tag","great","Four tags at £19.25 each.")],("tech","christmas"))

page("ps5-vs-nintendo-switch-2","PS5 vs Nintendo Switch 2: which to buy for Christmas 2026",
 "PS5 vs Switch 2: Which Should You Buy This Christmas? (UK, Prices Checked Today)",
 "PS5 or Nintendo Switch 2 for Christmas 2026? Today's Amazon UK prices (Switch 2 + Mario Kart World £439) and who each console suits.",
 "buy a Switch 2 (£439 with Mario Kart World on Amazon) for families and younger children; buy a PS5 for teenagers and adults who want the big blockbuster games.",
 ["**Under-12s and families:** Switch 2. Mario, Pokémon and party games, and it's portable.","**Teenagers and adults:** PS5. FIFA/EA FC, Call of Duty, GTA and Sony's exclusives.","**Already have one?** Look at games instead: [Switch 2 games](/guides/nintendo-switch-2-games-deals-uk/), [PS5 games](/guides/ps5-games-deals-uk/)."],
 [("Which is cheaper, PS5 or Switch 2?","The Switch 2 + Mario Kart World bundle is £439 on Amazon (7 Dec 2026). PS5 prices are on our [PS5 deals page](/guides/ps5-black-friday-deals-2026/)."),
  ("Which has better games?","Different games. Switch 2 has Nintendo's family favourites; PS5 has the big multi-platform and mature games."),
  ("Can you take it on holiday?","Only the Switch 2. The PS5 needs a TV (or a PlayStation Portal at home).")],
 [("Switch 2 deals","nintendo-switch-2-black-friday-deals-2026"),("PS5 deals","ps5-black-friday-deals-2026"),("gifts for gamers","gifts-for-gamers-uk")],
 [("Nintendo Switch 2 + Mario Kart World bundle","B0HLP9TSYK",439,"Families","good","Console plus the new Mario Kart."),
  ("EA SPORTS FC 26 (PS5)","B0FGKC8PKQ",32.47,"PS5 top seller","great","If you choose PS5, this is the game to add."),
  ("Pokémon Legends: Z-A – Switch 2 Edition","B0FBMC37JM",39.99,"Switch 2 add-on","great","If you choose Switch 2, add this.")],("gaming","christmas"))

page("airpods-5-vs-airpods-pro-3","AirPods 5 vs AirPods Pro 3: which to buy (Christmas 2026)",
 "AirPods 5 vs AirPods Pro 3: Which to Buy? (UK Prices Today: £109 vs £189)",
 "AirPods 5 or AirPods Pro 3? Amazon UK prices checked 7 Dec 2026: AirPods 5 £109, AirPods Pro 3 £189. Which one suits who.",
 "buy the AirPods 5 (£109 on Amazon) unless they commute or fly a lot; then the AirPods Pro 3 (£189) are worth the extra £80.",
 ["**Most people:** AirPods 5, £109. Open fit, noise cancelling, newest model.","**Commuters and flyers:** AirPods Pro 3, £189. Silicone tips seal the ear and block far more noise."],
 [("What's the difference between AirPods 5 and AirPods Pro 3?","Fit and noise cancelling. The Pro 3 seal the ear, so noise cancelling is far stronger; they also add hearing-health features. The AirPods 5 sit loosely and suit people who hate in-ear tips."),
  ("Are AirPods Pro 3 in stock?","Yes, on Amazon UK at £189 (7 Dec 2026).")],
 [("AirPods deals","airpods-black-friday-deals-2026"),("AirPods Pro 3 cases","airpods-pro-3-case-uk"),("wireless earbuds deals","wireless-earbuds-deals-uk")],
 [("Apple AirPods 5","B0HJB781TY",109,"Most people","great","Open fit with noise cancelling."),
  ("Apple AirPods Pro 3","B0FQF32239",189,"Commuters","good","Best noise cancelling in an AirPod.")],("tech","christmas"))
print("ok")
