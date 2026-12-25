# 25 Dec evening growth run (20:13, no browser). All prices from data/amz-prices.json dated 24-25 Dec (asserted). WINNER FREEZE respected: no new family batch, no lander rewrites.
# Demand (Bing UK, 3 months, sized 24 Dec): sunglasses 4.1K, wardrobe 4.5K, BBQ 3.3K, floor lamp 1.5K, bean bag 1.3K, air bed, trampoline.
# Left out: hot tub, bookcase, TV unit, bedside table, weight bench (only 2 fresh products each); adult e-scooters (private ones aren't legal on UK public roads, and only value brands matched).
exec(open("tools/_hdr1218b.py").read())
import os, sys
_p=price
def price(a):
    assert BY[a]["at"][:10]>="2026-12-24",(a,BY[a]["at"]); return _p(a)
NEW=[]
T={a:(v["p"],v["title"]) for a,v in BY.items() if v.get("p")}
def best(slug, thing, short, picks, faqs, see, tags=("home",)):
    lead, cheap = picks[0][1], min(picks, key=lambda x: T[x[1]][0])[1]
    seo = f"Best {thing} UK: Top Picks from {P(cheap)} (Prices Checked {{{{checked}}}})"
    faqs = faqs + [("How did you choose these?", "By today's Amazon UK price, the features on each listing and how well known the model is. We haven't lab-tested them; we track the prices every morning so you can see what each one really costs.")]
    page(slug, f"Best {thing} UK: which to buy and today's prices", seo, f"The best {' '.join(w if w in ('WiFi','SD','SSDs','PCs') else w[0].lower()+w[1:] for w in thing.split())} to buy in the UK, with today's Amazon prices from {P(cheap)}: our top pick, the cheapest worth having and the upgrade.", short, picks, faqs, see, tags)
g="great"; o="good"





best("best-sunglasses-uk","Sunglasses",f"Ray-Ban Justin ({P('B00ESVZSFO')}) is our pick if you want a brand that lasts. For a cheap pair, LINVO polarised are {P('B09ZQK2QQS')} and FANTESI cat-eye are {P('B09VPCWQK2')} for two pairs. Check the label says UV400 or 100% UV protection",
[("Ray-Ban Justin, black","B00ESVZSFO","Best overall",g,"Rectangular frame, green lenses, 54mm."),("LINVO polarised retro","B09ZQK2QQS","Best cheap polarised",g,"Unisex, UV400."),("FANTESI cat-eye, 2 pairs","B09VPCWQK2","Cheapest",g,"Women's, polarised, UV400."),("Oakley Frogskins, Prizm Sapphire","B078WFQBPJ","Best for sport and driving",o,"Clear frame, 55mm.")],
[("Do cheap sunglasses protect your eyes?","They can. What matters is the UV label: look for UV400, 100% UV protection or the UKCA/CE mark with a filter category. Dark lenses without UV protection are worse than none, because your pupils open wider."),("What does polarised mean?","Polarised lenses cut glare from water, wet roads and car bonnets. They're great for driving and fishing, but can make some phone and car screens hard to read."),("Can I drive in any sunglasses?","Filter categories 0 to 3 are fine for daytime driving. Category 4 lenses are too dark to drive in, and no tinted lenses should be worn at night."),("What size should I buy?","The first number in the size (such as 54) is the lens width in mm. 50-54mm suits most faces; go bigger for a wider face.")],
[("Best watch","best-watch-uk"),("Best wallet","best-wallet-uk")],tags=("fashion",))
best("best-wardrobe-uk","Wardrobes",f"the Vida Designs Denver ({P('B0H2F374CZ')}) is our pick: two doors, three drawers and a mirror. The cheapest here is a fabric wardrobe at {P('B0H1RNP1TR')}, and the Blisswood 120cm sliding wardrobe with a full mirror is {P('B0HQJF8VQX')}",
[("Vida Designs Denver, 2 doors and 3 drawers","B0H2F374CZ","Best overall",g,"White, mirrored, 175 x 77 x 54cm."),("Mavivegue fabric wardrobe","B0H1RNP1TR","Cheapest",g,"170 x 170 x 42cm, builds without tools."),("Blisswood sliding wardrobe, oak","B0HQJF8VQX","Best sliding doors",o,"120cm, shaker style, full mirror."),("Blisswood sliding wardrobe, black and oak","B0HQJ97C81","Same in black",o,"120cm, mirrored.")],
[("Do I need to fix a wardrobe to the wall?","Yes. Tall furniture can tip over, above all if a child pulls a drawer or climbs it. Use the wall strap in the box."),("Will it fit?","Measure the room height, any sloped ceiling and the doorway. Sliding doors need no room in front to open, so they suit small bedrooms."),("Are fabric wardrobes any good?","They're cheap and light, good for a spare room, students or renting. The rails bend if you overload them, so keep heavy coats elsewhere."),("How long does a wooden wardrobe take to build?","Allow two to four hours, ideally with two people.")],
[("Best chest of drawers","best-chest-of-drawers-uk"),("Best bed frame","best-bed-frame-uk"),("Best home storage","best-home-storage-uk")])
best("best-bbq-uk","BBQs",f"the Weber Original Kettle Premium 57cm ({P('B0FTZLKL53')}) is our pick for charcoal. The Weber Compact Kettle is the cheapest real Weber here at {P('B0FTZKKJDQ')}. For gas, the CosmoGrill 6+1 burner is {P('B07TN7QXR8')}, and the Ninja Woodfire electric grill and smoker is {P('B0BS753P4H')}",
[("Weber Original Kettle Premium, 57cm","B0FTZLKL53","Best overall",g,"Charcoal, ash catcher, wheels."),("Weber Compact Kettle, 57cm","B0FTZKKJDQ","Best value",g,"Charcoal."),("CosmoGrill Pro Deluxe 6+1 gas","B07TN7QXR8","Best gas BBQ",o,"Six burners plus a side burner, cover included."),("Ninja Woodfire OG701UK","B0BS753P4H","Best for balconies",g,"Electric grill and smoker using wood pellets for flavour."),("Ninja Woodfire Pro XL OG850UK","B0CJCL25XY","Bigger Ninja",o,"Built-in thermometer.")],
[("Charcoal, gas or electric?","Charcoal gives the most flavour and is cheapest to buy. Gas lights in seconds and is easy to control. Electric, like the Ninja Woodfire, suits balconies where flames aren't allowed."),("Is now a good time to buy a BBQ?","Winter prices are often lower than in May and June, when demand peaks. We check these every morning, so you can see if today's price is low."),("How do I cook safely on a BBQ?","Cook chicken, sausages and burgers until steaming hot all the way through with no pink inside. Never bring a lit or cooling BBQ indoors or into a tent: it gives off carbon monoxide."),("Is the gas bottle included?","Usually not. Most UK gas BBQs use propane or patio gas; check which regulator yours needs.")],
[("Ninja Woodfire deals","ninja-woodfire-deals-uk"),("Gifts for gardeners","gifts-for-gardeners-uk")],tags=("home","garden"))
best("best-floor-lamp-uk","Floor Lamps",f"the arc lamp with a remote ({P('B0FGDDZ62X')}) is our pick for a living room. The cheapest here is a dimmable LED standing lamp at {P('B0GHR88CTJ')}, and the Govee RGBIC smart lamp, which works with Alexa, is {P('B09TQG813W')}",
[("Arc floor lamp with remote","B0FGDDZ62X","Best overall",g,"Three colour temperatures, dimmable."),("LED floor lamp, dimmable, 67in","B0GHR88CTJ","Cheapest",g,"Remote included, slim."),("Govee RGBIC floor lamp","B09TQG813W","Best smart lamp",g,"Millions of colours, Alexa and Matter."),("Gold arc floor lamp, dimmable","B0CBV5DC7Y","Best looking",o,"65in tall.")],
[("How bright should a floor lamp be?","For reading, around 800 lumens or more. For mood lighting, much less is fine; a dimmer lets you have both."),("Warm or cool light?","Warm white (about 2700-3000K) is cosy for evenings. Cool white (4000K+) is better for reading and working."),("Do these come with a bulb?","The LED lamps here have built-in lights. Arc lamps with a bulb holder may not, so check the listing.")],
[("Best desk lamp","best-desk-lamp-uk"),("Best sofa","best-sofa-uk"),("Best home storage","best-home-storage-uk")])
best("best-bean-bag-uk","Bean Bags",f"the Bean Bag Bazaar gaming bean bag ({P('B001BL63HQ')}) is our pick and the cheapest here: made in the UK and sent already filled. The icon Kingston cord bean bag is {P('B075K95FLP')}, and the Bean Bag Bazaar with a footstool is {P('B01KO1EZUU')}",
[("Bean Bag Bazaar gaming chair, black","B001BL63HQ","Best overall and cheapest",g,"Filled, made in the UK, wipe-clean."),("Bean Bag Bazaar gaming chair, grey","B014USH532","Same in grey",g,"Filled."),("icon Kingston cord","B075K95FLP","Best for a living room",g,"Soft cord fabric, filled."),("Bean Bag Bazaar with footstool","B01KO1EZUU","Best with a footstool",o,"Filled.")],
[("Is the filling included?","For all of these, yes. Many cheap covers are sold empty, and filling costs extra, so check before you buy."),("Gaming bean bag or normal?","Gaming ones have a higher back to sit up straight. Normal ones are lower and softer for lounging."),("Are bean bags safe for small children?","Keep zips closed and check they have a child-safe zip. The small beads inside can be a choking risk if a child gets into one.")],
[("Best gaming chair","best-gaming-chair-uk"),("Best sofa","best-sofa-uk")])
best("best-air-bed-uk","Air Beds",f"the iDOO king-size air bed with a built-in electric pump ({P('B0GHY83LM4')}) is our pick for guests. The cheapest here is the Intex Dura-Beam at {P('B09M5YRC23')}, and the OlarHike double is {P('B0CZ9HX2WS')}",
[("iDOO king size, built-in pump","B0GHY83LM4","Best overall",g,"Plugs in and inflates itself."),("Intex Dura-Beam Prestige mid-rise","B09M5YRC23","Cheapest",g,"Fastfill USB pump. Check the size in the listing."),("OlarHike double, 135 x 190cm","B0CZ9HX2WS","Best double",o,"46cm high, 300kg max.")],
[("Why has my air bed gone soft overnight?","New air beds stretch for the first few nights, and the air cools and shrinks. Top it up before bed for the first week; it isn't always a puncture."),("Built-in pump or separate?","Built-in pumps are much easier, but need a socket. For camping, check if it runs from a car or battery."),("Is an air bed OK for a long stay?","For a week or two. For regular guests, a sofa bed is more comfortable.")],
[("Best sofa bed","best-sofa-bed-uk"),("Best mattress topper","best-mattress-topper-uk"),("Best bedding","best-bedding-uk")])
best("best-trampoline-uk","Trampolines",f"the Bestway Xtreme Air ({P('B0H1D3FMT6')}) is our pick for a garden: the frame and net come together. The cheapest outdoor one here is {P('B0GRTXPSC7')}, and the Bestway WonderJump 3ft indoor trampoline for young children is {P('B0D9YYFMTN')}. These listings come in several sizes, and bigger sizes cost more",
[("Bestway Xtreme Air, with net","B0H1D3FMT6","Best overall",g,"8, 10 or 12ft."),("Heavy duty outdoor trampoline with net","B0GRTXPSC7","Cheapest outdoor",o,"6 to 14ft."),("FK Sports outdoor trampoline","B0FFH614FH","Good value",o,"6 to 12ft, with net."),("Yohood garden trampoline with net","B0GT95VY5M","Best with a ladder",o,"7.5, 10 or 12ft."),("Bestway WonderJump 3ft","B0D9YYFMTN","Best indoor, for toddlers",g,"Folds away, with handle.")],
[("What size trampoline do I need?","8ft suits one small child and a small garden; 10ft is the most popular; 12ft and up for older children. Leave at least 2m of clear space all round."),("Is a safety net essential?","Yes for outdoor trampolines. All the outdoor ones here have one. Let only one child bounce at a time: most injuries happen when several bounce together."),("Will it blow away?","It can in storms. Use an anchor kit, or turn it over in high winds."),("Why does the price change when I pick a size?","Amazon lists every size under one product. The price we show is the one Amazon shows first.")],
[("Kids scooter deals","kids-scooter-deals-uk"),("Gifts for gardeners","gifts-for-gardeners-uk")],tags=("toys","garden"))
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
