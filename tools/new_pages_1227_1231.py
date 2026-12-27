# 27 Dec 12:31 pulse: Roomba (genuine cut on the Max 775), safe 4.6K, oven 2.9K, golf clubs 2.7K. Same pattern as new_pages_1227_0630.py.
exec(open("tools/_hdr1218b.py").read())
import os, sys
NEW=[]
NEWP = {
"B0HF5M82M8":(119,"iRobot Roomba 115 Combo Robot Vacuum & Mop, 15,000 Pa, LiDAR Navigation","31Y64DY5hwL"),
"B0F3JY6W4K":(179,"iRobot Roomba 105 Combo Robot Vacuum & Mop + AutoEmpty Dock","31JsyozORiL"),
"B0DWG127RY":(699,"iRobot Roomba 505 Combo + AutoWash Dock Robot Vacuum Cleaner with Mop","310kUedk+VL"),
"B0F24XGVTM":(999,"iRobot Roomba Max 705 Combo Robot Vacuum & Mop + AutoWash Dock","31VfEtlJ1xL"),
"B0B4BJ4D63":(43.99,"Yale Small Value Safe, Digital Keypad, Steel Locking Bolts","41bUscwOJaL"),
"B07CF4XMBB":(105.65,"Master Lock Certified Fire and Waterproof Safe Box with Digital Combination, 10L","41phMjRRDlL"),
"B00UG9HB1Q":(56.99,"Amazon Basics Steel Security Safe with Electronic Lock, 14 L, Black","41biqDaB7XL"),
"B00Z1NXQV6":(49.12,"Phoenix Safe Company SS0801E Vela Home & Office Security Safe, Twin Locking Bolts","31JTYg0pDxL"),
"B0CB4FTZC8":(159,"Russell Hobbs 70L, 60cm Wide, Single Electric Built-in Fan Oven and Grill, Stainless Steel","31klhL7Es9L"),
"B07GKTCGJX":(299,"Bosch Series 2 HHF113BR0B Built-in Single Oven, A Rated, Stainless Steel","41vNUiww3ZL"),
"B0DHTDGHGN":(199,"Hisense BI62020ABGUK Built-in 60L Electric Single Oven, Black","3134HImHXhL"),
"B08L87DYF8":(179,"Beko AeroPerfect BBRIF22300X Built In Electric Single Oven, Stainless Steel","417VUUwyNsL"),
"B0GVPBJTXX":(199,"Fazer CTR25 Men's Golf Club 14-Piece Package Set, Right-Handed","51E+I-oYnEL"),
"B0D6DL722Z":(659.99,"Callaway Edge 2024 Men's Golf Club Set, 10 Piece, Steel, Regular Flex","413-mjNVKfL"),
"B071N9SXBK":(363.7,"Wilson Men's Stretch Golf 10 Club Set with Stand Bag","51vxAIzKhlL"),
"B0DV5D56FR":(99,"Fazer CTRX Ladies Graphite 4 Piece Golf Club Starter Package Set with Carry Bag","31hRUNPjCtL"),
"B001H54J40":(158.23,"Longridge Challenger Cadet Junior Golf Club Set with Stand Bag","51V9dnLgG8L"),
"B0DK253CM2":(99.99,"Ninja CRISPi 3.8L Glass Air Fryer, Cyberspace Blue, FN101UKGY","41Uy+GqaefL"),
"B0F5C18XFL":(99.99,"Ninja CRISPi 3.8L Glass Air Fryer, Stone Gold, FN101UKSTGD","41TeGuf4HsL"),
}
if "inject" in sys.argv:  # run after the price bot has finished, so the two don't edit data/amz-prices.json at once
    raw=open("data/amz-prices.json").read(); pr=json.loads(raw); lines=raw.split("\n",2); ind=(len(lines[1])-len(lines[1].lstrip())) if len(lines)>1 and lines[1].strip() else None; n=0
    for a,(p,t,im) in NEWP.items():
        if "asin="+a in pr: continue
        pr["asin="+a]={"p":p,"at":"2026-12-27T12:45:00.000Z","title":t,"img":f"https://m.media-amazon.com/images/I/{im}._SL500_.jpg","asin":a,"h":[["2026-12-27",p,a]]}; n+=1
    open("data/amz-prices.json","w").write(json.dumps(pr,ensure_ascii=False,indent=ind,separators=None if ind else (",",":"))+("\n" if raw.endswith("\n") else "")); print("injected",n); sys.exit()
for a,(p,t,im) in NEWP.items(): BY[a]={"p":p,"at":"2026-12-27T12:45","title":t,"asin":a}
T={a:(v["p"],v["title"]) for a,v in BY.items() if v.get("p")}
def best(slug, thing, short, picks, faqs, see, tags=("home",)):
    lead, cheap = picks[0][1], min(picks, key=lambda x: T[x[1]][0])[1]
    seo = f"Best {thing} UK: Top Picks from {P(cheap)} (Prices Checked {{{{checked}}}})"
    faqs = faqs + [("How did you choose these?", "By today's Amazon UK price, the features on each listing and how well known the model is. We haven't lab-tested them; we track the prices every morning so you can see what each one really costs.")]
    page(slug, f"Best {thing} UK: which to buy and today's prices", seo, f"The best {' '.join(w if w in ('WiFi','SD','SSDs','PCs','USB','TVs') else w[0].lower()+w[1:] for w in thing.split())} to buy in the UK, with today's Amazon prices from {P(cheap)}: our top pick, the cheapest worth having and the upgrade.", short, picks, faqs, see, tags)
g="great"; o="good"





best("best-roomba-uk","Roombas",f"the Roomba 105 Combo with a self-emptying dock ({P('B0F3JY6W4K')}) is our pick for most homes. The Roomba 115 Combo is the cheapest at {P('B0HF5M82M8')}, and the best cut is the Roomba Max 775 for pet hair at {P('B0HF5FJ2S6')}, after £799 at our checks from 23 to 26 December",
[("Roomba 105 Combo with AutoEmpty dock","B0F3JY6W4K","Best for most homes",g,"Vacuums, mops and empties itself for up to 75 days as listed."),("Roomba Max 775 Combo","B0HF5FJ2S6","Biggest price cut",g,"It was £799 from 23 to 26 December. Heated roller mop, made for pet hair."),("Roomba 115 Combo","B0HF5M82M8","Cheapest",g,"LiDAR navigation, but you empty it yourself."),("Roomba 205 DustCompactor Combo","B0DV9TC7T5","Best without a big dock",o,"Squashes the dust inside the robot, so you empty it less."),("Roomba 505 Combo with AutoWash dock","B0DWG127RY","Washes its own mop",o,"Dock washes the mop pads."),("Roomba Max 705 Combo with AutoWash dock","B0F24XGVTM","Dearest",o,"Roller mop that slides out to reach edges. Compare the Max 775 first.")],
[("Which Roomba is best for pet hair?","The Max 775 is the one sold for pets. Check today's price on its card, because it had been far dearer until this week."),("Is a self-emptying dock worth it?","Yes if you have pets or run it every day, because you only change a bag every few weeks. It takes up floor space and the bags cost extra."),("Roomba or another brand?","Compare before you buy. Dreame, Roborock and Shark often give you more for the same money, and our robot vacuum page lists the best cuts across all of them."),("Can a Roomba clean carpets and hard floors?","Yes. The Combo models vacuum both and mop hard floors. Check how each one keeps its wet mop off carpet.")],
[("Best robot vacuum deals","robot-vacuum-deals-uk"),("Dreame deals","dreame-deals-uk"),("Amazon's real price cuts","amazon-boxing-day-sale-2026")])
best("best-safe-uk","Home Safes",f"the Phoenix Vela ({P('B00Z1NXQV6')}) is our pick, because it comes from a specialist safe maker. The Yale Small Value Safe is the cheapest at {P('B0B4BJ4D63')}, and for passports and papers the Master Lock is certified against fire and water at {P('B07CF4XMBB')}",
[("Phoenix Vela SS0801E, electronic lock","B00Z1NXQV6","Best overall",g,"Twin locking bolts."),("Yale Small Value Safe, digital keypad","B0B4BJ4D63","Cheapest",g,"Steel bolts and an emergency override."),("Master Lock fire and waterproof box, 10L","B07CF4XMBB","Best for documents",g,"Certified for fire and water as listed."),("Amazon Basics security safe, 14L","B00UG9HB1Q","Best simple safe",o,"Electronic lock.")],
[("Should I bolt a safe down?","Yes. A small safe can be carried off and opened later. Fix it to a solid floor or wall using the holes in the back or base."),("Will my insurer accept it?","Ask before you buy. Insurers often want a safe with a tested cash rating, and many cheap safes don't have one, so check what yours covers."),("Is every safe fireproof?","No. Only trust a fire claim that names a test or certificate and how long it lasts. An ordinary steel safe won't protect paper in a fire."),("What if I forget the code?","Most digital safes come with an emergency key. Keep it somewhere else, never inside the safe.")],
[("Home security deals","home-security-deals-uk"),("Household essentials","household-essentials-deals-uk")])
best("best-built-in-oven-uk","Built-In Ovens",f"the Bosch Series 2 ({P('B07GKTCGJX')}) is our pick for its A rating and well-known brand, and the Russell Hobbs 70L is the cheapest at {P('B0CB4FTZC8')}. Beko's AeroPerfect sits between them at {P('B08L87DYF8')}",
[("Bosch Series 2 HHF113BR0B","B07GKTCGJX","Best overall",g,"A rated, stainless steel."),("Russell Hobbs 70L fan oven and grill","B0CB4FTZC8","Cheapest",g,"60cm wide, big inside for the price."),("Beko AeroPerfect BBRIF22300X","B08L87DYF8","Best mid-price",g,"Stainless steel."),("Hisense BI62020ABGUK, 60L","B0DHTDGHGN","Best in black",o,"595 x 595 x 530mm.")],
[("What size oven do I need?","Most built-in single ovens fit a 60cm wide housing. Measure the height, width and depth of the gap and check them against the installation drawing."),("Can I fit an electric oven myself?","Some plug into a 13A socket and others must be wired in. Check the manual, and use a registered electrician for any wiring."),("Fan oven or conventional?","A fan spreads the heat, so food cooks more evenly and you can use a lower temperature, usually about 20C less."),("Does the price include fitting?","Usually not. Check the listing for delivery to the kitchen, installation and taking the old one away, because these can cost extra.")],
[("Best dishwasher","best-dishwasher-uk"),("Best fridge","best-fridge-uk"),("Air fryer deals","air-fryer-deals-uk")])
best("best-golf-clubs-uk","Golf Club Sets",f"the Wilson Stretch 10-club set with a stand bag ({P('B071N9SXBK')}) is our pick for beginners who mean to stick with it. The Fazer CTR25 men's set is {P('B0GVPBJTXX')}, and the cheapest is the Fazer ladies starter set at {P('B0DV5D56FR')}",
[("Wilson Stretch, 10 clubs and stand bag","B071N9SXBK","Best for beginners",g,"Forgiving clubs."),("Fazer CTR25 men's package set","B0GVPBJTXX","Best full set for less",g,"14 pieces, right-handed."),("Fazer CTRX ladies starter set","B0DV5D56FR","Cheapest, and best first ladies' set",g,"Four pieces with a carry bag."),("Longridge Challenger Cadet junior set","B001H54J40","Best for children",g,"With a stand bag. Check the size for their height."),("Callaway Edge, 10 pieces","B0D6DL722Z","Best upgrade",o,"Steel, regular flex.")],
[("How many clubs do I need to start?","Six or seven is plenty: a driver or 3-wood, a hybrid, a few irons, a wedge and a putter. The rules allow up to 14."),("Do I need left-handed clubs?","If you swing left-handed, yes. Most sets here are right-handed, so check the listing before you order."),("Is a package set worth it?","For a beginner, yes. Buying clubs one at a time costs far more, and you won't know what suits you until you've played a while."),("What size clubs for a child?","Go by height, not age. Clubs that are too long teach a bad swing.")],
[("Garmin deals","garmin-deals-uk"),("New Year fitness deals","new-year-fitness-deals-uk")],("sport",))
for s in NEW:
    f=f"content/posts/guide-{s}.json"; q=json.load(open(f)); q["date"]=q["updated"]="2026-12-27"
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
