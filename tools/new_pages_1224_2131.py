# 24 Dec 21:31 pulse. Bing UK searches (3 months): keyboard 27.3K, tv 23.3K, shampoo 22.5K, monitor 14.7K, watch 9.8K, trainers 9.4K, umbrella 7.2K.
# Also sized: laptop 22.4K, perfume 16.6K, aftershave 7.8K (covered). Not built: ashwagandha 8.8K (safety concerns), graphics card 6.5K, washing machine 6.4K,
# dishwasher 6.4K, jeans 5.8K, omega 3 5.2K, lamp 4.8K, fridge freezer 4.6K, electric bike 3.2K, wellies 2.8K, probiotics 2.4K.
exec(open("tools/_hdr1218b.py").read())
import os, sys
NEW=[]
NEWP = {
"B0CXDDWRK2":(5.95,'Head & Shoulders Classic Clean Anti-Dandruff Shampoo 750ml',"41S5NatJYwL"),
"B09DDM36MW":(6.62,'OGX Repairing Argan Oil of Morocco Shampoo 577ml',"31AUemAO2HL"),
"B0GY574PC9":(14.48,"L'Oreal Paris Elvive Hydra Hyaluronic Haircare Duo","41l7yT5jXkL"),
"B0GS3DXW8J":(8.13,'Aussie Miracle Moist Shampoo 600ml',"31NyjUTh66L"),
"B0DQV8G9HR":(12.93,'Nizoral Anti-Dandruff Treatment Shampoo, 100ml',"41EnODcwCHL"),
"B08ZT9HCPS":(21.09,'REDKEN Shampoo, All Soft, 500ml',"31RFivKUPyL"),
"B002PHM74S":(25.28,'Fulton Huntsman Umbrella Black',"31HqJX3ApOL"),
"B071CWYNNW":(17.73,'Totes Clear Canopy Automatic Open Foldable Umbrella',"31bVziyUbRL"),
"B0160HYB8S":(22.95,'Repel Windproof Travel Umbrella',"41arzdH6v3L"),
"B075MDJ87H":(22.49,'ACEIken Golf Umbrella Windproof Large 62 Inch',"41CZDgxcS3L"),
"B08NP8WMTH":(58.6,'Senz Large Stick Storm Umbrella - Pure Black',"318OmkL67qS"),
"B0983MDW1R":(74.99,"Nike Men's Court Vision Low Sneaker, White","21KfC7UXCNL"),
"B0BYB7NPL6":(50.98,"Skechers Men's Garza Gervin Loafer Trainer","31ehLNrahxL"),
"B096H5WBM1":(61,'Reebok Men Club C 85 Sneaker',"31NFtkEBACL"),
"B077CY72R6":(28.31,'PUMA Unisex Smash v2 Trainers',"31kcMfccCpL"),
"B07D7354RF":(61.99,'adidas Samba Og, White',"31qvraOSCAL"),
"B00FLMCJMY":(16.99,'CASIO STANDARD DIGITAL WATCH F-91W',"41z96ex1oaL"),
"B00P9F9890":(49.99,'Sekonda Jenson Mens Analogue Watch 44mm',"41GKQdz0kEL"),
"B0070Y60K8":(54.99,'Weekender Timex Central Park Quartz Watch',"41uAz5pi0bL"),
"B01MZAQ5OQ":(120.65,"Citizen Eco-Drive Men's Chronograph Watch CA0641-16X","51yUpHw1c5L"),
"B00F1D88FA":(23,'Sekonda Elizabeth Womens Analogue Watch 33mm',"41ggaVVOIXL"),
"B003PO22H2":(12.99,'Logitech K120 Wired Keyboard for Windows',"31WfceDmPHL"),
"B001QT6V7A":(35.99,'Microsoft Wired Keyboard 600, UK Layout - Black',"41wYV0VrjNS"),
"B0DD47YP27":(69.99,'CHERRY STREAM DESKTOP COMFORT, Wireless Keyboard & Mouse Combo, UK Layout',"31+MMD21JgL"),
}
if "inject" in sys.argv:  # run after the price bot has finished, so the two don't edit data/amz-prices.json at once
    raw=open("data/amz-prices.json").read(); pr=json.loads(raw); lines=raw.split("\n",2); ind=(len(lines[1])-len(lines[1].lstrip())) if len(lines)>1 and lines[1].strip() else None; n=0
    for a,(p,t,im) in NEWP.items():
        if "asin="+a in pr: continue
        pr["asin="+a]={"p":p,"at":"2026-12-24T21:40:00.000Z","title":t,"img":f"https://m.media-amazon.com/images/I/{im}._SL500_.jpg","asin":a,"h":[["2026-12-24",p,a]]}; n+=1
    open("data/amz-prices.json","w").write(json.dumps(pr,ensure_ascii=False,indent=ind,separators=None if ind else (",",":"))+("\n" if raw.endswith("\n") else "")); print("injected",n); sys.exit()
for a,(p,t,im) in NEWP.items(): BY[a]={"p":p,"at":"2026-12-24T21:40","title":t,"asin":a}
T={a:(v["p"],v["title"]) for a,v in BY.items() if v.get("p")}
def best(slug, thing, short, picks, faqs, see, tags=("home",)):
    lead, cheap = picks[0][1], min(picks, key=lambda x: T[x[1]][0])[1]
    seo = f"Best {thing} UK: Top Picks from {P(cheap)} (Prices Checked {{{{checked}}}})"
    faqs = faqs + [("How did you choose these?", "By today's Amazon UK price, the features on each listing and how well known the model is. We haven't lab-tested them; we track the prices every morning so you can see what each one really costs.")]
    page(slug, f"Best {thing} UK: which to buy and today's prices", seo, f"The best {' '.join(w if w in ('WiFi','SD','SSDs') else w[0].lower()+w[1:] for w in thing.split())} to buy in the UK, with today's Amazon prices from {P(cheap)}: our top pick, the cheapest worth having and the upgrade.", short, picks, faqs, see, tags)
g="great"; o="good"




best("best-keyboard-uk","Keyboards",f"the Logitech MX Keys S ({P('B07W4DG9WN')}) is our pick if you type all day. The Logitech K120 is the cheapest at {P('B003PO22H2')}, and the Pebble Keys 2 ({P('B07W6H8GY7')}) is the best small wireless one",
[("Logitech MX Keys S","B07W4DG9WN","Best overall",g,"Wireless, low profile, quiet."),("Logitech K120 (wired)","B003PO22H2","Cheapest",g,"Full size, spill resistant."),("Logitech Pebble Keys 2 K380s","B07W6H8GY7","Best small wireless",g,"Switches between devices."),("Microsoft Wired Keyboard 600 (UK)","B001QT6V7A","Best simple wired",o,"UK layout."),("CHERRY Stream Desktop Comfort (UK)","B0DD47YP27","Best with a mouse",o,"Keyboard and mouse set, UK layout."),("Apple Magic Keyboard (British English)","B0DL6LXVY5","Best for Mac",o,"UK layout."),("Keychron K2 HE","B0F63BK4ZB","Best mechanical",o,"Check the layout before you buy.")],
[("How do I know it's a UK layout?","A UK keyboard has a tall Enter key and the pound sign on 3. Look for UK or British English on the listing, because some sellers list US versions."),("Wired or wireless?","Wired is cheaper and never needs charging. Wireless keeps your desk clear, and many can switch between a computer, tablet and phone."),("Will any keyboard work with a Mac?","Most will, but some keys are in different places. One made for Mac, or with a Mac mode, saves the hassle.")],
[("Best gaming keyboard","best-gaming-keyboard-uk"),("Best wireless mouse","best-wireless-mouse-uk"),("Best monitor","best-monitor-uk")],("tech",))
best("best-tv-uk","TVs",f"the Hisense 55-inch E6 ({P('B0GV57GHGL')}) is our pick for most living rooms. The TCL 43-inch 4K is {P('B0GZPVKBN9')}, and the TCL 55-inch P8L Mini LED ({P('B0GY53DBN5')}) is the one for brighter, punchier pictures",
[("Hisense 55-inch 55E6STUK 4K","B0GV57GHGL","Best overall",g,"4K smart TV."),("TCL 43-inch 43V6D-UK 4K","B0GZPVKBN9","Best small 4K TV",g,"Fire TV built in, Dolby Atmos."),("Samsung 43-inch U8000H 4K","B0GYZQ5XDK","Best small Samsung",o,"4K, HDR10+."),("Samsung 55-inch U7020H 4K","B0GWJGV816","Best cheap 55-inch",g,"4K, HDR10+."),("Hisense 65-inch 65E6STUK 4K","B0GV4T4VYK","Best 65-inch for the money",g,"4K smart TV."),("TCL 55-inch 55P8L-UK Mini LED","B0GY53DBN5","Best picture under £600",o,"Dolby Vision and Atmos, Google TV."),("TCL 75-inch 75T6C-UK QLED","B0DW8RJSG6","Best big screen",o,"Fire TV built in, Dolby Vision.")],
[("What size TV do I need?","Measure how far you sit from the screen. As a rough guide, 43-inch suits up to about 1.7m, 55-inch about 2.1m and 65-inch about 2.5m."),("Is QLED or OLED better?","OLED has perfect blacks, so films look best in a dark room. QLED and Mini LED get brighter, so they suit sunny rooms and usually cost less."),("When are TVs cheapest?","Black Friday, the January sales, and spring when last year's models are cleared. You can [check if today's price is a good one](/amazon-price-checker/)."),("Do I need a TV licence?","In the UK you need one to watch or record live TV on any channel or service, or to use BBC iPlayer.")],
[("55-inch TV deals","55-inch-tv-deals-uk"),("65-inch TV deals","65-inch-tv-deals-uk"),("OLED TV deals","oled-tv-deals-uk")],("tech","home"))
best("best-shampoo-uk","Shampoos",f"Aussie Miracle Moist 600ml ({P('B0GS3DXW8J')}) is our pick for dry hair. For dandruff, Head & Shoulders Classic Clean 750ml is {P('B0CXDDWRK2')}, and it's the cheapest here",
[("Aussie Miracle Moist 600ml","B0GS3DXW8J","Best for dry hair",g,"Big bottle."),("Head & Shoulders Classic Clean 750ml","B0CXDDWRK2","Cheapest, and best for dandruff",g,"Anti-dandruff."),("OGX Argan Oil of Morocco 577ml","B09DDM36MW","Best sulphate-free",g,"Repairing."),("L'Oreal Elvive Hydra Hyaluronic duo","B0GY574PC9","Best set",o,"400ml shampoo and 300ml conditioner."),("Nizoral Anti-Dandruff 100ml","B0DQV8G9HR","Best for stubborn dandruff",o,"A medicated shampoo, so read the leaflet."),("Redken All Soft 500ml","B08ZT9HCPS","Best salon brand",o,"With argan oil."),("OLAPLEX No.4 250ml","B07D37PQGL","Best for bleached hair",o,"Bond repair.")],
[("How often should I wash my hair?","Whatever suits it. Oily hair may need washing every day or two, and dry, curly or coily hair often does better with less."),("Is sulphate-free better?","It's gentler, which suits dry, curly or coloured hair. If your hair gets greasy quickly, a normal shampoo cleans better."),("What if dandruff won't go away?","Try an anti-dandruff shampoo for about a month. See your GP if it's still bad, very itchy, or your scalp is red or swollen."),("Do hair growth shampoos work?","There's little good evidence that shampoo regrows hair. Speak to a pharmacist or GP if you're losing hair.")],
[("Hair dryer deals","hair-dryer-deals-uk"),("Best moisturiser","best-moisturiser-uk"),("Beauty gift sets","beauty-gift-sets-uk")],("beauty",))
best("best-monitor-uk","Monitors",f"the LG 27-inch 27U411B ({P('B0GZR4M1ZX')}) is our pick for everyday work, and the cheapest here. The Samsung ViewFinity S7 ({P('B0HG2VK6RD')}) is sharper at 4K, and the MSI MAG 275QF ({P('B0D1R9TMX7')}) is better for games",
[("LG 27U411B 27-inch Full HD","B0GZR4M1ZX","Best overall and cheapest",g,"144Hz IPS."),("Dell P2425H 24-inch Full HD","B0CZ7N3RH8","Best for small desks",o,"100Hz IPS, USB hub."),("Samsung ViewFinity S7 27-inch 4K","B0HG2VK6RD","Best cheap 4K",g,"60Hz IPS, HDR10."),("BenQ GW2790 27-inch","B0CQ2YLVJR","Best for tired eyes",o,"100Hz IPS, low blue light."),("MSI MAG 275QF 27-inch","B0D1R9TMX7","Best for games",g,"2560 x 1440, 180Hz."),("Dell 27 Plus USB-C S2725DC","B0FQ5B9BB1","Best for laptops",o,"One USB-C cable, 2560 x 1440."),("AOC CU34G4AD 34-inch ultrawide","B0GWDZGT4T","Best ultrawide",o,"Curved, 180Hz.")],
[("What size monitor should I get?","24-inch is fine for a small desk. 27-inch is the most popular size, and it looks best at 1440p or 4K."),("Can I charge my laptop from a monitor?","Yes, if the monitor has USB-C power delivery and your laptop supports it. Check the wattage against your laptop's charger."),("Do I need 4K?","It makes text sharper, which helps if you read or edit all day. For games, a faster 1440p screen is often a better buy.")],
[("Gaming monitor deals","gaming-monitor-deals-uk"),("Best monitor light bar","best-monitor-light-bar-uk"),("Best keyboard","best-keyboard-uk")],("tech",))
best("best-watch-uk","Watches",f"the Casio F-91W ({P('B00FLMCJMY')}) is still our favourite cheap watch. For something smarter, the Sekonda Jenson is {P('B00P9F9890')}, and the Citizen Eco-Drive ({P('B01MZAQ5OQ')}) runs on light, so it never needs a battery change",
[("Casio F-91W","B00FLMCJMY","Best cheap watch",g,"Digital, with light and alarm."),("Sekonda Elizabeth (women's)","B00F1D88FA","Best cheap women's watch",g,"33mm, rose gold."),("Sekonda Jenson (men's)","B00P9F9890","Best dressy watch for the money",g,"44mm steel bracelet, 50m water resistance."),("Timex Weekender","B0070Y60K8","Best casual",o,"Nylon strap you can swap."),("Casio G-Shock Classic Octagon","B07WDD3YW9","Toughest",g,"Chronograph."),("Citizen Eco-Drive CA0641","B01MZAQ5OQ","Best with no battery to change",o,"Chronograph, light powered."),("Seiko 5 SNXS79","B004YDLF3A","Best automatic",o,"Winds itself as you move.")],
[("Quartz or automatic?","Quartz runs on a battery, keeps better time and costs less. An automatic winds itself from your movement, and people love it for the craft."),("Can I swim with it?","As a rule, 30m means splashes only, 50m is fine for swimming and 100m for snorkelling."),("Do you mean a smartwatch?","For fitness and phone alerts, see [smartwatch deals](/guides/smartwatch-deals-uk/).")],
[("Smartwatch deals","smartwatch-deals-uk"),("Garmin Forerunner deals","garmin-forerunner-deals-uk")],("tech",))
best("best-trainers-uk","Trainers",f"the adidas Samba OG ({P('B07D7354RF')}) is our pick, and the PUMA Smash v2 is the cheapest here at {P('B077CY72R6')}. Prices change with size and colour, so check yours",
[("adidas Samba OG","B07D7354RF","Best overall",g,"Classic gum sole."),("PUMA Smash v2","B077CY72R6","Cheapest",g,"Suede."),("Skechers Garza Gervin slip-ins (men's)","B0BYB7NPL6","Easiest to put on",g,"Hands-free, memory foam."),("Reebok Club C 85","B096H5WBM1","Best plain white",o,"Goes with anything."),("adidas Gazelle","B0BL1K7SNW","Best in suede",o,"Slim shape."),("Nike Court Vision Low","B0983MDW1R","Best cheap Nike",o,"Basketball style."),("New Balance 530","B088WYKGLK","Most comfortable",o,"Chunkier, cushioned sole.")],
[("Why does the price change when I pick my size?","Amazon prices each size and colour separately. The price here is for the version we track."),("Can I run in these?","They're for everyday wear. For running, see [the best running shoes](/guides/best-running-shoes-uk/)."),("How do I spot fakes?","Look for sold by Amazon, or the brand itself, on the listing, and be wary of a price that looks too good.")],
[("Best running shoes","best-running-shoes-uk"),("Best shoe rack","best-shoe-rack-uk")],("fitness",))
best("best-umbrella-uk","Umbrellas",f"the Repel windproof travel umbrella ({P('B0160HYB8S')}) is our pick: it opens and folds at the press of a button. The totes clear canopy is the cheapest here at {P('B071CWYNNW')}, and the Senz Large ({P('B08NP8WMTH')}) is built for storms",
[("Repel windproof travel umbrella","B0160HYB8S","Best overall",g,"Folds small, opens and closes automatically."),("totes clear canopy automatic","B071CWYNNW","Cheapest",g,"You can see where you're going."),("ACEIken 62-inch golf umbrella","B075MDJ87H","Best for two people",o,"Vented double canopy."),("Fulton Huntsman","B002PHM74S","Best classic",o,"Full-length walking style."),("Senz Large storm umbrella","B08NP8WMTH","Best in strong wind",g,"Shaped to stay the right way out.")],
[("What makes an umbrella windproof?","A vented double canopy lets gusts through, and flexible ribs bend instead of snapping. No umbrella is safe in a gale, so put it away."),("How do I make one last?","Let it dry open before you fold it away, so the ribs don't rust and the canopy doesn't go mouldy.")],
[("Best winter jacket","best-winter-jacket-uk"),("Best walking boots","best-walking-boots-uk"),("Best flask","best-flask-uk")],("home",))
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
