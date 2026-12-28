# 28 Dec 06:45: UK Bing volumes: generator 5.3K, thermometer 5.2K, fan 4.3K, leaf blower 3.2K, shelves 3K, mascara 2.5K, cot 2.3K. Electric bikes (2.9K) left out: most listings aren't road-legal.
exec(open("tools/_hdr1218b.py").read())
import os, sys
NEW=[]
NEWP = {
"B0CYPKY7NQ":(199,"Jackery Explorer 240 v2 Portable Power Station, 256Wh, 300W AC","41lLDlPaYIL"),
"B0FLJH3ZZY":(209,"Anker SOLIX C300X, 300W 288Wh Portable Power Station","41xtiAkpV+L"),
"B0GMCHYHQR":(499,"EF ECOFLOW DELTA 3 Classic Portable Power Station, 1024Wh, 1800W AC","31MXZ2sZCBL"),
"B0H7W5JSF7":(369.99,"3300W Petrol Generator, Portable Inverter Generator with Pure Sine Wave","514GviF6dwL"),
"B00NVMIO02":(45.25,"Braun ThermoScan 7 Ear thermometer, Age Precision Technology","41rEPXOFUbL"),
"B085C7TCTC":(5.99,"Digital Thermometer, Results in 10 Seconds, Baby Adult","41xTjZ8vPBL"),
"B074XND445":(16.08,"ThermoPro TP17 Digital Meat Thermometer with Dual Probes","41yO9Jj9ecL"),
"B09VC5PKN5":(5.29,"TempPro TP157 Digital Hygrometer, Indoor Thermometer, Baby Room Thermometer","41IqV3HkJkL"),
"B0D2LQGJ2V":(79,"MEATER SE Smart Bluetooth Wireless Meat Thermometer","41kSAAaUbiL"),
"B0FJFW7XZY":(249,"Dyson Cool CF1 Desk Fan, White and Silver, Bladeless","31GyN07rIuL"),
"B0HDCCJN4N":(69.99,"Meaco Sefte 19 inch Ultra Quiet Tower Fan with Remote Control","311QHtALUBL"),
"B0DBR7F8N8":(18.95,"A2Z 16 Inch Pedestal Fan 40W With 3 Speed And Adjustable Height Black","21AIK7s5mEL"),
"B0BTZXZP1H":(56.99,"Bosch Cordless Leaf Blower UniversalLeafBlower 18V-130, Without Battery","41NZ6H-tmGL"),
"B09Q961ZTN":(62.99,"Einhell Cordless Leaf Blower 18V PXC Without Battery","31-sumiFCUL"),
"B07MY66F7W":(146.9,"Black+Decker BEBLV300-QS 3-in-1 Electric Leaf Vacuum/Leaf Blower 3000W","4172IYSF4ML"),
"B07SWQS9VL":(322,"Stihl BG56C-E 27.2cc Petrol Leaf Blower","31i2kurV0xL"),
"B08GY3ZG3G":(27.99,"Harbour Housewares Modern Floating Wall Shelf, 60cm, Black, Pack of 3","312qoCX2PGL"),
"B0DJR2QPKC":(23.99,"Garage Shelving Units, 5 Tier Heavy Duty Metal Boltless Racking","414i5k64CFL"),
"B08ZJ3S3YS":(29.99,"VASAGLE Ladder Shelf, 5-Tier Bookshelf, Rustic Brown and Matte Black","31rXMa5yGYL"),
"B086ZCMMLX":(25.99,"SONGMICS Shelving Unit, Adjustable Storage Shelves, 5-Tier, 30 x 75 x 150 cm","41HscSvUqhL"),
"B06W2G5YQ5":(269,"Obaby Stamford Sleigh Classic Cot Bed, White","515BOgz3raL"),
"B07RV9T5SH":(169,"Tutti Bambini Modena 3-in-1 Convertible Cot Bed, Oak 140x70cm","41sYupg2coL"),
"B0DPXZ9TNX":(139.99,"Love For Sleep LEVI Baby Cot Bed 120x60cm with Drawer and Mattress","41S-hgy5aoL"),
"B07DJ39C94":(33,"Red Kite Sleeptight Travel Cot, Grey","31V2qH26YsL"),
}
if "inject" in sys.argv:  # run after the price bot has finished, so the two don't edit data/amz-prices.json at once
    raw=open("data/amz-prices.json").read(); pr=json.loads(raw); lines=raw.split("\n",2); ind=(len(lines[1])-len(lines[1].lstrip())) if len(lines)>1 and lines[1].strip() else None; n=0
    for a,(p,t,im) in NEWP.items():
        if "asin="+a in pr: continue
        pr["asin="+a]={"p":p,"at":"2026-12-28T06:45:00.000Z","title":t,"img":f"https://m.media-amazon.com/images/I/{im}._SL500_.jpg","asin":a,"h":[["2026-12-28",p,a]]}; n+=1
    open("data/amz-prices.json","w").write(json.dumps(pr,ensure_ascii=False,indent=ind,separators=None if ind else (",",":"))+("\n" if raw.endswith("\n") else "")); print("injected",n); sys.exit()
for a,(p,t,im) in NEWP.items(): BY[a]={"p":p,"at":"2026-12-28T06:45","title":t,"asin":a}
T={a:(v["p"],v["title"]) for a,v in BY.items() if v.get("p")}
def best(slug, thing, short, picks, faqs, see, tags=("home",)):
    lead, cheap = picks[0][1], min(picks, key=lambda x: T[x[1]][0])[1]
    seo = f"Best {thing} UK: Top Picks from {P(cheap)} (Prices Checked {{{{checked}}}})"
    faqs = faqs + [("How did you choose these?", "By today's Amazon UK price, the features on each listing and how well known the model is. We haven't lab-tested them; we track the prices every morning so you can see what each one really costs.")]
    page(slug, f"Best {thing} UK: which to buy and today's prices", seo, f"The best {' '.join(w if w in ('WiFi','SD','SSDs','PCs','USB','TVs') else w[0].lower()+w[1:] for w in thing.split())} to buy in the UK, with today's Amazon prices from {P(cheap)}: our top pick, the cheapest worth having and the upgrade.", short, picks, faqs, see, tags)
g="great"; o="good"





best("best-generator-power-station-uk","Generators and Power Stations",f"for camping or keeping the Wi-Fi and phones on in a power cut, the Jackery Explorer 240 v2 battery power station ({P('B0CYPKY7NQ')}) is our pick, and the cheapest here. To run a fridge or a kettle for a while, the EcoFlow Delta 3 Classic is {P('B0GMCHYHQR')}. A petrol inverter generator that can run all day is {P('B0H7W5JSF7')}",
[("Jackery Explorer 240 v2 (256Wh)","B0CYPKY7NQ","Best for most people, and cheapest",g,"300W sockets. Light enough to carry in one hand."),("Anker SOLIX C300X (288Wh)","B0FLJH3ZZY","Best for charging laptops",g,"300W, with 140W USB-C charging and a strap."),("EcoFlow Delta 3 Classic (1,024Wh)","B0GMCHYHQR","Best for power cuts at home",g,"1,800W output, charges in about an hour as listed."),("3,300W petrol inverter generator","B0H7W5JSF7","Best for long jobs outdoors",o,"Up to 14 hours on a tank as listed. Outdoors only.")],
[("Generator or power station?","A power station is a big battery: silent, no fumes and safe indoors, but it runs out. A petrol generator keeps going as long as you have fuel, but it's noisy and must stay outside."),("Can I use a petrol generator indoors?","No, never, and not in a garage or shed or by an open window either. It gives off carbon monoxide, which can kill. Fit a carbon monoxide alarm at home."),("What size do I need?","Add up the watts of everything you'll run at once and pick an output above that. For how long it lasts, look at the watt-hours (Wh): a 256Wh battery runs a 25W device for up to about 10 hours before losses."),("Can I plug one into my house?","Not into a wall socket: that can electrocute you or someone working on the lines. Plug appliances straight into it, or have an electrician fit a changeover switch.")],
[("Best tent","best-tent-uk"),("Best batteries","best-batteries-uk"),("Best head torch","best-head-torch-uk")])
best("best-thermometer-uk","Thermometers",f"to check a temperature at home, a simple digital thermometer ({P('B085C7TCTC')}) does the job, and the Braun ThermoScan 7 ear thermometer is the quick one at {P('B00NVMIO02')}. For cooking, the ThermoPro TP17 is {P('B074XND445')}, and for a room the TempPro TP157 is {P('B09VC5PKN5')}",
[("Digital thermometer, 10-second reading","B085C7TCTC","Best for a first aid box",g,"For adults and children, and it reads quickly."),("Braun ThermoScan 7 ear thermometer","B00NVMIO02","Best for quick checks",g,"Colour-coded screen that adjusts for age."),("ThermoPro TP17 meat thermometer","B074XND445","Best for cooking",g,"Two probes, so you can check two joints at once."),("TempPro TP157 room thermometer","B09VC5PKN5","Best for a room, and cheapest",g,"Shows humidity too."),("MEATER SE wireless meat thermometer","B0D2LQGJ2V","Best upgrade for roasts and BBQs",o,"No wires, and the app tells you when it's done.")],
[("What counts as a high temperature?","The NHS says 38C or more. If a baby under 3 months has 38C or higher, or a baby of 3 to 6 months has 39C or higher, get medical help straight away: call 111 or your GP."),("Which thermometer is best for a baby?","The NHS advises a digital thermometer under the armpit for children under 5. Ear thermometers are quick, but they can read wrong if they aren't placed properly."),("What temperature should meat reach?","The Food Standards Agency says 70C for 2 minutes in the middle, or 75C for 30 seconds. Check the thickest part."),("What should a baby's room be?","The Lullaby Trust says 16 to 20C.")],
[("Best baby monitor","best-baby-monitor-uk"),("Best blood pressure monitor","best-blood-pressure-monitor-uk"),("Best BBQ","best-bbq-uk")])
best("best-fan-uk","Fans",f"the DREO tower fan ({P('B09MKPDJRT')}) is our pick, because it's quiet and has a remote{{{{below:B09MKPDJRT:72| (it was £79.99 until 27 December)|}}}}. The Meaco Sefte 19-inch is {P('B0HDCCJN4N')} and a basic pedestal fan is {P('B0DBR7F8N8')}. Winter is a good time to buy, before the first hot week",
[("DREO silent tower fan with remote","B09MKPDJRT","Best overall",g,"20dB at its quietest as listed."),("Meaco Sefte 19-inch tower fan","B0HDCCJN4N","Best for bedrooms",g,"12 speeds, night mode and a 12-hour timer."),("A2Z 16-inch pedestal fan","B0DBR7F8N8","Cheapest",g,"Three speeds and adjustable height."),("Honeywell QuietSet stand fan","B07CHNGPFX","Best cheap stand fan with a timer",g,"Five speeds."),("Shark FlexBreeze HydroGo","B0F5WXNQM4","Best cordless",o,"Runs without a plug and can add a fine mist."),("Dyson Cool CF1 desk fan","B0FJFW7XZY","Best looking, and dearest",o,"No blades, and you can set it from an app.")],
[("Tower fan or pedestal fan?","A tower takes less floor space and is usually quieter. A pedestal fan moves more air for the money and can be raised above a bed."),("Do fans cool a room?","No, they cool you by moving air over your skin, so switch it off when you leave. In very hot weather, open windows when it's cooler outside than in."),("Do fans cost a lot to run?","No, far less than air conditioning. Check the watts on the listing: most fans use between 20W and 60W."),("When are fans cheapest?","Usually in autumn and winter. Prices rise and models sell out in the first heatwave.")],
[("Air purifier deals","air-purifier-deals-uk"),("Electric heater deals","electric-heater-deals-uk")])
best("best-leaf-blower-uk","Leaf Blowers",f"for most gardens, the Bosch 18V cordless blower ({P('B0BTZXZP1H')}) is our pick if you already have a Bosch 18V battery, and the Einhell 18V is stronger at {P('B09Q961ZTN')}. Both are sold without a battery. To hoover leaves up too, the Black+Decker 3-in-1 is {P('B07MY66F7W')}",
[("Bosch UniversalLeafBlower 18V-130, no battery","B0BTZXZP1H","Best for Bosch battery owners, and cheapest",g,"Check that your battery fits: it uses the green Bosch 18V range."),("Einhell PXC 18V, no battery","B09Q961ZTN","Best cordless power for the money",g,"Brushless motor and a turbo switch."),("Black+Decker 3000W blower, vacuum and shredder","B07MY66F7W","Best for collecting leaves",g,"Plugs in, with a 72L backpack bag."),("Stihl BG56C-E petrol","B07SWQS9VL","Best for big gardens",o,"27.2cc petrol engine, no cable or battery.")],
[("Do leaf blowers come with a battery?","Often not. Both cordless ones here are the tool only, so add a battery and charger unless you already own one from the same range."),("Blower or blower vacuum?","A blower is quicker for paths and lawns. A vacuum with a shredder saves raking and turns leaves into mulch for the garden."),("When can I use one?","There's no set legal time for gardens, but councils can act on noise. Stick to the middle of the day, and not early on Sundays."),("Do I need ear protection?","With petrol and high-power models, yes, plus eye protection. Check the noise rating in the manual.")],
[("Best garden furniture","best-garden-furniture-uk"),("Best pressure washer","best-pressure-washer-uk"),("Best cordless drill","best-cordless-drill-uk")])
best("best-shelves-uk","Shelves and Shelving Units",f"for a garage or a cupboard, the Songmics five-tier unit ({P('B086ZCMMLX')}) is our pick. For a living room the Vasagle ladder shelf is {P('B08ZJ3S3YS')}, and for walls three Harbour Housewares floating shelves are {P('B08GY3ZG3G')}",
[("Songmics five-tier shelving unit","B086ZCMMLX","Best for most jobs",g,"Holds 130kg a shelf as listed. 75 x 30 x 150cm."),("Vasagle five-tier ladder shelf","B08ZJ3S3YS","Best for a living room",g,"Rustic brown and black."),("Harbour Housewares floating shelves, set of 3","B08GY3ZG3G","Best for walls",g,"60cm each."),("Five-tier metal garage racking","B0DJR2QPKC","Cheapest",g,"Slots together without bolts.")],
[("How much weight can a floating shelf hold?","It depends on the wall as much as the shelf. Fix into brick or a wooden stud where you can. On plasterboard, use proper hollow-wall fixings and keep it light."),("Do I need to fix a tall unit to the wall?","Yes, especially with children around, because it can tip over. Most units come with a wall strap or bracket."),("How deep should shelves be?","About 20 to 25cm for books, 30cm for folded clothes and 40cm or more for storage boxes in a garage."),("Will metal shelves rust in a shed?","Galvanised or powder-coated ones last best. Keep them off a damp floor.")],
[("Best bookcase","best-bookcase-uk"),("Best home storage","best-home-storage-uk")])
best("best-cot-uk","Cots and Cot Beds",f"the Tutti Bambini Modena ({P('B07RV9T5SH')}) is our pick, because it turns into a toddler bed and a small sofa. The Love For Sleep Levi comes with a mattress and a drawer at {P('B0DPXZ9TNX')}, and the Red Kite travel cot is the cheapest at {P('B07DJ39C94')}",
[("Tutti Bambini Modena 3-in-1 cot bed, 140x70cm","B07RV9T5SH","Best overall",g,"Adjustable mattress height. Check whether a mattress is included before you order."),("Love For Sleep Levi cot bed with mattress, 120x60cm","B0DPXZ9TNX","Best with a mattress included",g,"Has a large drawer underneath."),("Red Kite Sleeptight travel cot","B07DJ39C94","Best for travel, and cheapest",g,"Folds up for trips and grandparents' houses."),("Obaby Stamford sleigh cot bed","B06W2G5YQ5","Best looking",o,"Classic sleigh shape in white.")],
[("Cot or cot bed?","A cot suits a baby until about 2 or 3. A cot bed is bigger and turns into a toddler bed, so it lasts longer."),("What mattress does a baby need?","The NHS says firm, flat and waterproof, and it should fit the cot with no gaps. Buy a new one if you can."),("How should a baby sleep in a cot?","The NHS advises putting a baby on their back, with their feet at the foot of the cot, no pillows, bumpers or loose bedding, and in the same room as you for the first 6 months."),("What safety standard should a cot meet?","Look for BS EN 716 on the label. Be careful with second-hand cots: check that nothing is loose and that the bars are close enough together.")],
[("Best baby monitor","best-baby-monitor-uk"),("Best thermometer","best-thermometer-uk"),("Best chest of drawers","best-chest-of-drawers-uk")])
best("best-mascara-uk","Mascaras",f"the Maybelline Lash Sensational Sky High ({P('B08WR5CPNB')}) is our pick for length. Max Factor 2000 Calorie is a classic for volume at {P('B001GNBW0W')}, and the cheapest is Rimmel Extra Super Lash at {P('B001KYVX2E')}",
[("Maybelline Sky High, black","B08WR5CPNB","Best overall",g,"For length, with a bendy brush."),("Max Factor 2000 Calorie","B001GNBW0W","Best for volume on a budget",g,"A classic that has been around for years."),("Rimmel Extra Super Lash","B001KYVX2E","Cheapest",g,"A simple everyday black mascara."),("Maybelline Sky High, brown","B0BNJ6XS8Y","Best for a softer look",g,"The same mascara in brown."),("Benefit BADgal Bang","B07F2PMN65","Best to treat yourself",o,"Big volume from a premium brand.")],
[("How long does mascara last?","Replace it about every 3 to 6 months. Look for the little open-jar symbol on the pack, and throw it away sooner if it dries out, smells odd or you've had an eye infection."),("Waterproof or washable?","Washable comes off more easily and is kinder to lashes day to day. Keep waterproof for weddings, swimming and hot days, and use a proper remover."),("Black or brown?","Black gives the most drama. Brown looks softer, especially on fair lashes."),("How do I stop clumps?","Wipe the brush first, wiggle it from the roots and let the first coat dry before adding another.")],
[("Best foundation","best-foundation-uk"),("Best moisturiser","best-moisturiser-uk")],("beauty",))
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
