# 23 Dec 21:31 pulse. Bing UK searches (3 months): gaming chair 9.3K, soup maker 5.5K, bread maker 2.9K, gaming keyboard 2.3K, digital photo frame 2.3K,
# head torch 2.2K, blood pressure monitor 1.3K. Prices from /api/amz 23 Dec ~22:00. Skipped: HyperX Alloy Origins (US layout).
exec(open("tools/_hdr1218b.py").read())
import os, sys
NEW=[]
NEWP = {
"B0CWP2M13R":(129.99,"GTPLAYER Fabric Gaming Chair with Footrest, Ergonomic Computer Desk Chair","31I09Hh4hML"),
"B0BN4LHDYR":(159.99,"Corsair TC100 RELAXED Gaming Chair - Fabric","31t83LPj-xL"),
"B0F6N1SKYB":(95.99,"SONGMICS Gaming Chair, Ergonomic Office Chair with Footrest","41ZhLsvdhJL"),
"B0HJ8MCRMY":(119.99,"X-Rocker Veleno RGB Audio Pedestal Gaming Chair for Kids","31VtB2sWggL"),
"B0FZVDRNK2":(389.99,"Razer Iskur V2 NewGen - Ergonomic Gaming Chair","310pyB-85WL"),
"B01EMA3V4A":(299.99,"noblechairs EPIC Gaming Chair - Black and Red","31ktFJDGmhL"),
"B00QVKMPVA":(89.99,"Tefal Easy Soup and Smoothie Maker, 1.2L, 1000W, 5 Programs","315CzaDFnJL"),
"B077QG7L67":(39.95,"Tower Soup & Smoothie Maker, 1.6 Litre, Stainless Steel, T12031","31dvTmQhcpL"),
"B0D6WCRZGB":(49.99,"Salter Kuro Soup Maker, Digital 1.6L, 5 Programmes, 900W, Black","31j+m5ygTdL"),
"B07CZN8Q3Q":(95.98,"Morphy Richards 501014 Saute and Soup Maker, Brushed Stainless Steel","41qE2Fqr0TL"),
"B0HJ8Q15R4":(109,"Morphy Richards Fastbake Breadmaker Pro, 14 Automatic Programmes","31Yxhee6X1L"),
"B07YL823KG":(68.99,"Tower 2lb Digital Bread Maker with 12 Automatic Programs","31ZAF4yEBHL"),
"B07HGBSCX7":(119.99,"Cooks Professional Digital Bread Maker with Fruit & Seed Dispenser","41v0z7tfVfL"),
"B09X5YJ4V6":(35.99,"Razer Ornata V3 X - Low Profile Gaming Keyboard - QWERTY UK Layout","41NwucAEGFL"),
"B0DG365663":(139,"SteelSeries Apex Pro TKL Gen 3 Gaming Keyboard","41uzJ0XQkXL"),
"B0DWTRDJG7":(178,"Aura Aspen 12\" Digital Photo Frame | Wi-Fi","41XCTTxnsiL"),
"B0CMY1CT2J":(199.99,"Nixplay Digital Touch Screen Picture Frame - 15.6 inch","413ilQnYrEL"),
"B0DDKDKBT3":(159.99,"pexar by Lexar WiFi Digital Picture Frame 11 inch","418gzhasL6L"),
"B09X95XB8N":(78.98,"Petzl Actik Core, Rechargeable Front Lamp","31M83+eH-QL"),
"B013P5S1KC":(11.49,"Energizer Head Torch, 5 Modes, IPX4, 85m Beam","517CMTWkjGL"),
"B0DB2P84D2":(29.05,"Silva Head Torch Rechargeable USB-C - Smini Fly - 250 Lumen","313lV8Wo+oL"),
"B00KJ8FB1Q":(43.99,"Omron M2 Basic Upper Arm Blood Pressure Monitor","31ydwK8k7PL"),
"B0D8BFWHXZ":(99.99,"OMRON X7 Smart AFib Blood Pressure Monitor","41O1Toe0lzL"),
"B0D98N1KX2":(20.97,"Braun ExactFit 2 Upper arm Blood Pressure Monitor","41pmdh6IyKL"),
}
if "inject" in sys.argv:  # run after the price bot has finished, so the two don't edit data/amz-prices.json at once
    raw=open("data/amz-prices.json").read(); pr=json.loads(raw); lines=raw.split("\n",2); ind=(len(lines[1])-len(lines[1].lstrip())) if len(lines)>1 and lines[1].strip() else None; n=0
    for a,(p,t,im) in NEWP.items():
        if "asin="+a in pr: continue
        pr["asin="+a]={"p":p,"at":"2026-12-23T22:00:00.000Z","title":t,"img":f"https://m.media-amazon.com/images/I/{im}._SL500_.jpg","asin":a,"h":[["2026-12-23",p,a]]}; n+=1
    open("data/amz-prices.json","w").write(json.dumps(pr,ensure_ascii=False,indent=ind,separators=None if ind else (",",":"))+("\n" if raw.endswith("\n") else "")); print("injected",n); sys.exit()
for a,(p,t,im) in NEWP.items(): BY[a]={"p":p,"at":"2026-12-23T22:00","title":t,"asin":a}
T={a:(v["p"],v["title"]) for a,v in BY.items() if v.get("p")}
def best(slug, thing, short, picks, faqs, see, tags=("home",)):
    lead, cheap = picks[0][1], min(picks, key=lambda x: T[x[1]][0])[1]
    seo = f"Best {thing} UK: Top Picks from {P(cheap)} (Prices Checked {{{{checked}}}})"
    faqs = faqs + [("How did you choose these?", "By today's Amazon UK price, the features on each listing and how well known the model is. We haven't lab-tested them; we track the prices every morning so you can see what each one really costs.")]
    page(slug, f"Best {thing} UK: which to buy and today's prices", seo, f"The best {' '.join(w if w in ('WiFi','SD','SSDs') else w[0].lower()+w[1:] for w in thing.split())} to buy in the UK, with today's Amazon prices from {P(cheap)}: our top pick, the cheapest worth having and the upgrade.", short, picks, faqs, see, tags)
g="great"; o="good"

best("best-gaming-chair-uk","Gaming Chairs",f"the Corsair TC100 Relaxed ({P('B0BN4LHDYR')}) is our pick: a big-name fabric chair with a lumbar pillow. The Songmics with a footrest is the cheapest here at {P('B0F6N1SKYB')}, and the Razer Iskur V2 NewGen ({P('B0FZVDRNK2')}) is the upgrade",
[("Corsair TC100 Relaxed (fabric)","B0BN4LHDYR","Best overall",g,"Lumbar pillow and memory foam neck pillow."),("Songmics with footrest","B0F6N1SKYB","Cheapest",g,"Spring seat cushion."),("GTPLAYER fabric chair with footrest","B0CWP2M13R","Best with a footrest",o,"Pocket spring cushion."),("X-Rocker Veleno","B0HJ8MCRMY","Best for kids",o,"Pedestal chair with RGB lights and audio."),("noblechairs EPIC","B01EMA3V4A","Best for a firm seat",o,"Adjustable."),("Razer Iskur V2 NewGen","B0FZVDRNK2","Premium",g,"Breathable EPU leather.")],
[("Is a gaming chair or an office chair better?","For long days at a desk, a mesh office chair is often cooler and easier to adjust. A gaming chair suits you if you like to recline. See [the best office chairs](/guides/best-office-chair-uk/)."),("Fabric or faux leather?","Fabric stays cooler. Faux leather wipes clean, but cheaper versions can crack over time."),("What should I check before buying?","The height and weight limits on the listing, the seat width, and whether the armrests adjust to your desk.")],
[("Best office chair","best-office-chair-uk"),("Gaming monitor deals","gaming-monitor-deals-uk"),("Gaming headset deals","gaming-headset-deals-uk")],("tech","home"))
best("best-soup-maker-uk","Soup Makers",f"the Morphy Richards Classic 1.6L ({P('B00844D5FG')}) is our pick for most kitchens. The Tower is the cheapest at {P('B077QG7L67')}, and the Ninja HB150UK ({P('B07YF8YP5G')}) is also a full blender",
[("Morphy Richards Classic 1.6L","B00844D5FG","Best overall",g,"Several settings, LED panel."),("Tower T12031 1.6L","B077QG7L67","Cheapest",g,"Soup and smoothies."),("Salter Kuro 1.6L","B0D6WCRZGB","Best value digital",g,"Smooth or chunky presets."),("Tefal Easy Soup 1.2L","B00QVKMPVA","Best for one or two",o,"1.2L, 5 programmes."),("Morphy Richards Saute 501014","B07CZN8Q3Q","Best for frying first",o,"Browns onions in the same jug."),("Ninja HB150UK 1.7L","B07YF8YP5G","Best 2-in-1",o,"Hot and cold blender, glass jug.")],
[("Is a soup maker worth it?","If you make soup most weeks, yes: chop, add stock, press a button. If you only make it now and then, a pan and a hand blender do the same job."),("How many people does 1.6 litres serve?","About four bowls."),("Can you put raw meat in a soup maker?","Most makers' instructions say to add meat that's already cooked. Check the manual for your model.")],
[("Ninja blender deals","ninja-blender-deals-uk"),("Best slow cooker","best-slow-cooker-uk"),("Best food processor","best-food-processor-uk")])
best("best-bread-maker-uk","Bread Makers",f"the Panasonic SD-YR2550 ({P('B093T7F1YP')}) is the one to get if you'll bake every week: 31 programmes and a nut and raisin dispenser. The Tower 2lb is the cheapest here at {P('B07YL823KG')}",
[("Panasonic SD-YR2550","B093T7F1YP","Best overall",g,"31 programmes, bread up to 1.1kg."),("Tower 2lb digital","B07YL823KG","Cheapest",g,"12 programmes, 13-hour delay timer."),("Morphy Richards Fastbake Pro","B0HJ8Q15R4","Mid-price",o,"14 programmes, gluten-free setting."),("Cooks Professional","B07HGBSCX7","Cheapest with a dispenser",o,"19 programmes, fruit and seed dispenser.")],
[("Is a bread maker cheaper than buying bread?","It depends how often you bake. The machine only pays for itself if you use it most weeks, so buy one for fresh bread first and savings second."),("Can they make gluten-free bread?","The Morphy Richards and Cooks Professional here list a gluten-free programme. Use a recipe written for it."),("Can I wake up to fresh bread?","Yes, with a delay timer. Don't use the delay with fresh milk or eggs.")],
[("Best stand mixer","best-stand-mixer-uk"),("Best food processor","best-food-processor-uk"),("Toaster deals","toaster-deals-uk")])
best("best-gaming-keyboard-uk","Gaming Keyboards",f"the SteelSeries Apex 3 ({P('B0831T7JNK')}) is our pick for most people because it's quiet. The TECKNET is the cheapest at {P('B0C39ZT2QF')}, and the SteelSeries Apex Pro TKL Gen 3 ({P('B0DG365663')}) is the one for competitive games",
[("SteelSeries Apex 3","B0831T7JNK","Best overall",g,"Silent keys."),("TECKNET RGB (UK layout)","B0C39ZT2QF","Cheapest",g,"15-zone lighting."),("Logitech G213 Prodigy (UK)","B01L6L451Q","Best cheap big name",g,"QWERTY UK layout."),("Razer Ornata V3 X (UK)","B09X5YJ4V6","Best low-profile",o,"Silent membrane switches."),("Razer BlackWidow V4 X","B0C6MJGRSP","Best clicky mechanical",o,"Green switches."),("SteelSeries Apex Pro TKL Gen 3","B0DG365663","Best for competitive games",g,"Magnetic switches, compact.")],
[("Mechanical or membrane?","Mechanical keys feel crisper and can last longer, but they're louder and cost more. Membrane keyboards are quieter and fine for most games."),("How do I make sure I get a UK layout?","Look for QWERTY UK or UK layout on the listing. A UK keyboard has a tall Enter key and the pound sign on 3."),("What does TKL mean?","Tenkeyless: no number pad, which leaves more room for your mouse.")],
[("Logitech G gaming deals","logitech-g-gaming-deals-uk"),("Best wireless mouse","best-wireless-mouse-uk"),("Best gaming chair","best-gaming-chair-uk")],("tech",))
best("best-digital-photo-frame-uk","Digital Photo Frames",f"the Aura Carver 10-inch ({P('B09X1XN3FZ')}) is our pick: unlimited photos sent from anyone's phone and no subscription. The Frameo 10.1-inch does the basics for {P('B0CVXKL4Z6')}",
[("Aura Carver 10-inch","B09X1XN3FZ","Best overall",g,"Unlimited photo and video sharing, no subscription."),("Frameo 10.1-inch","B0CVXKL4Z6","Cheapest",g,"Touch screen, 32GB."),("Pexar by Lexar 11-inch","B0DDKDKBT3","Sharpest here",o,"2K screen."),("Aura Aspen 12-inch","B0DWTRDJG7","Best bigger frame",o,"Paper mat, no subscription."),("Nixplay 15.6-inch","B0CMY1CT2J","Largest",o,"Touch screen.")],
[("Do digital photo frames need WiFi?","WiFi frames need it to receive new photos from family. Photos already on the frame keep showing without it."),("Is there a monthly fee?","Not for the Aura frames, which list no subscription. Some brands sell an optional paid plan, so check the listing."),("Are they a good present for grandparents?","Yes, because you can set it up first and send photos from your phone, so there's nothing for them to learn.")],
[("Gifts for grandparents","christmas-gifts-for-grandparents-uk"),("Amazon Echo deals","amazon-echo-deals-uk")],("tech","home"))
best("best-head-torch-uk","Head Torches",f"the Silva Smini Fly ({P('B0DB2P84D2')}) is our pick for running: 38g, 250 lumens and USB-C charging. The Energizer is the cheapest at {P('B013P5S1KC')}, and the Ledlenser H7R Core ({P('B08F2LB5LS')}) is far brighter",
[("Silva Smini Fly","B0DB2P84D2","Best for running",g,"38g, 250 lumens, USB-C."),("Energizer 5-mode","B013P5S1KC","Cheapest",g,"Red night light, IPX4, 85m beam."),("Blukar rechargeable (2-pack)","B0D3VDXB19","Cheapest pair",o,"Two torches, 8 modes."),("Ledlenser H8R","B06XPXYN14","Best for work",o,"600 lumens, 150m beam."),("Ledlenser H7R Core","B08F2LB5LS","Brightest here",g,"1,000 lumens, 250m beam, IP68."),("Petzl Actik Core","B09X95XB8N","Best for hiking",o,"Rechargeable.")],
[("How many lumens do I need?","About 100 to 300 is plenty for dog walks, camping and lit streets. For unlit trails, look for 400 or more."),("Why do head torches have a red light?","It protects your night vision and doesn't dazzle other people."),("Rechargeable or batteries?","Rechargeable is cheaper if you use it every week. Batteries suit an emergency torch that sits in a drawer.")],
[("Fitness tracker deals","fitness-tracker-deals-uk"),("Best open-ear headphones","best-open-ear-headphones-uk")],("fitness","home"))
best("best-blood-pressure-monitor-uk","Blood Pressure Monitors",f"the Omron M3 Comfort ({P('B0B4VS7P24')}) is our pick, and the Braun ExactFit 2 is the cheapest at {P('B0D98N1KX2')}. Both go on the upper arm",
[("Omron M3 Comfort","B0B4VS7P24","Best overall",g,"Upper arm."),("Braun ExactFit 2","B0D98N1KX2","Cheapest",g,"Listed as clinically validated, colour-coded result."),("Beurer BM 27","B01B4PKQL2","Best value",o,"Checks the cuff fits."),("Omron M2 Basic","B00KJ8FB1Q","Simplest Omron",o,"Upper arm."),("Omron X7 Smart AFib","B0D8BFWHXZ","Best with an app",o,"Listed as screening for AFib with each reading.")],
[("Upper arm or wrist?","Upper arm. It's the type usually recommended for home use because wrist readings change with how you hold your arm."),("How do I know a monitor is accurate?","Look for one that's been clinically validated. The British and Irish Hypertension Society publishes a list of validated monitors, so check the exact model there."),("What size cuff do I need?","Measure round your upper arm and match it to the range on the listing. The wrong size gives a wrong reading."),("What if my reading is high?","One high reading doesn't always mean high blood pressure. Speak to your GP or a pharmacist, and call 999 for chest pain, trouble breathing or signs of a stroke.")],
[("Best bathroom scales","best-smart-scale-uk"),("Fitness tracker deals","fitness-tracker-deals-uk")],("home",))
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
