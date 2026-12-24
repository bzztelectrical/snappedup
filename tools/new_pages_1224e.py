# 24 Dec evening growth run (20:13, no browser; WINNER FREEZE: no new family/model batch, no lander rewrites).
# All-year and January pages built only from products the price bot priced on 24 Dec and that no page used yet (1,292 such products found).
# Rejected: Joie Stages R44 car seat (older R44 standard; car seats need fit checks, no page), North Face Denali (fleece, not a jacket), Nattork ice skates (different sport), Hydro Flask (a bottle, not a flask).
exec(open("tools/_hdr1218b.py").read())
import os, sys
NEW=[]
NEWP = {}
if "inject" in sys.argv:  # run after the price bot has finished, so the two don't edit data/amz-prices.json at once
    raw=open("data/amz-prices.json").read(); pr=json.loads(raw); lines=raw.split("\n",2); ind=(len(lines[1])-len(lines[1].lstrip())) if len(lines)>1 and lines[1].strip() else None; n=0
    for a,(p,t,im) in NEWP.items():
        if "asin="+a in pr: continue
        pr["asin="+a]={"p":p,"at":"2026-12-24T12:40:00.000Z","title":t,"img":f"https://m.media-amazon.com/images/I/{im}._SL500_.jpg","asin":a,"h":[["2026-12-24",p,a]]}; n+=1
    open("data/amz-prices.json","w").write(json.dumps(pr,ensure_ascii=False,indent=ind,separators=None if ind else (",",":"))+("\n" if raw.endswith("\n") else "")); print("injected",n); sys.exit()
for a,(p,t,im) in NEWP.items(): BY[a]={"p":p,"at":"2026-12-24T12:40","title":t,"asin":a}
T={a:(v["p"],v["title"]) for a,v in BY.items() if v.get("p")}
def best(slug, thing, short, picks, faqs, see, tags=("home",)):
    lead, cheap = picks[0][1], min(picks, key=lambda x: T[x[1]][0])[1]
    seo = f"Best {thing} UK: Top Picks from {P(cheap)} (Prices Checked {{{{checked}}}})"
    faqs = faqs + [("How did you choose these?", "By today's Amazon UK price, the features on each listing and how well known the model is. We haven't lab-tested them; we track the prices every morning so you can see what each one really costs.")]
    page(slug, f"Best {thing} UK: which to buy and today's prices", seo, f"The best {' '.join(w if w in ('WiFi','SD','SSDs') else w[0].lower()+w[1:] for w in thing.split())} to buy in the UK, with today's Amazon prices from {P(cheap)}: our top pick, the cheapest worth having and the upgrade.", short, picks, faqs, see, tags)
g="great"; o="good"

best("best-usb-c-hub-uk","USB-C Hubs",f"the UGREEN 7-in-1 ({P('B0BLNDNBG1')}) is our pick for most laptops and iPads: HDMI, USB-A, SD cards and charging pass-through in one. The UGREEN 5-in-1 is the cheapest here at {P('B0BR3M8XHK')}, and the Anker 8-in-1 ({P('B087QZVQJX')}) adds Ethernet for a desk setup",
[("UGREEN 7-in-1 USB-C hub","B0BLNDNBG1","Best overall",g,"4K HDMI, SD and microSD, USB-A."),("UGREEN 5-in-1 USB-C hub","B0BR3M8XHK","Cheapest",g,"4K HDMI and USB-A."),("Anker 5-in-1 USB-C hub","B0DKT8BB4M","Best cheap Anker",o,"4K HDMI, compact."),("Anker 8-in-1 USB-C hub","B087QZVQJX","Best for a desk",g,"Adds Ethernet, 4K at 60Hz."),("SATECHI 7-in-1 Slim Plus","B0DZFZYD96","Best for MacBook",o,"Ethernet, 100W pass-through, aluminium."),("SATECHI Hub and Stand for Mac mini","B0DV6WJ88D","Best for Mac mini",o,"Sits under it, front ports and an SSD slot.")],
[("Which USB-C hub works with a MacBook?","Any of these work with a MacBook Air or Pro through USB-C. A basic MacBook Air drives one external screen natively, so a hub won't add a second display on its own."),("Do I need power pass-through?","If your laptop has only one or two USB-C ports, yes: plug the charger into the hub so you don't lose a port."),("Will a hub work with an iPad?","iPads with USB-C (iPad A16, Air, Pro and mini) work with these hubs for screens, SD cards and USB sticks. See [iPad accessories](/guides/ipad-accessories-uk/).")],
[("Laptop deals","laptop-deals-uk"),("MacBook Air deals","macbook-air-deals-uk"),("Anker charger deals","anker-charger-deals-uk")],("tech",))

best("best-monitor-light-bar-uk","Monitor Light Bars",f"the Quntis light bar ({P('B08DKQ3JG1')}) is our pick for most desks: it clips on top of the screen, lights the desk and doesn't shine in your eyes. The Xiaomi is {P('B0BTVY9MBM')} with a wireless dial, and the BenQ ScreenBar Halo 2 ({P('B0DK59YKRS')}) is the premium choice with a back light and auto brightness",
[("Quntis 40cm light bar","B08DKQ3JG1","Best overall",g,"Wireless remote, touch control."),("Xiaomi Mi monitor light bar","B0BTVY9MBM","Best design",g,"Wireless control dial."),("BenQ ScreenBar Halo 2","B0DK59YKRS","Premium",o,"Front and back light, auto on/off.")],
[("Do monitor light bars fit curved screens?","Most clip onto flat screens. For a curved monitor check the listing for curved support (BenQ makes curved versions) and the clip depth."),("Is a light bar better than a desk lamp?","It takes no desk space and lights the desk without glare on the screen. A [desk lamp](/guides/best-desk-lamp-uk/) is better if you read paper or work away from the screen."),("How are they powered?","By USB from the monitor or a plug adapter, so check your screen has a spare USB port.")],
[("Best desk lamp","best-desk-lamp-uk"),("Best standing desk","best-standing-desk-uk"),("Gaming monitor deals","gaming-monitor-deals-uk")],("tech",))

best("best-foam-roller-uk","Foam Rollers",f"the TriggerPoint GRID ({P('B00K06I222')}) is our pick: firm, compact and it keeps its shape. The Amazon Basics roller is the cheapest at {P('B072J37MQJ')}, and the vibrating Wolady roller is {P('B0HFWSNZFK')}",
[("TriggerPoint GRID 1.0 (33cm)","B00K06I222","Best overall",g,"Firm, hollow core."),("Amazon Basics high-density roller (60cm)","B072J37MQJ","Cheapest",g,"Long, good for your back."),("Wolady vibrating foam roller","B0HFWSNZFK","Best vibrating",o,"Rechargeable, 4 speeds.")],
[("Which size foam roller should I buy?","A long roller (about 60cm) is easier for your back and to balance on. A short one (about 33cm) travels well and works legs and arms."),("Soft or firm?","Start softer if you're new to it; firm rollers dig in more. A textured roller like the GRID works deeper."),("Foam roller or massage gun?","A roller is cheaper and covers big muscles; a [massage gun](/guides/massage-gun-deals-uk/) is easier for shoulders and hard-to-reach spots.")],
[("Massage gun deals","massage-gun-deals-uk"),("Home gym equipment deals","home-gym-equipment-deals-uk"),("Best resistance bands","best-resistance-bands-uk")],("fitness",))

best("best-flask-uk","Flasks",f"the Thermos Stainless King 1.2L ({P('B00JOV3YDG')}) is our pick: Thermos says 24 hours hot and it's big enough to share. The Thermos Light and Compact 1L is {P('B00DGPB9S8')}, and the Stanley Classic ({P('B0FQW1DVZX')}) is the one built to last",
[("Thermos Stainless King 1.2L","B00JOV3YDG","Best overall",g,"24h hot, 24h cold (Thermos)."),("Thermos Light and Compact 1L","B00DGPB9S8","Best lightweight",g,"14h hot, 24h cold."),("Stanley Classic Legendary 0.6L","B0FQW1DVZX","Toughest",o,"Steel, lifetime guarantee."),("Thermos Stainless King food flask 470ml","B00DGPPY20","Best food flask",g,"Soup and porridge, 9h hot."),("Thermos Stainless King travel mug 470ml","B0752ZYQXT","Best for the car",o,"Drink from the lid.")],
[("How long does a flask keep drinks hot?","Good steel flasks keep drinks hot for 12 to 24 hours. Fill it with boiling water for a few minutes first and it stays hotter for longer."),("Flask or travel mug?","A flask keeps drinks hot all day and pours into a cup. A [travel mug](/guides/best-travel-mug-uk/) is for drinking on the move, for a few hours."),("Can you put a flask in the dishwasher?","Check each one: many steel flasks should be washed by hand to protect the seal and the vacuum.")],
[("Best travel mug","best-travel-mug-uk"),("Stanley cup deals","stanley-cup-deals-uk"),("Best walking boots","best-walking-boots-uk")],("home",))

best("best-roller-skates-uk","Roller Skates",f"the Impala quad skates ({P('B07D9KNK9Q')}) are our pick for adults starting out. For children, the Vleox light-up skates ({P('B0FZLTYZ73')}) adjust through four sizes, and the Chicago Premium quads are {P('B00005K418')}",
[("Impala quad roller skates","B07D9KNK9Q","Best overall",g,"Popular retro quads."),("Vleox kids light-up skates","B0FZLTYZ73","Best for children",g,"Adjust across 4 sizes."),("Rio Roller Signature quads","B08KTDPB7W","Best for beginners",o,"Soft wheels for outdoors."),("Chicago Premium quad skates","B00005K418","Classic",o,"Leather-look boot.")],
[("What size roller skates should I buy?","Most fit like trainers; check the size chart on the listing, which is in UK and EU sizes. Adjustable kids' skates last through a few shoe sizes."),("Quads or inline?","Quads (two pairs of wheels) feel more stable for standing and dancing. Inline skates are faster for distance."),("What safety kit do I need?","A helmet plus knee, elbow and wrist pads, especially while learning.")],
[("Kids scooter deals","kids-scooter-deals-uk"),("Micro scooter deals","micro-scooter-deals-uk"),("Gifts for 8 year old girls","gifts-for-8-year-old-girls-uk")],("kids",))

best("best-home-storage-uk","Home Storage",f"the KLASS 30L storage boxes ({P('B0DJFTLFCD')}, four with lids) are our pick for a January clear-out: clear, stackable and they fit under most beds. Amazon Basics vacuum bags are {P('B07RN64P2R')} for six jumbo bags, and the SONGMICS 10-tier shoe rack is {P('B09H29G2TY')}",
[("KLASS 30L storage boxes, 4 pack","B0DJFTLFCD","Best overall",g,"Clear, with lids, fit under the bed."),("Amazon Basics vacuum storage bags, 6 jumbo","B07RN64P2R","Cheapest",g,"Hand pump included."),("SONGMICS 10-tier shoe rack","B09H29G2TY","Best shoe rack",g,"Tall and narrow, 173cm."),("Sakugi clothes rail with shelf","B0DM62J1J3","Best clothes rail",o,"On wheels, 149cm."),("Sistema KLIP IT food storage set","B0001MQGXW","Best for the kitchen",g,"Six tubs, 200ml to 2L.")],
[("What's the best way to store duvets and winter clothes?","Vacuum bags shrink bulky duvets and coats to a fraction of the space. Air them first and don't keep down in them for months, so it can recover."),("Will 30L boxes fit under the bed?","Most low boxes need around 18cm of clearance; check the height on the listing against the gap under your bed."),("When is storage cheapest?","January, when people clear out after Christmas, and Prime Day. You can [check if today's price is a good one](/amazon-price-checker/).")],
[("Best bedding","best-bedding-uk"),("Best duvet","best-duvet-uk"),("January sales 2027","january-sales-2027-uk")],("home",))

best("best-winter-jacket-uk","Winter Jackets",f"the Columbia Powder Lite II ({P('B0CN3T7BKP')}) is our pick for most people: a light, warm hooded puffer. The Berghaus Deluge Pro is the waterproof here at {P('B0CRBFPJ18')}, and The North Face 1996 Retro Nuptse ({P('B0CNBXVCVL')}) is the classic down jacket",
[("Columbia Powder Lite II hooded puffer (men's)","B0CN3T7BKP","Best overall",g,"Light, synthetic fill."),("Berghaus Deluge Pro 2.0 (men's)","B0CRBFPJ18","Best waterproof",g,"Shell for rain, layer over a fleece."),("Barbour Chelsea Sportsquilt","B009ZHGCLK","Best quilted",o,"Classic quilted jacket."),("The North Face 1996 Retro Nuptse (men's)","B0CNBXVCVL","Best down jacket",o,"Very warm, packs away."),("Rab Cirrus Alpine (men's)","B0D79P1DZV","Best for walking",o,"Light insulation that copes with damp.")],
[("Why do prices change by size?","Amazon prices each size and colour separately, so the price shown is for the size on the listing. Tap through to see your size."),("Down or synthetic?","Down is the warmest for its weight. Synthetic fill keeps you warm when damp, which suits UK weather, and is easier to wash."),("Is a puffer waterproof?","Most aren't, only showerproof. For proper rain, wear a waterproof shell or choose a waterproof jacket.")],
[("North Face deals","north-face-deals-uk"),("Best walking boots","best-walking-boots-uk"),("January sales 2027","january-sales-2027-uk")],("fashion",))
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
