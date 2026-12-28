# 28 Dec 10:00 (owner: "Stop focusing on seasonal stuff we need to be hitting everything"): all-year UK Bing volumes: leggings 2.1K, CO detector 1.9K, chainsaw 1.9K, towels 1.7K, cat litter 1.4K, toilet seat 1.3K, air conditioner 1.1K, handbag 1.1K.
# Fish tank left out: RSPCA says over about 40 litres, and only one tank that size had a price. Nest Protect (reseller price) and the Tetra cabinet left out.
exec(open("tools/_hdr1218b.py").read())
import os, sys
NEW=[]
NEWP = {
"B0CRTZT9LR":(14.99,"Sanpetix 3 Pack Black Leggings for Women, High Waisted","41smjxifVeL"),
"B0D6B1PGNH":(10.79,"Leafigure 2-Pack High Waist Gym Leggings with Pockets for Women","41VKIhZWogL"),
"B0874WKKPC":(28.90,"Under Armour Women HG Armour HiRise Leg, sports leggings","31h-7q0l7FL"),
"B0CZPPCL7F":(15.99,"adidas Women's Essentials 3-Stripes Cotton Leggings, Black/White","31z7cUMO2HL"),
"B0CBBL7R8D":(8.06,"SINOPHANT Fleece Lined Leggings Women, Warm Thermal","312MlygnHiL"),
"B0F83YDS4P":(44.99,"NIKE Women's One Seamless Front High-Waisted Full-Length Leggings","31tcZkLRvUL"),
"B07WSX4NCV":(14.99,"Kidde K5CO Carbon Monoxide Detector Alarm with 10-Year Sensor Life, 2 x AA Batteries Included","31UnYR2sywL"),
"B0B9HC17ZG":(17.99,"FireAngel FA3820 Portable Carbon Monoxide Detector/Alarm, 10-Year Sealed Battery","21eQPzEP3ZL"),
"B0CKWGSX22":(15.99,"FireAngel FA6813 Portable Carbon Monoxide Detector/Alarm, 10 Year","21gOi5YpdGL"),
"B07PRLXKHY":(32,"FireAngel SCB10-R Combined Smoke & Carbon Monoxide Alarm","31+hr7kLgJL"),
"B01IVS4SBE":(90.99,"Einhell Cordless Chainsaw 25cm (10 Inch) with Battery and Charger 18V PXC","411YMQ1f-8L"),
"B087NR8KYW":(61.98,"Hyundai 1600W 14in (35cm) Electric Chainsaw, corded","41dyEIqWX4L"),
"B09MFYW6HY":(115,"Bosch Chainsaw UniversalChain 35, 1800 W, 35 cm bar, 4.2 kg","41qSXjXMzZL"),
"B0DJ8ZC2CC":(49.99,"SEESII Mini Chainsaw Cordless 6 Inch with 2 Batteries","518CBcIlygL"),
"B08SQCP9LH":(130.79,"Hyundai 62cc 20in Petrol Chainsaw","51kX7HuwPxL"),
"B07L9SWGJ6":(15.99,"GC GAVENO CAVAILIA 8 Piece Towel Bale Set, 100% Cotton, Teal","41gw4SnjlmL"),
"B09HXG3X32":(22,"Catherine Lansfield Bathroom Anti-Bacterial Cotton 6 Piece Bale Sage","51+HmqjVOnL"),
"B095HX99FD":(11.52,"GC GAVENO CAVAIILA Pack of 4 Hand Towel Set, 50x80cm, Charcoal","51sSO-yVrHL"),
"B0DG933ZKR":(7,"by Amazon Clumping Fine Unscented Cat Litter 10L","41az5B-dc2L"),
"B07RVCHMK1":(12.99,"Platinum Plus Cat Litter 30L Bag, Natural Wooden Pellets","518ILQfwOJL"),
"B001MZV3OO":(12.39,"Catsan Hygiene Plus Cat Litter White, 20L","41GORqK+ghL"),
"B00V7XP662":(16.89,"Ever Clean Clumping Cat Litter, Multicat, Scented, 10L","511BqM5pKLL"),
"B003TL03FE":(11.39,"Pettex Silica Cat Litter Granules, 7.6L, clear","51UwvernDYL"),
"B074N6D85M":(15.29,"SA Products Oval Quick Release Toilet Seat Soft Close, White","4116y+4EifL"),
"B0CLD1V2NG":(18.99,"Premium D Shape Soft Close Toilet Seat, Quick Release, White","319ctH8oCoL"),
"B0C9HRDRJ5":(12.99,"Ram White Soft Close Family Toilet Seat with Built in Child Seat","21Zb4Zlc0bL"),
"B07YGLSGYT":(30.27,"BEMIS Chicago Ultra-Fix White Wooden Toilet Seat","31V6nBSAxML"),
"B001DYPTGW":(17.49,"Croydex Soft Close Toilet Seat with Antibacterial and Adjustable Hinges","31YNp16u2eL"),
"B0HXGW7K8N":(289.99,"Kelsor S9 Portable Air Conditioner 9000 BTU, 3 in 1","31oWziLBe0L"),
"B0HK3SCR32":(419.99,"Air Pro 9000 BTU Portable Air Conditioner with Heating, WiFi & Remote, 4-in-1","41RB1h-J2ML"),
"B0GTJCYBGJ":(499.99,"Air Pro 4-in-1 Portable Air Conditioner 12000 BTU Smart Wifi","41WEE4LVc2L"),
"B0GT4DRFQS":(599.99,"DREO 12000 BTU Portable Air Conditioner, 3-in-1, Smart App","31p-rtZxynL"),
"B0BB7PJX3K":(47.99,"Woodland Leathers 100% Genuine Leather Women's Shoulder Bag Handbag","41MCMWxkZEL"),
"B0DTV5FCMW":(63.75,"Fiorelli Women's Etta Buckle Tote Bag, Black","214YBBe3iDL"),
"B083YBXSM7":(47.49,"Kipling Gabbie S Crossbody Bag, Lightweight Small Multi Pocket","314Kmx3WkxL"),
"B0DZWXKYSL":(16.99,"KALIDI Large Handbags for Women Tote Bag with Zip Nylon","31ZVPvfeNQL"),
}
if "inject" in sys.argv:  # run after the price bot has finished, so the two don't edit data/amz-prices.json at once
    raw=open("data/amz-prices.json").read(); pr=json.loads(raw); lines=raw.split("\n",2); ind=(len(lines[1])-len(lines[1].lstrip())) if len(lines)>1 and lines[1].strip() else None; n=0
    for a,(p,t,im) in NEWP.items():
        if "asin="+a in pr: continue
        pr["asin="+a]={"p":p,"at":"2026-12-28T10:00:00.000Z","title":t,"img":f"https://m.media-amazon.com/images/I/{im}._SL500_.jpg","asin":a,"h":[["2026-12-28",p,a]]}; n+=1
    open("data/amz-prices.json","w").write(json.dumps(pr,ensure_ascii=False,indent=ind,separators=None if ind else (",",":"))+("\n" if raw.endswith("\n") else "")); print("injected",n); sys.exit()
for a,(p,t,im) in NEWP.items(): BY[a]={"p":p,"at":"2026-12-28T10:00","title":t,"asin":a}
T={a:(v["p"],v["title"]) for a,v in BY.items() if v.get("p")}
def best(slug, thing, short, picks, faqs, see, tags=("home",)):
    lead, cheap = picks[0][1], min(picks, key=lambda x: T[x[1]][0])[1]
    seo = f"Best {thing} UK: Top Picks from {P(cheap)} (Prices Checked {{{{checked}}}})"
    faqs = faqs + [("How did you choose these?", "By today's Amazon UK price, the features on each listing and how well known the model is. We haven't lab-tested them; we track the prices every morning so you can see what each one really costs.")]
    page(slug, f"Best {thing} UK: which to buy and today's prices", seo, f"The best {' '.join(w if w in ('WiFi','SD','SSDs','PCs','USB','TVs') else w[0].lower()+w[1:] for w in thing.split())} to buy in the UK, with today's Amazon prices from {P(cheap)}: our top pick, the cheapest worth having and the upgrade.", short, picks, faqs, see, tags)
g="great"; o="good"





best("best-leggings-uk","Leggings",f"the adidas Essentials 3-Stripes cotton leggings ({P('B0CZPPCL7F')}) are our pick for every day. For the gym, the Under Armour HiRise pair is {P('B0874WKKPC')}, and a two-pack with pockets is {P('B0D6B1PGNH')}. Prices change by size and colour, so pick yours before you compare",
[("adidas Essentials 3-Stripes cotton leggings","B0CZPPCL7F","Best for every day",g,"Soft cotton from a brand you know."),("Under Armour HiRise leggings","B0874WKKPC","Best for the gym",g,"High waist and light, stretchy fabric."),("Leafigure gym leggings with pockets, 2-pack","B0D6B1PGNH","Best cheap pair for exercise",g,"High waist with side pockets."),("Sanpetix black leggings, 3-pack","B0CRTZT9LR","Best multipack",g,"Three plain black pairs."),("Sinophant fleece-lined leggings","B0CBBL7R8D","Best for cold days, and cheapest",g,"Fleece inside for warmth."),("Nike One high-waisted leggings","B0F83YDS4P","Best upgrade",o,"Full length with a seamless front.")],
[("How do I know if leggings are see-through?","Do a squat test in bright light with the pair you plan to wear. Thicker, tightly knitted fabric and darker colours are safest."),("Cotton or sports fabric?","Cotton is softer for lounging and walking. For running or the gym, polyester or nylon with elastane dries faster and holds its shape."),("What size should I buy?","Use the size chart on the listing, not your usual dress size, because brands differ. Between two sizes, most people find the larger one stays up without digging in."),("How should I wash leggings?","Inside out, on a cool wash, without fabric softener, and let them air dry.")],
[("Best yoga mat","best-yoga-mat-uk"),("Best trainers","best-trainers-uk"),("Best hoodie","best-hoodie-uk")],("fashion",))
best("best-carbon-monoxide-alarm-uk","Carbon Monoxide Alarms",f"the FireAngel FA3820 ({P('B0B9HC17ZG')}) is our pick, because its battery is sealed in for the alarm's 10-year life. The cheapest is the Kidde K5CO at {P('B07WSX4NCV')}, which uses AA batteries, and a combined smoke and carbon monoxide alarm is {P('B07PRLXKHY')}",
[("FireAngel FA3820, sealed battery","B0B9HC17ZG","Best overall",g,"No batteries to change for 10 years as listed."),("Kidde K5CO","B07WSX4NCV","Cheapest",g,"10-year sensor, with two AA batteries included."),("FireAngel FA6813","B0CKWGSX22","Best for travel and spare rooms",g,"Small enough to take on holiday."),("FireAngel SCB10-R smoke and CO alarm","B07PRLXKHY","Best two-in-one",o,"One alarm for smoke and carbon monoxide. Check that its position suits both.")],
[("Where should I put a carbon monoxide alarm?","In every room with something that burns fuel, such as a boiler, gas fire or wood burner. Follow the instructions in the box for the exact height and distance."),("What should I do if the alarm goes off?","Get everyone outside into fresh air straight away and don't go back in. Call the gas emergency line on 0800 111 999. If anyone feels unwell, call 999."),("What are the symptoms of carbon monoxide poisoning?","Headache, dizziness, feeling sick and breathlessness are common signs, and it can lead to collapse. It can feel like flu, but you may feel better when you leave the house."),("Does my landlord have to provide one?","In England, yes, in any rented room with a fixed appliance that burns fuel, except gas cookers. Wales, Scotland and Northern Ireland have their own rules."),("What standard should it meet?","Look for BS EN 50291 on the alarm or the box, and buy a brand you recognise. Test it regularly and replace it by the date on the label.")],
[("Best thermometer","best-thermometer-uk"),("Generators and power stations","best-generator-power-station-uk"),("Cheapest heater to run","cheapest-heater-to-run-uk")])
best("best-chainsaw-uk","Chainsaws",f"for most gardens, the Einhell 18V cordless chainsaw ({P('B01IVS4SBE')}) is our pick, because the battery and charger are included. The Hyundai corded saw costs less at {P('B087NR8KYW')} and has a longer bar, and a mini saw for small branches is {P('B0DJ8ZC2CC')}",
[("Einhell 18V cordless, 25cm, with battery","B01IVS4SBE","Best for most gardens",g,"Battery and charger included, and the battery fits other Einhell tools."),("Hyundai 1600W corded, 35cm","B087NR8KYW","Best value for logs near a socket",g,"Oils its own chain."),("Bosch UniversalChain 35 corded","B09MFYW6HY","Best corded upgrade",g,"1800W and 4.2kg as listed."),("Seesii 6-inch mini chainsaw","B0DJ8ZC2CC","Best for small branches, and cheapest",o,"Comes with two batteries."),("Hyundai 62cc petrol, 20-inch","B08SQCP9LH","Best for big logs",o,"Heavy and powerful, so it's for experienced users.")],
[("What size chainsaw do I need?","Pick a bar a little longer than the thickest wood you'll cut. About 25cm suits pruning and small logs, and 35cm covers most firewood."),("What safety gear do I need?","The Health and Safety Executive lists a helmet, ear and eye protection, gloves, chainsaw trousers and chainsaw boots. Get training before you fell a tree or work off the ground."),("Cordless, corded or petrol?","Cordless is easiest for a garden. Corded never runs flat but ties you to a socket. Petrol is strongest, but it's loud, heavy and needs more care."),("Do I need permission to cut down a tree?","You might. Check with your council first if the tree could have a preservation order or you live in a conservation area.")],
[("Best leaf blower","best-leaf-blower-uk"),("Best cordless drill","best-cordless-drill-uk"),("Best ladder","best-ladder-uk")])
best("best-towels-uk","Towels",f"the Christy Chroma bath towels ({P('B08Q5H7WRB')} for two) are our pick for thick, soft towels. For a full set, the Utopia eight-piece is {P('B00GQP0XTQ')}, and four hand towels are {P('B095HX99FD')}",
[("Christy Chroma bath towels, set of 2","B08Q5H7WRB","Best for softness",g,"Heavy 675gsm cotton."),("Utopia 8-piece towel set","B00GQP0XTQ","Best full set",g,"100% cotton, in grey."),("Gaveno Cavailia 8-piece towel bale","B07L9SWGJ6","Best cheap bale",g,"100% cotton, in teal."),("Catherine Lansfield 6-piece bale","B09HXG3X32","Best for a matching bathroom",g,"Cotton, in sage green."),("Gaveno Cavailia hand towels, 4-pack","B095HX99FD","Cheapest",g,"450gsm cotton, 50 x 80cm.")],
[("What does gsm mean on towels?","Grams per square metre: how thick the towel is. About 400 to 500 dries quickly, and 600 or more feels plush but takes longer to dry."),("Why do my towels feel scratchy?","Usually too much detergent or fabric softener, or drying them bone dry. Use less, skip the softener and give them a good shake before drying."),("How often should you wash towels?","Many people wash bath towels after three or four uses. Wash them hotter, and don't share them, when someone at home is ill."),("Which cotton is best?","Egyptian, Turkish and other long-fibre cottons tend to be softer and last longer, but the weight matters just as much.")],
[("Best bedding","best-bedding-uk"),("Best duvet","best-duvet-uk"),("Best toilet seat","best-toilet-seat-uk")])
best("best-cat-litter-uk","Cat Litters",f"Ever Clean Multicat ({P('B00V7XP662')}) is our pick if you have more than one cat, and Amazon's own clumping litter is the cheapest at {P('B0DG933ZKR')}. For a big bag, the Platinum Plus wood pellets are {P('B07RVCHMK1')} for 30 litres",
[("Ever Clean Multicat clumping, 10L","B00V7XP662","Best for homes with several cats",g,"Forms firm clumps. It's scented, so check your cat likes it."),("by Amazon clumping, unscented, 10L","B0DG933ZKR","Cheapest",g,"Fine and unscented, which many cats prefer."),("Catsan Hygiene Plus, 20L","B001MZV3OO","Best known non-clumping litter",g,"White mineral granules."),("Platinum Plus wood pellets, 30L","B07RVCHMK1","Best big bag",g,"Natural wood pellets."),("Pettex silica granules, 7.6L","B003TL03FE","Best lightweight litter",o,"Crystals that soak up moisture.")],
[("Which cat litter do cats like best?","Many cats prefer fine, unscented litter, because it's soft to dig in. If you're changing brand, mix the new one in slowly."),("Clumping or non-clumping?","Clumping litter lets you scoop out wet patches and keep the rest. Non-clumping is simpler, but you change the whole tray more often."),("How many litter trays do I need?","The usual advice from cat charities is one for each cat, plus one spare, in quiet places away from food."),("Can you flush cat litter?","No. It can block pipes, and cat waste can carry a parasite. Bag it and put it in the bin."),("Is clumping litter safe for kittens?","Non-clumping is the safer choice for very young kittens, because they may eat it. Ask your vet when to switch.")],
[("Best cat food","best-cat-food-uk"),("Best cat tree","best-cat-tree-uk")],("pets",))
best("best-toilet-seat-uk","Toilet Seats",f"for a standard oval toilet, the SA Products soft-close seat ({P('B074N6D85M')}) is our pick, because it unclips for cleaning. For a D-shaped toilet it's {P('B0CLD1V2NG')}, and a family seat with a child's seat built in is {P('B0C9HRDRJ5')}. Measure your toilet first",
[("SA Products soft-close seat, oval","B074N6D85M","Best for most toilets",g,"Quick-release hinges for cleaning."),("Soft-close seat, D shape","B0CLD1V2NG","Best for D-shaped toilets",g,"Quick release and fixes from the top."),("Ram family seat with child seat","B0C9HRDRJ5","Best for potty training, and cheapest",g,"A smaller seat folds down for children."),("Croydex soft-close seat","B001DYPTGW","Best from a known bathroom brand",g,"Fits without tools as listed."),("Bemis Chicago wooden seat","B07YGLSGYT","Best solid feel",o,"Painted wood.")],
[("How do I measure for a toilet seat?","Measure three things: the length from the fixing holes to the front, the widest point, and the gap between the two holes. Compare them with the sizes on the listing."),("Are toilet seats a standard size in the UK?","No. Many oval seats are similar, but D-shaped and square toilets vary, so always measure."),("What does top fixing mean?","The bolts go in from above. You need this if you can't reach under the toilet to tighten a nut."),("Is soft close worth it?","Yes for most homes: the lid lowers slowly, so it doesn't slam or trap little fingers.")],
[("Best towels","best-towels-uk"),("Best bathroom scales","best-bathroom-scales-uk")])
best("best-portable-air-conditioner-uk","Portable Air Conditioners",f"the Air Pro 9,000 BTU ({P('B0HK3SCR32')}) is our pick, because it heats as well as cools, so it's useful all year. The cheapest is the Kelsor S9 at {P('B0HXGW7K8N')}, and for a big room the DREO 12,000 BTU is {P('B0GT4DRFQS')}",
[("Air Pro 9,000 BTU, cooling and heating","B0HK3SCR32","Best all year",g,"Also dries the air, with Wi-Fi control."),("Kelsor S9 9,000 BTU","B0HXGW7K8N","Cheapest",o,"For rooms of 15 to 25 square metres as listed. A less known brand, so check the returns policy."),("Air Pro 12,000 BTU, cooling and heating","B0GTJCYBGJ","Best for bigger rooms",g,"For rooms up to 30 square metres as listed."),("DREO 12,000 BTU","B0GT4DRFQS","Best smart controls",o,"App, voice and remote control.")],
[("Do portable air conditioners need a window?","Yes. They push hot air out through a hose, so you need a window or a vent. A window kit seals the gap and makes a big difference."),("What size do I need?","As a rough guide, 9,000 BTU suits a bedroom and 12,000 BTU a living room. Go bigger for a loft or a sunny room."),("Is an air cooler the same thing?","No. An air cooler blows air over water. It's cheaper to run, but it can't lower a room's temperature like an air conditioner."),("How much does it cost to run?","Look for the power in watts on the listing. A 1,000W machine uses one unit of electricity (1kWh) an hour, so check the unit price on your bill."),("Are they noisy?","Yes, because the compressor is in the room with you. Check the decibels on the listing if it's for a bedroom.")],
[("Best fan","best-fan-uk"),("Dehumidifier deals","dehumidifier-deals-uk"),("Electric heater deals","electric-heater-deals-uk")])
best("best-handbag-uk","Handbags",f"the Woodland Leathers shoulder bag ({P('B0BB7PJX3K')}) is our pick for real leather. The Kipling Gabbie is the light one with lots of pockets at {P('B083YBXSM7')}, and a big nylon tote with a zip is {P('B0DZWXKYSL')}",
[("Woodland Leathers shoulder bag","B0BB7PJX3K","Best real leather",g,"Listed as 100% genuine leather."),("Kipling Gabbie S crossbody","B083YBXSM7","Best for travel and every day",g,"Lightweight with several pockets."),("Kalidi large nylon tote","B0DZWXKYSL","Best for work, and cheapest",g,"Has a zip and folds flat."),("Fiorelli Etta buckle tote","B0DTV5FCMW","Best smart tote",o,"Roomy, with a detachable pouch.")],
[("Which handbag is best for work?","A tote with a zip and an inside pocket. If you carry a laptop, check the bag's inside measurements against it, not just the screen size."),("Are handbags on Amazon genuine?","Buy where the listing says it's sold by Amazon or by the brand itself, and check the seller's name before you order."),("How do I look after a leather bag?","Keep it dry, stuff it with paper when you're not using it, and use a leather conditioner now and then. Test it on a hidden spot first."),("Crossbody or shoulder bag?","A crossbody keeps your hands free and is harder to snatch. A shoulder bag usually holds more.")],
[("Best suitcase","best-suitcase-uk"),("Backpack deals","backpack-deals-uk"),("Best watch","best-watch-uk")],("fashion",))

for s in NEW:
    f=f"content/posts/guide-{s}.json"; q=json.load(open(f)); q["date"]=q["updated"]="2026-12-28"
    if not s.startswith(("best-","2027-")):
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
