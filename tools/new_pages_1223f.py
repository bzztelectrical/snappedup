# 23 Dec 16:31 pulse. ChatGPT-User 24h: Kindle Scribe 24 reads, /brand/remarkable/. Bing UK (3 months): kindle scribe 1.5K, wireless charger 1.1K, wifi router 708.
# All prices already in data/amz-prices.json (22-23 Dec), so no inject step.
exec(open("tools/_hdr1218b.py").read())
import os, sys
NEW=[]
NEWP = {}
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
best("best-e-ink-tablet-for-notes-uk","E Ink Tablets for Notes",f"most people should buy the Kindle Scribe 32GB ({P('B0FC1XB22K')}): an 11-inch paper-like screen for reading and writing. The reMarkable 2 with Marker Plus and folio ({P('B0F8Z354YW')}) is better if you only want a notebook, and the Kindle Scribe Colorsoft ({P('B0FC1RMLVN')}) adds colour",
[("Kindle Scribe 32GB","B0FC1XB22K","Best overall",g,"11-inch, front light."),("BOOX Go 7","B0FSRXTCBJ","Cheapest",o,"Smaller 7-inch e-ink tablet."),("Kobo Elipsa 2E + Stylus 2","B0C15G7J3V","Best without Amazon",o,"10.3-inch, stylus included."),("Kindle Scribe Colorsoft 32GB","B0FC1RMLVN","Best colour",g,"11-inch colour display."),("reMarkable 2 + Marker Plus + Folio","B0F8Z354YW","Best for pure note-taking",o,"10.3-inch."),("reMarkable Paper Pro + Marker Plus","B0DGBDR2PM","Premium",o,"11.8-inch.")],
[("Kindle Scribe or reMarkable?","Kindle Scribe if you also read Kindle books. reMarkable if you want a distraction-free notebook. See [Kindle Scribe Colorsoft vs reMarkable Paper Pro](/guides/kindle-scribe-colorsoft-vs-remarkable-paper-pro-uk/)."),("Do I need a subscription?","Kindle Scribe doesn't need one. reMarkable works without one, but some cloud features are in its paid Connect plan."),("Can they replace a laptop?","No. They're for reading, writing by hand and marking up documents.")],
[("Kindle Scribe deals","kindle-scribe-deals-uk"),("reMarkable deals","remarkable-tablet-deals-uk"),("Kindle vs Kobo","kindle-vs-kobo-uk")],("tech",))
best("best-wireless-charger-uk","Wireless Chargers",f"for one iPhone, Apple's 1m MagSafe charger is {P('B0DGHXKNVD')}. To charge a phone, watch and earbuds together, the Anker MagGo 3-in-1 is {P('B0DGXKXKLC')} and the faster 25W Belkin UltraCharge {P('B0FKHGFLMG')}",
[("Apple MagSafe Charger (1m)","B0DGHXKNVD","Best for one iPhone",g,"Snaps on magnetically."),("Anker MagGo 3-in-1","B0DGXKXKLC","Best 3-in-1 value",g,"Qi2 15W, stand."),("Google Pixelsnap Charger with Stand","B0FGPKC21W","Best for Pixel",o,"25W Qi2."),("Belkin UltraCharge 3-in-1","B0FKHGFLMG","Fastest 3-in-1",o,"25W Qi2, foldable."),("Belkin BoostCharge 3-in-1","B0F8NSVFSN","Folds for travel",o,"15W Qi2.")],
[("What is Qi2?","The newer wireless charging standard. It uses magnets to line your phone up, so it charges faster and doesn't slip."),("Do wireless chargers come with a plug?","Often not. Check the listing; many need a USB-C plug of 20W or more."),("Does wireless charging work through a case?","Yes through most thin cases. For magnets to hold properly you need a MagSafe or Qi2 case.")],
[("Anker charger deals","anker-charger-deals-uk"),("Power bank deals","power-bank-deals-uk"),("iPhone 17 accessories","iphone-17-accessories-uk")],("tech",))
best("best-wifi-router-uk","WiFi Routers",f"the TP-Link Archer AX55 ({P('B09C27558Y')}) is our pick for most homes, and the AX18 ({P('B0CTD1CTHM')}) is the cheap Wi-Fi 6 upgrade. In a bigger house, a mesh set like the Deco X50 3-pack ({P('B09MFWNYC3')}) reaches further",
[("TP-Link Archer AX55","B09C27558Y","Best for most homes",g,"AX3000 Wi-Fi 6, gigabit."),("TP-Link Archer AX18","B0CTD1CTHM","Cheapest",g,"AX1500 Wi-Fi 6, 4 gigabit ports."),("TP-Link Deco S4 mesh","B084GTH5LL","Cheap mesh",o,"Whole-home system."),("Amazon eero 6+ (3-pack)","B08ZK15LWW","Easiest mesh",o,"App set-up."),("TP-Link Deco X50 (3-pack)","B09MFWNYC3","Best mesh",g,"AX3000 Wi-Fi 6.")],
[("Will a new router make my internet faster?","It can improve Wi-Fi speed and range, but not beyond the broadband speed you pay for. Test with a cable first to see where the slowdown is."),("Can I use my own router with BT, Sky or Virgin?","Usually. Some providers need their own hub kept in modem mode or special settings, so check with yours first."),("Router or extender?","An extender is cheaper for one weak room. See our [WiFi extender guide](/guides/best-wifi-extender-uk/).")],
[("Best WiFi extender and mesh","best-wifi-extender-uk"),("Best smart plug","best-smart-plug-uk")],("tech","home"))
best("best-wireless-mouse-uk","Wireless Mice",f"for work, the Logitech MX Master 3S ({P('B0FHHV6YR5')}) is the one to get. For gaming, the Logitech G305 Lightspeed ({P('B07CGNP3RH')}) is the cheap pick and the 61g G305 X Superlight is {P('B0GXVSWYMX')}",
[("Logitech MX Master 3S","B0FHHV6YR5","Best for work",g,"Ultra-fast scrolling, shaped for the hand."),("Logitech G305 Lightspeed","B07CGNP3RH","Best cheap gaming",g,"Wireless, HERO sensor."),("Logitech G305 X Superlight","B0GXVSWYMX","Light for less",o,"61g."),("Logitech G Pro X Superlight 2","B07W5JKP66","Best for competitive gaming",o,"60g."),("Apple Magic Mouse","B0DL6KSW78","For Mac",o,"Rechargeable, multi-touch.")],
[("Is a wireless mouse good enough for gaming?","Yes. Good 2.4GHz wireless mice respond as fast as wired ones for nearly everyone. Avoid Bluetooth-only mice for fast games."),("Can I use one with an iPad?","Yes, Bluetooth mice such as the MX Master 3S work with iPads.")],
[("Logitech mouse deals","logitech-mouse-deals-uk"),("Best office chair","best-office-chair-uk"),("Best webcam","best-webcam-uk")],("tech",))
best("best-open-ear-headphones-uk","Open-Ear Headphones",f"for running, the Shokz OpenRun Pro 2 is {P('B0D2HKCMBP')} and the standard OpenRun {P('B0CYFSQPJH')}. If you'd rather have earbuds, the clip-on OpenDots One are {P('B0DWF5S6K3')}",
[("Shokz OpenRun","B0CYFSQPJH","Cheapest",g,"Bone conduction, stays put."),("Shokz OpenDots One","B0DWF5S6K3","Best clip-on",g,"Open-ear earbuds."),("Shokz OpenFit Air 2","B0GY4GVFPG","Best all-day earbuds",o,"Light ear hooks."),("Shokz OpenRun Pro 2","B0D2HKCMBP","Best for running",g,"Bone conduction, Bluetooth 5.3."),("Shokz OpenSwim Pro","B0CS35T6NR","Best for swimming",o,"IP68.")],
[("Are open-ear headphones safer for running?","You can hear traffic and people around you, which helps. Some races also only allow open-ear or bone conduction headphones, so check the rules."),("Is the sound as good as normal earbuds?","Bass is weaker because nothing seals your ear. For noisy trains, choose noise-cancelling earbuds instead."),("Can you swim with them?","Only with a waterproof model with its own storage, such as the OpenSwim Pro. Bluetooth doesn't work well underwater.")],
[("Fitness tracker deals","fitness-tracker-deals-uk"),("Garmin Forerunner deals","garmin-forerunner-deals-uk"),("AirPods 5 deals","airpods-5-deals-uk")],("tech","fitness"))
best("best-travel-mug-uk","Travel Mugs",f"the Contigo Byron ({P('B0B7P2H383')}) is our pick: leakproof, and listed as keeping drinks hot for 7 hours. The Thermocafé is just {P('B00K1BBSCM')}, and the Thermos Stainless King {P('B0752ZYQXT')}",
[("Contigo Byron SnapSeal 470ml","B0B7P2H383","Best overall",g,"Leakproof, 7 hours hot."),("Thermocafé by Thermos 420ml","B00K1BBSCM","Cheapest",g,"Soft-touch grip."),("Thermos Stainless King 470ml","B0752ZYQXT","Keeps cold longest",o,"7 hours hot, 18 hours cold."),("Yeti Rambler 20oz","B0DHS4YNC1","Toughest",o,"Stainless steel tumbler.")],
[("Which travel mug doesn't leak?","Look for a lid that locks or seals, such as Contigo's. Tumblers like the Yeti have a sliding lid that isn't meant to go in a bag."),("Do they fit under a coffee machine?","Most 470ml mugs are tall, so measure the gap first.")],
[("Owala FreeSip deals","owala-freesip-deals-uk"),("Best coffee grinder","best-coffee-grinder-uk")])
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
