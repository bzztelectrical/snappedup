# 23 Dec 08:31 review, DEMAND LOOP. Bing UK impressions (3 months): tumble dryer 3.6K, duvet 3.5K, exercise bike 2.5K, laptop deals 2K, security camera 518;
# ChatGPT-User 24h: Clickeez mega pack 18 reads. Prices: /api/amz 23 Dec 08:38 (NEWP) or data/amz-prices.json 22 Dec.
exec(open("tools/_hdr1218b.py").read())
import os, sys
NEW=[]
NEWP = {"B0HS8DGN6F":(329,"Beko DryGuard BM3T3822NNW 8kg Heat Pump Tumble Dryer","31nkOC+B7FL"),"B0DZDD4KBQ":(379,"Hoover H-DRY 350 Heat Pump Tumble Dryer 9kg","41UGN6Ts4XL"),"B093W8PZLJ":(279,"Candy Smart Condenser Tumble Dryer 8kg","41mbNjQ2gIL"),"B0CZS4MBZG":(579,"Bosch Series 4 WTH85225GB Heat Pump Tumble Dryer 8kg","416DcNC2jYL"),"B08S7NCNDW":(134.1,"Russell Hobbs RH3VTD800S 2.5kg Mini Vented Tumble Dryer","41JtwxV0OaL"),
"B0D9XM6ZV7":(189.98,"MERACH Magnetic Exercise Bike","41iSMNj+eML"),"B0FNCQ28Z3":(298.99,"JLL Exercise Bike","41WfiVcINoL"),"B002KV383S":(297.25,"MARCY Upright Exercise Bike ME-708","41fWL4XS5LL"),"B089GK8LMF":(373.09,"Schwinn Fitness 510u Exercise Bike","31G6WQ+gLNL"),"B0H28QGKZ7":(119.99,"5-in-1 Folding Exercise Bike 16 Level Magnetic","41q78QojjeL"),
"B001AH2LKE":(22.66,"Silentnight Anti Allergy Duvet 10.5 Tog Double","41E2js51EmL"),"B086FJVBMS":(20.99,"Slumberdown Feels like Down Double Duvet 13.5 Tog","41lY2uQGRbL"),"B0D9HM519S":(75,"Night Lark Coverless Duvet 10.5 Tog Double","41WaQNxg7GL"),"B086FF1YQH":(20,"Slumberdown Feels like Down Double Duvet 10.5 Tog","41z-+YNtyhL"),"B07G5DKXTX":(32.98,"Silentnight Airmax Duvet 10.5 Tog Double","41678neId3L"),
"B0H8DYJ141":(239,"Ninja CrushBOSS 3-in-1 Blender & Food Processor","41itTDJR70L"),"B0BC1YZK6H":(48,"Kenwood MultiPro Go FDP22 Food Processor","41w1xHZtcxL"),"B0D2RCY57X":(99.99,"Bosch MultiTalent 3 Food Processor MCM3201BGB","3101Ymy8o4L"),"B0FB9N648R":(69.99,"Tefal Black Collection Food Processor 2.4L","41MbdfJbZOL"),
"B0976Z94V2":(20,"Oral-B iO Ultimate Clean Toothbrush Heads 4 Count","41ZWPSDa9TL"),"B0DHKT13SR":(29.99,"Philips Sonicare C3 Premium Plaque Defence Heads 4 Pack","51nYOuZHkeL"),
"B0GS6GZMWQ":(9.58,"Collins Debden 2027 A5 Day-to-Page Diary","21z5wK-ZqiL"),"B0HJP7SLXH":(6.99,"2027 A1 Year Wall Planner","51oh5LYfooL"),"B0HFX79QX6":(14.99,"Boxclever Press Big Family Planner Wall Calendar 2027","51f-ZXfQr7L"),
"B0GTZ15953":(24.99,"eufy Security Indoor Cam C220 2K","313QD3cdoVL"),"B0BLVZ2RSR":(42,"Tapo C225 2K 4MP Pan/Tilt Indoor Camera","41kBarVWR4L")}
if "inject" in sys.argv:  # run after the price bot has finished, so the two don't edit data/amz-prices.json at once
    raw=open("data/amz-prices.json").read(); pr=json.loads(raw); lines=raw.split("\n",2); ind=(len(lines[1])-len(lines[1].lstrip())) if len(lines)>1 and lines[1].strip() else None; n=0
    for a,(p,t,im) in NEWP.items():
        if "asin="+a in pr: continue
        pr["asin="+a]={"p":p,"at":"2026-12-23T08:38:00.000Z","title":t,"img":f"https://m.media-amazon.com/images/I/{im}._SL500_.jpg","asin":a,"h":[["2026-12-23",p,a]]}; n+=1
    open("data/amz-prices.json","w").write(json.dumps(pr,ensure_ascii=False,indent=ind,separators=None if ind else (",",":"))+("\n" if raw.endswith("\n") else "")); print("injected",n); sys.exit()
for a,(p,t,im) in NEWP.items(): BY[a]={"p":p,"at":"2026-12-23T08:38","title":t,"asin":a}
T={a:(v["p"],v["title"]) for a,v in BY.items() if v.get("p")}
def best(slug, thing, short, picks, faqs, see, tags=("home",)):
    lead, cheap = picks[0][1], min(picks, key=lambda x: T[x[1]][0])[1]
    seo = f"Best {thing} UK: Top Picks from {P(cheap)} (Prices Checked {{{{checked}}}})"
    faqs = faqs + [("How did you choose these?", "By today's Amazon UK price, the features on each listing and how well known the model is. We haven't lab-tested them; we track the prices every morning so you can see what each one really costs.")]
    page(slug, f"Best {thing} UK: which to buy and today's prices", seo, f"The best {' '.join(w if w in ('WiFi','SD','SSDs') else w[0].lower()+w[1:] for w in thing.split())} to buy in the UK, with today's Amazon prices from {P(cheap)}: our top pick, the cheapest worth having and the upgrade.", short, picks, faqs, see, tags)
g="great"; o="good"
best("best-tumble-dryer-uk","Tumble Dryers",f"for running costs, buy a heat pump model: the 8kg Beko DryGuard is {P('B0HS8DGN6F')} and the 9kg Hoover H-DRY 350 {P('B0DZDD4KBQ')}. The Candy condenser is cheaper to buy at {P('B093W8PZLJ')} but uses more electricity, and the 2.5kg Russell Hobbs ({P('B08S7NCNDW')}) suits a small flat",
[("Beko DryGuard 8kg Heat Pump","B0HS8DGN6F","Best value heat pump",g,"8kg."),("Hoover H-DRY 350 9kg Heat Pump","B0DZDD4KBQ","Best for families",o,"9kg."),("Candy Smart Condenser 8kg","B093W8PZLJ","Cheapest full size",o,"Sensor dry."),("Bosch Series 4 Heat Pump 8kg","B0CZS4MBZG","Upgrade",o,"AutoDry."),("Russell Hobbs 2.5kg Mini Vented","B08S7NCNDW","Small flats",g,"Tabletop size.")],
[("Heat pump, condenser or vented?","Heat pump dryers cost more to buy but use much less electricity. Condensers collect water in a tank and can go in most rooms. Vented ones need a hose to the outside."),("Is a heated airer cheaper to run?","Usually, though it's slower. See our heated airer page for prices.")],
[("Heated clothes airer deals","heated-clothes-airer-deals-uk"),("Dehumidifier deals","dehumidifier-deals-uk")])
best("best-exercise-bike-uk","Exercise Bikes",f"the Merach magnetic bike ({P('B0D9XM6ZV7')}) is our pick for home use, and a 5-in-1 folding bike ({P('B0H28QGKZ7')}) is the cheapest and easiest to store. The Schwinn 510u ({P('B089GK8LMF')}) has a proper console with 16 resistance levels",
[("Merach Magnetic Exercise Bike","B0D9XM6ZV7","Best for most homes",g,"Quiet magnetic resistance."),("5-in-1 Folding Exercise Bike","B0H28QGKZ7","Cheapest",g,"Folds away, 16 levels."),("Marcy ME-708 Upright","B002KV383S","Upright",o,"Upright bike with resistance."),("JLL Indoor Bike","B0FNCQ28Z3","Spin style",o,"Reinforced frame."),("Schwinn 510u","B089GK8LMF","Best console",o,"16 magnetic levels, app connection.")],
[("Is a folding exercise bike any good?","Yes for gentle, regular rides in a small space. For hard sessions, a heavier fixed bike is steadier."),("Upright or spin bike?","Upright is more comfortable for longer, steadier rides. A spin bike suits harder sessions and standing up on the pedals.")],
[("Best walking pad","best-walking-pad-uk"),("Treadmill deals","treadmill-deals-uk"),("Home gym equipment","home-gym-equipment-deals-uk")],("fitness",))
best("best-duvet-uk","Duvets",f"for all year, the Slumberdown Feels Like Down 10.5 tog double is {P('B086FF1YQH')}; for a cold bedroom the 13.5 tog is {P('B086FJVBMS')}. The Silentnight Anti Allergy is {P('B001AH2LKE')}, and Night Lark's coverless duvet ({P('B0D9HM519S')}) means no more changing covers",
[("Slumberdown Feels Like Down 10.5 tog (double)","B086FF1YQH","Best all year",g,"Soft microfibre."),("Slumberdown Feels Like Down 13.5 tog (double)","B086FJVBMS","Warmest",g,"For winter."),("Silentnight Anti Allergy 10.5 tog (double)","B001AH2LKE","Anti-allergy",o,"All year round."),("Silentnight Airmax 10.5 tog (double)","B07G5DKXTX","Better airflow",o,"Air-mesh sides."),("Night Lark Coverless 10.5 tog (double)","B0D9HM519S","No cover needed",o,"Quilt and cover in one.")],
[("What tog duvet for winter?","13.5 tog for a cold bedroom. 10.5 tog is enough for most heated homes all year."),("What size duvet do I need?","Match your bed, or go one size up if two of you fight over it.")],
[("Best pillow","best-pillow-uk"),("Best mattress topper","best-mattress-topper-uk"),("Electric blanket deals","electric-blanket-deals-uk")])
best("best-food-processor-uk","Food Processors",f"the Kenwood MultiPro Go ({P('B0BC1YZK6H')}) chops, slices, grates and kneads and is the cheapest here. The Tefal 2.4L ({P('B0FB9N648R')}) has a bigger bowl, and the Bosch MultiTalent 3 ({P('B0D2RCY57X')}) includes a blender jug",
[("Kenwood MultiPro Go","B0BC1YZK6H","Best value",g,"Compact, chops to kneads."),("Tefal Black Collection 2.4L","B0FB9N648R","Bigger bowl",o,"500W, 13 functions."),("Bosch MultiTalent 3","B0D2RCY57X","With blender",o,"1-litre jug blender."),("Ninja CrushBoss 3-in-1","B0H8DYJ141","Most powerful",o,"1200W blender and processor."),("Magimix 4200XL","B00U150FWW","Built to last",o,"3 bowls included.")],
[("Food processor or blender?","A processor chops, slices and makes dough. A blender is for smoothies and soups."),("What size do I need?","About 1.3 to 1.5 litres for two people, and 2 litres or more for a family.")],
[("Ninja blender deals","ninja-blender-deals-uk"),("Best slow cooker","best-slow-cooker-uk")])
best("electric-toothbrush-heads-deals-uk","Electric Toothbrush Heads",f"Oral-B CrossAction 4-packs are {P('B0C1H5XK7D')}, Oral-B iO Ultimate Clean 4-packs {P('B0976Z94V2')} and Philips Sonicare C3 4-packs {P('B0DHKT13SR')}. iO heads only fit iO handles, so check yours first",
[("Oral-B CrossAction (4 pack)","B0C1H5XK7D","Cheapest Oral-B",g,"For round-head Oral-B Pro handles."),("Oral-B iO Ultimate Clean (4 pack)","B0976Z94V2","For Oral-B iO",g,"iO handles only."),("Philips Sonicare C3 Premium (4 pack)","B0DHKT13SR","For Sonicare",o,"Click-on Sonicare handles."),("Suri recyclable heads","B0BHLRS3VD","For Suri",o,"Recyclable.")],
[("Do Oral-B iO heads fit other Oral-B toothbrushes?","No. iO heads only fit iO handles, and CrossAction heads don't fit iO."),("How often should you change the head?","About every 3 months, or sooner if the bristles splay.")],
[("Oral-B deals","oral-b-black-friday-deals-2026"),("Oral-B vs Philips Sonicare","oral-b-vs-philips-sonicare-uk"),("Suri toothbrush deals","suri-toothbrush-deals-uk")],("beauty",))
best("best-indoor-security-camera-uk","Indoor Security Cameras",f"the Tapo C200 ({P('B07XR2NWZC')}) pans, tilts and is cheap, and the 2K Eufy C220 is {P('B0GTZ15953')}. The Blink Mini 2K+ is the cheapest at {P('B0F3BCVPNJ')}, but Blink needs extra kit or a plan to save clips",
[("Tapo C200","B07XR2NWZC","Best value",g,"Full HD, pan and tilt."),("Eufy Indoor Cam C220","B0GTZ15953","Best 2K",g,"2K, 360° pan and tilt."),("Blink Mini 2K+","B0F3BCVPNJ","Cheapest",o,"2K, two-way audio."),("Tapo C225","B0BLVZ2RSR","Privacy shutter",o,"2K 4MP, pan and tilt."),("Ring Pan-Tilt Indoor 2K","B0GZLL4THW","For Ring homes",o,"360° coverage.")],
[("Which indoor camera has no subscription?","Tapo and Eufy cameras can record to a microSD card, so you don't have to pay monthly."),("Can I use one to watch my pet?","Yes. Pick one that pans and tilts and has two-way audio.")],
[("Best doorbell without a subscription","best-video-doorbell-without-subscription-uk"),("Ring vs Blink","ring-vs-blink-uk"),("Best micro SD card","best-micro-sd-card-uk")],("tech","home"))
best("clickeez-deals-uk","Clickeez",f"the Clickeez Series 3 Keyboard Mega Pack, with a case and 12 characters, is {P('B0GGRHLWQZ')} on Amazon UK. The smaller Series 3 multipack with 5 characters is {P('B0GGRDKHFN')}.",
[("Clickeez Series 3 Keyboard Mega Pack","B0GGRHLWQZ","Best present",g,"Case and 12 characters."),("Clickeez Series 3 Multipack","B0GGRDKHFN","Cheapest",g,"5 collectible keycap characters.")],
[("What are Clickeez?","Collectible keycap characters that click like a keyboard key. The Mega Pack has a case you can clip them into."),("Which pack should I buy first?","The Mega Pack if it's a main present, because it has the case. The multipack is a good stocking filler or top-up.")],
[("Squishmallows deals","squishmallows-deals-uk"),("Trending toys","trending-toys-christmas-2026-uk")],("toys","kids"))
best("2027-diary-and-planner-uk","2027 Diaries, Planners and Calendars",f"a 2027 A1 wall planner is {P('B0HJP7SLXH')}, a Collins Debden A5 day-to-page diary {P('B0GS6GZMWQ')} and the Boxclever Press family calendar with 6 columns {P('B0HFX79QX6')}",
[("Boxclever Press Family Calendar 2027","B0HFX79QX6","Best for families",g,"6 columns."),("Collins Debden A5 Day-to-Page Diary 2027","B0GS6GZMWQ","Best desk diary",g,"A page a day."),("2027 A1 Wall Planner","B0HJP7SLXH","Cheapest",o,"The whole year at a glance.")],
[("Day-to-page or week-to-view?","Day-to-page if you write a lot or have many appointments. Week-to-view is slimmer and easier to carry."),("When are 2027 diaries cheapest?","Often in January once the year has started, but the best designs sell out first.")],
[("Best printer for home","best-printer-for-home-uk"),("January sales","january-sales-2027-uk")])
best("best-smart-bulb-uk","Smart Bulbs",f"the Tapo L530B 2-pack ({P('B08Z4HXHR7')}) is the best value: colour bulbs that need no hub. If you want whole-home lighting, the Philips Hue white starter kit is {P('B07SV87NPM')}",
[("Tapo L530B B22 (2 pack)","B08Z4HXHR7","Best value",g,"Colour, 806 lumens, bayonet."),("Philips Hue White E27 Starter Kit","B07SV87NPM","Cheapest way into Hue",o,"Twin pack, screw fitting."),("Philips Hue Essential Kit B22","B0FJY1PGK7","Hue with bridge",o,"Bridge and 2 colour bulbs."),("Philips Hue Bridge + 4 Essential E27","B0FJXZJ9N7","More rooms",o,"Bridge and 4 bulbs.")],
[("Do smart bulbs need a hub?","Tapo bulbs don't: they use Wi-Fi. Philips Hue works best with its bridge, especially with lots of bulbs."),("B22 or E27?","B22 is the bayonet push-and-twist fitting common in the UK. E27 is the screw fitting. Check your lamp before you buy.")],
[("Best smart plug","best-smart-plug-uk"),("Philips Hue deals","philips-hue-deals-uk"),("Tapo deals","tapo-deals-uk")],("tech","home"))
best("best-budget-laptop-uk","Budget Laptops",f"for everyday Windows use, the Asus Vivobook 15 ({P('B0GYFCJN4N')}) is our pick. If you mostly use a browser, a Chromebook is better value: the Asus CX1505 is {P('B0DQ8LL4BP')}. For more storage, the HP 15 with 512GB is {P('B0HJ67L4P2')}",
[("Asus Vivobook 15","B0GYFCJN4N","Best Windows value",g,"8GB, 256GB SSD, 15.6-inch."),("Asus Chromebook Plus CX1505","B0DQ8LL4BP","Best Chromebook",g,"8GB, 256GB, 15.6-inch."),("Acer Chromebook 315","B0GLP59KM8","Simple and cheap",o,"8GB, 128GB."),("Acer Aspire Go 15","B0H6JLJ89Z","Cheapest Windows laptop",o,"8GB, 128GB."),("HP 15 (Core i3)","B0HJ67L4P2","More storage",o,"8GB, 512GB SSD."),("HP 15 (Ryzen 5, 16GB)","B0HJ6CYNQX","Best for multitasking",o,"16GB, 512GB.")],
[("Is 8GB of memory enough?","For browsing, Office and streaming, yes. Get 16GB if you keep lots open or plan to keep it for years."),("Chromebook or Windows?","A Chromebook is simpler and quicker for the money if you work in a browser. Choose Windows if you need full desktop programs.")],
[("Laptop deals","laptop-deals-uk"),("Boxing Day laptop deals","boxing-day-laptop-deals-uk"),("Best webcam","best-webcam-uk")],("tech",))
best("best-external-hard-drive-uk","External Hard Drives and SSDs",f"for cheap backup, the WD Elements 2TB is {P('B0H2G6V8KQ')}. For speed, a portable SSD is worth it: the SanDisk Extreme 1TB is {P('B0GMWYYRQL')} and the Crucial X10 Pro 2TB {P('B0FHVNNYY9')}",
[("WD Elements 2TB","B0H2G6V8KQ","Cheapest for backups",g,"Hard drive, USB-C."),("SanDisk Extreme Portable SSD 1TB","B0GMWYYRQL","Best fast drive",g,"Up to 2000MB/s."),("Samsung T9 1TB","B0CGQ466W8","Samsung option",o,"Up to 2000MB/s."),("Crucial X10 Pro 2TB","B0FHVNNYY9","Best value for 2TB SSD",o,"Up to 2100MB/s."),("Samsung T7 Shield 2TB","B09S9N4T6K","Rugged",o,"USB 3.2 Gen 2.")],
[("Hard drive or SSD?","A hard drive is cheaper per terabyte and fine for backups. An SSD is far faster, smaller and copes better with being dropped."),("Can I use one with a PS5?","Yes for storing PS5 games and playing PS4 games. PS5 games have to run from the internal storage.")],
[("Samsung SSD deals","samsung-ssd-deals-uk"),("Best micro SD card","best-micro-sd-card-uk")],("tech",))
best("best-adjustable-dumbbells-uk","Adjustable Dumbbells",f"the Straame 20kg set ({P('B0FRN736GB')}) is the cheapest and turns into a barbell. The Yaheetech 12kg pair is {P('B0GY4MX5P3')}, and the BowFlex SelectTech 52 ({P('B0GK9NBDKX')}) goes from 2 to 24kg with a quick adjust",
[("Straame 2-in-1 20kg Set","B0FRN736GB","Cheapest",g,"Dumbbells and barbell."),("Yaheetech 12kg Pair","B0GY4MX5P3","Pair for beginners",o,"2 to 12kg, 5-in-1."),("Quick Select 24kg or 40kg","B0G2611FTR","Heavier",o,"Quick select system."),("BowFlex SelectTech 52","B0GK9NBDKX","Best quality",g,"2 to 24kg; check if one or a pair is listed.")],
[("Are adjustable dumbbells worth it?","Yes in a small space: one pair replaces a whole rack."),("What weight should I start with?","Something you can lift 10 to 12 times with good form. If you have an injury or health condition, ask a professional first.")],
[("Home gym equipment","home-gym-equipment-deals-uk"),("Best exercise bike","best-exercise-bike-uk"),("Best walking pad","best-walking-pad-uk")],("fitness",))
best("best-tablet-uk","Tablets",f"for most people it's the iPad 11-inch ({P('B0DZ77X9FQ')}). For streaming and reading, the Fire HD 10 ({P('B0CXL5RV2F')}) is far cheaper, and the 11-inch Lenovo Idea Tab ({P('B0FQV6TCLP')}) is the best Android middle ground",
[("Apple iPad 11-inch (A16, 128GB)","B0DZ77X9FQ","Best overall",g,"128GB."),("Lenovo Idea Tab 11-inch","B0FQV6TCLP","Best Android value",g,"2.5K screen."),("Amazon Fire HD 10","B0CXL5RV2F","Best for streaming",o,"10.1-inch Full HD."),("Amazon Fire HD 8","B0CVDW6RLG","Cheapest",g,"64GB, 8-inch."),("Amazon Alexa Tablet 11","B0F5FDF1D8","Biggest Amazon screen",o,"8GB, 128GB, 2.5K.")],
[("Fire tablet or iPad?","A Fire tablet is great for video, books and children, but it uses Amazon's app store. An iPad is faster and has far more apps."),("How much storage do I need?","64GB is fine for streaming; choose 128GB or more for games and downloads.")],
[("iPad deals","ipad-deals-uk"),("Best tablet for kids","best-tablet-for-kids-uk"),("iPad vs Samsung Galaxy Tab","ipad-vs-samsung-galaxy-tab-uk")],("tech",))
for s in NEW:
    f=f"content/posts/guide-{s}.json"; q=json.load(open(f)); q["date"]=q["updated"]="2026-12-23"
    if not s.startswith("best-"):
        n={"electric-toothbrush-heads-deals-uk":"Electric toothbrush heads UK: today's cheapest prices","clickeez-deals-uk":"Clickeez UK: today's prices and which pack to buy","2027-diary-and-planner-uk":"2027 diaries, planners and calendars: today's prices"}[s]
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
