# 24 Dec 16:31 pulse. Bing UK searches (3 months): headphones 23.8K, phone 23.5K, hoover 6.8K, vr headset 5.9K. All products already tracked, so nothing to inject.
# Also sized: webcam 7.6K, kettle 6.6K, power bank 5.9K, coffee machine 5.2K, office chair 5K, treadmill 4.1K, toaster 3.9K, smart watch 4.5K, projector 4.5K (all covered);
# not covered: wardrobe 4.5K, scales 2.5K (smart only), tv unit 1.6K, hot tub 1.5K. Renewed and imported phones rejected.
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




best("best-headphones-uk","Headphones",f"the Sony WH-CH720N ({P('B0BTDX26B2')}) are our pick for most people: light, over-ear and noise cancelling. The JBL Tune 520BT are the cheapest here at {P('B0BYWMLVG1')}, and the Sony WH-1000XM5 ({P('B09Y2MYL5C')}) are the upgrade for flights and commuting",
[("Sony WH-CH720N","B0BTDX26B2","Best overall",g,"Over-ear, noise cancelling."),("JBL Tune 520BT","B0BYWMLVG1","Cheapest",g,"On-ear, wireless."),("Soundcore Q20i","B0C3HCD34R","Best cheap noise cancelling",g,"Over-ear, folds."),("Soundcore Space One","B0C6KFZC9Z","Best mid-price",o,"Adaptive noise cancelling."),("SHOKZ OpenRun","B0CYFSQPJH","Best for running",o,"Bone conduction, so your ears stay open."),("Beats Studio Pro","B0C95J98LV","Best for iPhone and Android",o,"40-hour battery."),("Bose QuietComfort","B0CCZ26B5V","Most comfortable",o,"Over-ear, noise cancelling."),("Sony WH-1000XM5","B09Y2MYL5C","Best noise cancelling",g,"Premium over-ear.")],
[("Over-ear or in-ear?","Over-ear headphones are more comfortable for long listening and block more noise. Earbuds are easier to carry and better for the gym. See [the best earbud deals](/guides/wireless-earbuds-deals-uk/)."),("Is noise cancelling worth it?","If you travel, commute or work somewhere noisy, yes. For listening at home, put the money into sound and comfort instead."),("When are headphones cheapest?","Black Friday and Prime Day bring the biggest cuts, but good pairs drop most months. You can [check if today's price is a good one](/amazon-price-checker/).")],
[("Noise cancelling headphone deals","noise-cancelling-headphones-deals-uk"),("Sony headphone deals","sony-headphones-deals-uk"),("Best open-ear headphones","best-open-ear-headphones-uk")],("tech",))
best("best-phone-uk","SIM-Free Phones",f"the Google Pixel 9a ({P('B0FXP86B4J')}) is our pick for most people. The Samsung Galaxy A17 5G is {P('B0FJ8PB39S')}, and the cheapest new iPhone here is the iPhone 17e at {P('B0GQV7WMPX')}",
[("Google Pixel 9a","B0FXP86B4J","Best overall",g,"Great camera for the price."),("Nokia 3210 4G","B0D26JC9X1","Best simple phone",g,"Buttons, no apps to distract you."),("Motorola moto g06","B0FW7SJ84M","Cheapest smartphone",g,"6.88-inch screen."),("Samsung Galaxy A17 5G","B0FJ8PB39S","Best cheap Samsung",o,"5G, large screen."),("Google Pixel 10","B0FHJNDQBR","Best mid-price",g,"Three rear cameras."),("Samsung Galaxy S25 FE","B0FJSNZ54K","Best mid-price Samsung",o,"6.7-inch screen."),("Apple iPhone 17e 256GB","B0GQV7WMPX","Cheapest new iPhone here",o,"6.1-inch, A19 chip."),("Apple iPhone Air 256GB","B0FQFZLX6D","Slimmest iPhone",o,"6.5-inch screen.")],
[("Is SIM-free cheaper than a contract?","Often, over two years: buy the phone and add a cheap SIM-only plan. Add up the full cost of the contract before you compare."),("Will a SIM-free phone work on any UK network?","UK SIM-free models work on EE, O2, Vodafone and Three. On Amazon, check the listing says UK version, because some sellers list imported models."),("How long will it last?","Look at how many years of updates are left. Pixels and recent Galaxy phones get some of the longest support.")],
[("Best tablet","best-tablet-uk"),("Power bank deals","power-bank-deals-uk"),("Best wireless charger","best-wireless-charger-uk")],("tech",))
best("best-hoover-uk","Hoovers",f"the Shark PowerPro cordless ({P('B0DSR14R6J')}) is our pick for most homes, because its brush resists tangled hair. The Vax Blade 4 is the cheapest cordless here at {P('B0DVGSKZVR')}, and the Dyson V8 Cyclone is {P('B0FT37QR5C')}",
[("Shark PowerPro cordless IZ380UK","B0DSR14R6J","Best overall",g,"Floor detection, anti hair wrap."),("Vax Blade 4 Classic Plus","B0DVGSKZVR","Cheapest cordless",g,"45 minutes."),("Henry Pet XL","B0CXTKPKWY","Best for big homes",g,"Cylinder, 15 litres."),("Henry Quick","B0BX9X5XRX","Best bagged cordless",o,"No dust cloud when you empty it."),("Shark Stratos corded upright","B0B3JR3JKK","Best upright for pets",o,"No battery to run out."),("Dyson Ball Animal Origin","B0HDSQYQCL","Best for carpets",o,"Corded upright."),("Dyson V8 Cyclone","B0FT37QR5C","Best cheap Dyson",g,"Up to 60 minutes."),("Dyson V15 Detect Absolute","B0CJRWZPP5","Premium",o,"Shows you the dust.")],
[("Corded or cordless?","Cordless is easier for quick cleans and stairs. Corded has steady power and suits big homes with a lot of carpet."),("How long do cordless batteries last?","The time on the box is on the lowest setting. On full power expect about 5 to 15 minutes, so check if a spare battery is sold."),("Bagged or bagless?","Bagged is cleaner to empty, which helps with allergies. Bagless costs less to run, but you need to wash the filters.")],
[("Robot vacuum deals","robot-vacuum-deals-uk"),("Shark cordless vacuum deals","shark-cordless-vacuum-deals-uk"),("Best carpet cleaner","best-carpet-cleaner-uk")])
best("best-vr-headset-uk","VR Headsets",f"the Meta Quest 3S 128GB ({P('B09MJRCXHN')}) is the one to buy, because it works on its own with no computer or console. The PlayStation VR2 ({P('B0DP5B9XS8')}) is for PS5 owners",
[("Meta Quest 3S 128GB","B09MJRCXHN","Best overall",g,"Works on its own."),("Meta Quest 3S 256GB","B0FDQV637D","Best for lots of games",o,"Twice the storage."),("PlayStation VR2","B0DP5B9XS8","Best for PS5",g,"4K. Needs a PS5.")],
[("Do I need a PC for a VR headset?","Not for a Quest, which has everything built in. A PlayStation VR2 needs a PS5."),("Is 128GB enough?","For most people. Games vary a lot in size, and you can delete and download them again for free."),("What age is VR for?","Meta says 10 and over, with a parent-managed account for ages 10 to 12. Sony says 12 and over for PlayStation VR2. Take regular breaks."),("Will it make me feel sick?","Some people feel queasy at first. Start with games where you stay in one place, and stop as soon as you feel unwell.")],
[("Meta Quest 3S deals","meta-quest-3s-deals-uk"),("Meta Quest 3S accessories","meta-quest-3s-accessories-uk"),("Best gaming headsets","gaming-headset-deals-uk")],("tech",))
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
