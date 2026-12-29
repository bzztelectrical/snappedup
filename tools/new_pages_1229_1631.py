# 29 Dec 16:31: "<popular product> deals uk" pages: biggest Bing categories (printer, blender, Wi-Fi router, cordless drill) (see GROWTH_LOG, rival review).
exec(open("tools/_hdr1218b.py").read())
import os
g,o="great","good"
def cat(slug,name,short,picks,faqs,see,tags=("home",)):
    page(slug,f"{name} deals UK: today's best prices compared",f"{name} Deals UK Today: Prices Compared (Checked {{{{checked}}}})",f"{name} deals on Amazon UK today, compared by price and % off.",short,picks,faqs,see,tags)
cat("printer-deals-uk","Printer",f"the HP DeskJet 2922 at {P('B0FBX3QYJS')} is the cheap one for light use. If you print a lot, the HP Smart Tank 5105 is {P('B0BPJK37V7')} and refills from bottles, and the Brother HL-L2400DW black-and-white laser is {P('B0CJV53RC8')}",
[("HP Smart Tank 5105","B0BPJK37V7","Best if you print a lot",g,"Refillable tanks, so each page costs far less than with cartridges."),("HP DeskJet 2922","B0FBX3QYJS","Cheapest here",g,"Fine for the odd page. Print, copy and scan."),("HP DeskJet 2910","B0FP5K1XGL","Cheap alternative",o,"Only worth it when it's close to the 2922's price."),("HP Envy 6120","B0H6BBDK4N","Best for family photos and homework",o,"Colour, print, copy and scan."),("Brother HL-L2400DW","B0CJV53RC8","Best for plain documents",g,"Black-and-white laser. It only prints: no scanner."),("Canon SELPHY CP1500","B0BNJKDB3Q","Best for photo prints",g,"Small photo printer, not for documents.")],
[("Ink tank, cartridge or laser?","Tanks cost more to buy and much less per page. Cartridge printers are cheap to buy and dear to run. A laser is best for lots of black text, and its toner doesn't dry out."),("Do I have to join HP Instant Ink?","No. It's an optional monthly plan. Check what's included, and when payments start, before you switch it on."),("When are printers cheapest?","Black Friday, back to school and the January sales. The table shows the lowest price we've recorded.")],
[("Best printer for home","best-printer-for-home-uk"),("HP printer deals","hp-printer-deals-uk"),("Printer ink deals","printer-ink-deals-uk"),("Laptop deals","laptop-deals-uk")],("tech",))
cat("blender-deals-uk","Blender",f"the nutribullet 600 at {P('B01N27W15O')} is our pick for smoothies. The nutribullet 900 is {P('B01N39HGLD')}, and for soups and sauces the Bosch ErgoMixx hand blender is {P('B09BDCQMWQ')}",
[("nutribullet 600","B01N27W15O","Best for smoothies",g,"Blend and drink from the same cup."),("nutribullet 900","B01N39HGLD","Best for frozen fruit",o,"A stronger motor than the 600."),("Bosch ErgoMixx hand blender","B09BDCQMWQ","Cheapest here",g,"With a mini chopper. For soups and sauces in the pan."),("Ninja Foodi Power Nutri 2-in-1","B08RJVDD69","Best for thick blends",o,"1100W as listed."),("Ninja Blast portable","B0CNH4G2TV","Best on the go",g,"Rechargeable, 530ml."),("Tower Soup & Smoothie Maker","B077QG7L67","Best for soup",g,"1.6 litres. Makes hot soup as well.")],
[("nutribullet or Ninja?","nutribullet is simpler and usually cheaper. Ninja's stronger models cope better with ice and thick mixes."),("Can a smoothie blender do hot soup?","Not usually. Sealed cups can build up pressure with hot liquid, so use a hand blender or a soup maker."),("When are blenders cheapest?","January, Black Friday and Prime Day. The table shows the lowest price we've recorded.")],
[("nutribullet vs Ninja blender","nutribullet-vs-ninja-blender-uk"),("Ninja blender deals","ninja-blender-deals-uk"),("Kettle deals","kettle-deals-uk"),("Air fryer deals","air-fryer-deals-uk")])
cat("wifi-router-deals-uk","Wi-Fi router",f"the TP-Link Archer AX18 at {P('B0CTD1CTHM')} is a cheap step up from an old router. For bigger homes, the TP-Link Deco X55 three-pack is {P('B0B8F146PQ')}, and the Amazon eero 6+ three-pack is {P('B08ZK15LWW')}",
[("TP-Link Archer AX18","B0CTD1CTHM","Cheapest here",g,"Wi-Fi 6, for flats and smaller homes."),("TP-Link Archer AX55","B09C27558Y","Best single router",g,"Faster Wi-Fi 6 for busy homes."),("TP-Link Deco X55, 3-pack","B0B8F146PQ","Best mesh for bigger homes",g,"Three units to spread around the house."),("TP-Link Deco X50, 3-pack","B09MFWNYC3","Mesh alternative",o,"Buy whichever Deco is cheaper today."),("Amazon eero 6+, 3-pack","B08ZK15LWW","Easiest to set up",o,"Set up in an app, and works with Alexa.")],
[("Router or mesh?","One good router is enough for most flats and small houses. Choose mesh if you have dead spots upstairs or at the far end of the house."),("Will a new router make my broadband faster?","It can't beat the speed you pay for, but it can get more of that speed to every room. Move your current router into the open first, as that's free."),("Will it work with my broadband?","Check with your provider. Some let you plug your own router in, and others need theirs kept in place, with yours connected to it.")],
[("Best Wi-Fi router","best-wifi-router-uk"),("Laptop deals","laptop-deals-uk")],("tech",))
cat("cordless-drill-deals-uk","Cordless drill",f"the BLACK+DECKER 18V hammer drill at {P('B079K56H8T')} is the cheap one for odd jobs, with its battery and charger. The Bosch EasyImpact 18V-40 with two batteries is {P('B0C1H4DNMN')}, and the Ryobi ONE+ starter kit is {P('B07YT5HGH3')}",
[("Bosch EasyImpact 18V-40","B0C1H4DNMN","Best for most homes",g,"Combi drill with two batteries."),("BLACK+DECKER 18V hammer drill","B079K56H8T","Cheapest here",g,"With battery, charger and a bag."),("Ryobi ONE+ combi drill kit","B07YT5HGH3","Best to build a set",o,"Battery and charger included. The battery fits other ONE+ tools."),("Makita DHP490Z","B0FC2KN8L4","Best if you own Makita batteries",o,"Body only: no battery or charger."),("Makita DHP453, body only","B005R2RKEK","Cheaper Makita body",o,"Body only: check you have a battery that fits.")],
[("What does \"body only\" mean?","You get the drill without a battery or charger. It's only cheaper if you already own that brand's batteries, so check before you buy."),("Do I need a combi drill?","For brick walls, yes: a combi or hammer drill has the hammer action you need. For flat-pack and wood, a plain drill driver is fine."),("How do I drill a wall safely?","Check for pipes and cables first with a detector, wear eye protection, and never drill directly above or below a socket or switch.")],
[("Best cordless drill","best-cordless-drill-uk"),("Makita drill deals","makita-drill-deals-uk")])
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
