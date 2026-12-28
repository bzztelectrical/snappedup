# 28 Dec 12:31: all-year UK Bing volumes: shed 3.4K, lipstick 2.1K, car battery charger 1.5K, extension lead 1.1K, pram 1K + pushchair 447 + stroller 603, car seat 812.
# Left out: the Joie Spin 360 (older R44 rule), a "6000A" jump starter (implausible claim), "mirror" and "paint" (searches for the newspaper and the app).
exec(open("tools/_hdr1218b.py").read())
import os, sys
NEW=[]
NEWP = {
"B0DK28XYWR":(499.99,"Waltons 8x6 Wooden Garden Shed, Overlap Pent Roof with Window","41sFMCBGFHL"),
"B0FZJRQ533":(142.98,"Aoxun 6x4 FT Metal Garden Shed with foundation frame","51sPAONJjQL"),
"B09RQTM341":(424.79,"Keter Darwin Apex Garden Storage Shed, Brown, 6 x 4 ft","417UYr8DN4L"),
"B0DKXGKQZ2":(259.99,"WALTONS 3 x 4 Overlap Outdoor Garden Shed, Windowless","31klWFtqxWL"),
"B0DVZM4DSZ":(54.95,"hauck Sport, Grey, Lightweight Travel Pushchair with Raincover","41WCJKF5v8L"),
"B0CWB2JTLM":(169.99,"Gcarebb 3 in 1 Prams Travel System","519JLM3Y4EL"),
"B0C44TWRVN":(49.9,"Graco EZLite lightweight stroller 6.6kg, Midnight","31i828lLo-L"),
"B09NHTCBCQ":(79.17,"Joie Litetrax 3 2in1 3-Wheel Stroller/Pushchair, Coal","31BL7jffmDL"),
"B0CX231396":(145,"Silver Cross Pop 2 Stroller, Birth to 22kg","41RdbUwwy2L"),
"B0FS2B154V":(58.99,"My Babiie MBCS02 i-Size Baby Car Seat 40-87cm R129","41Noo6YoHyL"),
"B0CWRZDY72":(209,"Maxi-Cosi Emerald 360 S i-Size ISOFIX Car Seat 40-150 cm","41Q6ar1gWUL"),
"B0FGD9K18P":(154,"CYBEX Gold Pallas G3 i-Size Child Car Seat 76-150 cm","317YXvoRVBL"),
"B0BMGNDJHV":(34.99,"Graco Junior Maxi i-Size R129 Highback Booster 100-150cm","31BxkLrpA+L"),
"B00FC42HAA":(76.99,"CTEK MXS 5.0 Battery Charger","41wQ-L+ziDL"),
"B0828HLDZC":(65.99,"NOCO GENIUS5 5A 6/12V Smart Battery Charger","51VPVo5HL3L"),
"B0CV4D5V6H":(34.41,"RING SMARTCHARGE 8A Car Charger & Battery Maintainer","41axNdEOpSL"),
"B004GXF0AW":(6.99,"Maybelline SuperStay 24H Liquid Duo Colour 310","21MVm6z9LuL"),
"B004U7BKHG":(25.32,"MAC Matte Lipstick, Honeylove","31TA7KIQmRL"),
"B0067JFIFA":(4.79,"Rimmel Lasting Finish Lipstick Coffee Shimmer","21tiGVs8XxS"),
"B071CWB3CL":(19.92,"Charlotte Tilbury Matte Revolution Lipstick Pillow Talk","31MJ3rie2hL"),
"B000V5OQNG":(5.06,"Revlon Super Lustrous Lipstick 535 Rum Raisin","31lMrz-LLCL"),
"B091DRYXDQ":(19.99,"DEWENWILS 6 Way Surge Protected Extension Lead 3M with Individual Switches","41TEWiC35rL"),
"B08TWZD1H4":(6.99,"DESIRETECH Extension Lead 4 Way 2m, White","31EU8p8CnXL"),
"B07VXVHZNY":(34.99,"SLx Outdoor Extension Lead Waterproof 20m Reel IP54","41CzUIgNSwL"),
"B07ZGDK9L5":(12.97,"Extension Lead 2 Way with 4 USB, Surge Protection, 1.6M","41FevtgaKEL"),
"B006Z93Y80":(9.95,"STATUS 4 Socket Cable Reel 5m","41ZgIyLNtsL"),
}
if "inject" in sys.argv:  # run after the price bot has finished, so the two don't edit data/amz-prices.json at once
    raw=open("data/amz-prices.json").read(); pr=json.loads(raw); lines=raw.split("\n",2); ind=(len(lines[1])-len(lines[1].lstrip())) if len(lines)>1 and lines[1].strip() else None; n=0
    for a,(p,t,im) in NEWP.items():
        if "asin="+a in pr: continue
        pr["asin="+a]={"p":p,"at":"2026-12-28T12:45:00.000Z","title":t,"img":f"https://m.media-amazon.com/images/I/{im}._SL500_.jpg","asin":a,"h":[["2026-12-28",p,a]]}; n+=1
    open("data/amz-prices.json","w").write(json.dumps(pr,ensure_ascii=False,indent=ind,separators=None if ind else (",",":"))+("\n" if raw.endswith("\n") else "")); print("injected",n); sys.exit()
for a,(p,t,im) in NEWP.items(): BY[a]={"p":p,"at":"2026-12-28T12:45","title":t,"asin":a}
T={a:(v["p"],v["title"]) for a,v in BY.items() if v.get("p")}
def best(slug, thing, short, picks, faqs, see, tags=("home",)):
    lead, cheap = picks[0][1], min(picks, key=lambda x: T[x[1]][0])[1]
    seo = f"Best {thing} UK: Top Picks from {P(cheap)} (Prices Checked {{{{checked}}}})"
    faqs = faqs + [("How did you choose these?", "By today's Amazon UK price, the features on each listing and how well known the model is. We haven't lab-tested them; we track the prices every morning so you can see what each one really costs.")]
    page(slug, f"Best {thing} UK: which to buy and today's prices", seo, f"The best {' '.join(w if w in ('WiFi','SD','SSDs','PCs','USB','TVs') else w[0].lower()+w[1:] for w in thing.split())} to buy in the UK, with today's Amazon prices from {P(cheap)}: our top pick, the cheapest worth having and the upgrade.", short, picks, faqs, see, tags)
g="great"; o="good"





best("best-garden-shed-uk","Garden Sheds",f"the Keter Darwin 6 x 4ft ({P('B09RQTM341')}) is our pick, because resin doesn't rot or need painting. The cheapest is a 6 x 4ft metal shed at {P('B0FZJRQ533')}, and a wooden 8 x 6ft Waltons shed is {P('B0DK28XYWR')}",
[("Keter Darwin 6 x 4ft resin shed","B09RQTM341","Best low-maintenance shed",g,"Double doors, and it can be locked."),("Aoxun 6 x 4ft metal shed","B0FZJRQ533","Cheapest",g,"Comes with a foundation frame."),("Waltons 8 x 6ft wooden shed","B0DK28XYWR","Best for space",g,"7mm overlap boards and a window."),("Waltons 3 x 4ft wooden shed","B0DKXGKQZ2","Best for small gardens",o,"Apex roof, no windows, one door.")],
[("Do I need planning permission for a shed?","Usually not, if it's behind the front of the house and within the size limits. Within 2 metres of a boundary it can't be taller than 2.5 metres. Check the Planning Portal, especially for listed buildings and conservation areas."),("Wood, metal or plastic?","Wood looks best and is easy to put shelves in, but needs treating. Metal is cheap but can drip with condensation. Plastic needs the least care."),("What base does a shed need?","A firm, level one: paving slabs, concrete or a plastic grid on compacted ground. Doors stick and roofs leak when the base isn't level."),("What size shed do I need?","6 x 4ft holds a mower and tools. For bikes or a workbench, go for 8 x 6ft or bigger.")],
[("Best shelves","best-shelves-uk"),("Best garden furniture","best-garden-furniture-uk"),("Best leaf blower","best-leaf-blower-uk")])
best("best-pushchair-uk","Pushchairs and Prams",f"the Silver Cross Pop 2 ({P('B0CX231396')}) is our pick, because it lasts from birth up to 22kg. The Joie Litetrax 3 is the sturdy three-wheeler at {P('B09NHTCBCQ')}, and the cheapest is the Graco EZLite at {P('B0C44TWRVN')}",
[("Silver Cross Pop 2","B0CX231396","Best overall",g,"Seat lies flat, and it folds like an umbrella."),("Joie Litetrax 3","B09NHTCBCQ","Best three-wheeler",g,"From birth to about 3 years as listed."),("Hauck Sport with raincover","B0DVZM4DSZ","Best for holidays",g,"5.9kg, with a raincover included."),("Graco EZLite","B0C44TWRVN","Cheapest",g,"6.6kg and suitable from birth as listed."),("Gcarebb 3-in-1 travel system","B0CWB2JTLM","Best all-in-one set",o,"A less known brand, so check what's in the box and the returns policy.")],
[("Which pushchairs are suitable from birth?","Ones with a seat that lies fully flat, or a carrycot. Newborns can't hold their heads up, so an upright seat isn't suitable."),("What is a travel system?","A pushchair that a baby car seat clips on to. Check that your car seat fits, because many need adaptors."),("What should I check before buying?","The folded size against your car boot, the weight if you use stairs or buses, and the maximum weight for your child."),("Can a baby sleep in a car seat on wheels?","Keep it short. The Lullaby Trust advises moving a sleeping baby on to a firm, flat surface as soon as you can.")],
[("Best car seat","best-car-seat-uk"),("Best cot","best-cot-uk"),("Best baby monitor","best-baby-monitor-uk")])
best("best-car-seat-uk","Car Seats",f"the Maxi-Cosi Emerald 360 S ({P('B0CWRZDY72')}) is our pick, because one seat covers birth to 12 years. For a baby carrier the My Babiie is {P('B0FS2B154V')}, and a high-back booster for older children is {P('B0BMGNDJHV')}. All four here meet the newer R129 (i-Size) rule as listed",
[("Maxi-Cosi Emerald 360 S, 40-150cm","B0CWRZDY72","Best all-in-one",g,"Turns to face you, and fits with ISOFIX."),("Cybex Pallas G3, 76-150cm","B0FGD9K18P","Best from 15 months",g,"Reclining headrest, and lasts to about 12 years."),("My Babiie i-Size baby seat, 40-87cm","B0FS2B154V","Best baby carrier",g,"From birth to about 15 months."),("Graco Junior Maxi high-back booster, 100-150cm","B0BMGNDJHV","Best booster, and cheapest",g,"With cup holders, from about 3 and a half years.")],
[("What's the law on car seats in the UK?","Children must use one until they're 12 years old or 135cm tall, whichever comes first. The seat must suit your child's height or weight."),("How long must a baby face backwards?","In a height-based i-Size seat, until they're over 15 months. Many safety experts suggest staying rear-facing for longer if your seat allows it."),("Can I put a baby seat in the front?","Only if you switch off the front passenger airbag first when the seat faces backwards. It's against the law not to."),("Will it fit my car?","Check the maker's car fit list, and look for ISOFIX points in your back seat. A shop with trained staff can check the fitting."),("Should I buy a second-hand car seat?","Best not to, unless you know its full history. A crash can damage a seat in ways you can't see.")],
[("Best pushchair","best-pushchair-uk"),("Best cot","best-cot-uk"),("Best baby monitor","best-baby-monitor-uk")])
best("best-car-battery-charger-uk","Car Battery Chargers",f"the CTEK MXS 5.0 ({P('B00FC42HAA')}) is our pick, because it can stay connected to look after the battery. The NOCO Genius5 is {P('B0828HLDZC')}, and the Ring SmartCharge is the cheapest at {P('B0CV4D5V6H')}",
[("CTEK MXS 5.0","B00FC42HAA","Best overall",g,"Adjusts to the temperature by itself."),("NOCO Genius5","B0828HLDZC","Best for lithium and 6V batteries too",g,"Works with 6V and 12V."),("Ring SmartCharge 8A","B0CV4D5V6H","Best for very flat batteries, and cheapest",g,"Charges from as low as 1 volt as listed, with a cold weather mode.")],
[("How long does it take to charge a car battery?","Often overnight. Divide the battery's size in amp-hours by the charger's amps for a rough number of hours: a 60Ah battery on a 5A charger takes about 12."),("Can I charge the battery while it's in the car?","Usually, yes. Turn everything off, follow your car's handbook for where to connect, and work somewhere with fresh air, because batteries can give off gas."),("Which charger does a stop-start car need?","One that lists AGM or EFB batteries. Check the label on your battery first."),("Charger or jump starter?","A jump starter gets you going in minutes. A charger fills the battery properly, which is what an old or little-used car needs.")],
[("Best tyre inflator","best-tyre-inflator-uk"),("Generators and power stations","best-generator-power-station-uk"),("Best extension lead","best-extension-lead-uk")],("tech",))
best("best-lipstick-uk","Lipsticks",f"Charlotte Tilbury's Pillow Talk ({P('B071CWB3CL')}) is our pick for a nude pink that suits most occasions. The cheapest is Rimmel Lasting Finish at {P('B0067JFIFA')}, and for colour that stays on, Maybelline SuperStay 24H is {P('B004GXF0AW')}. Prices change by shade",
[("Charlotte Tilbury Matte Revolution, Pillow Talk","B071CWB3CL","Best overall",g,"A well-known nude pink with a soft matte finish."),("Maybelline SuperStay 24H","B004GXF0AW","Best long-lasting",g,"Colour at one end and balm at the other."),("Revlon Super Lustrous, Rum Raisin","B000V5OQNG","Best classic on a budget",g,"A creamy brown-red."),("Rimmel Lasting Finish","B0067JFIFA","Cheapest",g,"A creamy satin finish."),("MAC Matte, Honeylove","B004U7BKHG","Best true matte",o,"A light, beige nude.")],
[("How do I make lipstick last longer?","Start with dry, smooth lips, use a liner, apply one thin coat, blot with a tissue and add a second."),("How do I pick the right nude?","Go a shade or two deeper than your own lips, and match the undertone: pinker for cool skin, peachier for warm."),("How long does lipstick keep?","Often 12 to 24 months after opening. Look for the open-jar symbol, and bin it if it smells or changes texture."),("Is matte lipstick drying?","It can be. Use a balm ten minutes before, wipe it off, then apply.")],
[("Best mascara","best-mascara-uk"),("Best foundation","best-foundation-uk"),("Best moisturiser","best-moisturiser-uk")],("beauty",))
best("best-extension-lead-uk","Extension Leads",f"the Dewenwils six-way, 3m lead ({P('B091DRYXDQ')}) is our pick, because each socket has its own switch and it has surge protection. A simple four-way, 2m lead is {P('B08TWZD1H4')}, and a 20m outdoor reel is {P('B07VXVHZNY')}",
[("Dewenwils 6-way with switches, 3m","B091DRYXDQ","Best for a TV or desk",g,"Surge protected, with a switch for each socket."),("DesireTech 4-way, 2m","B08TWZD1H4","Cheapest",g,"Can be fixed to a wall."),("2-way with 4 USB ports, 1.6m","B07ZGDK9L5","Best for a bedside",g,"Two USB-C and two USB-A ports."),("SLx outdoor reel, 20m, 2-way","B07VXVHZNY","Best for the garden",g,"IP54 rated, with a thermal cut-out."),("Status cable reel, 5m, 4-way","B006Z93Y80","Best short reel",o,"Thermal cut-out.")],
[("What can't I plug into an extension lead?","Avoid heaters, tumble dryers, washing machines and other high-power appliances. Plug them straight into the wall."),("How many things can I plug in?","The total matters, not the number. A UK lead with a 13 amp fuse can take about 3,000 watts in all, and some take less, so check the label."),("Can I plug one extension lead into another?","No. It can overload and overheat. Buy one longer lead instead."),("Do I need to unwind a cable reel?","Yes, fully, before using it with anything powerful. A coiled cable can overheat."),("Can I use an indoor lead outside?","No. Use one made for outdoors, with an IP rating, and plug it into a socket protected by an RCD.")],
[("Best smart plug","best-smart-plug-uk"),("Best batteries","best-batteries-uk"),("Best car battery charger","best-car-battery-charger-uk")],("tech",))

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
