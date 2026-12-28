# 28 Dec 16:31 (freezer page removed: best-freezer-uk already existed; ALWAYS check ls content/posts for the exact slug first): all-year home and clothing gaps, chosen by hand (Bing Keyword Research said "too many requests" today, so no volumes).
# Left out: Titan boots (one size at 10.96), triple bunk with no brand history is kept as an option.
exec(open("tools/_hdr1218b.py").read())
import os, sys
NEW=[]
NEWP = {
"B0CB9ZK3PG":(81.99,"VASAGLE Lift Top Coffee Table, with Storage Drawers, Rustic Brown","41veLvpfAUL"),
"B0HJBMJV7M":(109.99,"LYNCOHOME Lift Top Coffee Table with Hidden Storage, Walnut","51dk74lRLGL"),
"B0HNPCTQHV":(39.99,"GC GAVENO CAVAILIA Nesting Coffee Table Set Of 2, Black Marble Effect","414u2iGZJgL"),
"B0BGBD42M9":(58.75,"Multigot Tempered Glass Coffee Table, 3-Tier","41lw6YSDeyL"),
"B0FGXYFP6G":(138.99,"Karl home Heavy Duty Metal Bunk Bed Frame with Ladder, Black","41nYqxX9IJL"),
"B0HBMZZ2G7":(179.99,"AOGLLATI Bunk Bed with 3 Storage Drawers, 90x190cm, Black","51384P1Y4KL"),
"B0F6Y486MP":(295.99,"Miyemo Bunk Bed with Stairs and Storage Cabinets, 90 x 190cm, White","41ZzmlxocQL"),
"B0D1R8M2YQ":(235.79,"Blisswood Triple Bunk Bed, Solid Pine Wood, White","51+tWS9OzaL"),
"B0HVPZLTXW":(189.99,"mojiasion Mid Sleeper Bed for Children with Desk & Bookcase, 90x190cm","51XoqtKa1RL"),
"B07C2N6WN4":(49.99,"DEWALT Builder Men's Safety Work Boots, Steel Toe, Honey, UK10","41Fli+s0TfL"),
"B0H1HXYQKL":(56.05,"DEWALT Bedrock Men's Waterproof Safety Boots S7, Black, UK 10","413ksVLKMGL"),
"B0D14QPXQB":(39.99,"Safety Trainers Womens Steel Toe Cap, Black Pink UK 6","41rUE9xJYfL"),
"B0798NN3RQ":(17.79,"Regatta Mens Pack It III Waterproof Walking Jacket","31yoNuhosXL"),
"B0HC2X9LTR":(9.99,"GDOKKNY Women Waterproof Rain Jacket, Packable","41fIZHsEZwL"),
"B00J2A8GK0":(39.99,"Mountain Warehouse Torrent Mens Waterproof Rain Jacket Black L","31EcLmFrMAL"),
"B0CNBPT6DG":(68.99,"The North Face Men's Antora Jacket, Black, M","41WF9NeJtYL"),
"B0CRBFPJ18":(83.83,"Berghaus Men's Deluge Pro 2.0 Waterproof Shell Jacket, Black, XL","31PVS81CsVL"),
"B0FPQRG933":(67.99,"VASAGLE Bar Stools Set of 2, Adjustable with Backs, Swivel, Black","413P6m6zeAL"),
"B083B9ZCWP":(31.99,"VASAGLE Round Bar Stools Set of 2, Metal, Rustic Brown, 64cm","41Sj1EKzUNL"),
"B081V3XVGY":(79.99,"WOLTU Bar Stools Set of 2, Swivel, Velvet, Black","41OC8lB-KQL"),
"B0GXL6BPH4":(123.91,"Hoover Freestanding Chest Freezer, 100L, White, E Class","21TI+xR6zgL"),
"B09BZVB63Q":(129.99,"Cookology 99L Freestanding Chest Freezer, Black","31ZzK46zrqL"),
"B0CT5CHMS4":(118.99,"COMFEE' 60L Under Counter Freezer, White","31JXEzL+GPL"),
"B0F5HB6XBG":(187,"COMFEE' 174L Freestanding Fridge Freezer, Low Frost, Black","21PnldtOrnL"),
"B0CX1WXXLL":(319,"Russell Hobbs Freestanding Fridge Freezer, 54cm Wide, 180cm High, Black","21p95ZmFyaL"),
}
if "inject" in sys.argv:  # run after the price bot has finished, so the two don't edit data/amz-prices.json at once
    raw=open("data/amz-prices.json").read(); pr=json.loads(raw); lines=raw.split("\n",2); ind=(len(lines[1])-len(lines[1].lstrip())) if len(lines)>1 and lines[1].strip() else None; n=0
    for a,(p,t,im) in NEWP.items():
        if "asin="+a in pr: continue
        pr["asin="+a]={"p":p,"at":"2026-12-28T16:40:00.000Z","title":t,"img":f"https://m.media-amazon.com/images/I/{im}._SL500_.jpg","asin":a,"h":[["2026-12-28",p,a]]}; n+=1
    open("data/amz-prices.json","w").write(json.dumps(pr,ensure_ascii=False,indent=ind,separators=None if ind else (",",":"))+("\n" if raw.endswith("\n") else "")); print("injected",n); sys.exit()
for a,(p,t,im) in NEWP.items(): BY[a]={"p":p,"at":"2026-12-28T16:40","title":t,"asin":a}
T={a:(v["p"],v["title"]) for a,v in BY.items() if v.get("p")}
def best(slug, thing, short, picks, faqs, see, tags=("home",)):
    lead, cheap = picks[0][1], min(picks, key=lambda x: T[x[1]][0])[1]
    seo = f"Best {thing} UK: Top Picks from {P(cheap)} (Prices Checked {{{{checked}}}})"
    faqs = faqs + [("How did you choose these?", "By today's Amazon UK price, the features on each listing and how well known the model is. We haven't lab-tested them; we track the prices every morning so you can see what each one really costs.")]
    page(slug, f"Best {thing} UK: which to buy and today's prices", seo, f"The best {' '.join(w if w in ('WiFi','SD','SSDs','PCs','USB','TVs') else w[0].lower()+w[1:] for w in thing.split())} to buy in the UK, with today's Amazon prices from {P(cheap)}: our top pick, the cheapest worth having and the upgrade.", short, picks, faqs, see, tags)
g="great"; o="good"





best("best-coffee-table-uk","Coffee Tables",f"the Vasagle lift-top table ({P('B0CB9ZK3PG')}) is our pick, because the top rises for eating or working and there's storage underneath. The cheapest is a nesting set of two at {P('B0HNPCTQHV')}, and a glass one is {P('B0BGBD42M9')}",
[("Vasagle lift-top with drawers","B0CB9ZK3PG","Best overall",g,"Rustic brown, with drawers and hidden space."),("Gaveno Cavailia nesting set of 2","B0HNPCTQHV","Best for small rooms, and cheapest",g,"Two round marble-effect tables that tuck together."),("Multigot 3-tier glass table","B0BGBD42M9","Best glass table",g,"Tempered glass on a steel frame."),("Lyncohome lift-top, walnut","B0HJBMJV7M","Best walnut finish",o,"Lift-up top with drawers and a hidden compartment.")],
[("What size coffee table do I need?","About two-thirds the length of your sofa, and roughly level with the seat or slightly lower. Leave 40 to 45cm between the table and the sofa."),("Is a lift-top table worth it?","Yes if you eat or use a laptop on the sofa. Check the raised height on the listing, and that small fingers can't reach the hinge."),("Round or rectangular?","Round is easier to walk around and has no corners for toddlers to hit. Rectangular suits a long sofa and gives more surface."),("Is glass safe around children?","Choose tempered (toughened) glass, which is stronger and breaks into small pieces. A table with no sharp corners is still the safer choice.")],
[("Best sofa","best-sofa-uk"),("Best TV unit","best-tv-unit-uk"),("Best rug","best-rug-uk")])
best("best-bunk-bed-uk","Bunk Beds",f"the Karl Home metal bunk ({P('B0FGXYFP6G')}) is our pick for most families, and the cheapest here. For storage, the Aogllati with three drawers is {P('B0HBMZZ2G7')}, and one with stairs is {P('B0F6Y486MP')}. Mattresses usually cost extra",
[("Karl Home metal bunk bed","B0FGXYFP6G","Best overall, and cheapest",g,"Metal frame with a ladder and guard rails. Takes 5 to 8 inch mattresses as listed."),("Aogllati bunk with 3 drawers","B0HBMZZ2G7","Best for storage",g,"Drawers, shelves and lights, for 90 x 190cm mattresses."),("Miyemo bunk with stairs","B0F6Y486MP","Best with stairs",o,"Stairs with cupboards instead of a ladder."),("Blisswood triple bunk, pine","B0D1R8M2YQ","Best for three children",o,"Solid pine, 198cm high."),("Mojiasion mid sleeper with desk","B0HVPZLTXW","Best for one child",o,"A raised single with a desk and bookcase below.")],
[("What age can a child sleep in the top bunk?","Six or over. Makers and safety bodies advise against the top bunk for younger children, because of the risk of falling."),("Do bunk beds come with mattresses?","Usually not. Check the size and the maximum mattress thickness: one that's too thick makes the guard rail too low."),("How high should my ceiling be?","Your child should be able to sit up in the top bunk. Measure the bed's full height and leave about 75cm or more above the top mattress."),("Can adults use a bunk bed?","Only if the weight limit allows it. Check the limit for each bunk on the listing.")],
[("Best mattress","best-mattress-uk"),("Best bedding","best-bedding-uk"),("Best duvet","best-duvet-uk")])
best("best-safety-boots-uk","Safety Boots",f"the waterproof DeWalt Bedrock S7 ({P('B0H1HXYQKL')}) is our pick for outdoor work. The DeWalt Builder is the classic steel toe boot at {P('B07C2N6WN4')}, and women's steel toe trainers are {P('B0D14QPXQB')}. Prices change by size",
[("DeWalt Bedrock S7, waterproof","B0H1HXYQKL","Best for outdoor work",g,"Steel toe cap and midsole, with a slip-resistant sole."),("DeWalt Builder, honey","B07C2N6WN4","Best classic boot",g,"Steel toe, lace-up ankle boot. SB is the basic safety rating."),("Women's steel toe safety trainers","B0D14QPXQB","Best lightweight pair, and cheapest",g,"Breathable, for indoor work and warehouses.")],
[("What do S1, S3 and S7 mean?","SB is a basic toe cap. S1 adds an energy-absorbing heel and anti-static sole, S3 adds water resistance, a grippy sole and protection from nails underfoot, and S7 is like S3 but fully waterproof."),("Does my employer have to pay for safety boots?","Yes, if you need them for your job's risks. The Health and Safety Executive says employers must provide protective equipment free of charge."),("Steel or composite toe?","Both must pass the same impact test. Steel is slimmer and often cheaper. Composite is lighter, isn't as cold and won't set off metal detectors."),("How should safety boots fit?","Try them with work socks. Your toes shouldn't touch the cap, and your heel shouldn't lift."),("When should I replace them?","When the sole is worn smooth, the upper splits, or something heavy has hit the toe cap, even if you can't see damage.")],
[("Best wellies","best-wellies-uk"),("Best waterproof jacket","best-waterproof-jacket-uk"),("Best trainers","best-trainers-uk")],("fashion",))
best("best-waterproof-jacket-uk","Waterproof Jackets",f"the North Face Antora ({P('B0CNBPT6DG')}) is our pick for everyday rain. On a budget, the men's Regatta Pack It is {P('B0798NN3RQ')} and a women's packable jacket is {P('B0HC2X9LTR')}. Prices change by size and colour",
[("The North Face Antora, men's","B0CNBPT6DG","Best overall",g,"Waterproof and windproof, with an adjustable hood."),("Regatta Pack It III, men's","B0798NN3RQ","Best cheap men's jacket",g,"Folds away into a small bag."),("Gdokkny packable jacket, women's","B0HC2X9LTR","Best cheap women's jacket",g,"Hooded and light, with its own pouch. A less known brand, so check the size chart."),("Mountain Warehouse Torrent, men's","B00J2A8GK0","Best mid-price",g,"Breathable, with adjustable cuffs."),("Berghaus Deluge Pro 2.0, men's","B0CRBFPJ18","Best for walking in heavy rain",o,"A tougher shell from a known outdoor brand.")],
[("What's the difference between waterproof and water-resistant?","Waterproof jackets have sealed seams and keep out steady rain. Water-resistant ones only cope with a shower."),("What does a waterproof rating mean?","It's a water pressure test in millimetres. About 5,000mm copes with light rain, 10,000mm suits most walking, and 20,000mm is for long, heavy rain."),("Why does my jacket get wet inside?","Often it's sweat. Look for a breathable jacket, open the zips when you warm up, and wear a base layer that isn't cotton."),("Can I wash a waterproof jacket?","Yes. Follow the label, use a cleaner made for waterproofs, skip fabric softener, and re-proof it when rain stops beading.")],
[("Best wellies","best-wellies-uk"),("Best hoodie","best-hoodie-uk"),("Best tent","best-tent-uk")],("fashion",))
best("best-bar-stools-uk","Bar Stools",f"the Vasagle pair with backs ({P('B0FPQRG933')}) is our pick, because you can change the height and they swivel. The cheapest is a pair of simple round stools at {P('B083B9ZCWP')}, and a velvet pair is {P('B081V3XVGY')}",
[("Vasagle adjustable stools with backs, set of 2","B0FPQRG933","Best overall",g,"Faux leather, with a metal footrest."),("Vasagle round stools, set of 2","B083B9ZCWP","Best for small kitchens, and cheapest",g,"64cm high, and slim enough to push under a counter."),("Woltu velvet stools, set of 2","B081V3XVGY","Best soft seat",o,"Swivel and adjust in height.")],
[("What height bar stool do I need?","Measure from the floor to the underside of the counter and take off 25 to 30cm. A 90cm kitchen worktop needs a seat around 60 to 65cm, and a 105 to 110cm bar needs 75 to 80cm."),("How many stools will fit?","Allow about 60cm of counter for each person."),("Are adjustable stools stable?","Yes on a flat floor if the base is wide. Check the weight limit, and choose fixed legs if young children will climb on them."),("Do bar stools mark the floor?","They can. Look for a rubber ring or pads on the base, or add felt pads.")],
[("Best shelves","best-shelves-uk"),("Best coffee table","best-coffee-table-uk"),("Best sofa","best-sofa-uk")])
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
