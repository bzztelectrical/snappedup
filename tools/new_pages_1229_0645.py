# 29 Dec 06:45: all-year UK Bing volumes: gazebo 3.9K, wheelchair 3.5K, rollator 3.3K, electric bike 3K, knee support 2.6K, mobility scooter 1.6K, monitor arm 1.2K, epilator 770.
# E-bikes: only listings that state a 250W motor. Left out: dual motor and 100Nm fat-tyre bikes (may not be road legal), Engwe EP-2 Boost (power not stated).
# Rules checked on GOV.UK (electric-bike-rules, mobility-scooters-and-powered-wheelchairs-rules) and NHS walking aids page, 29 Dec.
exec(open("tools/_hdr1218b.py").read())
import os, sys
NEW=[]
NEWP = {
"B00CXKAU6E":(99.95,"Stylish Black Sport Self-Propelled Lightweight Folding Wheelchair","41WxQb8pvPL"),
"B0CLXJHT9V":(64.95,"Angel Mobility Folding Transit Lightweight Wheelchair","41attjS0T2L"),
"B079C382S6":(120,"Drive Devilbiss Black Sport Self Propel Folding Wheelchair","41DRTwD+yGL"),
"B01BSVVGRU":(79.99,"Aidapt Folding Attendant Propelled Steel Wheelchair with Brakes, Lap Strap","418Dyu6UdkL"),
"B0HN1LZ8GK":(399.99,"ByteTecpeak Lightweight Electric Wheelchair, Folding, 20.5kg","51g4CjrKooL"),
"B0DMWQXW5F":(76.49,"VOCIC Rollator Walker with Seat, Brakes, Bag, 8in Wheels, Purple","51J6sq1yJaL"),
"B0DJMHHWB7":(54.99,"Ultra Lightweight Folding rollator with Brakes, seat and Bag, 5.8kg, Red","91x5nqDlW+L"),
"B009DZS1WW":(59.99,"Drive Devilbiss R8 Blue Aluminium Rollator with Padded Seat","41JuaUXmm8L"),
"B008CFML16":(119.99,"Days Deluxe Lightweight Folding Rollator, Aluminium","31aPBfGXLAL"),
"B0GKFWGYXR":(119.99,"Indoor Rollator Walker with Tray, 4 Wheel, White","41YPaKRQ0JL"),
"B0FY7DBFPR":(349.99,"Discover Mobility Pilot Portable Mobility Scooter, 4mph, 136kg","41wFrbQm6lL"),
"B0FHKVR8M8":(540,"Drive Devilbiss Air Active Portable Mobility Scooter 4mph","41AL+9gmmZL"),
"B0GT5Y1GD7":(699.99,"iCan Mobility EasyFold X-12 Automatic Folding Mobility Scooter, 22kg, Class 2","41iEHcvqh5L"),
"B0HNQ8YDQL":(1699.99,"SSR Mobility Maverick Class 3 Mobility Scooter, 8mph","51R8lZjcCdL"),
"B0F6LW81W5":(299.99,"URLIFE 14in Folding Electric Bike, 250W, 48V 7.5Ah","51-buyVMYxL"),
"B0HCCD3KCX":(459.99,"26in Step-Through Electric Bike, 250W, 36V 13Ah","41IcvXwIZ8L"),
"B0HQ2SCDN5":(409.99,"Aairsk 24in Electric Bike, 250W, 36V 13Ah","510RgbVPlML"),
"B09JB3YKNW":(599,"VARUN Electric Bike 27.5in, 250W, 21 Speed","51GPs061yeL"),
"B0GWYTZ4DS":(999,"ADO Air28 Electric Bike, Belt Drive, 250W","41+jiHrikjL"),
"B001M04WVK":(19.99,"Neo-G Knee Support Open Patella Brace, One Size","51B6e+eIJ3L"),
"B08GH5RC66":(6.79,"KGONE Knee Support Compression Sleeve, single","519EyQQ412L"),
"B0DS2BYY57":(15.99,"AOOWU Hinged Knee Support Brace, Open Patella","414yLEFdpvL"),
"B08PVWN3BJ":(51.56,"BAUERFEIND Knee Support with silicone ring","41A6JBnylmL"),
"B0DHBV1PMZ":(84.99,"VOUNOT 3m x 3m Pop Up Waterproof Gazebo with Sides, Grey","41KvlMlxRUL"),
"B0CPF338NN":(99.12,"VOUNOT 3m x 3m Pop Up Heavy Duty Gazebo with Sides, Central Lock","41TiSi3rj4L"),
"B0H86PRNRG":(245,"Aoxun 3m x 4m Party Tent Marquee Gazebo with Sides White","41q29JzJISL"),
"B0DTYGQBH4":(535.99,"Outsunny 3 x 3m Hardtop Gazebo, Polycarbonate Roof, Curtains","41n-Skr7WdL"),
"B09963RQ6Y":(19.99,"Invision MX200 Single Monitor Arm 19-32in, 2-9kg","41QguvPqxUL"),
"B09CQCYH75":(49.99,"Invision MX400 Dual Monitor Arm 19-32in, 2-9kg","41HkHGvaAvL"),
"B07T3KCQ94":(27.97,"HUANUO Single Monitor Arm 13-32in, 9kg","41ETKOM20kL"),
"B0DSJJMRFL":(139.71,"Ergotron LX Pro Premium Monitor Arm, White","31ZPcO6SO+L"),
"B0G4CNQBVG":(59.96,"Braun Silk-epil 7 Epilator, SE7-011, Wet & Dry","41YF3gSZnaL"),
"B0G4CSZGBC":(99.98,"Braun Silk-epil 9 SkinSpa Epilator, 9-080","41wm80DuwZL"),
"B0GK1ZYPFF":(71.99,"Philips Epilator Series 8000, BRE709/00","413MVPznQfL"),
}
if "inject" in sys.argv:  # run after the price bot has finished, so the two don't edit data/amz-prices.json at once
    raw=open("data/amz-prices.json").read(); pr=json.loads(raw); lines=raw.split("\n",2); ind=(len(lines[1])-len(lines[1].lstrip())) if len(lines)>1 and lines[1].strip() else None; n=0
    for a,(p,t,im) in NEWP.items():
        if "asin="+a in pr: continue
        pr["asin="+a]={"p":p,"at":"2026-12-29T06:55:00.000Z","title":t,"img":f"https://m.media-amazon.com/images/I/{im}._SL500_.jpg","asin":a,"h":[["2026-12-28",p,a]]}; n+=1
    open("data/amz-prices.json","w").write(json.dumps(pr,ensure_ascii=False,indent=ind,separators=None if ind else (",",":"))+("\n" if raw.endswith("\n") else "")); print("injected",n); sys.exit()
for a,(p,t,im) in NEWP.items(): BY[a]={"p":p,"at":"2026-12-29T06:55","title":t,"asin":a}
T={a:(v["p"],v["title"]) for a,v in BY.items() if v.get("p")}
def best(slug, thing, short, picks, faqs, see, tags=("home",)):
    lead, cheap = picks[0][1], min(picks, key=lambda x: T[x[1]][0])[1]
    seo = f"Best {thing} UK: Top Picks from {P(cheap)} (Prices Checked {{{{checked}}}})"
    faqs = faqs + [("How did you choose these?", "By today's Amazon UK price, the features on each listing and how well known the model is. We haven't lab-tested them; we track the prices every morning so you can see what each one really costs.")]
    page(slug, f"Best {thing} UK: which to buy and today's prices", seo, f"The best {' '.join(w if w in ('WiFi','SD','SSDs','PCs','USB','TVs') else w[0].lower()+w[1:] for w in thing.split())} to buy in the UK, with today's Amazon prices from {P(cheap)}: our top pick, the cheapest worth having and the upgrade.", short, picks, faqs, see, tags)
g="great"; o="good"





best("best-wheelchair-uk","Wheelchairs",f"the Drive DeVilbiss Sport ({P('B079C382S6')}) is our pick if you'll push yourself. If someone else will push, the Angel Mobility transit chair is the cheapest at {P('B0CLXJHT9V')}. A folding electric wheelchair is {P('B0HN1LZ8GK')}",
[("Drive DeVilbiss Sport, self-propelled","B079C382S6","Best to push yourself",g,"Folds, with big rear wheels, from a known mobility brand."),("Angel Mobility transit wheelchair","B0CLXJHT9V","Best for days out, and cheapest",g,"Folds, and is pushed by someone else."),("Aidapt steel transit wheelchair","B01BSVVGRU","Best with a lap strap",g,"Has brakes and removable foot rests."),("Sport self-propelled wheelchair","B00CXKAU6E","Best cheap self-propelled",o,"Lightweight and folding."),("ByteTecpeak folding electric wheelchair","B0HN1LZ8GK","Best electric",o,"20.5kg with a removable battery as listed. A less known brand, so check the warranty and who repairs it.")],
[("Can I get a wheelchair free?","You may be able to through your local NHS wheelchair service. Ask your GP, physiotherapist or hospital for a referral before you buy."),("Can I hire one for a short time?","Yes. The British Red Cross hires wheelchairs by the week, and many shopping centres lend them through Shopmobility."),("What size wheelchair do I need?","Measure across the hips while sitting and allow a little extra on each side. Check the weight limit, and the folded size against your car boot."),("Do I pay VAT on a wheelchair?","You may not have to if you're disabled or have a long-term illness and it's for your own use. The seller has to offer the relief, so ask before you order."),("Self-propelled or transit?","Self-propelled chairs have large rear wheels that you turn yourself. Transit chairs have small wheels, weigh less and need someone to push.")],
[("Best rollator","best-rollator-uk"),("Best mobility scooter","best-mobility-scooter-uk"),("Best knee support","best-knee-support-uk")])
best("best-rollator-uk","Rollators",f"the Drive DeVilbiss R8 ({P('B009DZS1WW')}) is our pick for most people, with a padded seat and a bag. The lightest here is a 5.8kg folding one, also the cheapest at {P('B0DJMHHWB7')}, and for indoors one with a tray is {P('B0GKFWGYXR')}",
[("Drive DeVilbiss R8","B009DZS1WW","Best for most people",g,"Aluminium, with a padded seat and a bag underneath."),("Ultra lightweight folding rollator, 5.8kg","B0DJMHHWB7","Best to lift into a car, and cheapest",g,"With brakes, a seat and a bag."),("Vocic rollator, 8-inch wheels","B0DMWQXW5F","Best for rougher ground",g,"Bigger wheels, and folds."),("Days Deluxe","B008CFML16","Best for kerbs",o,"With kerb climbers and a walking stick holder."),("Indoor rollator with tray","B0GKFWGYXR","Best around the house",o,"A tray for carrying meals and drinks, plus a basket.")],
[("What is a rollator?","A walking frame with wheels, brakes and usually a seat. You push it along, so there's no lifting with each step."),("How high should the handles be?","Level with your wrists when you stand up straight with your arms by your sides."),("Is a rollator right for me?","It suits people who need a steady hand and a rest. If you need to put your full weight on a frame, ask a physiotherapist or your GP first, because it can roll away from you."),("Can I get one free?","Your council may provide one after a needs assessment, and the NHS can lend walking aids. Ask before you buy.")],
[("Best wheelchair","best-wheelchair-uk"),("Best mobility scooter","best-mobility-scooter-uk"),("Best knee support","best-knee-support-uk")])
best("best-mobility-scooter-uk","Mobility Scooters",f"the Drive DeVilbiss Air Active ({P('B0FHKVR8M8')}) is our pick for shops and pavements. The cheapest is the Discover Mobility Pilot at {P('B0FY7DBFPR')}, one that folds itself is {P('B0GT5Y1GD7')}, and a road-legal 8mph scooter is {P('B0HNQ8YDQL')}",
[("Drive DeVilbiss Air Active, 4mph","B0FHKVR8M8","Best for most people",g,"Light travel scooter from a known mobility brand."),("Discover Mobility Pilot, 4mph","B0FY7DBFPR","Cheapest",g,"Carries up to 136kg and has a removable battery, as listed."),("iCan EasyFold X-12","B0GT5Y1GD7","Best for car boots",o,"Folds by itself and weighs 22kg as listed."),("SSR Maverick, 8mph","B0HNQ8YDQL","Best for the road",o,"Class 3, so you need to register it with DVLA.")],
[("Do I need a licence for a mobility scooter?","No driving licence is needed for class 2 or class 3. Class 3 scooters, which can go on the road, must be registered with DVLA."),("What's the difference between class 2 and class 3?","Class 2 goes up to 4mph and is for pavements. Class 3 goes up to 8mph on the road, but still only 4mph on pavements."),("Do I need insurance?","The law doesn't require it for class 2 or 3, but it's a good idea, because a scooter can hurt someone or be stolen."),("Can I get one on the NHS?","Not usually. You may be able to lease one through the Motability Scheme if you get certain benefits, and many towns lend them through Shopmobility."),("What should I check before buying?","The weight limit, how far it goes on a charge, whether it fits your car and hallway, and who will service it. Try one first if you can.")],
[("Best wheelchair","best-wheelchair-uk"),("Best rollator","best-rollator-uk"),("Best electric bike","best-electric-bike-uk")])
best("best-electric-bike-uk","Electric Bikes",f"the ADO Air28 ({P('B0GWYTZ4DS')}) is our pick for commuting, because its belt drive doesn't need oiling like a chain. The cheapest is the small folding Urlife at {P('B0F6LW81W5')}, and a step-through bike is {P('B0HCCD3KCX')}. All five here list a 250W motor, the UK limit",
[("ADO Air28","B0GWYTZ4DS","Best for commuting",g,"Belt drive and a removable battery."),("Urlife 14-inch folding","B0F6LW81W5","Best for trains and car boots, and cheapest",g,"Small wheels, so best for short trips."),("26-inch step-through","B0HCCD3KCX","Easiest to get on and off",g,"Front suspension and disc brakes."),("Varun 27.5-inch, 21-speed","B09JB3YKNW","Best for hills",g,"More gears than the others here."),("Aairsk 24-inch","B0HQ2SCDN5","Best full-size bike on a budget",o,"A less known brand, so check the warranty.")],
[("What makes an electric bike legal in the UK?","It needs working pedals, a motor rated at no more than 250 watts, and help that cuts out at 15.5mph. You also have to be at least 14."),("Do I need a licence or insurance?","Not if the bike meets those rules. A bike that's faster or more powerful counts as a moped or motorbike, so it needs registering, tax, insurance and a licence."),("How do I charge an e-bike safely?","Use only the charger made for it, unplug it when it's full, and don't charge it overnight or in a hallway you'd need in a fire."),("How far will it go?","Usually less than the listing says. Hills, cold weather, heavy loads and higher power settings all shorten the range."),("Can I use the Cycle to Work scheme?","Possibly, if your employer offers it, but usually only with shops in that scheme. Ask before you buy from Amazon.")],
[("Best mobility scooter","best-mobility-scooter-uk"),("Best exercise bike","best-exercise-bike-uk"),("Best tyre inflator","best-tyre-inflator-uk")])
best("best-knee-support-uk","Knee Supports",f"the Neo-G open patella brace ({P('B001M04WVK')}) is our pick, because it adjusts to fit. The cheapest is a simple compression sleeve at {P('B08GH5RC66')}, and one with side supports is {P('B0DS2BYY57')}",
[("Neo-G open patella brace","B001M04WVK","Best overall",g,"One adjustable size, from a known brand."),("Kgone compression sleeve","B08GH5RC66","Best for light support, and cheapest",g,"Pulls on under clothes. Sold as a single."),("Aoowu hinged brace","B0DS2BYY57","Best with side supports",g,"Stabilisers on both sides and adjustable straps."),("Bauerfeind knee support","B08PVWN3BJ","Best premium knit",o,"A shaped knit with a silicone ring around the kneecap.")],
[("Which knee support do I need?","A sleeve gives warmth and light support. A brace with straps holds more firmly, and side supports help stop the knee moving sideways. A physiotherapist can tell you which suits your knee."),("How tight should it be?","Snug, but not painful. Take it off if your foot goes numb, cold, swollen or a different colour."),("Can I sleep in a knee support?","Usually best not to, unless a health professional has told you to."),("When should I see someone about knee pain?","See a GP or physiotherapist if it isn't improving after a few weeks. Get urgent help from NHS 111 if you can't put weight on it, it's badly swollen or misshapen, or it's hot and red and you feel feverish.")],
[("Best rollator","best-rollator-uk"),("Best trainers","best-trainers-uk")])
best("best-gazebo-uk","Gazebos",f"the Vounot 3 x 3m pop-up with sides ({P('B0DHBV1PMZ')}) is our pick for parties, and the cheapest here. Its heavy-duty version is {P('B0CPF338NN')}, and a permanent Outsunny gazebo with a hard roof is {P('B0DTYGQBH4')}",
[("Vounot 3 x 3m pop-up with sides","B0DHBV1PMZ","Best for parties, and cheapest",g,"With weight bags and a carry bag."),("Vounot 3 x 3m heavy duty","B0CPF338NN","Best for regular use",g,"Central lock, sides, weight bags and a carry bag."),("Aoxun 3 x 4m party tent","B0H86PRNRG","Best for bigger groups",o,"With sides and ground anchors."),("Outsunny 3 x 3m hardtop","B0DTYGQBH4","Best to leave up",o,"Polycarbonate roof, with curtains and netting.")],
[("Can I leave a pop-up gazebo up all year?","No. They're made for short use, and wind or snow can wreck them. For something permanent, choose a hard roof on a fixed base."),("How windy is too windy?","Take a pop-up gazebo down if it's gusty or a weather warning is out. Weigh down every leg, even on a calm day."),("Do I need planning permission for a gazebo?","Usually not within the normal size limits for garden buildings. Near a boundary, height matters, so check the Planning Portal before you build a permanent one."),("Can I use a barbecue under a gazebo?","No. The fabric can catch fire, and barbecues give off carbon monoxide, which builds up under a cover.")],
[("Best garden furniture","best-garden-furniture-uk"),("Best garden shed","best-garden-shed-uk"),("Best tent","best-tent-uk")])
best("best-monitor-arm-uk","Monitor Arms",f"the Invision MX200 ({P('B09963RQ6Y')}) is our pick for one screen, and the cheapest here. For two screens the Invision MX400 is {P('B09CQCYH75')}, and the Ergotron LX Pro is the premium one at {P('B0DSJJMRFL')}",
[("Invision MX200, single","B09963RQ6Y","Best for one screen, and cheapest",g,"For 19 to 32 inch screens of 2 to 9kg as listed."),("Invision MX400, dual","B09CQCYH75","Best for two screens",g,"The same limits for each screen."),("Huanuo single arm","B07T3KCQ94","Best for smaller screens too",g,"For 13 to 32 inches, up to 9kg."),("Ergotron LX Pro","B0DSJJMRFL","Best premium arm",o,"For screens up to 34 inches, ultrawides included.")],
[("Will a monitor arm fit my screen?","Check three things: the VESA holes on the back (usually 75 or 100mm apart), the screen's weight without its stand, and its size."),("Will it fit my desk?","Measure the desk's thickness and the lip at the back. Glass and very thin desks aren't suitable for most clamps."),("Why does my screen droop?","The spring is set for a different weight. Turn the tension screw with the hex key until the screen stays where you put it."),("What height should my monitor be?","With the top of the screen at or just below eye level, about an arm's length away.")],
[("Gaming monitor deals","gaming-monitor-deals-uk"),("Best extension lead","best-extension-lead-uk"),("Best shelves","best-shelves-uk")],("tech",))
best("best-epilator-uk","Epilators",f"the Braun Silk-epil 7 ({P('B0G4CNQBVG')}) is our pick, and the cheapest here, with a wide head for legs. The Philips Series 8000 is {P('B0GK1ZYPFF')}, and the Braun Silk-epil 9 SkinSpa, with extra brushes, is {P('B0G4CSZGBC')}",
[("Braun Silk-epil 7, SE7-011","B0G4CNQBVG","Best overall, and cheapest",g,"Wide head, for wet or dry use."),("Philips Epilator Series 8000","B0GK1ZYPFF","Best for battery life",g,"60 minutes a charge and five accessories as listed."),("Braun Silk-epil 9 SkinSpa","B0G4CSZGBC","Best set",o,"Adds an exfoliating brush, a massage pad and a shaver head.")],
[("Does an epilator hurt?","It pulls hairs out at the root, so it stings, mostly the first few times. Going slowly, holding the skin tight and using it in a warm bath or shower can help if yours is waterproof."),("How long does it last?","Often two to four weeks before you need to do it again."),("How long should hair be?","About 2 to 5mm. Trim longer hair first."),("How do I avoid ingrown hairs?","Exfoliate gently a day or two before and after, and don't epilate over broken or irritated skin."),("Epilator or IPL?","An epilator works on all hair colours and costs less. IPL aims to reduce regrowth over time, but doesn't suit every skin tone or very light hair.")],
[("Best electric shavers","electric-shaver-deals-uk"),("Best moisturiser","best-moisturiser-uk"),("Philips Lumea deals","philips-lumea-deals-uk")],("beauty",))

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
