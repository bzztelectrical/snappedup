# 8 Dec 2026 evening: pages for today's hot topics (Which?/Argos/John Lewis trending-toy lists 8 Dec: Pokémon, Toniebox,
# Jellycat, Hot Wheels, Paw Patrol, Minecraft; STRATEGY "Next ideas": Hot Wheels, Barbie, Nerf, LEGO Technic, Fitbit,
# Ugg slippers, dressing gowns, gin gifts, Hotel Chocolat/Lindt, Ring vs Blink, Fire TV vs Roku) + 2 ChatGPT-queue rebuilds
# (garmin-deals-uk, home-security-deals-uk). No browser this run: every price is read from data/amz-prices.json and
# must be dated 8 Dec 2026 (script aborts otherwise). Text uses live {{p:ASIN}} tokens.
import json,sys
TODAY="2026-12-08"
L={}
for k,v in json.load(open("data/amz-prices.json")).items():
    a=v.get("asin")
    if a and v.get("at","")[:10]==TODAY: L.setdefault(a,v["p"])
def price(a):
    if a not in L: sys.exit(f"no {TODAY} price for {a}")
    return L[a]
T="Amazon price refreshed every morning."
A=lambda a:f"https://www.amazon.co.uk/dp/{a}"
P=lambda a:"{{p:"+a+"}}"
def page(slug,title,seo,desc,short,buy,faqs,see,deals,tags=("christmas",),date=TODAY,extra=""):
    ds=[{"name":n,"retailer":"Amazon","price":price(a),"url":A(a),"verdict":v,"verdictLevel":l,"note":f"{note} {T}"} for (n,a,v,l,note) in deals]
    body=(extra+"\n\n" if extra else "")+"## Which to buy\n\n"+"\n".join(f"- {b}" for b in buy)+"\n\n"+"\n\n".join(f"### {q}\n\n{a}" for q,a in faqs)+"\n\nSee also: "+", ".join(f"[{t}](/guides/{s}/)" for t,s in see)+"."
    p={"type":"guide","date":date,"updated":TODAY,"slug":slug,"tags":list(tags),"title":title,"seoTitle":seo,"description":desc,
       "intro":f"**Short answer (checked {{{{checked}}}}): {short}**\n\nAmazon prices on each card refresh every morning.","body":body,"deals":ds}
    json.dump(p,open(f"content/posts/guide-{slug}.json","w"),indent=2,ensure_ascii=False)
    print(slug,len(ds))

page("trending-toys-christmas-2026-uk","Trending toys for Christmas 2026 UK: the ones everyone wants",
 "Trending Toys Christmas 2026 UK: Pokémon, Toniebox, Jellycat & More (Amazon Prices Today)",
 "The toys topping UK Christmas 2026 lists (Which?, Argos, John Lewis, Amazon): Pokémon tins, Toniebox 2, Jellycat Bartholomew Bear, Hot Wheels Mario Kart, Paw Patrol, LEGO Minecraft. Amazon prices checked every morning.",
 f"the trending toys this Christmas are Pokémon (the Mega Gengar tin is {P('B0GWK631XY')}), the Toniebox 2 (Pikachu starter set {P('B0H9Z4K785')}), the Jellycat Bartholomew Bear ({P('B0CM9Z77YS')}) and Hot Wheels Mario Kart Rainbow Road ({P('B08V579PXJ')}).",
 ["**Pokémon fan:** Mega Gengar ex tin (4 booster packs) or a 12-inch Gengar plush.","**Under-6s:** Toniebox 2 starter set, Paw Patrol Lookout Tower, Bluey Hide and Seek.","**Cuddly:** Jellycat Bartholomew Bear, Disney Stitch plush, Squishmallows.","**Cars and tracks:** Hot Wheels Mario Kart Rainbow Road.","**Builders:** LEGO Minecraft Wither Battle."],
 [("What is the most popular toy for Christmas 2026?","Pokémon tops almost every UK list this year (cards, plush and the Switch 2 game), alongside the Toniebox 2, Jellycat, K-Pop Demon Hunters dolls, LEGO Smart Play and Toy Story 5 toys."),
  ("Will these toys sell out?","The most-wanted ones often go out of stock in mid-December. Amazon's last Prime order dates for Christmas are usually around 22–23 December; buy earlier for big toys."),
  ("Where are trending toys cheapest?","Amazon is usually at or near the lowest price on these; each card shows today's Amazon price.")],
 [("Pokémon gifts","pokemon-gifts-uk"),("Toniebox 2 deals","toniebox-2-deals-uk"),("Hot Wheels deals","hot-wheels-deals-uk"),("Hamleys top toys","hamleys-top-toys-christmas-2026")],
 [("Pokémon TCG Mega Moonlit Tin: Mega Gengar ex","B0GWK631XY","Pokémon","great","4 booster packs and a foil promo."),
  ("tonies Toniebox 2 starter set with Pikachu","B0H9Z4K785","Under-6s","great","Screen-free audio player for little ones."),
  ("Jellycat Medium Bartholomew Bear","B0CM9Z77YS","Cuddly","good","On John Lewis's and Which?'s trending lists."),
  ("Hot Wheels Mario Kart Rainbow Road Raceway","B08V579PXJ","Big present","good","8-foot track with lights and sounds."),
  ("Paw Patrol Lookout Tower playset","B0DQBPTSJ9","Paw Patrol","good","20-inch tower with two Chase figures."),
  ("LEGO Minecraft Wither Battle 21590","B0FPXCCCPT","Builders","good","Ages 8+."),
  ("Pokémon Gengar 12-inch plush","B0CTTWT8BT","Under £20","great","Official plush."),
  ("Disney Store Stitch soft toy, 38cm","B0B5FH8TSJ","Stitch fans","good","Official Disney Store plush."),
  ("Bluey Hide and Seek electronic game","B0DBXM87ZF","Under £15","great","Interactive Bluey figure."),
  ("Squishmallows 12-inch Marcelina","B0GTQ55CY4","Stocking","good","Collectable plush.")],("christmas","kids"))

page("pokemon-gifts-uk","Pokémon gifts UK 2026: cards, plush, games and Toniebox",
 "Pokémon Gifts UK 2026: Tins, Elite Trainer Boxes, Plush & Legends Z-A (Prices Today)",
 "The best Pokémon gifts on Amazon UK for Christmas 2026: Mega Gengar tin, 30th Celebration Elite Trainer Box, Prismatic Evolutions booster bundle, Gengar plush, Pokémon Legends: Z-A for Switch 2 and the Pikachu Toniebox.",
 f"the best-value Pokémon gift is the Mega Gengar ex tin ({P('B0GWK631XY')}); for a bigger present, the 30th Celebration Elite Trainer Box is {P('B0H8SV3WJ8')} and Pokémon Legends: Z-A for Switch 2 is {P('B0FBMC37JM')}.",
 ["**Card collector, under £25:** Mega Gengar tin or Prismatic Evolutions booster bundle.","**Big card present:** 30th Celebration Elite Trainer Box.","**Switch 2 owner:** Pokémon Legends: Z-A.","**Little fan:** Gengar plush or the Pikachu Toniebox starter set."],
 [("What's the best Pokémon gift for a 10 year old?","An Elite Trainer Box (9 booster packs, sleeves, dice) is the classic; a tin is the cheaper version."),
  ("Is the Mega Evolution Chaos Rising Elite Trainer Box worth £130+?","No: that's a Pokémon Center exclusive at a marketplace mark-up. The 30th Celebration box is far better value."),
  ("Are Pokémon cards cheaper on Amazon?","Sold-by-Amazon listings are usually at RRP; avoid third-party sellers charging well above it.")],
 [("Pokémon Elite Trainer Box deals","pokemon-elite-trainer-box-deals-uk"),("Pokémon TCG deals","pokemon-tcg-black-friday-deals-2026"),("trending toys 2026","trending-toys-christmas-2026-uk")],
 [("Pokémon TCG Mega Moonlit Tin: Mega Gengar ex","B0GWK631XY","Best value","great","4 boosters + foil promo."),
  ("Pokémon TCG 30th Celebration Elite Trainer Box","B0H8SV3WJ8","Big present","great","9 boosters and a full-art promo."),
  ("Pokémon Prismatic Evolutions booster bundle (6 packs)","B0DN98RVZM","Collector","good","Six packs of the most-wanted set."),
  ("Pokémon booster pack gift bundle (3 packs)","B0DK5L81LQ","Stocking","good","Assorted sets."),
  ("Pokémon Legends: Z-A, Switch 2 Edition","B0FBMC37JM","Switch 2","good","The new Pokémon game."),
  ("Pokémon Gengar 12-inch plush","B0CTTWT8BT","Plush","great","Official."),
  ("Toniebox 2 starter set with Pikachu","B0H9Z4K785","Under-6s","good","Audio player with Pikachu Tonie.")],("christmas","kids","gaming"))

page("toniebox-2-deals-uk","Toniebox 2 deals UK: starter set prices today",
 "Toniebox 2 Deals UK Today: Starter Set Prices on Amazon (Christmas 2026)",
 "Toniebox 2 starter set prices on Amazon UK today: the Pikachu and Bluey bundles, what's in the box, and whether to buy now or wait.",
 f"the cheapest Toniebox 2 starter set on Amazon today is the Pikachu bundle at {P('B0H9Z4K785')}; the Bluey Sky Blue set is {P('B0HBCWBZ28')}.",
 ["**Cheapest:** Toniebox 2 starter set with Pokémon Pikachu.","**Bluey fan:** Toniebox 2 Sky Blue starter set with Bluey."],
 [("What age is the Toniebox 2 for?","Tonies say 3+; it's screen-free, you squeeze its ears to change the volume and tap it to skip."),
  ("Do old Tonies work with the Toniebox 2?","Yes, existing Tonies figures play on the Toniebox 2."),
  ("Is the Toniebox 2 on Argos's top toys list?","Yes, the Toniebox (Lite) is in Argos's top 20 toys for Christmas 2026.")],
 [("best toys for 3 year olds","best-toys-for-3-year-olds-2026"),("trending toys 2026","trending-toys-christmas-2026-uk"),("Pokémon gifts","pokemon-gifts-uk")],
 [("tonies Toniebox 2 starter set with Pokémon Pikachu","B0H9Z4K785","Best price","great","Box, charger and Pikachu Tonie."),
  ("Toniebox 2 Sky Blue starter set with Bluey","B0HBCWBZ28","Bluey","good","Box, charger and Bluey Tonie.")],("christmas","kids"))

page("hot-wheels-deals-uk","Hot Wheels deals UK 2026: tracks, playsets and Mario Kart",
 "Hot Wheels Deals UK Today: Mario Kart Rainbow Road, City Sets & Monster Trucks (Amazon)",
 "Hot Wheels deals on Amazon UK, checked every morning: Mario Kart Rainbow Road Raceway, City Dragon Transporter, Monster Trucks multipack, Stunt Box track and Super Fire Station.",
 f"the cheapest Hot Wheels playset on Amazon today is the City Super Fire Station ({P('B0FHJ86L4D')}); the big present is Mario Kart Rainbow Road Raceway at {P('B08V579PXJ')}.",
 ["**Big present:** Mario Kart Rainbow Road Raceway.","**Ages 4+ playset:** City Dual Dragon Transporter.","**Collector:** Monster Trucks Trophy Champions multipack.","**Under £15:** City Super Fire Station.","**Portable:** Unlimited Fuel Can Stunt Box."],
 [("What's the best Hot Wheels set for a 5 year old?","A City playset (fire station or dragon transporter) connects to other City sets and is easy to use."),
  ("Are Hot Wheels cheaper on Amazon?","Amazon usually matches or beats Argos and Smyths on Hot Wheels; each card shows today's price.")],
 [("best toys for 5 year olds","best-toys-for-5-year-olds-2026"),("trending toys 2026","trending-toys-christmas-2026-uk"),("Christmas gifts for kids under £20","christmas-gifts-for-kids-under-20")],
 [("Hot Wheels Mario Kart Rainbow Road Raceway","B08V579PXJ","Big present","good","8-foot track with lights and sounds."),
  ("Hot Wheels City Ultimate Dual Dragon Transporter","B0DQY6WXQK","Playset","good","Two dragons and two cars."),
  ("Hot Wheels Monster Trucks Trophy Champions multipack","B0DS3P54M5","Collector","good","1:64 monster trucks."),
  ("Hot Wheels Unlimited Fuel Can Stunt Box","B09BW4241F","Portable","good","Track set that packs into a can."),
  ("Hot Wheels City Super Fire Station Rescue","B0FHJ86L4D","Under £15","great","Fire station and truck.")],("christmas","kids"))

page("barbie-dreamhouse-deals-uk","Barbie Dreamhouse deals UK 2026",
 "Barbie Dreamhouse Deals UK Today: Price on Amazon + Cheaper Barbie Gifts",
 "Barbie Dreamhouse price on Amazon UK today, plus cheaper Barbie gifts: fashion dolls and the MEGA Barbie Dream Camper.",
 f"the Barbie Dreamhouse is {P('B0FXYDLXXG')} on Amazon today; for a smaller Barbie gift, a fashion doll is {P('B0BRSH5YJG')}.",
 ["**Big present:** Barbie Dreamhouse (2 pools, 2 slides, lift).","**Builder:** MEGA Barbie Dream Camper (580 pieces).","**Stocking:** Barbie fashion doll."],
 [("Is the Barbie Dreamhouse worth it?","It's the biggest Barbie gift (2 pools, 2 slides, a lift and 9 play areas) and lasts years; it needs a fair bit of floor space."),
  ("Will the Dreamhouse be cheaper on Boxing Day?","It sometimes drops after Christmas, but stock runs low in mid-December.")],
 [("best gifts for 6 year old girls","best-gifts-for-6-year-old-girls-2026"),("trending toys 2026","trending-toys-christmas-2026-uk"),("best toys for 5 year olds","best-toys-for-5-year-olds-2026")],
 [("Barbie Dreamhouse","B0FXYDLXXG","Big present","good","2 pools, 2 slides, lift, 9 play areas."),
  ("MEGA Barbie Dream Camper Adventure","B0BBST62Y1","Builder","good","580-piece building set."),
  ("Barbie fashion doll (beach)","B0BRSH5YJG","Stocking","good","Doll with accessories.")],("christmas","kids"))

page("nerf-deals-uk","Nerf deals UK 2026: best Nerf blasters today",
 "Nerf Deals UK Today: Elite 2.0, Loadout & Eaglepoint (Amazon Prices)",
 "Nerf blaster deals on Amazon UK, checked every morning: Elite 2.0 Ranger PD-5, Elite 2.0 Eaglepoint RD-8 and Loadout Zerostriker.",
 f"the best cheap Nerf on Amazon today is the Elite 2.0 Ranger PD-5 ({P('B09D7CWQ3R')}); the Eaglepoint RD-8 with scope is {P('B09B171QW7')}.",
 ["**Under £25:** Elite 2.0 Ranger PD-5.","**Older kids:** Elite 2.0 Eaglepoint RD-8 (16 darts, scope).","**Customisable:** Loadout Arctic Zerostriker."],
 [("What age is Nerf for?","Most Elite blasters are 8+."),("Do Nerf darts fit all blasters?","Elite darts fit Elite blasters; Rival and Mega use different ammo.")],
 [("best toys for 8 year olds","best-toys-for-8-year-olds-2026"),("gifts for teenage boys","gifts-for-teenage-boys-2026"),("best gifts for 10 year olds","best-gifts-for-10-year-olds-2026")],
 [("Nerf Elite 2.0 Ranger PD-5","B09D7CWQ3R","Under £25","great","5-barrel blaster with 10 darts."),
  ("Nerf Elite 2.0 Eaglepoint RD-8","B09B171QW7","Older kids","good","16 darts, scope and bipod."),
  ("Nerf Loadout Arctic Zerostriker","B0DPRL2YPB","Customisable","good","4 attachments.")],("christmas","kids"))

page("lego-technic-deals-uk","LEGO Technic deals UK 2026: supercars from £40",
 "LEGO Technic Deals UK Today: Bugatti, Lamborghini, Ferrari F1 & McLaren P1 (Amazon)",
 "LEGO Technic car deals on Amazon UK, checked every morning: Bugatti Chiron Pur Sport 42222, Lamborghini Huracán 42161, Ferrari SF-24 F1 42207, McLaren P1 42172.",
 f"the best LEGO Technic deal under £50 is the Bugatti Chiron Pur Sport 42222 ({P('B0FPXDNXZH')}); for adults, the Ferrari SF-24 F1 car is {P('B0DHSCYDL2')}.",
 ["**Kids 9+, under £50:** Bugatti 42222 or Lamborghini Huracán 42161.","**F1 fan:** Ferrari SF-24 42207.","**Big build:** McLaren P1 42172 (3,800+ pieces)."],
 [("Which LEGO Technic car is best for adults?","The McLaren P1 is the showpiece; the Ferrari SF-24 is the best F1 model for under £150."),
  ("Is LEGO Technic hard?","The small cars are fine from 9; the big 18+ sets take 10+ hours.")],
 [("LEGO gifts for adults","lego-gifts-for-adults-uk"),("LEGO deals","lego-black-friday-deals-2026"),("LEGO Star Wars deals","lego-star-wars-deals-uk")],
 [("LEGO Technic Bugatti Chiron Pur Sport 42222","B0FPXDNXZH","Under £50","great","Ages 9+."),
  ("LEGO Technic Lamborghini Huracán Tecnica 42161","B0BV7CKX2Q","Under £50","great","Ages 9+."),
  ("LEGO Technic Ferrari SF-24 F1 Car 42207","B0DHSCYDL2","F1 fan","good","Adult collector set."),
  ("LEGO Technic McLaren P1 42172","B0CWH3TBGB","Big build","good","1:8 scale showpiece.")],("christmas","lego"))

page("lego-minecraft-deals-uk","LEGO Minecraft deals UK 2026",
 "LEGO Minecraft Deals UK Today: Sets From £13 (Amazon Prices Checked Daily)",
 "LEGO Minecraft deals on Amazon UK: Chicken Farm 21585, Wither Battle 21590, Pillager Outpost 21278 and the Crafting Box, plus Minecraft for Switch and PS5.",
 f"the cheapest LEGO Minecraft set on Amazon today is the Chicken Farm 21585 ({P('B0FPXDBPSZ')}); the best mid-price set is the Wither Battle 21590 ({P('B0FPXCCCPT')}).",
 ["**Stocking:** Chicken Farm 21585.","**Main present:** Wither Battle 21590 or Pillager Outpost 21278.","**Game instead:** Minecraft for Switch or PS5."],
 [("What age is LEGO Minecraft for?","Most sets are 7+ or 8+."),("Which Minecraft game should I buy?","Get the version for the console they own; Minecraft is the same game on Switch, PS5 and Xbox.")],
 [("best toys for 8 year olds","best-toys-for-8-year-olds-2026"),("gifts for gamers","gifts-for-gamers-uk"),("LEGO deals","lego-black-friday-deals-2026")],
 [("LEGO Minecraft Chicken Farm 21585","B0FPXDBPSZ","Stocking","great","Ages 7+."),
  ("LEGO Minecraft Wither Battle 21590","B0FPXCCCPT","Main present","good","Ages 8+."),
  ("LEGO Minecraft Pillager Outpost and Ravager 21278","B0DWDX1TWR","Bigger set","good","Ages 9+."),
  ("Minecraft (Nintendo Switch)","B07DG77KPX","Switch","great","Physical copy."),
  ("Minecraft (PS5, disc)","B0DCPC2N86","PS5","good","Disc version.")],("christmas","lego","kids"))

page("paw-patrol-toys-deals-uk","Paw Patrol toys deals UK 2026",
 "Paw Patrol Toys Deals UK Today: Lookout Tower, Vehicles & Games (Amazon)",
 "Paw Patrol toy deals on Amazon UK, checked every morning: Lookout Tower, Mighty Lookout Tower, Marshall's Fire Engine, Zuma's Hovercraft and Hedbanz Junior.",
 f"the best Paw Patrol present on Amazon today is the Lookout Tower playset ({P('B0DQBPTSJ9')}); for a stocking, a vehicle and figure is {P('B0DCBYRHSZ')}.",
 ["**Main present:** Lookout Tower (20-inch).","**Huge present:** Mighty Lookout Tower with 4 bonus figures.","**Under £20:** Marshall's Rescue Wheels fire engine, Hedbanz Junior.","**Stocking:** a single vehicle with figure."],
 [("What age is Paw Patrol for?","Most toys are 3+."),("Lookout Tower or Mighty Lookout Tower?","The standard tower is half the price and plenty for most 3–5 year olds.")],
 [("best toys for 3 year olds","best-toys-for-3-year-olds-2026"),("best gifts for 2 year olds","best-gifts-for-2-year-olds-2026"),("trending toys 2026","trending-toys-christmas-2026-uk")],
 [("Paw Patrol Lookout Tower playset","B0DQBPTSJ9","Main present","good","Two Chase figures included."),
  ("Paw Patrol Mighty Lookout Tower","B08W5DGL1V","Huge present","good","4 bonus figures."),
  ("Paw Patrol Rescue Wheels Marshall's Fire Engine","B0CSP38R6T","Under £20","great","Launches projectiles."),
  ("Hedbanz Junior Paw Patrol game","B097PHYGZ2","Game","good","Picture guessing game."),
  ("Paw Patrol Zuma's Hovercraft with figure","B0DCBYRHSZ","Stocking","great","Vehicle plus figure.")],("christmas","kids"))

page("fitbit-deals-uk","Fitbit deals UK 2026: Charge 6, Inspire 3, Versa 4, Fitbit Air",
 "Fitbit Deals UK Today: Charge 6, Inspire 3, Versa 4 & Fitbit Air (Amazon Prices)",
 "Fitbit deals on Amazon UK, checked every morning: Inspire 3, Charge 6, Fitbit Air (screenless) and Versa 4, with which to buy.",
 f"the best Fitbit for most people is the Charge 6 at {P('B0CHN2F11G')} on Amazon; the cheapest is the Inspire 3 at {P('B0B6WRPS2L')}.",
 ["**Cheapest:** Inspire 3.","**Best overall:** Charge 6 (built-in GPS, heart rate, Google Wallet).","**No screen:** Fitbit Air.","**Smartwatch:** Versa 4."],
 [("Which Fitbit is best?","The Charge 6 for most people: GPS, accurate heart rate and a week of battery."),
  ("Fitbit or Garmin?","Fitbit is simpler and cheaper; Garmin is better for runners and doesn't need a subscription for its data. See our Fitbit vs Garmin guide."),
  ("Do Fitbits need a subscription?","No, but Premium (now Google Health) unlocks extra insights; most models include a few months free.")],
 [("Fitbit vs Garmin","fitbit-vs-garmin-uk"),("fitness tracker deals","fitness-tracker-deals-uk"),("Garmin deals","garmin-deals-uk")],
 [("Fitbit Inspire 3","B0B6WRPS2L","Cheapest","good","Slim tracker, 10-day battery."),
  ("Fitbit Charge 6","B0CHN2F11G","Best overall","great","GPS, heart rate, Google Wallet."),
  ("Fitbit Air (screenless)","B0GHSNQKXX","No screen","good","Screenless band."),
  ("Fitbit Versa 4","B0B6WRPZCM","Smartwatch","good","Built-in GPS, 6-day battery.")],("tech","christmas"))

page("fitbit-vs-garmin-uk","Fitbit vs Garmin UK 2026: which to buy",
 "Fitbit vs Garmin UK 2026: Which Should You Buy? (Prices Today)",
 "Fitbit or Garmin? Today's Amazon UK prices on Charge 6, Versa 4, Forerunner 165 and Vivoactive 6, and the honest differences.",
 f"buy a Fitbit Charge 6 ({P('B0CHN2F11G')}) for simple everyday tracking; buy a Garmin Forerunner 165 ({P('B0CT3SGHXL')}) if they run or train seriously.",
 ["**Everyday steps, sleep, heart rate:** Fitbit Charge 6.","**Smartwatch feel on a budget:** Fitbit Versa 4.","**Runners:** Garmin Forerunner 165.","**Gym and all-round health:** Garmin Vivoactive 6."],
 [("Is Garmin more accurate than Fitbit?","For GPS and running metrics, yes. For steps and sleep they're close."),
  ("Which has better battery?","Garmin: a Forerunner 165 runs up to 11 days; most Fitbits manage 6–10."),
  ("Which needs a subscription?","Neither does. Fitbit's extra insights need Premium; Garmin Connect is free.")],
 [("Fitbit deals","fitbit-deals-uk"),("Garmin deals","garmin-deals-uk"),("gifts for runners","gifts-for-runners-uk")],
 [("Fitbit Charge 6","B0CHN2F11G","Everyday","great","GPS, heart rate, Google Wallet."),
  ("Fitbit Versa 4","B0B6WRPZCM","Fitbit watch","good","Built-in GPS."),
  ("Garmin Forerunner 165","B0CT3SGHXL","Runners","great","AMOLED GPS running watch."),
  ("Garmin Vivoactive 6 (42mm)","B0FHBYJCS9","All-round","good","Gym and health tracking.")],("tech",))

page("ugg-slippers-deals-uk","Ugg slippers deals UK 2026 (and cheaper slippers)",
 "Ugg Slippers Deals UK Today: Tasman & Scuffette Prices on Amazon (+ Cheaper Picks)",
 "Ugg slippers on Amazon UK today: Tasman II and Scuffette II prices, plus cheaper slippers (totes) and sherpa slipper socks for stockings.",
 f"the Ugg Scuffette II is {P('B082HJ2NQN')} and the Tasman II {P('B0G7KM4YTH')} on Amazon today; for a cheaper gift, totes moccasin slippers are {P('B0HLLBBDWC')}.",
 ["**Her:** Ugg Scuffette II.","**Him or unisex:** Ugg Tasman II.","**Under £30:** totes moccasin slippers.","**Stocking:** sherpa-lined slipper socks."],
 [("Do Ugg slippers come up small?","Ugg suggests sizing down if you're between sizes; check the size chart on each listing."),
  ("Are Amazon Uggs genuine?","Buy listings sold by Amazon or Ugg's official store, not unknown third parties.")],
 [("Christmas gifts for women","christmas-gifts-for-women-2026"),("stocking fillers for women","stocking-fillers-for-women"),("dressing gown deals","dressing-gown-deals-uk")],
 [("UGG Women's Scuffette II slipper","B082HJ2NQN","Her","good","Sheepskin slip-on."),
  ("UGG Tasman II slipper","B0G7KM4YTH","Unisex","good","The suede slipper-shoe."),
  ("totes toasties men's moccasin slipper","B0HLLBBDWC","Under £30","great","Fleece-lined moccasins."),
  ("CityComfort sherpa slipper socks","B0BLJ34HZ4","Stocking","great","Grippy soles.")],("christmas","fashion"))

page("dressing-gown-deals-uk","Dressing gown deals UK 2026: men's and women's",
 "Dressing Gown Deals UK Today: Men's & Women's Fleece Gowns Under £20 (Amazon)",
 "Cosy dressing gowns on Amazon UK under £20, checked every morning: Michael Paul men's hooded gowns, OHS and Brentfords women's fleece gowns.",
 f"the best cheap women's dressing gown on Amazon today is the OHS braided fleece gown ({P('B0DM2QFKDM')}); for men, the Michael Paul hooded fleece gown is {P('B08P3GFXXQ')}.",
 ["**Women:** OHS braided fleece or Brentfords teddy gown.","**Men:** Michael Paul hooded fleece or snuggle gown."],
 [("What's the warmest type of dressing gown?","Thick fleece or teddy (sherpa) with a hood."),("Is a dressing gown a good Christmas present?","Yes: it's one of the most-searched gifts in December and easy to get right on size (S/M/L).")],
 [("Ugg slippers deals","ugg-slippers-deals-uk"),("Christmas gifts for mum","christmas-gifts-for-mum-2026"),("Christmas gifts for dad","christmas-gifts-for-dad-2026")],
 [("OHS women's braided fleece hooded dressing gown","B0DM2QFKDM","Women","great","Cream fleece."),
  ("Brentfords women's teddy marl dressing gown","B0CKNVNDMR","Women","good","Hooded teddy fleece."),
  ("Michael Paul men's hooded fleece dressing gown","B08P3GFXXQ","Men","great","Soft fleece."),
  ("Michael Paul men's snuggle hooded dressing gown","B0FM8G8X3V","Men","good","Extra-thick.")],("christmas","home"))

page("gin-gifts-uk","Gin gifts UK 2026: best gin deals on Amazon",
 "Gin Gifts UK 2026: Gordon's, Tanqueray, Sipsmith & Silent Pool (Amazon Prices Today)",
 "Gin gifts on Amazon UK, prices checked every morning: Gordon's 1L, Tanqueray 1L, Whitley Neill 1L, Sipsmith, Silent Pool and a 4-gin tasting set.",
 f"the best-value gin on Amazon today is Gordon's 1 litre ({P('B01HZ6YAUW')}); for a nicer gift, Silent Pool is {P('B00WWTY3K0')} and a 4-gin tasting set {P('B0G2STCHNJ')}.",
 ["**Best value:** Gordon's or Tanqueray 1L.","**Nicer bottle:** Silent Pool or Sipsmith.","**Try-them-all gift:** Ben Lomond 4-gin tasting set."],
 [("What's a good gin gift under £25?","Sipsmith, Whitley Neill 1L or a tasting set."),("Can you buy alcohol on Amazon UK?","Yes, for over-18s; someone 18+ must accept delivery.")],
 [("whisky gifts","whisky-gifts-uk"),("Christmas drinks deals","christmas-drinks-deals-uk"),("Christmas hampers","christmas-hampers-2026")],
 [("Gordon's Special Dry London Gin, 1L","B01HZ6YAUW","Best value","great","Big bottle."),
  ("Tanqueray London Dry Gin, 1L","B005RYHCUU","Classic","great","Big bottle."),
  ("Whitley Neill London Dry Gin, 1L","B0CYCFNWW6","Value","good","Big bottle."),
  ("Sipsmith Origin 1639 Gin, 70cl","B0DFYNPT13","Gift","good","Limited edition."),
  ("Silent Pool Gin, 70cl","B00WWTY3K0","Premium","good","Surrey gin in a gift-worthy bottle."),
  ("Ben Lomond gin tasting set, 4 x 5cl","B0G2STCHNJ","Tasting set","good","Four Scottish gins.")],("christmas","food"))

page("luxury-chocolate-gifts-uk","Luxury chocolate gifts UK 2026: Hotel Chocolat, Lindt and more",
 "Luxury Chocolate Gifts UK 2026: Hotel Chocolat, Lindt & the Velvetiser (Amazon Prices)",
 "Chocolate gifts on Amazon UK, checked every morning: Hotel Chocolat Everything box, Velvetiser, Lindt Lindor 600g, Lindt Excellence selection.",
 f"the best chocolate gift on Amazon today is the Hotel Chocolat Everything box ({P('B0GH8M6471')}); the Velvetiser hot chocolate machine is {P('B0FKNGS62F')}, and a 600g Lindor box {P('B0CFTYNC77')}.",
 ["**Under £25:** Hotel Chocolat Everything box or Lindor 600g.","**Big present:** Hotel Chocolat Velvetiser.","**Dark chocolate fan:** Lindt Excellence selection.","**Stocking:** Lindor 200g box."],
 [("Is Hotel Chocolat cheaper on Amazon?","Sometimes; the card shows today's Amazon price."),("Is the Velvetiser worth it?","If they drink hot chocolate most days, yes: it makes café-style hot chocolate in 2.5 minutes.")],
 [("Christmas chocolate deals","christmas-chocolate-deals-uk"),("Christmas hampers","christmas-hampers-2026"),("gifts for women who have everything","gifts-for-women-who-have-everything-uk")],
 [("Hotel Chocolat Everything gift box (18 pieces)","B0GH8M6471","Under £25","great","Assorted selection."),
  ("Hotel Chocolat Velvetiser (Pebble)","B0FKNGS62F","Big present","good","Hot chocolate machine."),
  ("Lindt Lindor Silver Assorted Truffles, 600g","B0CFTYNC77","Big box","great","Assorted truffles."),
  ("Lindt Excellence Discovery Selection (5 x 100g)","B0796BVNPD","Dark","good","Five bars."),
  ("Lindt Lindor milk truffles, 200g","B00NW479QO","Stocking","great","Classic gift box.")],("christmas","food"))

page("ring-vs-blink-uk","Ring vs Blink UK 2026: which to buy",
 "Ring vs Blink UK 2026: Which Doorbell & Camera Should You Buy? (Prices Today)",
 "Ring or Blink? Today's Amazon UK prices on Ring Battery Doorbell 2K, Ring Indoor Cam, Blink Mini 2K+ and Blink Outdoor 4, and the real difference: subscriptions.",
 f"buy Ring for the best video doorbell (Battery Doorbell 2K, {P('B0FHJ91JY5')}); buy Blink if you want cameras without a monthly plan (Outdoor 4 bundle, {P('B0FTSRCZ38')}).",
 ["**Doorbell:** Ring Battery Video Doorbell 2K.","**Doorbell wiring already:** Ring Wired Doorbell 2K.","**Cameras, no subscription:** Blink Outdoor 4 (saves clips to a USB stick via the Sync Module).","**Indoor:** Blink Mini 2K+ or Ring Indoor Camera 2-pack."],
 [("What's the difference between Ring and Blink?","Both are Amazon brands. Ring has better doorbells and more features; Blink cameras run for up to two years on AA batteries and can store clips locally without a plan."),
  ("Do I need a subscription?","Ring needs a paid plan to save and replay video. Blink can save clips locally via the Sync Module with a USB stick."),
  ("Do Ring and Blink work with Alexa?","Yes, both show live view on Echo Show.")],
 [("Ring doorbell deals","ring-doorbell-black-friday-deals-2026"),("home security deals","home-security-deals-uk"),("Echo Show deals","echo-show-deals-uk")],
 [("Ring Battery Video Doorbell 2K","B0FHJ91JY5","Best doorbell","good","No wiring needed."),
  ("Ring Wired Video Doorbell 2K","B0FJJM9R3Z","Wired","good","For existing doorbell wiring."),
  ("Ring Indoor Camera (2nd gen), 2-pack","B0C22B3M2J","Indoor","great","Two cameras."),
  ("Blink Mini 2K+ indoor camera","B0F3BQK4R4","Blink indoor","good","Plug-in camera."),
  ("Blink Outdoor 4 + free Blink Mini 2K+","B0FTSRCZ38","No subscription","good","Sync Module Core included.")],("tech","home"))

page("fire-tv-stick-vs-roku-uk","Fire TV Stick vs Roku UK 2026: which streaming stick?",
 "Fire TV Stick vs Roku UK 2026: Which Should You Buy? (Prices Today)",
 "Fire TV Stick or Roku Streaming Stick 4K? Today's Amazon UK prices and the real differences: menus, Alexa, apps and Wi-Fi.",
 f"the Roku Streaming Stick 4K ({P('B09HMN88PC')}) is the cheapest 4K stick on Amazon today and has the simplest menus; buy the Fire TV Stick 4K Plus ({P('B0F7ZFCZNL')}) if you use Alexa or want Wi-Fi 6.",
 ["**Cheapest 4K:** Roku Streaming Stick 4K.","**Alexa home:** Fire TV Stick 4K Plus.","**Best Fire TV:** Fire TV Stick 4K Max (Wi-Fi 6E)."],
 [("Is Roku better than Fire TV Stick?","Roku's menus are simpler and less ad-heavy; Fire TV is faster with Alexa and Prime Video built in. Both have Netflix, iPlayer, ITVX, Disney+ and Prime Video."),
  ("Do I need a 4K stick?","Only if your TV is 4K; most TVs bought since 2018 are.")],
 [("Fire TV Stick deals","fire-tv-stick-deals-uk"),("soundbar deals","soundbar-deals-uk"),("OLED TV deals","oled-tv-deals-uk")],
 [("Roku Streaming Stick 4K","B09HMN88PC","Cheapest 4K","great","HDR, Dolby Vision."),
  ("Amazon Fire TV Stick 4K Plus","B0F7ZFCZNL","Alexa","good","Wi-Fi 6, Dolby Vision/Atmos."),
  ("Amazon Fire TV Stick 4K Max","B0CW4BT33G","Best Fire TV","good","Wi-Fi 6E.")],("tech",))

# ---- ChatGPT queue rebuilds (2) ----
page("garmin-deals-uk","Garmin deals UK today: Forerunner, Venu, Instinct and fēnix prices",
 "Garmin Deals UK Today: Forerunner 165 £{0}, Vivoactive 6, Venu 4 & fēnix 8 (Amazon)".replace("£{0}","{{p:B0CT3SGHXL}}"),
 "Garmin prices on Amazon UK, checked every morning: Forerunner 165, Forerunner 70, Vivoactive 6, Instinct E/3, Forerunner 265, Venu 4, fēnix 8 and HRM 600.",
 f"the best Garmin deal for most people is the Forerunner 165 at {P('B0CT3SGHXL')} on Amazon; for gym and health tracking get the Vivoactive 6 ({P('B0FHBYJCS9')}), and the fēnix 8 47mm is {P('B0DC6ZD31R')}.",
 ["**First running watch:** Forerunner 165.","**Gym and all-round:** Vivoactive 6.","**Rugged, long battery:** Instinct E (40mm) or Instinct 3 AMOLED.","**Serious runner:** Forerunner 265.","**Premium smartwatch:** Venu 4.","**Adventure:** fēnix 8.","**Add-on:** HRM 600 chest strap."],
 [("What is the best Garmin deal right now?","The Forerunner 165: Garmin's training tools and an AMOLED screen at the lowest price in the range."),
  ("Will Garmin be cheaper on Boxing Day?","Garmin is usually cut in the Boxing Day and January sales, but the Forerunner 165 is already near its lowest. If it's a Christmas present, buy now."),
  ("Is Garmin worth it over a Fitbit?","For running, GPS accuracy and battery, yes. See Fitbit vs Garmin.")],
 [("Fitbit vs Garmin","fitbit-vs-garmin-uk"),("gifts for runners","gifts-for-runners-uk"),("smartwatch deals","smartwatch-deals-uk")],
 [("Garmin Forerunner 165","B0CT3SGHXL","Best value","great","AMOLED GPS running watch."),
  ("Garmin Vivoactive 6 (42mm)","B0FHBYJCS9","All-round","great","Gym, health and GPS."),
  ("Garmin Forerunner 70 (43mm)","B0H1FBRQD9","New","good","Lightweight AMOLED."),
  ("Garmin Instinct E (40mm)","B0DSC72873","Rugged","good","Long battery, tough case."),
  ("Garmin Instinct 3 AMOLED (45mm)","B0DSC8JF59","Rugged AMOLED","good","Built-in torch."),
  ("Garmin Forerunner 265 (46mm)","B0BS1T9J4Y","Serious runner","good","Training readiness, HRV."),
  ("Garmin Venu 4 (45mm)","B0FRG18TLS","Premium","good","Health-first smartwatch."),
  ("Garmin fēnix 8 AMOLED (47mm)","B0DC6ZD31R","Adventure","good","Premium multisport."),
  ("Garmin HRM 600 heart rate strap","B0F7ZGDDCX","Add-on","good","Running dynamics.")],("tech","christmas"),date="2026-11-26")

page("home-security-deals-uk","Home security deals UK today: Ring and Blink prices",
 "Home Security Deals UK Today: Ring Doorbell 2K {{p:B0FHJ91JY5}}, Blink Outdoor 4 & Cameras (Amazon)",
 "Home security deals on Amazon UK, checked every morning: Ring Battery and Wired Doorbell 2K, Ring Indoor Camera 2-pack, Ring Pan-Tilt, Blink Outdoor 4 and Ring Alarm. Plus SimpliSafe vs Ring.",
 f"the best home security deal on Amazon today is the Ring Indoor Camera 2-pack at {P('B0C22B3M2J')}; the Ring Battery Video Doorbell 2K is {P('B0FHJ91JY5')} and the Wired Doorbell 2K {P('B0FJJM9R3Z')}.",
 ["**Doorbell, no wiring:** Ring Battery Video Doorbell 2K.","**Doorbell, wired:** Ring Wired Video Doorbell 2K.","**Indoor:** Ring Indoor Camera 2-pack or Pan-Tilt 2K.","**Outdoor, no subscription:** Blink Outdoor 4 bundle.","**Outdoor, Ring:** Outdoor Camera Battery.","**Full alarm:** Ring Alarm Pack XL."],
 [("What is the best home security deal right now?","The Ring Indoor Camera 2-pack for inside, and the Ring Battery Doorbell 2K for the front door."),
  ("Will Ring be cheaper on Boxing Day?","Ring and Blink are usually cut in Amazon's big sales; if you want it before Christmas, these are today's prices."),
  ("SimpliSafe or Ring?","SimpliSafe offers professional monitoring (a centre checks alarms). Ring is self-monitored and cheaper to buy and run. Both are DIY.")],
 [("Ring vs Blink","ring-vs-blink-uk"),("Ring doorbell deals","ring-doorbell-black-friday-deals-2026"),("smart home gifts","smart-home-gifts-uk")],
 [("Ring Indoor Camera (2nd gen), 2-pack","B0C22B3M2J","Best value","great","Two plug-in cameras."),
  ("Ring Battery Video Doorbell 2K","B0FHJ91JY5","Doorbell","good","No wiring needed."),
  ("Ring Wired Video Doorbell 2K","B0FJJM9R3Z","Wired","good","Uses existing wiring."),
  ("Ring Pan-Tilt Indoor Camera 2K","B0GZLL4THW","360° indoor","good","Auto tracking."),
  ("Ring Outdoor Camera Battery (Stick Up Cam)","B0C5QXCP7Z","Outdoor","good","Wireless."),
  ("Blink Outdoor 4 + free Blink Mini 2K+","B0FTSRCZ38","No subscription","good","Sync Module Core included."),
  ("Ring Spotlight Cam Pro Battery","B09DRCXV4C","Spotlight","good","2K with 3D motion."),
  ("Ring Alarm Pack XL with outdoor siren","B092BBK1GF","Full alarm","good","Self-monitored alarm.")],("home","tech"),date="2026-11-03")
