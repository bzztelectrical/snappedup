# 26 Dec evening growth run (20:13, no browser). All prices from data/amz-prices.json dated 26 Dec (asserted). WINNER FREEZE respected: no new family batch, no lander rewrites.
# Demand (Bing UK, 3 months, sized 24 Dec): sunglasses 4.1K, wardrobe 4.5K, BBQ 3.3K, floor lamp 1.5K, bean bag 1.3K, air bed, trampoline.
# Left out: hot tub, bookcase, TV unit, bedside table, weight bench (only 2 fresh products each); adult e-scooters (private ones aren't legal on UK public roads, and only value brands matched).
exec(open("tools/_hdr1218b.py").read())
import os, sys
_p=price
def price(a):
    assert BY[a]["at"][:10]>="2026-12-26",(a,BY[a]["at"]); return _p(a)
NEW=[]
T={a:(v["p"],v["title"]) for a,v in BY.items() if v.get("p")}
def best(slug, thing, short, picks, faqs, see, tags=("home",)):
    lead, cheap = picks[0][1], min(picks, key=lambda x: T[x[1]][0])[1]
    seo = f"Best {thing} UK: Top Picks from {P(cheap)} (Prices Checked {{{{checked}}}})"
    faqs = faqs + [("How did you choose these?", "By today's Amazon UK price, the features on each listing and how well known the model is. We haven't lab-tested them; we track the prices every morning so you can see what each one really costs.")]
    page(slug, f"Best {thing} UK: which to buy and today's prices", seo, f"The best {' '.join(w if w in ('WiFi','SD','SSDs','PCs') else w[0].lower()+w[1:] for w in thing.split())} to buy in the UK, with today's Amazon prices from {P(cheap)}: our top pick, the cheapest worth having and the upgrade.", short, picks, faqs, see, tags)
g="great"; o="good"






best("best-bedside-table-uk","Bedside Tables",f"the VASAGLE 3-drawer bedside table ({P('B0CFV1FZQ3')}) is our pick: it has two plug sockets and two USB ports built in, so your phone charges by the bed. The cheapest here is a set of two Vida Designs Denver 2-drawer bedside chests at {P('B0HCZ8ZQMP')} for the pair",
[("VASAGLE bedside table, 3 drawers, sockets and USB","B0CFV1FZQ3","Best overall",g,"2 AC sockets, 2 USB ports."),("Vida Designs Denver 2-drawer bedside chest, set of 2","B0HCZ8ZQMP","Cheapest (two for the price)",g,"White, compact."),("VASAGLE bedside table, 3 drawers, oak effect","B0CFV3TK6T","Same in oak effect",o,"Sockets and USB built in.")],
[("What height should a bedside table be?","About level with the top of your mattress, or a few centimetres lower. Measure your bed before you buy: most bedside tables are 50-65cm tall."),("Are bedside tables with plug sockets safe?","Buy one with a UK plug and don't overload it: no heaters or hair dryers. Keep drinks off the socket strip."),("Do I need to fix it to the wall?","Small bedside tables rarely tip, but if a young child could climb it or pull the drawers out, use the wall strap if one comes in the box.")],
[("Best chest of drawers","best-chest-of-drawers-uk"),("Best bed frame","best-bed-frame-uk"),("Best wardrobe","best-wardrobe-uk")])
best("best-bookcase-uk","Bookcases",f"the VASAGLE 6-tier tall bookshelf with a door ({P('B0DTHXQJ8K')}) is our pick for lots of books plus a closed cupboard. The cheapest is the Vida Designs Oxford 5-tier cube bookcase at {P('B079NJYBHB')}, and a pack of three 60cm floating shelves is {P('B08GY3ZG3G')}",
[("VASAGLE 6-tier tall bookshelf with door","B0DTHXQJ8K","Best overall",g,"60 x 24 x 174.5cm."),("Vida Designs Oxford 5-tier cube bookcase, white","B079NJYBHB","Cheapest",g,"Open cube shelves."),("Harbour Housewares floating shelves, 60cm, pack of 3","B08GY3ZG3G","Best for small rooms",o,"Black, wall-mounted.")],
[("How do I stop a bookcase tipping over?","Fix any tall bookcase to the wall with the strap or bracket in the box, and put the heaviest books on the bottom shelves. This matters most in homes with children."),("How much weight can floating shelves hold?","It depends on the wall, not just the shelf. Use the right plugs for plasterboard or brick, and keep heavy books for a freestanding bookcase."),("Do cheap bookcases sag?","Long shelves made of thin board can bow under heavy books over time. Cube bookcases have short shelves, so they sag less.")],
[("Best home storage","best-home-storage-uk"),("Best desk","best-desk-uk"),("Best chest of drawers","best-chest-of-drawers-uk")])
best("best-tv-unit-uk","TV Units and TV Stands",f"the Blisswood 140cm TV unit ({P('B0GV4CLTSN')}) is our pick for 43-55 inch TVs. If you'd rather have sockets, USB and LED lights built in, the Coleshome white TV unit is {P('B0F7KS818L')}. The cheapest here is the BONTEC table-top TV stand for 24-60 inch TVs at {P('B075FN4GH5')}",
[("Blisswood TV unit, 140cm","B0GV4CLTSN","Best overall",g,"Wood and rattan, for 43-55 inch TVs."),("Coleshome white TV unit with sockets, USB and LED","B0F7KS818L","Best with power built in",o,"Cabinet with storage."),("BONTEC universal table-top TV stand, 24-60 inch","B075FN4GH5","Cheapest",g,"Height adjustable, holds 45kg."),("BONTEC universal table-top TV stand, 32-65 inch","B07YDLBP6D","Best cheap stand for a 65 inch",o,"Height adjustable, holds 45kg.")],
[("What size TV unit do I need?","The unit should be at least as wide as the TV, ideally a bit wider. A 55 inch TV is about 123cm wide, so a 140cm unit suits it. Check the TV's feet fit on the top, or use a table-top stand."),("What is a table-top TV stand?","A metal pole and bracket that sits on your unit and holds the TV by its VESA holes. It lets you put a big TV on a narrow unit and lift it higher. Check your TV's VESA size and weight against the stand."),("Should I strap the TV down?","Yes, above all with young children. A TV anti-tip strap is cheap and stops it being pulled over.")],
[("Best TV","best-tv-uk"),("55 inch TV deals","55-inch-tv-deals-uk"),("65 inch TV deals","65-inch-tv-deals-uk")])
best("best-weight-bench-uk","Weight Benches",f"the Mirafit M150 ({P('B086HVK2ZY')}) is our pick: fully adjustable flat and incline, from a UK gym brand. The YOLEO adjustable bench is {P('B08GKRVB4Y')} with a long 82cm backrest for tall users, and the cheapest here is a foldable 300kg bench at {P('B0GSYX9T71')}",
[("Mirafit M150 adjustable weight bench","B086HVK2ZY","Best overall",g,"Flat and incline."),("YOLEO adjustable weight bench","B08GKRVB4Y","Best for tall users",g,"375kg rating, 82cm backrest."),("Foldable adjustable weight bench","B0GSYX9T71","Cheapest",o,"300kg rating, folds for storage.")],
[("Flat or adjustable bench?","Adjustable. Incline lets you do more exercises (incline press, seated shoulder press, rows) and it still lies flat."),("What does the weight rating mean?","It's the most the bench should hold: you plus whatever you're lifting. Leave plenty of margin."),("Is a bench worth it without a rack?","Yes with dumbbells. For heavy barbell bench press you need a rack with safety arms, or a spotter.")],
[("Best adjustable dumbbells","best-adjustable-dumbbells-uk"),("Home gym equipment deals","home-gym-equipment-deals-uk"),("Best exercise bike","best-exercise-bike-uk")],tags=("fitness",))
best("best-necklace-uk","Necklaces for Women",f"the Swarovski Attract pendant ({P('B078SCH7SB')}) is our pick for a gift: a known name, gift-boxed, well under £50. For a bigger present, the Pandora Elevated Heart pendant is {P('B0B1MVZ642')}. The cheapest here is a DORANA 925 sterling silver rope chain at {P('B0FB3N1S9Q')}",
[("Swarovski Attract pendant necklace","B078SCH7SB","Best overall",g,"Round crystal, rhodium plated."),("Pandora Elevated Heart pendant necklace","B0B1MVZ642","Best for a special gift",g,"Sterling silver, 45cm, gift box."),("DORANA 925 sterling silver rope chain","B0FB3N1S9Q","Cheapest",g,"1.5mm twisted chain.")],
[("What length necklace should I buy?","45cm is the most common: it sits just below the collarbone. 40cm is close to the neck; 50-60cm sits lower, good over a jumper."),("Is it real silver?","Look for 925 or sterling silver in the listing. Rhodium-plated or silver-tone means a coating over another metal, which is fine but can wear over time."),("Will it arrive in time for Valentine's Day?","Order by early February to be safe. Prime delivery dates show on Amazon's page before you buy.")],
[("Valentine's gifts for her","valentines-gifts-for-her-uk"),("Valentine's Day 2027","valentines-day-2027-uk"),("Best watch","best-watch-uk")],tags=("gifts","fashion"))
best("best-skateboard-uk","Skateboards",f"the Xootz complete skateboard ({P('B01B2YNSJC')}) is our pick for a beginner: a full-size 31 x 8 inch double-kick deck, ready to ride. For young children, the CLYCTIP 22 inch mini cruiser with light-up wheels is {P('B0FQ41GDR2')}",
[("Xootz complete skateboard, 31 x 8 inch","B01B2YNSJC","Best overall",g,"9-ply maple, double kick."),("CLYCTIP 22 inch mini cruiser","B0FQ41GDR2","Best for young children",o,"Flashing wheels.")],
[("What size skateboard for a beginner?","A full-size deck (31 inch long, 7.75-8.25 inch wide) is best for learning tricks from about age 8 up. Mini cruisers (22 inch) are for rolling around and for younger children."),("Do I need a helmet?","Yes, and wrist guards for beginners: falls on the hands are the most common injury."),("Cruiser or trick board?","Cruisers have soft, big wheels for pavements. Trick boards have hard, small wheels and a kick at each end for ollies.")],
[("Best roller skates","best-roller-skates-uk"),("Kids scooter deals","kids-scooter-deals-uk")],tags=("toys",))
best("best-bathroom-scales-uk","Bathroom Scales",f"the Salter Max digital bathroom scale ({P('B00KG58C7M')}) is our pick if you just want your weight, from a well-known UK brand. The cheapest is the RENPHO Core 1S at {P('B07S9PTLNZ')}. If you want an app, the RENPHO Elis 1 smart scale is {P('B01N1UX8RW')} and the Withings Body Smart is {P('B0GKBJ6F7S')}",
[("Salter Max digital bathroom scale","B00KG58C7M","Best overall",g,"Big display."),("RENPHO Core 1S","B07S9PTLNZ","Cheapest",g,"Weight only, LED display."),("RENPHO Elis 1 smart scale","B01N1UX8RW","Best cheap smart scale",g,"Bluetooth app."),("Withings Body Smart","B0GKBJ6F7S","Best smart scale",o,"Wi-Fi and Bluetooth.")],
[("Are cheap scales accurate?","For weight, most digital scales are accurate to within about 100g. Put them on a hard, flat floor, not carpet, and weigh at the same time of day."),("Are body fat readings reliable?","Treat them as a trend, not an exact number. They change with how much water you've drunk."),("Do I need a smart scale?","Only if you want the app to track your weight over time. A plain scale does the same job on the day.")],
[("Best smart scale","best-smart-scale-uk"),("Home gym equipment deals","home-gym-equipment-deals-uk")],tags=("home","fitness"))
for s in NEW:
    f=f"content/posts/guide-{s}.json"; q=json.load(open(f)); q["date"]=q["updated"]="2026-12-26"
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
