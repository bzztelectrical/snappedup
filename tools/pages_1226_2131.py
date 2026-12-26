# 26 Dec 21:31: fix landers that had gone stale (Quest 3S said "lowest we've tracked" at a higher price), roll the Christmas Eve deals page to January, two New Year fitness pages.
src=open("tools/new_pages_1226_1231.py").read(); exec(src[:src.index('mk("apple-watch-ultra-4-deals-uk"')])
src=open("tools/bing_pages_1226.py").read(); exec(src[src.index("def load"):src.index("TVS=[")])
for _a,_v in BY.items(): D.setdefault("asin="+_a,_v)
def ed(s,subs,**kw):
    p=load(s)
    for a,b in subs:
        hit=0
        for k in ("title","seoTitle","description","intro","body"):
            if a in (p.get(k) or ""): p[k]=p[k].replace(a,b); hit=1
        if not hit: print("MISS",s,a[:80])
    p.update(kw); p["updated"]="2026-12-26"; save(s,p)
def cut(s,start,end):  # drop from start up to end marker
    p=load(s); b=p["body"]; i=b.index(start); j=b.index(end,i+3); p["body"]=b[:i]+b[j:]; save(s,p)
def pcard(n,a,v,extra=""):
    n_,_,vv,l,note=pk(n,a,v,extra); return {"name":n,"retailer":"Amazon","price":row(a)[0],"url":"https://www.amazon.co.uk/dp/"+a,"verdict":vv,"verdictLevel":l,"note":(note+" Amazon price refreshed every morning.").strip()}
PC="[Boxing Day price check](/boxing-day-price-check-2026/)"
AMZ="Amazon prices on each card refresh every morning."
# --- Quest 3S
p=load("meta-quest-3s-deals-uk")
p["intro"]=f"**Short answer (checked {{{{checked}}}}): the Meta Quest 3S 128GB is {T('B09MJRCXHN')} on Amazon UK with Resident Evil 4 included, and the 256GB is {T('B09MJSXLQ1')}. The 128GB was £286.99 for the week before Christmas, so if today's price is above that and you're not in a hurry, it's worth waiting for it to come back down.**\n\n{AMZ}"
p["body"]=(p["body"].replace("Quest 3S 256GB, £359.99 at our 19 December check ([Amazon listing](https://www.amazon.co.uk/dp/B09MJSXLQ1?tag=snappedup-21)).",f"Quest 3S 256GB, {T('B09MJSXLQ1')}. It was £359.99 in the middle of December, so don't rush.")
 .replace("- **256GB:** £359.99 on every check from 13 to 19 December.","- **256GB:** {{range:B09MJSXLQ1}}.")
 .replace(" That's the lowest price on our daily checks: {{range:B09MJRCXHN}}."," Our daily checks this month: {{range:B09MJRCXHN}}.")
 .replace("Possibly a little, but it has already sat at {{p:B09MJRCXHN}} for a week, the lowest we've tracked. If you'd rather wait, our","It may well be. The 128GB was £286.99 for the week before Christmas and went up afterwards, so a return to that price is realistic, though not certain. Our"))
for d in p["deals"]:
    if d["url"].endswith("B09MJRCXHN"): d.update(verdict="Best for most people",verdictLevel="good",price=row("B09MJRCXHN")[0],note="Resident Evil 4 included. It was £286.99 the week before Christmas. Amazon price refreshed every morning.")
if not any(d["url"].endswith("B09MJSXLQ1") for d in p["deals"]): p["deals"].insert(1,pcard("Meta Quest 3S 256GB (Resident Evil 4 included)","B09MJSXLQ1","Only if you need the storage","It was £359.99 in mid-December."))
p["updated"]="2026-12-26"; save("meta-quest-3s-deals-uk",p)
import re as _r
p=load("boxing-day-meta-quest-deals-uk"); b=p["body"]; i=b.index("### Buy now or wait?"); j=b.index("See also:",i)
p["body"]=b[:i]+"### Buy now or wait?\n\nWait if you can. The 128GB was £286.99 for the week before Christmas, so there's a fair chance it drops again in January. If you want it now, check the price on its card first.\n\n"+b[j:]; p["updated"]="2026-12-26"; save("boxing-day-meta-quest-deals-uk",p)
# --- PlayStation Portal
p=load("playstation-portal-deals-uk"); W="B0CJJCZMKJ"
p["description"]="PlayStation Portal price on Amazon UK today, what it has cost on our daily checks, and whether to buy now or wait."
p["seoTitle"]="PlayStation Portal Deals UK Today: {{p:B0CJJCZMKJ}} on Amazon"
p["intro"]=f"**Short answer (checked {{{{checked}}}}): the PlayStation Portal in white is {T(W)} on Amazon UK. It has been as low as £182.57 this December, so if you're not in a hurry, wait for a price under £190.**\n\nThe Midnight Black one comes and goes. {AMZ}"
b=p["body"].replace("- **For a PS5 owner who loses the TV:** PlayStation Portal, £219.",f"- **For a PS5 owner who loses the TV:** PlayStation Portal, {T(W)}.").replace("- **Add a case:** carry case, £12.74.",f"- **Add a case:** carry case, {T('B0DG876R13')}. It was £12.74 earlier in December.")
i=b.index("### Will it be cheaper"); j=b.index("See also:",i)
p["body"]=b[:i]+f"### Will it be cheaper in the January sales?\n\nIt could be. Amazon's price for the white one has moved between £182.57 and £219 this December, so a dip is normal. Our price page shows each daily check.\n\n### What is a good price for a PlayStation Portal?\n\nUnder £190. The lowest we saw this December was £179 for Midnight Black.\n\n"+b[j:]
D3={x["url"][-10:]:x for x in p["deals"]}
D3[W].update(name="PlayStation Portal Remote Player, White",price=row(W)[0],verdict="In stock at Amazon",verdictLevel="good",note="Plays your PS5 on an 8-inch screen anywhere with good Wi-Fi. Amazon price refreshed every morning.")
D3["B0DG876R13"].update(price=row("B0DG876R13")[0],note="Protects the screen and sticks in a bag. Amazon price refreshed every morning.")
D3["B0DSPWD3RP"].update(price=209.95,verdict="Check stock",verdictLevel="ok" if False else "good",note="Same console in black. Amazon has had no price for it since 15 December.")
p["deals"]=[D3[W],D3["B0DG876R13"],D3["B0DSPWD3RP"]]; p["updated"]="2026-12-26"; save("playstation-portal-deals-uk",p)
# --- OLED, iPad and other leftovers
ed("oled-tv-deals-uk",[("so under £880 is a strong price in the Boxing Day sales","so under £880 is a strong price in the January sales")])
ed("ipad-deals-uk",[("## Buy now or wait for Boxing Day?","## Buy now or wait?"),("If it's a present, buy now and check the delivery date before you pay. If it's for you, it's fine to wait until 26 December, but expect around £30 off at most on the basic iPad. Our [Boxing Day Apple prices](/guides/boxing-day-apple-deals-uk/) page has the figures to beat.","The basic iPad was £372.37 at its lowest in December, so if today's price is well above that and you're not in a hurry, wait. Our [Boxing Day Apple prices](/guides/boxing-day-apple-deals-uk/) page has the figures to beat.")])
ed("ray-ban-meta-deals-uk",[("### Should I wait for Boxing Day?","### Buy now or wait?"),(" If it's a present, buy now and check the delivery date; if it's for you, waiting until 26 December risks little."," There's no sign of a cut yet, so waiting costs nothing if you're not in a hurry.")])
ed("55-inch-tv-deals-uk",[("### Are TVs cheaper on Boxing Day or in January?","### Are TVs cheaper in the January sales?")])
cut("boxing-day-nintendo-switch-2-deals-uk","### Will it arrive before Christmas?","See also:")
ed("boxing-day-fire-tv-stick-deals-uk",[("so there's little reason to wait for Boxing Day","so there's little reason to wait")])
ed("boxing-day-airpods-deals-uk",[("Buy now if it's a Christmas present.","")])
ed("boxing-day-kindle-deals-uk",[("If it's a present for Christmas Day, buy now.","")])
ed("boxing-day-samsung-tablet-deals-uk",[("Tablets are one of the categories that often drop on Boxing Day; if it's not a gift, waiting may pay.","Tablets often drop in the January sales, so waiting may pay if you're not in a hurry.")])
ed("shark-black-friday-deals-2026",[("If you need a vacuum as a Christmas present, the PowerPro Pet at £199 is the one to buy now; for the Stratos or PowerDetect Speed, it's worth waiting.","If you need a vacuum now, start with the PowerPro Pet; the Stratos was £229 for a few days around Christmas, so wait for it to drop again.")])
ed("yoto-player-deals-uk",[("The prices haven't moved on our December checks, so don't hold back a Christmas present for it.","The prices haven't moved much on our December checks, so there's no strong reason to wait.")])
ed("nintendo-switch-online-deals-uk",[("so they arrive by email and can be redeemed on Christmas Day","so they arrive by email within minutes")])
ed("kirby-air-riders-deals-uk",[("so it can be redeemed on Christmas Day","so you can start downloading straight away")])
ed("nintendo-switch-2-black-friday-deals-2026",[("For a Christmas present, add","For family games, add"),(" for family games.",".")])
ed("air-fryer-black-friday-deals-2026",[("If it's not a Christmas present, the Boxing Day and January sales are worth waiting for.","The January sales are on now, so compare today's price with its recent low.")])
for f in glob.glob("content/posts/guide-*.json") if "glob" in globals() else __import__("glob").glob("content/posts/guide-*.json"):
    p=json.load(open(f)); d=p.get("description") or ""
    n=d.replace("whether to buy now or wait for Boxing Day","whether to buy now or wait").replace("as a Christmas present","for your kitchen")
    if n!=d: p["description"]=n; json.dump(p,open(f,"w"),indent=2,ensure_ascii=False)
# --- Air fryers (stale since 6 December)
S,DS,DZ,MX,TW="B0CXTPK12L","B0D3V52R7T","B08CN3G4N9","B09BZR9JFG","B0CTS3W442"
af=[pcard("Ninja Foodi Dual Zone 7.6L air fryer (AF300UK)",DZ,"Best for most families","Two drawers that finish together."),pcard("Ninja Double Stack 7.6L air fryer (SL300UK)",DS,"Best for small kitchens","Stacked drawers take up less worktop."),pcard("Ninja Double Stack XL 9.5L air fryer (SL400UK)",S,"Best for big meals"),pcard("Ninja Foodi MAX Dual Zone 9.5L air fryer (AF400UK)",MX,"Biggest side-by-side drawers")]
for s,t,se in (("air-fryer-deals-uk","Air fryer deals UK: today's best prices","Air Fryer Deals UK Today: Ninja Dual Zone {{p:B08CN3G4N9}}, Double Stack {{p:B0D3V52R7T}}"),("air-fryer-black-friday-deals-2026","Ninja air fryer deals UK: today's best prices","Ninja Air Fryer Deals UK Today: Dual Zone {{p:B08CN3G4N9}}, Double Stack {{p:B0D3V52R7T}}")):
    p=load(s); p["title"]=t; p["seoTitle"]=se; p["description"]="The best air fryer deals on Amazon UK today, checked against the rest of December, and which size to buy."
    p["intro"]=f"**Short answer (checked {{{{checked}}}}): the best air fryer deal on Amazon UK today is the Ninja Foodi Dual Zone 7.6L (AF300UK) at {T(DZ)}. If worktop space is tight, the Ninja Double Stack 7.6L is {T(DS)}, and for big meals the Double Stack XL 9.5L is {T(S)}.** The AF300UK was £119.99 on Black Friday, so it can go lower, but it was £190 to £200 for most of December.\n\n{AMZ}"
    keep=[d for d in p["deals"] if d["url"][-10:] not in {DZ,DS,S,MX} and "/dp/" in d["url"]]
    p["deals"]=af+[d for d in keep if "asin="+d["url"][-10:] in D and D["asin="+d["url"][-10:]]["at"][:10]=="2026-12-26" and d["url"][-10:]!="B09GBDY9D6"]; p["updated"]="2026-12-26"; save(s,p)
# --- Dyson Airwrap (said Christmas Eve)
I,O,C2,FX="B0HKY6WT94","B0HBBN8LF1","B0FQC73ZFV","B0DQ5YDZ53"; p=load("dyson-airwrap-deals-uk")
p["seoTitle"]="Dyson Airwrap Price UK Today: i.d. {{p:B0HKY6WT94}} (January Sales)"
p["description"]="How much does the Dyson Airwrap cost? Today's Amazon UK prices for the i.d., Origin and Co-anda 2x, and which one to buy."
p["intro"]=f"**How much does the Dyson Airwrap cost? On Amazon UK today ({{{{checked}}}}), the Airwrap i.d. (Straight/Wavy, Plum Copper) is {T(I)}, against a £479.99 list price. The Ceramic Apricot i.d. is {T('B0GSN7VKQD')}, the Airwrap Origin {T(O)} and the Co-anda 2x {T(C2)}.**\n\nThe i.d. has been cheaper than the Origin since before Christmas, so it's the one to buy: you get the app and the full attachment set. The Origin was £266.11 in early December, so don't pay more than £300 for it. Check the listing says it's sold by Amazon or Dyson before you pay. {AMZ}"
b=p["body"]
for x,y in [("With the i.d. at £349 today, the i.d. is the better buy.",f"With the i.d. at {T(I)}, the i.d. is the better buy."),("Normally the Origin is the cheaper one, but at Amazon today the i.d. is","Normally the Origin is the cheaper one, but at Amazon the i.d. is"),("so the i.d. is the better present on every count right now","so compare the two before you buy"),("Amazon UK prices on 24 December 2026, against our daily checks","Today's Amazon UK prices, against our daily checks"),(", the same since at least 19 December. It hit",". It hit"),(" It was £266.11 on 5 December, so **under £300 is the price to wait for**."," It was £266.11 on 5 December, so **under £300 is the price to wait for**."),("and prices usually dip again before Christmas and in the [Boxing Day sales](/guides/boxing-day-sales-2026-uk/)","and prices often dip again in the [January sales](/guides/january-sales-2027-uk/)"),
 ("If it's a present for tomorrow, the i.d. at {{p:B0HKY6WT94}} is the one to get, as long as the Amazon page shows delivery in time. If it's for after Christmas, Boxing Day prices are worth a look first. ",""),(", today's [Christmas live deals](/guides/black-friday-2026-live-deals-uk/) and our [Christmas gift guides](/christmas-gifts/)"," and today's [live deals](/guides/black-friday-2026-live-deals-uk/)"),("On 24 December 2026 at Amazon UK: Airwrap i.d.","At Amazon UK today: Airwrap i.d."),("It already is: on 24 December the i.d. is {{p:B0HKY6WT94}} at Amazon, £130 off its list price. The next likely drop is the Boxing Day sales, which start online from Christmas Day, but the i.d. is already close to its lowest price, so there's little reason to wait.","It often is: the i.d. is {{p:B0HKY6WT94}} at Amazon today, against a list price of £479.99. £349 is close to the lowest we've seen, so there's little reason to wait if it's at that price."),("At Amazon UK on 24 December, the Airwrap i.d. at {{p:B0HKY6WT94}} is the cheapest, cheaper even than the Origin ({{p:B0HBBN8LF1}}).","Of the ones we track at Amazon UK, compare the Airwrap i.d. at {{p:B0HKY6WT94}} with the Origin at {{p:B0HBBN8LF1}}."),(" and has been £349 at Amazon since at least 19 December"," and £349 at Amazon from 19 to 26 December")]:
    if x not in b: print("MISS airwrap",x[:70])
    b=b.replace(x,y)
p["body"]=b
N={I:"The full kit with Bluetooth and the MyDyson app. £349 on every check from 19 to 26 December.","B0GSN7VKQD":"The same i.d. in a different colour. This listing's price swings: it was £424.27 for two days in December.",O:"Fewer attachments and no app, so only buy it under £300.",C2:"Dyson's most powerful Airwrap. Check which hair type the listing is for before you buy.",FX:"The best-known Airwrap rival, with a pivoting handle. It was £199.99 on Christmas Eve, so wait if it's well above that.","B0DW7RJ8SZ":"A heated round brush for a smooth look on dry hair. It doesn't dry or curl like an Airwrap, but costs a fraction of the price."}
for d in p["deals"]:
    a=d["url"][-10:]; d["note"]=N[a]+" Amazon price refreshed every morning."; d["price"]=row(a)[0]
    if a==FX: d["verdict"]="Alternative: wait for £200"
p["updated"]="2026-12-26"; save("dyson-airwrap-deals-uk",p)
# --- Treadmills (November prices)
p=load("treadmill-deals-uk")
WP=[pcard("Citysports walking pad, 6% incline","B0DN5LCDCM","Cheapest walking pad"),pcard("Mobvoi 2-in-1 walking pad","B0DRHVSHQY","Best known brand here"),pcard("Walking pad with 9% incline, 5-in-1","B0GWJPYJ7Y","Best for hills")]
p["title"]="Treadmill deals UK 2027: walking pads, treadmills and rowers"; p["seoTitle"]="Treadmill Deals UK: Walking Pads from {{p:B0DN5LCDCM}} Today"
p["description"]="Treadmill and walking pad deals in the UK: today's Amazon prices, which type to buy, and what bigger treadmills and rowers normally cost."
p["intro"]=f"**Short answer (checked {{{{checked}}}}): for walking at home or under a desk, the Citysports walking pad is {T('B0DN5LCDCM')} on Amazon UK, the Mobvoi 2-in-1 is {T('B0DRHVSHQY')} and a pad with a 9% incline is {T('B0GWJPYJ7Y')}. For running you need a full treadmill.**\n\nThe other prices below are from our November check of Very, Currys, Decathlon and the makers, so confirm them on the shop's page. New Year is a busy time for fitness kit, so compare before you buy."
p["deals"]=WP+p["deals"]; p["updated"]="2026-12-26"; save("treadmill-deals-uk",p)
# --- Boxing Day vacuums: the Stratos went back up tonight
p=load("boxing-day-vacuum-deals-uk"); k=p["intro"].index("**",p["intro"].index("**")+2)
p["intro"]=f"**Short answer (checked {{{{checked}}}}): the best Boxing Day vacuum deals on Amazon UK are the Dyson V10 Konical with its auto-empty dock at {T('B0GR5PGML1')} and the DREAME L50 Ultra AE robot at {T('B0GT1X2B1P')}. The Shark Stratos is {T('B0B42KZTH2')}; it was £229 until the morning of 26 December, so wait for it to drop again.**"+p["intro"][k+2:]
for d in p["deals"]:
    if d["url"].endswith("B0B42KZTH2"): d.update(verdict="Wait: it was £229",verdictLevel="skip" if any(x.get("verdictLevel")=="skip" for x in p["deals"]) else "good",price=row("B0B42KZTH2")[0],note="£229 around Christmas, then back up on the evening of 26 December. Amazon price refreshed every morning.")
p["deals"].sort(key=lambda d:d["url"].endswith("B0B42KZTH2")); p["updated"]="2026-12-26"; save("boxing-day-vacuum-deals-uk",p)
# --- Live deals page: Christmas Eve -> January
L=[("Dyson V10 Konical with auto-empty dock","B0GR5PGML1","Biggest vacuum cut"),("Sage Barista Express coffee machine","B077YZXR1W","Best coffee deal"),("Amazon Kindle Paperwhite, 16GB","B0CFPWLGF2","Best Kindle deal"),("Garmin Venu 3 smartwatch, 45mm","B0CDC6H66Y","Best watch deal"),("Ninja Foodi Dual Zone 7.6L air fryer","B08CN3G4N9","Best air fryer deal"),("Dyson Airwrap i.d., Ceramic Apricot","B0GSN7VKQD","Best hair deal"),("PlayStation DualSense Edge controller","B0HL8TWPPR","Best gaming deal"),("ghd Gold straightener","B0CFFTMVJN","Best straightener deal"),("Smeg retro jug blender","B0CGVTXHCH","Best kitchen extra"),("Philips Hue starter kit","B0FJY1PGK7","Best smart home deal"),("Amazon Kindle Scribe, 64GB","B0FC254WQH","For note-takers"),("Amazon Kindle, 16GB","B0G4SM81G1","Cheapest Kindle"),("Astro Bot (PS5)","B0D67G5Y6T","Best game deal"),("Clinique Healthy Skin routine set","B0H4MQXXF5","Best beauty set")]
cs=[pcard(n,a,v) for n,a,v in L]; assert all(c["verdictLevel"]=="great" for c in cs),[c["name"] for c in cs if c["verdictLevel"]!="great"]
p=load("black-friday-2026-live-deals-uk")
p.update(title="Best deals UK today: live January sale prices",seoTitle="Best Deals UK Today: January Sale Prices That Are Really Lower",updated="2026-12-26",
 description="The best deals live in the UK today: Amazon prices at their lowest since the start of December, checked every day, with no inflated 'was' prices.",
 intro=f"**Short answer (checked {{{{checked}}}}): the best deals we've found today are the Dyson V10 Konical with its auto-empty dock at {T('B0GR5PGML1')}, the Sage Barista Express at {T('B077YZXR1W')}, the Kindle Paperwhite at {T('B0CFPWLGF2')} and the Garmin Venu 3 at {T('B0CDC6H66Y')}.** On 26 December every product on this page was at its lowest price since the start of the month.\n\n{AMZ}",
 body=f"""## Is it worth buying in the January sales?

Only if today's price is really lower. On 26 December only about 2% of the 1,753 Amazon products we checked were at least 3% below their lowest December price. Our {PC} lists them, and shows which "sale" prices were lower before Christmas.

## Deals by type

- **Tech:** [Kindle](/guides/kindle-black-friday-deals-2026/), [iPad](/guides/ipad-deals-uk/), [Apple Watch](/guides/apple-watch-deals-uk/), [AirPods](/guides/airpods-black-friday-deals-2026/), [laptops](/guides/laptop-deals-uk/), [TVs](/guides/tv-black-friday-deals-2026/)
- **Home:** [vacuums](/guides/boxing-day-vacuum-deals-uk/), [air fryers](/guides/air-fryer-deals-uk/), [coffee machines](/guides/sage-coffee-machine-deals-uk/), [dehumidifiers](/guides/dehumidifier-deals-uk/)
- **Gaming:** [PS5](/guides/ps5-black-friday-deals-2026/), [Switch 2](/guides/nintendo-switch-2-console-deals-uk/), [Meta Quest 3S](/guides/meta-quest-3s-deals-uk/)
- **New Year fitness:** [fitness deals](/guides/new-year-fitness-deals-uk/), [walking pads](/guides/best-walking-pad-uk/), [exercise bikes](/guides/best-exercise-bike-uk/)
- **Beauty:** [hair stylers](/guides/dyson-airwrap-deals-uk/), [Boots sale](/guides/boots-black-friday-2026/)

### Which January sales are on now?

Most big shops. Our [January sales guide](/guides/january-sales-2027-uk/) lists who has started and when each one ends.

### How do you pick these deals?

We record Amazon's price for each product every day and compare today's with the rest of December. We ignore the 'was' price. You can look up any other product in our [price checker](/amazon-price-checker/).

### Do I need Prime?

Not for most deals. A [free Prime trial](/guides/amazon-prime-free-trial-black-friday-2026/) helps if you want fast free delivery on small orders.

See also: [Amazon Boxing Day deals](/guides/amazon-boxing-day-sale-2026/), [Boxing Day sales 2026](/guides/boxing-day-sales-2026-uk/), [today's price drops](/amazon-price-drops-today/).""",deals=cs); save("black-friday-2026-live-deals-uk",p)
# --- New Year fitness
FIT=[("Best walking pads","best-walking-pad-uk"),("Best exercise bikes","best-exercise-bike-uk"),("Best adjustable dumbbells","best-adjustable-dumbbells-uk"),("Best weight bench","best-weight-bench-uk")]
mk("new-year-fitness-deals-uk","New Year fitness deals UK 2027: home gym kit and watches","New Year Fitness Deals UK 2027: Home Gym & Watches (Checked {{checked}})","New Year fitness deals on Amazon UK: today's prices for walking pads, exercise bikes, dumbbells, protein and fitness watches.",
 f"the best fitness deal we've found is the Garmin Venu 3 watch at {T('B0CDC6H66Y')}. For a home gym, a walking pad starts at {T('B0DN5LCDCM')}, a folding exercise bike is {T('B0H28QGKZ7')} and a 20kg dumbbell and barbell set is {T('B0FRN736GB')}",
 [pk("Garmin Venu 3, 45mm","B0CDC6H66Y","Best deal","Heart rate, sleep and workouts, with an AMOLED screen."),pk("Straame 20kg dumbbell and barbell set","B0FRN736GB","Best way to start","Dumbbells that join up to make a barbell."),pk("Citysports walking pad, 6% incline","B0DN5LCDCM","Best for walking at home"),pk("5-in-1 folding exercise bike","B0H28QGKZ7","Best for small rooms","Folds away after use."),pk("Merach magnetic exercise bike","B0D9XM6ZV7","Best bike for regular use"),pk("Optimum Nutrition Gold Standard whey, 900g","B000GISTZ4","Best protein deal"),pk("KAYMAN yoga mat, 8mm","B0BRQQVRJW","Cheapest yoga mat")],
 [HOW,("What should I buy first for a home gym?","A mat and a set of adjustable dumbbells. They cover most exercises, cost little and store in a cupboard. Buy a machine only once you know you'll use it."),("Is a walking pad worth it?","If you work at a desk or can't get out much, yes. It's for walking, not running, and most fit under a sofa. Check the maximum user weight first."),("When is fitness equipment cheapest?","Big sales such as Black Friday and the January sales. Compare today's price with its price history, because demand is high in the New Year and some prices go up.")],
 FIT+[("Garmin deals","garmin-deals-uk"),("January sales 2027","january-sales-2027-uk")],("deals","fitness"))
mk("best-yoga-mat-uk","Best Yoga Mats UK: which to buy and today's prices","Best Yoga Mat UK 2027: Our Picks from {{p:B0BRQQVRJW}}","The best yoga mats to buy in the UK, with today's Amazon prices: our top pick, the cheapest worth having and one with alignment lines.",
 f"the Gaiam Premium Print ({T('B077V135W7')}) is our pick for regular yoga. The KAYMAN 8mm mat is the cheapest here at {T('B0BRQQVRJW')}, and the YOGATI ({T('B0CJ39LHNX')}) has alignment lines that help beginners",
 [pk("Gaiam Premium Print yoga mat","B077V135W7","Best for regular yoga","Extra thick with a non-slip surface."),pk("KAYMAN yoga mat, 8mm","B0BRQQVRJW","Cheapest","NBR foam, 180 x 60cm."),pk("YOGATI mat with alignment lines","B0CJ39LHNX","Best for beginners","Comes with a carry strap."),pk("OZE SPORTS thick mat","B0BMGCKQT4","Best for floor exercises","High-density foam.")],
 [("How thick should a yoga mat be?","4 to 6mm suits most yoga. Thicker foam (8mm or more) is kinder to knees and better for Pilates and floor work, but harder to balance on."),("How do I clean a yoga mat?","Wipe it with warm water and a little mild soap, then let it dry flat. Don't put it in the washing machine unless the label says you can."),("What size do I need?","Most mats are about 180 x 60cm, which suits people up to around 6ft.")],
 FIT[:3]+[("New Year fitness deals","new-year-fitness-deals-uk")],("deals","fitness"))
for s in ("best-walking-pad-uk","best-exercise-bike-uk","best-adjustable-dumbbells-uk","best-weight-bench-uk","january-sales-2027-uk","fitness-tracker-deals-uk","treadmill-deals-uk"):
    p=load(s)
    if "new-year-fitness-deals-uk" not in p["body"]:
        p["body"]=p["body"].replace("See also: ","See also: [New Year fitness deals](/guides/new-year-fitness-deals-uk/), ",1) if "See also: " in p["body"] else p["body"].rstrip()+"\n\nSee also: [New Year fitness deals](/guides/new-year-fitness-deals-uk/)."
        save(s,p)
print("ok",NEW)
