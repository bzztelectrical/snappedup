# 23 Dec 12:31 pulse. Bing UK impressions (3 months): sewing machine 3.1K, printer ink 2.2K, dog bed 1.5K. Prices /api/amz 23 Dec 12:40.
exec(open("tools/_hdr1218b.py").read())
import os, sys
NEW=[]
NEWP = {"B07XBNC3BR":(165.79,"SINGER M1505 Sewing Machine","31IihiwFv8L"),"B0DG8VJG9J":(118,"Janome 224A Sewing Machine","31N2u72omXL"),"B00A27XD0K":(295,"Brother Innov-is 15 Electronic Sewing Machine","31eg76vRGcL"),
"B0GF865XLS":(35.69,"Bedsure Orthopedic Dog Bed Large 89x64cm","51bgnyER3yL"),"B0DR1MY5BX":(30.99,"Feandrea Dog Bed Sofa Medium","41ftMKagZbL"),"B0039CIZBC":(39.59,"Danish Design Hunter Tweed Dog Bed","41nk3kosBmL"),
"B01KM5ZHD2":(41.99,"HP 304XL High Yield Black Original Ink Cartridge","51Gr4rZ9q4L"),"B08BXSR45Z":(33.1,"Epson EcoTank 102 Genuine Multipack Ink Bottles","41OAplVgG6L"),"B0GV5CJPJN":(48.5,"HP 903XL Black Original Ink Cartridge","41moGgSA51L"),
"B0CHDM8VVZ":(359,"Bambu Lab P1S 3D Printer","310MKMdMPvL"),"B0GQ98KT2C":(469.99,"Anycubic Kobra X Combo 3D Printer","41DCsYbnh-L"),
"B0D7RR21ZK":(10,"Cushelle Simply Soft Toilet Roll 24 Rolls","51YZ8zAF2KL"),"B0GCJT84VD":(16.39,"Bold Lavender and Camomile PODS","51iAYHcdBwL"),
"B0GKBJ6F7S":(89.95,"Withings Body Smart Scale","31K8FUzKApL"),"B0D2XRMJBV":(32.99,"eufy Smart Scale C20","41tt9VQ2coL")}
if "inject" in sys.argv:  # run after the price bot has finished, so the two don't edit data/amz-prices.json at once
    raw=open("data/amz-prices.json").read(); pr=json.loads(raw); lines=raw.split("\n",2); ind=(len(lines[1])-len(lines[1].lstrip())) if len(lines)>1 and lines[1].strip() else None; n=0
    for a,(p,t,im) in NEWP.items():
        if "asin="+a in pr: continue
        pr["asin="+a]={"p":p,"at":"2026-12-23T12:40:00.000Z","title":t,"img":f"https://m.media-amazon.com/images/I/{im}._SL500_.jpg","asin":a,"h":[["2026-12-23",p,a]]}; n+=1
    open("data/amz-prices.json","w").write(json.dumps(pr,ensure_ascii=False,indent=ind,separators=None if ind else (",",":"))+("\n" if raw.endswith("\n") else "")); print("injected",n); sys.exit()
for a,(p,t,im) in NEWP.items(): BY[a]={"p":p,"at":"2026-12-23T12:40","title":t,"asin":a}
T={a:(v["p"],v["title"]) for a,v in BY.items() if v.get("p")}
def best(slug, thing, short, picks, faqs, see, tags=("home",)):
    lead, cheap = picks[0][1], min(picks, key=lambda x: T[x[1]][0])[1]
    seo = f"Best {thing} UK: Top Picks from {P(cheap)} (Prices Checked {{{{checked}}}})"
    faqs = faqs + [("How did you choose these?", "By today's Amazon UK price, the features on each listing and how well known the model is. We haven't lab-tested them; we track the prices every morning so you can see what each one really costs.")]
    page(slug, f"Best {thing} UK: which to buy and today's prices", seo, f"The best {' '.join(w if w in ('WiFi','SD','SSDs') else w[0].lower()+w[1:] for w in thing.split())} to buy in the UK, with today's Amazon prices from {P(cheap)}: our top pick, the cheapest worth having and the upgrade.", short, picks, faqs, see, tags)
g="great"; o="good"
best("printer-ink-deals-uk","Printer Ink",f"genuine HP 305 two-packs are {P('B08T1HR5CS')}, a Canon PG-545XL black is {P('B00ET01FR4')} and an Epson 603 four-colour multipack {P('B07VVSTH27')}. Match the number on your old cartridge exactly: HP 304 and 305 look alike but don't swap",
[("HP 305 2-pack (black and colour)","B08T1HR5CS","For newer HP DeskJets",g,"Original HP."),("Epson 603 multipack","B07VVSTH27","All four colours",g,"Genuine Epson."),("Canon PG-545XL black","B00ET01FR4","High yield",o,"Genuine Canon."),("Epson EcoTank 102 bottles","B08BXSR45Z","For EcoTank printers",g,"All four colours."),("HP 304XL black","B01KM5ZHD2","For older HP DeskJets",o,"High yield, original HP."),("HP 903XL black","B0GV5CJPJN","For HP OfficeJet",o,"High yield, original HP.")],
[("Which ink does my printer take?","The number is on the old cartridge, inside the lid, or in your printer's settings. Letters such as XL just mean it holds more ink."),("Are XL cartridges better value?","Usually, because they cost less per page. If you rarely print, a standard one is less likely to dry out."),("Is compatible ink OK?","It can be much cheaper, but quality varies and some HP printers are set up to reject non-HP chips. Check your model first."),("How can I stop buying so much ink?","Switch to a tank printer. See our [best printers for home](/guides/best-printer-for-home-uk/).")],
[("Best printer for home","best-printer-for-home-uk"),("Photo printer deals","photo-printer-deals-uk")],("tech","home"))
best("best-sewing-machine-uk","Sewing Machines",f"beginners should start with the Brother LS14S ({P('B07B6KL7VZ')}): 14 stitches, a drop-in bobbin and a light. For thicker fabric like denim, the Singer 4411 Heavy Duty is {P('B008CCK4RC')}, and the computerised Brother Innov-is 15 is {P('B00A27XD0K')}",
[("Brother LS14S","B07B6KL7VZ","Best for beginners",g,"14 stitches, drop-in bobbin, LED light."),("Janome 224A","B0DG8VJG9J","Simple step up",o,"Mechanical machine."),("Singer M1505","B07XBNC3BR","Singer for home use",o,"Mechanical machine."),("Singer 4411 Heavy Duty","B008CCK4RC","Best for denim",g,"Made for thicker fabric."),("Brother Innov-is 15","B00A27XD0K","Best electronic",o,"Electronic stitch selection."),("Sew Amazing Kids Machine","B086QW7GBN","For children 6+",o,"Foot pedal and accessories.")],
[("What's the best sewing machine for a beginner?","A simple mechanical one with a drop-in bobbin and a handful of stitches. You'll rarely need more than straight, zigzag and buttonhole."),("Can a normal machine sew denim?","A few layers, with a denim needle and slow speed. For regular jeans repairs, get a heavy duty model.")],
[("Kids craft kits","kids-craft-kits-uk"),("Best pillow","best-pillow-uk")],("home","craft"))
best("best-dog-bed-uk","Dog Beds",f"the Bedsure orthopaedic bed ({P('B0GF865XLS')}, 89 x 64cm) is our pick for medium and large dogs. The Silentnight donut ({P('B08W47SZ3D')}) suits dogs that curl up, and the Feandrea sofa bed ({P('B0DR1MY5BX')}) is the cheapest",
[("Bedsure Orthopaedic Large","B0GF865XLS","Best overall",g,"89 x 64cm, raised sides."),("Feandrea Dog Sofa Medium","B0DR1MY5BX","Cheapest",g,"Orthopaedic, for medium dogs."),("EHEYCIGA Memory Foam Large","B0CRYWDWDG","Big dogs",o,"91 x 68 x 17cm, washable."),("Silentnight Donut","B08W47SZ3D","Dogs that curl up",o,"Soft raised edge."),("Danish Design Hunter Tweed","B0039CIZBC","Hard-wearing",o,"Fully washable.")],
[("What size dog bed do I need?","Measure your dog from nose to tail while lying down and add about 15cm. If in doubt, go bigger."),("How do I wash a dog bed?","Pick one with a removable cover and wash it every couple of weeks. Hoover the hair off first.")],
[("Christmas gifts for dogs","christmas-gifts-for-dogs-uk"),("Best carpet cleaner","best-carpet-cleaner-uk"),("Robot vacuum deals","robot-vacuum-deals-uk")],("pets",))
best("household-essentials-deals-uk","Household Essentials",f"Finish Power dishwasher tablets (110) are {P('B07VM1HQDJ')}, Ariel PODS (85 washes) {P('B0GCHXC91D')} and 24 Cushelle toilet rolls {P('B0D7RR21ZK')} on Amazon UK. Divide by the number of washes or rolls before you compare with the supermarket",
[("Finish Power All in One (110 tablets)","B07VM1HQDJ","Dishwasher",g,"110 tablets."),("Ariel PODS Original (85 washes)","B0GCHXC91D","Laundry",g,"85 washes."),("Cushelle Toilet Roll (24)","B0D7RR21ZK","Toilet roll",o,"24 rolls."),("Fairy Platinum tablets (113)","B0G6V5WBRV","Dishwasher upgrade",o,"113 capsules."),("Persil Non Bio capsules (75 washes)","B0GTWDP24V","Sensitive skin",o,"75 washes."),("Bold Lavender PODS","B0GCJT84VD","Scented laundry",o,"Laundry capsules."),("Duracell Plus AA (24)","B093C9B1HK","Batteries",g,"24 AA.")],
[("Is Amazon cheaper than the supermarket for these?","Sometimes. Big packs and Subscribe & Save often win, but supermarket loyalty offers can beat them. Compare the price per wash or per roll."),("What is Subscribe & Save?","A repeat delivery with a discount. You can skip or cancel it in your Amazon account at any time.")],
[("What to buy with an Amazon gift card","what-to-buy-with-amazon-gift-card-uk"),("Best smart plug","best-smart-plug-uk")])
best("best-3d-printer-uk","3D Printers",f"the Bambu Lab A1 mini kit ({P('B0GQMJ8QQT')}) is the one to start with: it arrives ready to use and is made for beginners. The Creality Ender-3 V3 Neo is {P('B0HGLSNRFR')}, and the enclosed Bambu Lab P1S {P('B0CHDM8VVZ')}",
[("Bambu Lab A1 mini + LED Lamp Kit","B0GQMJ8QQT","Best for beginners",g,"Ready to use."),("Creality Ender-3 V3 Neo","B0HGLSNRFR","Bigger prints",o,"220mm bed, up to 500mm/s, auto levelling."),("Bambu Lab P1S","B0CHDM8VVZ","Best upgrade",g,"Ready to use, enclosed."),("Anycubic Kobra X Combo","B0GQ98KT2C","Best for colour",o,"Native 7-colour printing.")],
[("What else do I need to start?","Filament: PLA is the easiest. Everything else for a first print usually comes in the box."),("Are 3D printers safe for children?","They have hot parts, so an adult should supervise. An enclosed printer in a ventilated room is the better choice.")],
[("STEM gifts for kids","stem-gifts-for-kids"),("Best tech gadgets","best-tech-gadgets-uk")],("tech",))
best("best-smart-scale-uk","Bathroom Scales",f"the Renpho Elis 1 ({P('B01N1UX8RW')}) is the best value smart scale, and the Salter 9049 ({P('B00KG58C7M')}) is a simple digital one with no app. The Withings Body Smart ({P('B0GKBJ6F7S')}) connects over Wi-Fi",
[("Renpho Elis 1","B01N1UX8RW","Best value",g,"App with 13 measurements."),("Salter 9049 Max","B00KG58C7M","Simplest",g,"Digital, no app needed."),("Eufy Smart Scale C20","B0D2XRMJBV","Bigger screen",o,"Large display."),("Withings Body Smart","B0GKBJ6F7S","Best app",o,"Wi-Fi and Bluetooth.")],
[("Are smart scales accurate?","Weight readings are usually close. Body fat and other figures are estimates, so treat them as a rough guide."),("Do they work with Apple Health?","Most do through their own app. Check the listing for yours.")],
[("Fitness tracker deals","fitness-tracker-deals-uk"),("Best walking pad","best-walking-pad-uk")],("fitness",))
for s in NEW:
    f=f"content/posts/guide-{s}.json"; q=json.load(open(f)); q["date"]=q["updated"]="2026-12-23"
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
