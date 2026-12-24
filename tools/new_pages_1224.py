# 24 Dec 08:31 review. Bing UK searches (3 months): creatine 10.7K, lego sets 8.2K, gaming laptop 8.1K, record player 6.4K, standing desk 4.8K, running shoes 4.7K,
# weighted blanket 4.1K, shoe rack 3.4K, gaming mouse 3K, pressure cooker 2.6K, desk lamp 1.8K, ice cream maker 1.7K, rowing machine 1.4K.
# Next: sofa bed 8.1K, electric scooter 5.1K, cat tree 1.7K. Rejected: Hawkins pressure cooker at £9 (implausible).
exec(open("tools/_hdr1218b.py").read())
import os, sys
NEW=[]
NEWP = {
"B08D3JDJGK":(138.04,'FLEXISPOT E1 Plus Electric Standing Desk Height Adjustable, 80kg Load, 4 Memory',"31FfapHGKBL"),
"B0DZHMPWJM":(79.99,'FEZIBO Electric Standing Desk 100 x 60 cm, Height Adjustable, Black',"41BZ0o1IHnL"),
"B0FSQFRHMV":(72.99,'VASAGLE Electric Standing Desk, Height Adjustable, 120 x 60 cm',"41aq+yNpKZL"),
"B0FSQNNDFK":(91.99,'VASAGLE Electric Standing Desk, Height Adjustable, 140 x 60 cm',"31Uuq+kIUKL"),
"B0FBVMFDV8":(84.66,'Brooks Ghost 17 Running Shoes Mens Road',"410YtJlR-VL"),
"B0G44XRKC4":(66.19,'ASICS Gel-Contend 10 Running Shoe',"317yqlQIvTL"),
"B0DHXCW57Q":(22,"adidas Men's Duramo RC2 Running Shoes","316qspPeuBL"),
"B0F9LKKLF8":(104.49,'Saucony Ride 19 Running Shoes',"31SYbqPPY+L"),
"B0GZLCPYD6":(40,'New Balance 520 Running Shoe',"319OrKR5mAL"),
"B0FBRBJMW1":(59.99,"Nike Men's Revolution 8 Easyon Road Running Shoes","31IfEsfcHoL"),
"B087X86KNH":(40.77,'Silentnight Weighted Blanket, Supersoft Grey, 6.8kg',"41Pw6uQU-KL"),
"B0DB8HMZ5P":(24.99,'Brentfords Weighted Blanket Adult 8kg Black, Double',"41sKkblybwL"),
"B0D14BYD5K":(72.99,'Sivio Weighted Blanket 7kg Grey 150x200cm, Sherpa reversible',"51AmW3+1HcL"),
"B0CJ9MJ76T":(17.99,'OHS Weighted Blanket Teddy Fleece 3kg Space Navy',"41xTwuq28SL"),
"B09H29G2TY":(20.99,'SONGMICS 10-Tier Shoe Rack, 45 x 28 x 173 cm',"41adDQftp8L"),
"B0GK9RRD3D":(32.29,'VIDA DESIGNS Altino 2 Drawer Shoe Cabinet, White & Oak',"41hBFO1PUAL"),
"B0DPHJWPPL":(14.69,'SONGMICS 4-Tier Shoe Rack, Metal, Fits 10 to 15 Pairs',"51qYgSaxh9L"),
"B0D3LSTZHV":(12.99,'Lifewit 6 Tier Over the Door Shoe Organiser',"41PURcF3RzL"),
"B01E4KGXWK":(54.99,'Tower 6L/22cm Pressure Cooker with Steamer Basket, Stainless Steel, T80244',"31m5sG-EnqL"),
"B0007U94U0":(43.32,'Prestige Pressure Cooker 6l - Classic High Dome',"31usTJQE8hL"),
"B00RHK1A8W":(75,'Tefal Secure 5 Neo Stainless Steel Pressure Cooker, 6L, Induction',"312vcdsyRHL"),
"B09C874YNC":(164.98,'Ninja Foodi 11-in-1 6L SmartLid Multi-Cooker OL550UK',"31-cdCbNEOL"),
"B001D650FA":(89.36,'Cuisinart Deluxe Ice cream Maker',"310g0wXu7YL"),
"B0HFWL86V2":(52.99,'Ice Cream Maker 1.5L for Gelato, Sorbet & Frozen Yogurt',"41Lr1fvIezL"),
"B09BZS5RCD":(186,'Ninja CREAMi Ice Cream & Frozen Dessert Maker NC300UK',"31xIMIHEWOL"),
"B017NOD2PU":(199,'BenQ WiT e-Reading Desk Lamp, Eye-Care, Ultra-Wide Lighting, Silver',"21VAq52jibL"),
"B0FCS4D8P1":(16.98,'60 LED Desk Lamp with USB Charging Ports, Dimmable',"41KBJ6x1dNL"),
"B0BKT611XR":(31.99,'LEPOWER LED Desk Lamp, 800LM, 50 Lighting Modes',"31-NplFJYPL"),
"B0D8FF8ZPP":(162.99,'Merach Q1S Magnetic Rowing Machine, 16 Levels',"41Us07LPeNL"),
"B0GKGG1D37":(299.99,'YOSUDA 22L Water Rowing Machine, Foldable Wood',"41LI9tSSw5L"),
"B0BV2GJ8Y9":(511.54,'MSI Thin 15 Gaming laptop, i5-13420H, RTX 4050, 16GB, 512GB',"41Kt48a-JxL"),
"B0H1S5LN6K":(899.99,'ASUS TUF Gaming F16 FX607VU, Core 5 210H, RTX 4050, 16GB, 512GB',"41dVIHpJ2kL"),
"B0D2DS7XHD":(18.93,'Applied Nutrition Creatine Monohydrate Powder Unflavoured 500g',"41wbRazIfnL"),
"B00CHJ3DW4":(11.99,'Myprotein Impact Pure Creatine Monohydrate Powder 500 g',"41vkpKPH30L"),
"B0FPD8LCCW":(15.71,'Myprotein Creatine Monohydrate Gummies Raspberry (90)',"41cGoUWFX6L"),
"B000TCV7TW":(33,'Reflex Creapure Creatine Monohydrate Powder, Unflavoured, 500g',"41lE0k6GijL"),
}
if "inject" in sys.argv:  # run after the price bot has finished, so the two don't edit data/amz-prices.json at once
    raw=open("data/amz-prices.json").read(); pr=json.loads(raw); lines=raw.split("\n",2); ind=(len(lines[1])-len(lines[1].lstrip())) if len(lines)>1 and lines[1].strip() else None; n=0
    for a,(p,t,im) in NEWP.items():
        if "asin="+a in pr: continue
        pr["asin="+a]={"p":p,"at":"2026-12-24T08:40:00.000Z","title":t,"img":f"https://m.media-amazon.com/images/I/{im}._SL500_.jpg","asin":a,"h":[["2026-12-24",p,a]]}; n+=1
    open("data/amz-prices.json","w").write(json.dumps(pr,ensure_ascii=False,indent=ind,separators=None if ind else (",",":"))+("\n" if raw.endswith("\n") else "")); print("injected",n); sys.exit()
for a,(p,t,im) in NEWP.items(): BY[a]={"p":p,"at":"2026-12-24T08:40","title":t,"asin":a}
T={a:(v["p"],v["title"]) for a,v in BY.items() if v.get("p")}
def best(slug, thing, short, picks, faqs, see, tags=("home",)):
    lead, cheap = picks[0][1], min(picks, key=lambda x: T[x[1]][0])[1]
    seo = f"Best {thing} UK: Top Picks from {P(cheap)} (Prices Checked {{{{checked}}}})"
    faqs = faqs + [("How did you choose these?", "By today's Amazon UK price, the features on each listing and how well known the model is. We haven't lab-tested them; we track the prices every morning so you can see what each one really costs.")]
    page(slug, f"Best {thing} UK: which to buy and today's prices", seo, f"The best {' '.join(w if w in ('WiFi','SD','SSDs') else w[0].lower()+w[1:] for w in thing.split())} to buy in the UK, with today's Amazon prices from {P(cheap)}: our top pick, the cheapest worth having and the upgrade.", short, picks, faqs, see, tags)
g="great"; o="good"


best("best-creatine-uk","Creatine",f"plain creatine monohydrate powder is the one to buy, and Myprotein's 500g bag is the cheapest here at {P('B00CHJ3DW4')}. If you compete in tested sport, choose Applied Nutrition ({P('B0D2DS7XHD')}), listed as Informed Sport certified",
[("Myprotein Impact Creatine 500g","B00CHJ3DW4","Cheapest",g,"147 servings."),("Bulk Creatine 500g","B00SP2ZKW8","Best value alternative",g,"100 servings, unflavoured."),("Applied Nutrition Creatine 500g","B0D2DS7XHD","Best for tested athletes",g,"Listed as Informed Sport certified."),("Optimum Nutrition Creatine 317g","B00T7L20AQ","Best-known brand",o,"Micronised, unflavoured."),("Reflex Creapure 500g","B000TCV7TW","Best Creapure",o,"German-made Creapure."),("Myprotein Creatine Gummies (90)","B0FPD8LCCW","No mixing",o,"3g a serving, 30 servings.")],
[("How much creatine should you take?","Follow the label. The usual daily serving is 3g to 5g, any time of day."),("Is powder better than gummies?","It's the same ingredient, and powder is much cheaper per serving. Gummies only win on convenience."),("Is creatine safe?","It's one of the most studied sports supplements and is considered safe for most healthy adults. Ask your GP or pharmacist first if you have a kidney condition, take regular medicine, or are pregnant or breastfeeding."),("What does it do?","It helps performance in short, repeated, high-intensity exercise such as lifting and sprints. It doesn't replace training or food.")],
[("Best protein powder","best-protein-powder-uk"),("Best resistance bands","best-resistance-bands-uk"),("Best adjustable dumbbells","best-adjustable-dumbbells-uk")],("fitness",))
best("best-lego-sets-uk","LEGO Sets",f"for most children the Classic Large Creative Brick Box ({P('B00PY3EYQO')}) gives the most play. For adults, the Botanicals Bonsai Tree ({P('B08G4PCG8F')}) is the easy choice, and the Hogwarts Castle Main Tower ({P('B0DHZ5B366')}) is the big one",
[("LEGO Classic Large Creative Brick Box 10698","B00PY3EYQO","Best for free building",g,"Age 4+."),("LEGO DUPLO Classic Brick Box 10913","B07W4KVGJM","Best for toddlers",g,"From 18 months."),("LEGO Speed Champions BMW M3 77263","B0GGSVM789","Best under £20",g,"Age 9+."),("LEGO City Fire Station 60414","B0CFWMZQ3Y","Best playset",o,"Age 6+."),("LEGO Botanicals Bonsai Tree 10281","B08G4PCG8F","Best for adults",g,"Display model."),("LEGO Harry Potter Hogwarts Castle: The Main Tower 76454","B0DHZ5B366","Best big set",o,"Age 10+.")],
[("Is LEGO cheaper on Amazon?","Often, but not always. Our price pages show each set's recent low, so you can see if today is a good day."),("What age is DUPLO for?","From 18 months. DUPLO bricks are twice the size of normal LEGO, and most children move on at about 4 or 5."),("When is LEGO cheapest?","Black Friday, Prime Day and the weeks before a set is retired tend to be the best times.")],
[("LEGO Botanicals deals","lego-botanicals-deals-uk"),("LEGO Technic deals","lego-technic-deals-uk"),("LEGO gifts for adults","lego-gifts-for-adults-uk")],("toys",))
best("best-gaming-laptop-uk","Gaming Laptops",f"the ASUS TUF F16 with an RTX 4050 ({P('B0H1S5LN6K')}) is our pick for most people. The MSI Thin 15 has the same graphics chip and is the cheapest at {P('B0BV2GJ8Y9')}, and the Acer Nitro V16 ({P('B089KB12LW')}) steps up to an RTX 5070",
[("ASUS TUF Gaming F16 (RTX 4050)","B0H1S5LN6K","Best overall",g,"16-inch, 16GB RAM, 512GB SSD."),("MSI Thin 15 (RTX 4050)","B0BV2GJ8Y9","Cheapest",g,"15.6-inch 144Hz, 16GB RAM."),("Lenovo LOQ Essential 15.6-inch","B0GQGQB2KS","Mid-price",o,"AMD Ryzen 7."),("Lenovo LOQ Gen 10 17.3-inch","B0GQGDTBN7","Best big screen",o,"Intel Core i7."),("Acer Nitro V16 (RTX 5070)","B089KB12LW","Most powerful here",g,"Ryzen 7, 16GB RAM, 512GB SSD.")],
[("What matters most in a gaming laptop?","The graphics chip first, then 16GB of RAM. A faster processor makes less difference in most games."),("Is an RTX 4050 good enough?","Yes for Full HD at medium to high settings in most games. For demanding new games on high, look at an RTX 5060 or above."),("Who is selling it?","Check the seller and warranty on the Amazon page before you order, especially on the cheapest listing: laptops are often sold by other shops through Amazon.")],
[("Laptop deals","laptop-deals-uk"),("Best budget laptop","best-budget-laptop-uk"),("Gaming monitor deals","gaming-monitor-deals-uk")],("tech",))
best("best-record-player-uk","Record Players",f"the Audio-Technica AT-LP60X bundled with Edifier speakers ({P('B07B652V54')}) is our pick because it's ready to play out of the box. The Crosley Cruiser Plus is the cheapest at {P('B09JKPJ7NT')}",
[("Audio-Technica AT-LP60X + Edifier R1280T speakers","B07B652V54","Best overall",g,"Turntable and powered speakers together."),("Crosley Cruiser Plus","B09JKPJ7NT","Cheapest",g,"Suitcase style, Bluetooth."),("Denon DP-29F","B0000BZHGV","Best for a hi-fi you own",o,"Analogue turntable."),("Sony PS-LX5BT","B0GF9FHN2L","Best with Bluetooth speakers",g,"Fully automatic, wireless.")],
[("Do I need speakers?","Yes, unless they're built in. The Crosley has its own; the others need powered speakers, a hi-fi, or Bluetooth speakers if the turntable supports them."),("Do cheap record players damage records?","Any player with a worn or badly set needle can. A better cartridge tracks more gently, so spend more if you have records you care about."),("What does fully automatic mean?","Press a button and the arm lowers itself, then lifts and returns at the end.")],
[("Edifier speaker deals","edifier-speaker-deals-uk"),("Sonos deals","sonos-deals-uk"),("Gifts for music lovers","gifts-for-music-lovers-uk")],("tech","home"))
best("best-standing-desk-uk","Standing Desks",f"the FlexiSpot E1 Plus ({P('B08D3JDJGK')}) is our pick, with an 80kg limit and four saved heights. The VASAGLE 120 x 60cm electric desk is the cheapest here at {P('B0FSQFRHMV')}",
[("FlexiSpot E1 Plus","B08D3JDJGK","Best overall",g,"80kg load, 4 memory heights."),("VASAGLE electric 120 x 60cm","B0FSQFRHMV","Cheapest",g,"4 memory heights."),("FEZIBO electric 100 x 60cm","B0DZHMPWJM","Best for small rooms",o,"72 to 118cm, 3 presets."),("VASAGLE electric 140 x 60cm","B0FSQNNDFK","Best for two screens",g,"4 memory heights.")],
[("How high should a standing desk go?","High enough that your elbows bend at about 90 degrees when you stand. If you're over about 6ft, check the maximum height on the listing."),("How long should I stand?","Swap between sitting and standing through the day rather than standing for hours. Start with short spells."),("Electric or manual?","Electric. If changing the height is a chore, most people stop doing it.")],
[("Best office chair","best-office-chair-uk"),("Best walking pad","best-walking-pad-uk"),("Best desk lamp","best-desk-lamp-uk")])
best("best-running-shoes-uk","Running Shoes",f"the Brooks Ghost 17 ({P('B0FBVMFDV8')}) is our pick for regular road running. For starting out, the ASICS Gel-Contend 10 is {P('B0G44XRKC4')} and the adidas Duramo RC2 is the cheapest at {P('B0DHXCW57Q')}. Prices change with size and colour",
[("Brooks Ghost 17 (men's)","B0FBVMFDV8","Best overall",g,"Cushioned road shoe."),("adidas Duramo RC2 (men's)","B0DHXCW57Q","Cheapest",g,"Everyday running."),("New Balance 520","B0GZLCPYD6","Best cheap all-rounder",o,"Road shoe."),("Nike Revolution 8 EasyOn (men's)","B0FBRBJMW1","Easiest to put on",o,"Road shoe."),("ASICS Gel-Contend 10","B0G44XRKC4","Best for beginners",g,"Road shoe."),("Saucony Ride 19","B0F9LKKLF8","Best for longer runs",o,"Road shoe.")],
[("Why does the price change when I pick my size?","Amazon prices each size and colour separately. The price here is for the version we track, so check yours before you buy."),("What size should I get?","Many runners go up half a size from their everyday shoes, with about a thumb's width in front of the longest toe."),("How long do running shoes last?","Commonly 300 to 500 miles. Replace them when the cushioning feels flat or the sole is worn.")],
[("Garmin Forerunner deals","garmin-forerunner-deals-uk"),("Best head torch","best-head-torch-uk"),("Best open-ear headphones","best-open-ear-headphones-uk")],("fitness",))
best("best-weighted-blanket-uk","Weighted Blankets",f"the Silentnight 6.8kg ({P('B087X86KNH')}) is our pick for most adults. The Brentfords 8kg double is cheaper at {P('B0DB8HMZ5P')}, and the Sivio 7kg ({P('B0D14BYD5K')}) has a warm sherpa side",
[("Silentnight 6.8kg","B087X86KNH","Best overall",g,"Supersoft grey."),("Brentfords 8kg double","B0DB8HMZ5P","Best cheap adult size",g,"Double size."),("Sivio 7kg sherpa","B0D14BYD5K","Warmest",o,"150 x 200cm, reversible."),("OHS teddy fleece 3kg","B0CJ9MJ76T","Lightest",o,"3kg.")],
[("What weight should I choose?","A common guide is about 10% of your body weight. If you're between two, go lighter."),("Are they safe for children?","Never use one for a baby or toddler. For an older child, follow the age and weight limits on the listing and ask your GP first if they have any breathing, heart or movement problem. They must be able to take it off by themselves."),("Do they help you sleep?","Some people find the weight calming, but the evidence is mixed. Check the returns policy in case it isn't for you."),("Can you wash them?","Many heavy ones are too much for a home washing machine, so look for a removable cover.")],
[("Electric blanket deals","electric-blanket-deals-uk"),("Best pillow","best-pillow-uk"),("Best mattress topper","best-mattress-topper-uk")])
best("best-shoe-rack-uk","Shoe Racks",f"the SONGMICS 4-tier metal rack ({P('B0DPHJWPPL')}) is our pick for most hallways: it holds 10 to 15 pairs. For a tidier look, the Altino shoe cabinet hides them for {P('B0GK9RRD3D')}",
[("SONGMICS 4-tier metal rack","B0DPHJWPPL","Best overall",g,"10 to 15 pairs, 68 x 30 x 72cm."),("Lifewit over-door organiser","B0D3LSTZHV","Cheapest",g,"Takes no floor space."),("SONGMICS 10-tier rack","B09H29G2TY","Best for lots of shoes",g,"45 x 28 x 173cm."),("VIDA DESIGNS Altino shoe cabinet","B0GK9RRD3D","Best looking",o,"Two drawers, white and oak.")],
[("How deep does a shoe rack need to be?","About 28 to 30cm for most adult shoes. Tip-out cabinets are slimmer, so they suit narrow halls."),("Should I fix it to the wall?","Yes for anything tall, especially with children around. Use the wall fixing if one is supplied.")],
[("Household essentials","household-essentials-deals-uk"),("Best running shoes","best-running-shoes-uk")])
best("best-gaming-mouse-uk","Gaming Mice",f"the Logitech G502 HERO ({P('B07GS6ZB7T')}) is our pick for most players. The Razer DeathAdder Essential is the cheapest at {P('B092R71V77')}, and the Logitech G305 ({P('B07CGNP3RH')}) is the wireless one to buy",
[("Logitech G502 HERO","B07GS6ZB7T","Best overall",g,"Wired, HERO 25K sensor."),("Razer DeathAdder Essential","B092R71V77","Cheapest",g,"Wired, simple shape."),("Razer Basilisk V3","B097F8H1MC","Best for extra buttons",o,"Wired, 10+1 buttons."),("Logitech G305 Lightspeed","B07CGNP3RH","Best cheap wireless",g,"Wireless, HERO sensor."),("Logitech G305 X Superlight","B0GXVSWYMX","Light for less",o,"Wireless, 61g."),("Logitech G Pro X Superlight 2","B07W5JKP66","Best for competitive games",g,"Wireless, 60g.")],
[("Wired or wireless?","Good wireless mice are as quick as wired for nearly everyone. Wired costs less and never needs charging."),("Does a higher DPI matter?","Not much. Most players use 400 to 1,600 DPI, and every mouse here covers that."),("Light or heavy?","Light mice suit fast shooters. Heavier ones with more buttons suit strategy and role-playing games.")],
[("Best gaming keyboard","best-gaming-keyboard-uk"),("Logitech mouse deals","logitech-mouse-deals-uk"),("Gaming headset deals","gaming-headset-deals-uk")],("tech",))
best("best-pressure-cooker-uk","Pressure Cookers",f"the Instant Pot Duo 5.7L ({P('B00OP26T4K')}) is our pick because it switches itself off when it's done. For the hob, the Prestige 6L is the cheapest here at {P('B0007U94U0')}",
[("Instant Pot Duo 5.7L (electric)","B00OP26T4K","Best overall",g,"7-in-1, also a slow cooker and rice cooker."),("Prestige 6L high dome (hob)","B0007U94U0","Cheapest",g,"Classic design."),("Tower 6L (hob)","B01E4KGXWK","Best hob value",o,"Stainless steel, steamer basket."),("Tefal Secure 5 Neo 6L (hob)","B00RHK1A8W","Best for induction",o,"5 safety devices, 2 programmes."),("Ninja Foodi 11-in-1 6L","B09C874YNC","Best that also air fries",g,"SmartLid.")],
[("Electric or hob?","Electric is easier: set it and walk away. Hob models reach a higher pressure, so they're a bit faster and last for years."),("Is a pressure cooker safe?","Modern ones have several safety locks. Don't overfill it, keep the valve clean, and never force the lid."),("Does it save money?","It cooks stews and pulses in much less time than a pan or oven, so it usually uses less energy.")],
[("Instant Pot deals","instant-pot-deals-uk"),("Best slow cooker","best-slow-cooker-uk"),("Best soup maker","best-soup-maker-uk")])
best("best-desk-lamp-uk","Desk Lamps",f"the LEPOWER LED lamp ({P('B0BKT611XR')}) is our pick for a home office: 800 lumens and 50 lighting modes. A simple dimmable LED lamp with USB charging is {P('B0FCS4D8P1')}, and the BenQ WiT ({P('B017NOD2PU')}) lights a whole desk",
[("LEPOWER LED 800 lumen","B0BKT611XR","Best overall",g,"Flexible neck, 50 modes."),("60-LED lamp with USB charging","B0FCS4D8P1","Cheapest",g,"3 colours, 5 brightness levels, timer."),("BenQ WiT e-Reading Lamp","B017NOD2PU","Best for long hours",o,"Extra-wide light, 13 colour modes.")],
[("What colour light is best for working?","Cooler white helps you stay alert in the day. Switch to warm white in the evening."),("Where should I put it?","On the opposite side from your writing hand, so your hand doesn't cast a shadow, and out of the screen's reflection.")],
[("Best standing desk","best-standing-desk-uk"),("Best office chair","best-office-chair-uk")])
best("best-ice-cream-maker-uk","Ice Cream Makers",f"the Ninja CREAMi ({P('B09BZS5RCD')}) is our pick if you'll use it often. The Cuisinart Deluxe ({P('B001D650FA')}) churns a batch in about 25 minutes, and a basic 1.5L machine is {P('B0HFWL86V2')}",
[("Ninja CREAMi NC300UK","B09BZS5RCD","Best overall",g,"7 programmes, from a frozen tub."),("1.5L ice cream maker with LCD timer","B0HFWL86V2","Cheapest",g,"Pre-freeze bowl, about 30 minutes."),("Cuisinart Deluxe","B001D650FA","Best classic churner",o,"About 25 minutes.")],
[("Do I have to freeze anything first?","Yes, with all three. The CREAMi needs your mix frozen in its tub for about 24 hours; the others need the empty bowl frozen overnight."),("Ninja CREAMi or a churner?","The CREAMi is better for single flavours, protein ice cream and mix-ins. A churner makes a bigger, softer batch on the same day.")],
[("Ninja CREAMi deals","ninja-creami-deals-uk"),("Best stand mixer","best-stand-mixer-uk")])
best("best-rowing-machine-uk","Rowing Machines",f"the Merach Q1S magnetic rower ({P('B0D8FF8ZPP')}) is our pick: quiet, with 16 resistance levels, and the cheapest here. The YOSUDA water rower ({P('B0GKGG1D37')}) feels closest to real rowing",
[("Merach Q1S magnetic","B0D8FF8ZPP","Best overall and cheapest",g,"16 levels, dual rail, quiet."),("JLL Hydro","B0DSWK3K3S","Best for taller or heavier users",o,"150kg capacity, 5 levels."),("YOSUDA 22L water rower","B0GKGG1D37","Best water rower",g,"Wooden, folds.")],
[("Is rowing good exercise?","Yes. It works your legs, back and arms with little impact on your joints. Learn the technique first to protect your back."),("Magnetic or water?","Magnetic is quieter and cheaper. Water gets harder as you pull harder, and makes a swoosh."),("How much space do I need?","About 2 metres by half a metre in use, plus room to get on and off. Check the folded size on the listing.")],
[("Best walking pad","best-walking-pad-uk"),("Best exercise bike","best-exercise-bike-uk"),("Best adjustable dumbbells","best-adjustable-dumbbells-uk")],("fitness",))
for s in NEW:
    f=f"content/posts/guide-{s}.json"; q=json.load(open(f)); q["date"]=q["updated"]="2026-12-24"
    if not s.startswith("best-"):
        n={"printer-ink-deals-uk":"Printer ink UK: today's cheapest prices for HP, Canon and Epson","household-essentials-deals-uk":"Household essentials UK: today's Amazon prices"}[s]
        q["title"]=n; q["seoTitle"]=q["seoTitle"].replace("Best ","",1).replace("Top Picks from","From")
    for m in set(re.findall(r"/guides/([a-z0-9-]+)/",q["body"])):
        if not os.path.exists(f"content/posts/guide-{m}.json"): print("DEAD",s,m)
    json.dump(q,open(f,"w"),indent=2,ensure_ascii=False)
# links: reverse of each page's own see-also list
n=0
for s in NEW:
    q=json.load(open(f"content/posts/guide-{s}.json")); t=q["title"].split(":")[0]
    for h in list(dict.fromkeys(re.findall(r"/guides/([a-z0-9-]+)/",q["body"].split("See also:")[-1])))+["product-deals-uk"]:
        f=f"content/posts/guide-{h}.json"
        if not os.path.exists(f): continue
        raw=open(f).read(); p=json.loads(raw); b=p.get("body","")
        if f"/guides/{s}/" in b: continue
        if h=="product-deals-uk": b=b.replace("## Everyday best buys\n\n",f"## Everyday best buys\n\n- [{t}](/guides/{s}/)\n",1)
        else:
            m=list(re.finditer(r"See also: (.*)$",b,re.M))
            if m: x=m[-1]; b=b[:x.start(1)]+x.group(1).rstrip().rstrip(".")+f", [{t}](/guides/{s}/)."+b[x.end(1):]
            else: b=b.rstrip()+f"\n\nSee also: [{t}](/guides/{s}/)."
        p["body"]=b; open(f,"w").write(json.dumps(p,indent=2,ensure_ascii=False)+("\n" if raw.endswith("\n") else "")); n+=1
print(len(NEW),"pages; links",n)
