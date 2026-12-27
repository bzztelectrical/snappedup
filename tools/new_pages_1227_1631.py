# 27 Dec 16:31 pulse: Pixel 10 Pro (£649.99 to £492.33, held 2 days), ladder 2.1K, shredder 1.9K, hot tub 1.4K (high value).
exec(open("tools/_hdr1218b.py").read())
import os, sys
NEW=[]
NEWP = {
"B01M8O571G":(29.99,"HIGHLANDS Superior 4 Step Rubber Ladder Non Slip Tread Safety Kitchen","41U1FJrFwrL"),
"B004QXM7QC":(89.99,"Abru 37000 3 Section Compact Aluminium Loft Ladder, 150kg Load Capacity","31XU9j7Tp3L"),
"B001O3CJDS":(194.99,"Trade Master Pro 3 Section Combination Ladder, Aluminium","3111JGqG3IL"),
"B08Z3321J4":(41.99,"HAILO SELEKTA BASICLINE Folding Step Ladder 3 Steps, Steel","31hGQvBROiL"),
"B0DG5L3GKH":(26.59,"Bonsaii 6-Sheet Cross-Cut Compact Paper Shredder for Home Use, 13L Bin","41JjtlQg3iL"),
"B09R4JHMY4":(29.99,"Fellowes Shredder Powershred FS-6C, 6 Sheet Cross Cut, 15L","416R3WKgolL"),
"B0DDPJR6XJ":(24.99,"Amazon Basics Cross Cut Paper Shredder, 6 Sheets, 14L waste basket","312DYXORlEL"),
"B08QSMST8M":(127,"Rexel Optimum Auto Feed+ 50 Sheet Automatic Paper Shredder, Cross Cut, P4, 20L","41Dpnrzh4fL"),
"B0CNVD4S4B":(89.99,"Bonsaii 12-Sheet Micro-Cut Heavy Duty Paper Shredder, 60-Min Runtime, 16L","31BvZyvqKfL"),
"B08DJBCL7M":(299.99,"Lay-Z-Spa Miami Round Hot Tub, 2-4 Person, Inflatable, 120 AirJet","3161RkYt4+L"),
"B0CDXVCKJJ":(620,"Lay-Z-Spa Helsinki Round Hot Tub, 5-7 Person, Wifi App Control, 180 AirJet","41CPLbvhyJL"),
"B09T3QCM2W":(750,"Intex PureSpa Bubble 8 Person Inflatable Hot Tub Spa, 170 Bubble Jets","41wS7I9ASbL"),
"B0GPF1VS6K":(388.49,"WAVE Atlantic 4 Person Inflatable Hot Tub, 110 BubbleJet","31teBC8kSqL"),
"B0FHKCB3PJ":(515.82,"Google Pixel 10 Pro - Unlocked Android Smartphone with Gemini, Porcelain, 128GB","31AELpIvJLL"),
"B0FHL2WPNW":(576.86,"Google Pixel 10 Pro - Unlocked Android Smartphone with Gemini, Moonstone, 128GB","41mPnXXlMqL"),
}
if "inject" in sys.argv:  # run after the price bot has finished, so the two don't edit data/amz-prices.json at once
    raw=open("data/amz-prices.json").read(); pr=json.loads(raw); lines=raw.split("\n",2); ind=(len(lines[1])-len(lines[1].lstrip())) if len(lines)>1 and lines[1].strip() else None; n=0
    for a,(p,t,im) in NEWP.items():
        if "asin="+a in pr: continue
        pr["asin="+a]={"p":p,"at":"2026-12-27T16:40:00.000Z","title":t,"img":f"https://m.media-amazon.com/images/I/{im}._SL500_.jpg","asin":a,"h":[["2026-12-27",p,a]]}; n+=1
    open("data/amz-prices.json","w").write(json.dumps(pr,ensure_ascii=False,indent=ind,separators=None if ind else (",",":"))+("\n" if raw.endswith("\n") else "")); print("injected",n); sys.exit()
for a,(p,t,im) in NEWP.items(): BY[a]={"p":p,"at":"2026-12-27T16:40","title":t,"asin":a}
T={a:(v["p"],v["title"]) for a,v in BY.items() if v.get("p")}
def best(slug, thing, short, picks, faqs, see, tags=("home",)):
    lead, cheap = picks[0][1], min(picks, key=lambda x: T[x[1]][0])[1]
    seo = f"Best {thing} UK: Top Picks from {P(cheap)} (Prices Checked {{{{checked}}}})"
    faqs = faqs + [("How did you choose these?", "By today's Amazon UK price, the features on each listing and how well known the model is. We haven't lab-tested them; we track the prices every morning so you can see what each one really costs.")]
    page(slug, f"Best {thing} UK: which to buy and today's prices", seo, f"The best {' '.join(w if w in ('WiFi','SD','SSDs','PCs','USB','TVs') else w[0].lower()+w[1:] for w in thing.split())} to buy in the UK, with today's Amazon prices from {P(cheap)}: our top pick, the cheapest worth having and the upgrade.", short, picks, faqs, see, tags)
g="great"; o="good"





best("best-hot-tub-uk","Inflatable Hot Tubs",f"the Lay-Z-Spa Miami ({P('B08DJBCL7M')}) is our pick for a couple or a small family, and it's the cheapest here. For four people the WAVE Atlantic is {P('B0GPF1VS6K')}, and for five to seven the Lay-Z-Spa Helsinki is {P('B0CDXVCKJJ')}",
[("Lay-Z-Spa Miami, 2 to 4 people","B08DJBCL7M","Best overall, and cheapest",g,"120 air jets and a freeze shield as listed."),("WAVE Atlantic, 4 people","B0GPF1VS6K","Best for four",g,"110 bubble jets, heats to 40C."),("Lay-Z-Spa Helsinki, 5 to 7 people","B0CDXVCKJJ","Best for bigger groups",g,"180 jets, and you can start it from an app."),("Intex PureSpa Bubble, 8 people","B09T3QCM2W","Biggest",o,"170 bubble jets and a hard water system.")],
[("Can I use an inflatable hot tub in winter?","Only if the maker says so. Many must be drained and stored when it's near freezing. Look for freeze protection on the listing and read the manual."),("How much does it cost to run?","It depends on the heater, the weather and your electricity rate. The heater uses the most, so keep the lid on, heat it only when you'll use it, and multiply its kilowatts by the unit rate on your bill."),("Do I need chemicals?","Yes. Warm water grows germs quickly, so test and treat it as the manual says, clean the filter often and change the water regularly."),("Where can I put one?","On flat, solid ground that can hold the weight when it's full. Keep it near an outdoor socket with RCD protection, and always keep the lid locked when children are around.")],
[("Electric heater deals","electric-heater-deals-uk"),("Amazon's real price cuts","amazon-boxing-day-sale-2026")])
best("best-ladder-uk","Ladders",f"for jobs round the house, the Highlands four-step ladder ({P('B01M8O571G')}) is our pick and the cheapest here. For the loft, the Abru three-section ladder is {P('B004QXM7QC')}, and for outside the Trade Master Pro combination ladder is {P('B001O3CJDS')}",
[("Highlands 4-step ladder, rubber treads","B01M8O571G","Best for the house, and cheapest",g,"Folds flat."),("Hailo 3-step folding ladder","B08Z3321J4","Best for a small kitchen",g,"Steel, from a well-known ladder maker."),("Abru 3-section loft ladder","B004QXM7QC","Best loft ladder",g,"150kg load as listed, stowing pole included."),("Trade Master Pro 3-section combination ladder","B001O3CJDS","Best for outside jobs",o,"Works as an extension ladder or a stepladder.")],
[("What does EN 131 mean?","It's the safety standard for portable ladders. Look for EN 131 on the label, with 'Professional' for work and 'Non-Professional' for home use."),("Are telescopic ladders safe?","Good ones are, but cheap ones have failed safety tests in the past. Buy a named brand that is marked EN 131-6, and check that every section locks before you climb."),("What angle should a ladder be?","About 75 degrees. The usual rule is one step out for every four up."),("How long a loft ladder do I need?","Measure from the floor of the landing to the top of the loft floor, and check the hatch size and swing space against the listing.")],
[("Best cordless drill","best-cordless-drill-uk"),("Home security deals","home-security-deals-uk")])
best("best-paper-shredder-uk","Paper Shredders",f"the Fellowes FS-6C ({P('B09R4JHMY4')}) is our pick for most homes. The Amazon Basics six-sheet shredder is the cheapest at {P('B0DDPJR6XJ')}, and if you have piles to get through the Rexel Auto Feed+ takes 50 sheets by itself at {P('B08QSMST8M')}",
[("Fellowes Powershred FS-6C","B09R4JHMY4","Best for most homes",g,"Six sheets, cross cut, 15L bin."),("Amazon Basics six-sheet","B0DDPJR6XJ","Cheapest",g,"Cross cut, 14L bin with a window."),("Bonsaii six-sheet compact","B0DG5L3GKH","Best for small spaces",g,"Takes bank cards and staples as listed."),("Bonsaii 12-sheet micro cut","B0CNVD4S4B","Best for private papers",o,"Smaller pieces, and runs for up to 60 minutes."),("Rexel Optimum Auto Feed+ 50","B08QSMST8M","Best for big piles",o,"Load up to 50 sheets and walk away.")],
[("Cross cut or micro cut?","Cross cut is fine for bills and bank letters. Micro cut makes much smaller pieces, so it's better for medical or business papers."),("What should I shred?","Anything with your name and address next to an account number, a signature or a date of birth, plus old bank cards."),("Can I recycle shredded paper?","It depends on your council. Many don't take it loose, so check their website first."),("How do I stop it jamming?","Feed in fewer sheets than the maximum, let it cool between batches and oil the blades now and then with shredder oil.")],
[("Printer ink","printer-ink-deals-uk"),("Best desk","best-desk-uk"),("Home security deals","home-security-deals-uk")],("tech",))
best("google-pixel-10-pro-deals-uk","Google Pixel 10 Pro",f"the Google Pixel 10 Pro 128GB is {P('B0FHL2XPXS')} in Obsidian (black) on Amazon UK. {{{{below:B0FHL2XPXS:560|It was £649.99 at our checks from 22 to 25 December, so this is a genuine price cut. |}}}}Porcelain is {P('B0FHKCB3PJ')} and Moonstone {P('B0FHL2WPNW')}. The standard Pixel 10 is {P('B0FHJNDQBR')}",
[("Google Pixel 10 Pro, 128GB (Obsidian)","B0FHL2XPXS","Best Pixel deal",g,"6.3-inch screen and three rear cameras."),("Google Pixel 10, 128GB","B0FHJNDQBR","Best for less",g,"The same Gemini features for less money."),("Google Pixel 10 Pro, 128GB (Porcelain)","B0FHKCB3PJ","If you want white",o,"The same phone in another colour."),("Google Pixel 10 Pro, 128GB (Moonstone)","B0FHL2WPNW","If you want blue-grey",o,"The same phone in another colour.")],
[("Is the Pixel 10 Pro worth it over the Pixel 10?","If you zoom in a lot or want the better screen and cameras, yes. For everyday photos and apps, the Pixel 10 does the job for less."),("Is this phone SIM-free?","Yes, the listing says unlocked, so it works with any UK network. A SIM-only plan with it is often cheaper over two years than a contract."),("Will it get cheaper?","It might. Our daily checks so far: {{range:B0FHL2XPXS}}. Phones usually fall in price until the next model comes out."),("Is 128GB enough?","For most people who use cloud photo storage, yes. If you film a lot of video, look for the 256GB, and check it's new: the one we found on Amazon was renewed.")],
[("Google Pixel deals","google-pixel-deals-uk"),("Pixel 9a vs Pixel 10","google-pixel-9a-vs-pixel-10-uk"),("Best phone","best-phone-uk")],("tech",))
q=json.load(open("content/posts/guide-google-pixel-10-pro-deals-uk.json"))
q["title"]="Google Pixel 10 Pro deals UK: today's SIM-free price"; q["seoTitle"]="Google Pixel 10 Pro Deals UK: {{p:B0FHL2XPXS}} SIM-Free Today"; q["description"]="The cheapest SIM-free Google Pixel 10 Pro price on Amazon UK today, what it has cost on our daily checks, and whether the Pixel 10 is the better buy."
json.dump(q,open("content/posts/guide-google-pixel-10-pro-deals-uk.json","w"),indent=2,ensure_ascii=False)
for s in NEW:
    f=f"content/posts/guide-{s}.json"; q=json.load(open(f)); q["date"]=q["updated"]="2026-12-27"
    if not s.startswith(("best-","2027-","google-")):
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
