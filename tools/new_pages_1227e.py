# 27 Dec evening growth run: demand pages from the tracked gaps (tent 1.9K, hoodie 2.9K, garden furniture, wellies), all prices from data/amz-prices.json dated 26-27 Dec.
exec(open("tools/_hdr1218b.py").read())
import os, sys
NEW=[]
NEWP = {}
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
for a in "B0B4KB43CQ B077Y8DLSN B00H5IPJ7Y B0BHZ7QTSG B08862T86M B099FH9HCL B0G4955DK6 B0GS8GCL94 B006DI1FXO B0014E7RJ8 B08KCV5XV4 B0FQXZR4JM B0CZVCL8S1 B0FZ22F9B2 B09B141F5Q B08CK1Q29J".split():
    assert BY[a]["at"][:10]>="2026-12-26", a
best("best-tent-uk","Tents",f"for festivals and the odd weekend, the Eurohike Pop 200 ({P('B0B4KB43CQ')}) is our pick and the cheapest here: it pops up in seconds. For three people the Vango Talas 300 is {P('B00H5IPJ7Y')}, and the Coleman Darwin 3 Plus, with a porch and a 3000mm waterproof rating, is {P('B0BHZ7QTSG')}",
[("Eurohike Pop 200, 2 people","B0B4KB43CQ","Best pop-up, and cheapest",g,"Sewn-in groundsheet, pitches in seconds."),("Amazon Basics dome tent with rainfly","B077Y8DLSN","Best budget dome tent",o,"Three-season, with a carry bag. Sizes on the listing change the price."),("Vango Talas 300, 3 people","B00H5IPJ7Y","Best for three",g,"Tunnel tent from a well-known UK outdoor brand."),("Coleman Darwin 3 Plus, 3 people","B0BHZ7QTSG","Best for wet weekends",g,"3000mm waterproof rating and a porch for bags and boots.")],
[("When is the cheapest time to buy a tent?","Usually now, in winter, and again at the end of the summer. Prices tend to rise from March as people book festivals and camping trips, so buying in January or February often saves money."),("How many people should a tent sleep?","Buy one size up. A '2 person' tent fits two people lying down with little room for bags, so a couple with kit is happier in a three-person tent."),("What waterproof rating do I need?","For UK summer camping, 1500mm to 2000mm is the usual minimum and 3000mm copes better with heavy rain. Taped seams matter as much as the number."),("Are pop-up tents any good?","They're great for festivals and short trips because they go up in seconds. They're harder to fold away and less sturdy in strong wind than a dome or tunnel tent.")],
[("Best air bed","best-air-bed-uk"),("Best head torch","best-head-torch-uk"),("Best walking boots","best-walking-boots-uk"),("Best BBQ","best-bbq-uk")],("home",))
best("best-garden-furniture-uk","Garden Furniture Sets",f"for a small patio or balcony, the Bonnlo folding bistro set ({P('B0G4955DK6')}) is the cheapest here. The Panana four-piece rattan set is our pick for most gardens at {P('B08862T86M')}, and for a big corner the BIRCHTREE five-seater L-shaped sofa set is {P('B0GS8GCL94')}",
[("Panana 4-piece rattan set","B08862T86M","Best overall",g,"Sofa, two chairs and a glass table."),("Bonnlo 3-piece folding bistro set","B0G4955DK6","Best for a balcony, and cheapest",g,"Table and two chairs that fold flat."),("EVRE Malibu rattan set","B099FH9HCL","Best for a family",o,"Three-seater sofa, chairs and table."),("BIRCHTREE 5-seater corner sofa set","B0GS8GCL94","Best for a big patio",o,"L-shaped corner sofa with a table.")],
[("When is garden furniture cheapest?","Usually from late summer to winter, once the shops clear stock. Prices tend to rise from March and peak in May, so buying in the January sales can save a lot if you have room to store it."),("Can rattan furniture stay outside all year?","Plastic (PE) rattan copes with rain, but covering it or storing it over winter makes it last longer, and cushions should always come inside."),("How big a set do I need?","Measure the space and leave about 60cm round the table so chairs can pull out. The listing gives the size of each piece."),("Do these need putting together?","Most do. Check the listing for how much assembly it needs and whether tools are included.")],
[("Best greenhouse","best-greenhouse-uk"),("Best BBQ","best-bbq-uk"),("Best rug","best-rug-uk"),("Gifts for gardeners","gifts-for-gardeners-uk")],("home",))
best("best-wellies-uk","Wellies",f"the Dunlop Pricemastor wellies are our pick at {P('B006DI1FXO')} for women's sizes and {P('B0014E7RJ8')} for men's: cheap, fully waterproof and they last. For children, Zorax kids' wellies are {P('B08KCV5XV4')}",
[("Dunlop Pricemastor classic wellies (women's sizes)","B006DI1FXO","Best overall",g,"Waterproof PVC, the classic green welly."),("Dunlop wellies (men's sizes)","B0014E7RJ8","Best for men",g,"The same Dunlop boot in men's sizes."),("Zorax kids' wellies","B08KCV5XV4","Best for children, and cheapest",g,"Light rain boots for children.")],
[("Do prices change by size?","Yes. Amazon often charges different prices for different sizes and colours, so check the price once you've picked yours."),("Are rubber or PVC wellies better?","Natural rubber is softer and more flexible in the cold, but costs more. PVC wellies like the Dunlop ones are cheaper, tough and easy to clean."),("How should wellies fit?","Leave room for a thick sock, about a thumb's width at the toe. If you're between sizes, go up."),("How do I stop my feet getting cold?","Wear wool or thermal socks, or add a fleece welly liner. Wellies don't keep heat in by themselves.")],
[("Best walking boots","best-walking-boots-uk"),("Best winter jacket","best-winter-jacket-uk"),("Best tent","best-tent-uk")],("home",))
best("best-hoodie-uk","Hoodies",f"the adidas Essentials Feelcozy fleece hoodie ({P('B0CZVCL8S1')}) is our pick for everyday wear. The Champion full-zip hoodie is the cheapest branded one here at {P('B0FZ22F9B2')}, and the Nike Club hoodie is {P('B0FQXZR4JM')}. For the sofa, an oversized blanket hoodie is from {P('B09B141F5Q')}",
[("adidas Essentials Feelcozy fleece hoodie","B0CZVCL8S1","Best overall",g,"Soft fleece inside, a classic fit."),("Champion Core Heritage full-zip hoodie","B0FZ22F9B2","Cheapest branded hoodie",g,"Zips up, so it works over a T-shirt or under a coat."),("Nike Sportswear Club hoodie","B0FQXZR4JM","Best Nike",o,"Brushed fleece and a big Nike logo."),("Sienna oversized blanket hoodie","B09B141F5Q","Best for staying warm at home",g,"Sherpa fleece, extra long, one size fits most."),("Bedsure sherpa blanket hoodie","B08CK1Q29J","Best blanket hoodie gift",o,"A well-reviewed alternative to an Oodie.")],
[("Why is the price different when I pick a size?","Amazon sets a price for each size and colour, so the one you choose can cost more or less than the price shown here, which is for the size on the listing we check."),("Is a blanket hoodie the same as an Oodie?","It's the same idea: an oversized, fleece-lined hoodie you wear like a blanket. Oodie is a brand, and these cost a lot less."),("What size hoodie should I buy?","Check the brand's size chart against a hoodie you already own, measured across the chest. Go up a size for an oversized fit."),("How do I stop a fleece hoodie bobbling?","Wash it inside out on a cool wash, skip fabric conditioner and dry it flat or on a low tumble setting.")],
[("adidas deals","adidas-deals-uk"),("Best slippers","best-slippers-uk"),("Best winter jacket","best-winter-jacket-uk")],("home",))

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
