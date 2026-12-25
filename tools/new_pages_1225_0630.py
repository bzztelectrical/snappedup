# 25 Dec 06:30 review. Bing UK searches (3 months): mattress 128.9K, camera 69.9K, candles 9K, socks 8.9K, slippers 7K, graphics card 6.5K, electrolytes 6.1K, jeans 5.8K, omega 3 5.2K.
# Also sized: boots 723K (the shop) and printer 68K (covered); pyjamas 6.3K, electric scooter 5.1K, speaker 4.7K (covered), coat 4.3K (covered), drone 4.3K (covered), hoodie 3.1K,
# foundation 3.1K, deodorant 3.1K, power tools 2.8K, mascara 2.7K, ladder 2.3K, lipstick 2.3K. Topper and protector results rejected as mattresses.
exec(open("tools/_hdr1218b.py").read())
import os, sys
NEW=[]
NEWP = {
"B0066KUMT2":(385,'Silentnight Mirapocket 1000 Mattress, Medium Firm',"41i3Hox7aHL"),
"B076PLV4Z7":(909,'Simba Mattress Hybrid Pro, Double 4ft6, 28 cm',"21yb+9TVyzL"),
"B00Y2AW1E2":(359.99,'Dormeo Memory Deluxe, Memory Foam Mattress, Double',"41xxqPz8ZIL"),
"B0H7VZ5CQ1":(129.99,'Zinus 4ft6 Double Mattress, Memory Foam Pocket Sprung Hybrid',"41506jOVe9L"),
"B0F1X6LHK8":(189.99,'Inofia Double Mattress, 12 Inch Hybrid Mattress',"41INPx5fWNL"),
"B0GYDHTCVV":(76.49,'HomeMay 3FT Single Mattress, 90x190x28cm Hybrid Pocket Sprung',"418UzLUEl0L"),
"B0C65KGFTM":(459,'Canon EOS R100 Beginner-Friendly Mirrorless Camera, 24.1MP',"416BaGd9z9L"),
"B0BHTWW59W":(449,'Sony Vlog camera ZV-1F Digital Camera - Black',"313ZFHvVtzL"),
"B0DQYCXLT9":(419,'Panasonic LUMIX DC-TZ99E-K Compact Travel Zoom Camera',"31OJvajB7GL"),
"B0972BP9YR":(469.98,'MSI GeForce RTX 5060 8G VENTUS 2X OC Graphics Card',"41BeBLI-uML"),
"B0F4DQYLP5":(752.98,'ASUS Prime GeForce RTX 5060 Ti 16GB GDDR7 OC Edition Graphics Card',"41MO-zrAO0L"),
"B0DYPFY7JG":(849.99,'ASUS Prime GeForce RTX 5070 GDDR7 12GB OC Edition Graphics Card',"41IoRMgPFSL"),
"B0F9QS3L7B":(529.99,'PowerColor Radeon RX 9060 XT Reaper 8GB GDDR6 Graphics Card',"417hNWttokL"),
"B0DT7B79K9":(999.95,'Gigabyte Radeon RX 9070 XT GAMING OC 16G Graphics Card',"418fF7b936L"),
"B086ZSQZZ7":(269.99,'ASUS GeForce RTX 3050 6G DUAL OC Gaming Graphics Card',"41xktjuWkHL"),
"B07CZC5HBY":(19.45,'Science in Sport Hydro Electrolyte Tablets, Berry, 3 x 20 Tablets',"41etQNXabpL"),
"B003AIF4Q4":(4.99,'HIGH5 ZERO Electrolyte Tablets for Hydration, Berry, 20 Tablets',"41G2RzmT7sL"),
"B001E4CZ4U":(4.48,'Dioralyte Supplement Treatment for Replacing Electrolytes',"51rM7bV3EBL"),
"B07RY2VG7Q":(15,'Phizz Electrolytes Tablets, Daily Hydration and Multivitamin, 60 Servings',"41NF4XbQEpL"),
"B07PKQQGRM":(6.91,'Natures Aid Omega-3 Fish Oil 1000mg - 120 Softgel Capsules',"41gTflKOz5L"),
"B07MLJKVX5":(32.95,'Bare Biology Life & Soul Omega 3 Capsules High Strength',"31ORQ0IuESL"),
"B001FFLPS0":(7,'Vitabiotics Ultra Omega-3 Fish Oils Capsules',"41aQFoPLneL"),
"B008DZNOA2":(8.84,'Seven Seas Cod Liver Oil One-A-Day, 120 Capsules',"416Y90DVz1L"),
"B0DJMZMZDC":(15.95,'Vegan Omega 3 Algae Oil, Plant Based DHA EPA',"41i4RzOXGHL"),
"B001QOJ1MM":(39.2,"Levi's Men's 501 Original Fit Jeans, Stonewash","31BnstuGX+L"),
"B00VGIPLFO":(60,"Levi's Men's 511 Slim Jeans","31lixUBVW1L"),
"B000Y3WYFC":(25.76,'Wrangler Mens Jeans Authentic Straight Fit Texas Stonewash',"41Zhy3JzG3L"),
"B07J9Y8STC":(36.38,'LEE Mens Jeans Regular Straight Fit Extreme Motion',"31+2J0SIdoL"),
"B07SCR6G4G":(53.93,"Levi's 724 High Rise Straight Women's Jeans","31KFdCHExhL"),
"B0F5B93B2K":(12.49,'adidas Unisex Cushioned Crew 6 Pair Pack Socks',"31e--LH2+tL"),
"B00OCU022K":(9.89,'PUMA Unisex Sport 3p Socks, White',"21OpyAqOOGL"),
"B09R4DBZHK":(9.98,'HEAT HOLDERS Mens & Womens 2.3 Tog Original Winter Thick Thermal Socks',"21O6sHxNomL"),
"B08X6Q3RR7":(17.9,'PHORPI Mens Bamboo Socks - Soft Top, 4 Pair 6-11',"51EROwLraYL"),
}
if "inject" in sys.argv:  # run after the price bot has finished, so the two don't edit data/amz-prices.json at once
    raw=open("data/amz-prices.json").read(); pr=json.loads(raw); lines=raw.split("\n",2); ind=(len(lines[1])-len(lines[1].lstrip())) if len(lines)>1 and lines[1].strip() else None; n=0
    for a,(p,t,im) in NEWP.items():
        if "asin="+a in pr: continue
        pr["asin="+a]={"p":p,"at":"2026-12-25T06:40:00.000Z","title":t,"img":f"https://m.media-amazon.com/images/I/{im}._SL500_.jpg","asin":a,"h":[["2026-12-25",p,a]]}; n+=1
    open("data/amz-prices.json","w").write(json.dumps(pr,ensure_ascii=False,indent=ind,separators=None if ind else (",",":"))+("\n" if raw.endswith("\n") else "")); print("injected",n); sys.exit()
for a,(p,t,im) in NEWP.items(): BY[a]={"p":p,"at":"2026-12-25T06:40","title":t,"asin":a}
T={a:(v["p"],v["title"]) for a,v in BY.items() if v.get("p")}
def best(slug, thing, short, picks, faqs, see, tags=("home",)):
    lead, cheap = picks[0][1], min(picks, key=lambda x: T[x[1]][0])[1]
    seo = f"Best {thing} UK: Top Picks from {P(cheap)} (Prices Checked {{{{checked}}}})"
    faqs = faqs + [("How did you choose these?", "By today's Amazon UK price, the features on each listing and how well known the model is. We haven't lab-tested them; we track the prices every morning so you can see what each one really costs.")]
    page(slug, f"Best {thing} UK: which to buy and today's prices", seo, f"The best {' '.join(w if w in ('WiFi','SD','SSDs') else w[0].lower()+w[1:] for w in thing.split())} to buy in the UK, with today's Amazon prices from {P(cheap)}: our top pick, the cheapest worth having and the upgrade.", short, picks, faqs, see, tags)
g="great"; o="good"





best("best-mattress-uk","Mattresses",f"the Emma Original double ({P('B0HK5SNJBY')}) is our pick for most people: memory foam over pocket springs with a medium-firm feel. The Zinus hybrid double is {P('B0H7VZ5CQ1')}, and the cheapest single here is the HomeMay at {P('B0GYDHTCVV')}. Prices change with size, so pick yours on Amazon",
[("Emma Original (double)","B0HK5SNJBY","Best overall",g,"Memory foam and pocket springs, 22cm, medium firm."),("Zinus hybrid (double)","B0H7VZ5CQ1","Best cheap double",g,"Memory foam and pocket springs, 25cm."),("HomeMay hybrid (single)","B0GYDHTCVV","Cheapest single",g,"Pocket sprung, 28cm, medium firm."),("Inofia 12-inch hybrid (double)","B0F1X6LHK8","Best deep mattress for less",o,"Medium firm."),("Dormeo Memory Deluxe (double)","B00Y2AW1E2","Best for a softer feel",o,"Memory foam, medium to soft."),("Silentnight Mirapocket 1000","B0066KUMT2","Best sprung",o,"Medium firm. Check the size before you add it."),("Simba Hybrid Pro (double)","B076PLV4Z7","Premium",o,"Springs and foam, 28cm.")],
[("Memory foam, pocket sprung or hybrid?","Memory foam hugs you and stops you feeling a partner move, but it can feel warm. Pocket springs are bouncier and cooler. A hybrid mixes the two, which is why most people get on with one."),("How firm should it be?","Your spine should stay level when you lie on your side. Medium-firm suits most people. Lighter people and side sleepers often like it softer, heavier people and front sleepers firmer."),("What are the UK sizes?","Single 90 x 190cm, small double 120 x 190cm, double 135 x 190cm, king 150 x 200cm and super king 180 x 200cm."),("How long does a mattress last?","About 7 to 10 years. If you wake up stiff or sleep better in other beds, it's probably time."),("Can I return it?","Check the listing. Some brands offer a long trial if you buy direct, and the terms on Amazon can be different.")],
[("Best mattress topper","best-mattress-topper-uk"),("Best duvet","best-duvet-uk"),("Best pillow","best-pillow-uk")])
best("best-camera-uk","Cameras",f"the Canon EOS R50 with a lens ({P('B0BWS15F7Y')}) is our pick if you want to learn photography. For holidays, the Kodak PIXPRO FZ55 is a simple compact at {P('B09ZRN1N3Z')}, and the DJI Osmo Pocket 3 ({P('B0CG19QXWD')}) is the best for video",
[("Canon EOS R50 + 18-45mm lens","B0BWS15F7Y","Best overall",g,"Small mirrorless camera, easy to learn on."),("Kodak PIXPRO FZ55","B09ZRN1N3Z","Best cheap compact",g,"16MP, 5x zoom, fits a pocket."),("Canon EOS R100","B0C65KGFTM","Best cheap mirrorless",o,"24.1MP. Check which lens is included."),("Panasonic Lumix TZ99","B0DQYCXLT9","Best for travel",o,"30x zoom, tilting screen."),("Sony ZV-1F","B0BHTWW59W","Best for vlogging",o,"4K, screen turns to face you."),("DJI Osmo Pocket 3","B0CG19QXWD","Best for video",g,"Built-in stabiliser, 4K."),("GoPro HERO13 Black","B0DCQVQDQ7","Best for action",o,"Waterproof, 5.3K."),("instax mini 12","B0BV6JGPTG","Best instant camera",g,"Prints in seconds. Film is extra.")],
[("Is a camera better than my phone?","For zoom, low light and blurred backgrounds, yes. For everyday snaps a good phone is hard to beat, so buy a camera for something your phone can't do."),("What does mirrorless mean?","It's the modern version of a DSLR: smaller and lighter, and you can still change the lens."),("Does more megapixels mean better photos?","Not really. Around 16 to 24 megapixels is plenty for prints and social media. The lens and sensor matter more."),("What else will I need?","A fast SD card, a spare battery and a small bag.")],
[("Instant camera deals","instant-camera-deals-uk"),("Drone deals","drone-deals-uk"),("Best micro SD card","best-micro-sd-card-uk")],("tech",))
best("best-candles-uk","Candles",f"Yankee Candle's Clean Cotton 22oz jar ({P('B07KLVQ9WX')}) is our pick: a big jar that lasts for weeks. NEOM's travel candle is the cheapest here at {P('B00LC6BXM0')}, and the WoodWick Hourglass ({P('B0058WBMC0')}) crackles like a fire",
[("Yankee Candle Clean Cotton 22oz","B07KLVQ9WX","Best overall",g,"Large jar, fresh laundry scent."),("NEOM Perfect Night's Sleep travel size","B00LC6BXM0","Cheapest",g,"Lavender and chamomile."),("Yankee Candle Lemon Lavender large","B000WQZ5PC","Best big jar for the money",g,"Long burning."),("WoodWick Trilogy Warm Woods","B0058WBMC0","Best crackling wick",o,"Three scents in one jar."),("NEOM Real Luxury 3-wick","B00LC3N5GK","Best for a treat",o,"Lavender, jasmine and sandalwood."),("Diptyque Baies 35g","B06XKK5X55","Best designer",o,"Small, but a famous scent.")],
[("How do I make a candle last longer?","Trim the wick to about 5mm each time. On the first burn, let the melted wax reach the edges so it doesn't tunnel."),("How do I burn one safely?","Never leave it alone or fall asleep with it lit. Keep it away from curtains, children and pets, and stand it on something that won't burn."),("Are candles safe around pets?","Keep the room aired and let your pet leave. Some essential oils can harm cats and dogs, so ask your vet if you're unsure.")],
[("Yankee Candle deals","yankee-candle-deals-uk"),("Best home storage","best-home-storage-uk")])
best("best-slippers-uk","Slippers",f"the totes toasties knitted mules ({P('B0HLLBVDSQ')}) are our pick for men and the isotoner Popcorn mules ({P('B075JF76PY')}) for women. The Dunlop Winston II is the cheapest here at {P('B00QS9TZ76')}. Prices change with size",
[("totes toasties knitted mules (men's)","B0HLLBVDSQ","Best for men",g,"Memory foam."),("isotoner Popcorn mules (women's)","B075JF76PY","Best for women",g,"Soft and easy to slip on."),("Dunlop Winston II (men's)","B00QS9TZ76","Cheapest",g,"Classic shape, padded sole."),("EverFoams moccasins (men's)","B07MBX3M1T","Best with a proper sole",o,"Fine for nipping to the bins."),("EverFoams fuzzy slippers (women's)","B0BYNYWKC7","Warmest for the money",o,"Memory foam."),("mahabis Lite","B0DKTQ91H4","Best lightweight",o,"Unisex, vegan."),("UGG Tasman II","B0DPLM8Z1G","Best treat",o,"Tough enough for outdoors.")],
[("What's safest for an older person?","Pick a full slipper with a back and a grippy sole that fits snugly. Backless mules are easier to trip in."),("What size should I buy?","Your normal size. Many slippers cover two sizes, so go for the smaller range if you're in between: they stretch.")],
[("UGG slipper deals","ugg-slippers-deals-uk"),("Best weighted blanket","best-weighted-blanket-uk"),("Best socks","best-socks-uk")])
best("best-graphics-card-uk","Graphics Cards",f"the MSI GeForce RTX 5060 8GB ({P('B0972BP9YR')}) is our pick for Full HD games. The ASUS RTX 3050 6GB is the cheapest here at {P('B086ZSQZZ7')}, and the ASUS Prime RTX 5070 12GB ({P('B0DYPFY7JG')}) is better for 1440p",
[("MSI GeForce RTX 5060 8GB","B0972BP9YR","Best for Full HD",g,"GDDR7."),("ASUS GeForce RTX 3050 6GB","B086ZSQZZ7","Cheapest",g,"For older or lighter games."),("PowerColor Radeon RX 9060 XT 8GB","B0F9QS3L7B","Best AMD for Full HD",o,"GDDR6."),("ASUS Prime GeForce RTX 5060 Ti 16GB","B0F4DQYLP5","Best for extra memory",o,"16GB helps with newer games."),("ASUS Prime GeForce RTX 5070 12GB","B0DYPFY7JG","Best for 1440p",g,"2.5-slot."),("Gigabyte Radeon RX 9070 XT 16GB","B0DT7B79K9","Best for 1440p high settings",o,"16GB.")],
[("Will it fit my PC?","Check three things: the card's length against your case, your power supply's wattage, and the power plugs it needs. The listing gives all three."),("Is 8GB of memory enough?","For Full HD, usually. Some new games want more at high settings, so choose 12GB or 16GB if you plan to keep it for years."),("Is now a good time to buy?","Graphics card prices move a lot. You can [check today's price against what we've tracked](/amazon-price-checker/)."),("NVIDIA or AMD?","NVIDIA's DLSS and ray tracing are ahead. AMD often gives you more memory for the money.")],
[("Best gaming laptop","best-gaming-laptop-uk"),("Gaming monitor deals","gaming-monitor-deals-uk"),("Best gaming keyboard","best-gaming-keyboard-uk")],("tech",))
best("best-electrolytes-uk","Electrolyte Drinks",f"HIGH5 Zero ({P('B003AIF4Q4')} for 20 tablets) is our pick for exercise: no sugar and easy to carry. The Science in Sport three-pack is {P('B07CZC5HBY')} for 60",
[("HIGH5 ZERO, 20 tablets","B003AIF4Q4","Best overall",g,"No sugar or calories."),("Science in Sport Hydro, 3 x 20 tablets","B07CZC5HBY","Best multipack",o,"Four electrolytes and B vitamins."),("Phizz, 60 servings","B07RY2VG7Q","Best with vitamins",g,"Electrolytes and a multivitamin."),("Dioralyte sachets","B001E4CZ4U","For sickness and diarrhoea",o,"A medicine, so read the leaflet.")],
[("Do I need electrolytes?","Not for everyday life or a short workout: water and normal food are enough. They help if you sweat a lot for more than about an hour, or in hot weather."),("Are sports tablets the same as Dioralyte?","No. Oral rehydration sachets such as Dioralyte have a set balance of salts and glucose for replacing what you lose when you're ill. Sports tablets aren't a substitute."),("Who should be careful?","Ask your GP or pharmacist first if you have high blood pressure, heart or kidney problems, or take medicine for them, because these drinks contain salt and potassium.")],
[("Best creatine","best-creatine-uk"),("Best running shoes","best-running-shoes-uk"),("Best flask","best-flask-uk")],("fitness",))
best("best-omega-3-uk","Omega-3 Supplements",f"Natures Aid Omega-3 1,000mg ({P('B07PKQQGRM')} for 120) is our pick for value. If you don't eat fish, an algae oil is {P('B0DJMZMZDC')}",
[("Natures Aid Omega-3 1,000mg, 120 capsules","B07PKQQGRM","Best overall and cheapest",g,"Fish oil with EPA and DHA."),("Vitabiotics Ultra Omega-3","B001FFLPS0","Best-known brand",o,"Check the pack size."),("Vegan algae omega-3","B0DJMZMZDC","Best vegan",g,"EPA and DHA with no fish."),("Seven Seas cod liver oil, 120 capsules","B008DZNOA2","Best with vitamin D",o,"Not suitable in pregnancy."),("Bare Biology Life & Soul","B07MLJKVX5","Best high strength",o,"1,100mg EPA and 500mg DHA a serving, as listed.")],
[("Do I need omega-3 tablets?","Probably not if you eat fish. The NHS suggests two portions of fish a week, one of them oily, such as salmon or mackerel."),("Is cod liver oil the same as fish oil?","No. It also contains vitamins A and D. Too much vitamin A can harm an unborn baby, so the NHS says not to take cod liver oil if you're pregnant."),("What should I look for on the label?","The EPA and DHA per capsule, not the total oil. That's the part that counts."),("Who should ask first?","Speak to your GP or pharmacist if you take blood thinners, have a heart condition or are due to have surgery.")],
[("Best vitamin D","best-vitamin-d-uk"),("Best magnesium","best-magnesium-supplement-uk"),("Best collagen","best-collagen-uk")],("home","fitness"))
best("best-jeans-uk","Jeans",f"the Levi's 501 Original ({P('B001QOJ1MM')}) is our pick for men, and the Levi's 724 High Rise Straight ({P('B07SCR6G4G')}) for women. The Wrangler Texas is the cheapest here at {P('B000Y3WYFC')}. Prices change with size and colour",
[("Levi's 501 Original (men's)","B001QOJ1MM","Best for men",g,"Straight leg."),("Levi's 724 High Rise Straight (women's)","B07SCR6G4G","Best for women",g,"High waist."),("Wrangler Texas (men's)","B000Y3WYFC","Cheapest",g,"Straight fit."),("Lee Extreme Motion (men's)","B07J9Y8STC","Most comfortable",o,"Stretchy."),("Levi's 511 Slim (men's)","B00VGIPLFO","Best slim fit",o,"Narrow, but not skinny.")],
[("Why does the price change when I pick my size?","Amazon prices every size and colour separately, sometimes by £20 or more. Try a couple of washes in your size."),("How do I measure for jeans?","Measure round your waist where you wear them, and the inside leg from crotch to ankle. A pair that already fits, laid flat, is the easiest guide."),("How often should I wash them?","As little as you can. Turn them inside out, wash cool and skip the tumble dryer to stop them fading and shrinking.")],
[("Best trainers","best-trainers-uk"),("Best winter jacket","best-winter-jacket-uk")])
best("best-socks-uk","Socks",f"the adidas cushioned crew six-pack ({P('B0F5B93B2K')}) is our pick for every day. For cold feet, Heat Holders thermal socks are {P('B09R4DBZHK')} and rated 2.3 tog",
[("adidas cushioned crew, 6 pairs","B0F5B93B2K","Best overall",g,"Thick sole."),("PUMA Sport, 3 pairs","B00OCU022K","Cheapest",g,"White."),("Heat Holders thermal","B09R4DBZHK","Warmest",g,"2.3 tog."),("PHORPI bamboo soft top (men's), 4 pairs","B08X6Q3RR7","Best for a loose top",o,"Doesn't dig in.")],
[("What does the tog rating on socks mean?","It's a measure of warmth, like a duvet. A normal cotton sock is well under 1 tog, so 2.3 is very warm."),("Are bamboo socks better?","They're soft and handle sweat well. They can wear through faster than a cotton mix."),("How do I stop my feet getting cold?","Wear one thick, loose pair rather than two tight ones. See your GP if your toes change colour or go numb.")],
[("Best slippers","best-slippers-uk"),("Best walking boots","best-walking-boots-uk"),("Best trainers","best-trainers-uk")])
for s in NEW:
    f=f"content/posts/guide-{s}.json"; q=json.load(open(f)); q["date"]=q["updated"]="2026-12-25"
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
