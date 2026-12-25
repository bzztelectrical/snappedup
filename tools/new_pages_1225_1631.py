# 25 Dec 16:31 pulse. Bing UK searches (3 months, sized 12:31): sofa 11.3K, cat food 9K, pyjamas 6.3K, wallet 5.9K, chest of drawers 5.6K, batteries 5.3K.
# Left out: bikes 8.2K (no well-known brand in stock at Amazon today) and electric bikes 3.2K (the match had a throttle, which UK e-bike rules restrict).
exec(open("tools/_hdr1218b.py").read())
import os, sys
NEW=[]
NEWP = {
"B0FZJ8S33C":(299.99,"YODOLLA 3 Seater Sofa 226cm Chenille Fabric Couch, Beige","51O8nYuguCL"),
"B0F4D4VPTT":(149.99,"Xbro 2-Seater Sofa, Small Couch with Armrest and Side Pocket, 145 x 77 x 77cm","41zeuHX654L"),
"B0H75J2PH8":(299.99,"Gegcucey 3 Seater Sofa, L-Shaped Corner Couch with Ottoman, Dark Grey","51MtQFshiPL"),
"B0GR5962Q1":(339.99,"Hamlody Boneless Corner Sectional Sofa, 240cm Modular Velvet Couch, Grey","51H5GyjcqaL"),
"B0BQ3Q43CD":(11.85,"WHISKAS Adult Wet Cat Food Pouches 40x85g Poultry in Jelly","41Hzm9DhMCL"),
"B0DPJC2Y3S":(12.5,"FELIX As Good As it Looks Ocean Feasts Wet Cat Food 40x85g","51rQUcejTdL"),
"B0DYDVGJBP":(23.99,"PURINA ONE Bifensis Adult Dry Cat Food Chicken 7.5kg Pack","51Kamoe2NdL"),
"B00GWF7CKS":(31,"Royal Canin Cat Food Indoor Appetite Control 2 KG","41dHFfpl09S"),
"B07H5V7MP4":(11.69,"IAMS Senior Dry Cat Food Chicken 3kg","41PVxmxeXoL"),
"B0763DZ8SJ":(18.29,"Lily's Kitchen Chicken with Veggies, Adult Cat Dry Food (2kg)","41utzT35uxL"),
"B0FDB9D197":(13.33,"Jahetuul Men's Pyjamas Set Cotton Long Sleeve, Plaid Bottoms","41jSBn77EoL"),
"B07WGQCC4C":(19.99,"SWOMOG Satin Pyjamas Women Long Sleeve Button-Down","31Am2uaGqQL"),
"B07HQT5K5B":(19.95,"Daisy Dreamer Women's Shimmer Fleece Pyjamas, Hooded","31kW2V-BWaL"),
"B07NVQVD2T":(17.09,"CityComfort Mens Pyjamas Set, Super Soft Fleece","31ud4WAQvcL"),
"B08XQXJPST":(18.6,"Amazon Essentials Women's Cotton Modal Long-Sleeve Pyjama Set, Black","31JHiAJJSSL"),
"B074N5HRR8":(19.49,"VISCONTI Small Genuine Leather Bifold RFID Wallet, Shield 707 Tan","413HTolhFcL"),
"B016DFCN6O":(4.89,"URAQT Credit Card Holder Wallet, RFID Blocking Leather Slim Black","51+p5GmGKEL"),
"B01M5J3NB1":(65,"Ridge Wallet for Men, Slim Minimalist Card Holder, RFID","31IsWcbnR-L"),
"B00X0W9Y6Q":(39.95,"Tommy Hilfiger Men's Eton Wallet with Coin Pocket, Black","31C3rh6ANtL"),
"B018ZMVPQC":(59.59,"Fossil Men's RFID Flip ID Bifold Wallet, Ingram Black","31YnJK7z2NL"),
"B08K8R2XB1":(13.99,"Roulens Ladies Purse, RFID Blocking PU Leather","41I3JA5JKqL"),
"B08Z7LD1R1":(34.99,"SONGMICS Chest of Drawers, 7 Fabric Drawers, Metal Frame","51PWJs+d70L"),
"B0GF3K4Y31":(38.69,"Vida Designs Trega 4 Drawer Chest of Drawers White","41KTJSzkS8L"),
"B0FJRVNHL3":(24.99,"Coleshome Tall Chest of Drawers, 4 Fabric Drawers, Black","31-IoGIxR4L"),
"B0GF3M2WP3":(50.55,"Vida Designs Trega 5 Drawer Chest of Drawers White","41ki2Cye8AL"),
"B0GTWGN47N":(129.59,"Blisswood 5 Drawer Chest of Drawers, Oak Rattan Tallboy","41-ON4dQurL"),
"B093C9B1HK":(14.59,"DURACELL Plus AA Alkaline Batteries (24 Pack)","51XcKpjHGBL"),
"B0132XVLDG":(9.89,"Energizer AA Pack Of 24 Alkaline Batteries","51Ly0WfeM1L"),
"B01B8R6PF2":(14.36,"Amazon Basics 100-Pack AA Alkaline Batteries","51BJMfuVjzL"),
"B094YMYM5G":(15.4,"DURACELL Plus AAA Alkaline Batteries (24 Pack)","51SV03ayCpL"),
"B09ZL8R2DN":(14.69,"eneloop pro Rechargeable AA Batteries (4 Pack) 2500 mAh","41TxQzU1bdL"),
"B06VW5BH2K":(7.99,"DURACELL 2032 Lithium Coin Batteries (8 Pack)","51Cr-u5fmUL"),
}
if "inject" in sys.argv:  # run after the price bot has finished, so the two don't edit data/amz-prices.json at once
    raw=open("data/amz-prices.json").read(); pr=json.loads(raw); lines=raw.split("\n",2); ind=(len(lines[1])-len(lines[1].lstrip())) if len(lines)>1 and lines[1].strip() else None; n=0
    for a,(p,t,im) in NEWP.items():
        if "asin="+a in pr: continue
        pr["asin="+a]={"p":p,"at":"2026-12-25T16:45:00.000Z","title":t,"img":f"https://m.media-amazon.com/images/I/{im}._SL500_.jpg","asin":a,"h":[["2026-12-25",p,a]]}; n+=1
    open("data/amz-prices.json","w").write(json.dumps(pr,ensure_ascii=False,indent=ind,separators=None if ind else (",",":"))+("\n" if raw.endswith("\n") else "")); print("injected",n); sys.exit()
for a,(p,t,im) in NEWP.items(): BY[a]={"p":p,"at":"2026-12-25T16:45","title":t,"asin":a}
T={a:(v["p"],v["title"]) for a,v in BY.items() if v.get("p")}
def best(slug, thing, short, picks, faqs, see, tags=("home",)):
    lead, cheap = picks[0][1], min(picks, key=lambda x: T[x[1]][0])[1]
    seo = f"Best {thing} UK: Top Picks from {P(cheap)} (Prices Checked {{{{checked}}}})"
    faqs = faqs + [("How did you choose these?", "By today's Amazon UK price, the features on each listing and how well known the model is. We haven't lab-tested them; we track the prices every morning so you can see what each one really costs.")]
    page(slug, f"Best {thing} UK: which to buy and today's prices", seo, f"The best {' '.join(w if w in ('WiFi','SD','SSDs','PCs') else w[0].lower()+w[1:] for w in thing.split())} to buy in the UK, with today's Amazon prices from {P(cheap)}: our top pick, the cheapest worth having and the upgrade.", short, picks, faqs, see, tags)
g="great"; o="good"





best("best-sofa-uk","Sofas",f"the YODOLLA three-seater ({P('B0FZJ8S33C')}) is our pick for a living room: 226cm wide with deep cushions. The Xbro two-seater is the cheapest here at {P('B0F4D4VPTT')} and fits small flats. These are value brands, so read recent reviews and check the returns terms first",
[("YODOLLA 3-seater, 226cm","B0FZJ8S33C","Best overall",g,"Chenille, beige, removable headrests."),("Xbro 2-seater, 145cm","B0F4D4VPTT","Cheapest, and best for small rooms",g,"Side pocket, easy to build."),("Gegcucey L-shaped with ottoman","B0H75J2PH8","Best corner sofa",o,"Cup holders and charging sockets."),("Hamlody boneless corner sofa, 240cm","B0GR5962Q1","Best with no assembly",o,"Arrives squashed flat. Allow 72 hours to puff up.")],
[("How do I know it'll fit through my door?","Measure the narrowest point on the way in, including stairs and corners, and compare it with the box size as well as the sofa. Boxed sofas are easiest to get upstairs."),("What is a boneless sofa?","One made of foam with no wooden frame. It arrives vacuum packed and expands over a few days. It sits lower and softer than a normal sofa."),("What should I check on the label?","Upholstered furniture sold in the UK should meet UK fire safety rules. Ask the seller if the listing doesn't say so."),("Is a sofa bed a better buy?","If guests stay more than a few times a year, yes. See our [sofa bed picks](/guides/best-sofa-bed-uk/).")],
[("Best sofa bed","best-sofa-bed-uk"),("Best bed frame","best-bed-frame-uk"),("Best weighted blanket","best-weighted-blanket-uk")])
best("best-cat-food-uk","Cat Food",f"Purina ONE chicken ({P('B0DYDVGJBP')} for 7.5kg) is our pick for dry food. For wet food, 40 Whiskas pouches are {P('B0BQ3Q43CD')} and 40 Felix pouches are {P('B0DPJC2Y3S')}",
[("Purina ONE adult chicken, 7.5kg","B0DYDVGJBP","Best dry food",g,"Big bag, lasts one cat for months."),("Whiskas poultry in jelly, 40 pouches","B0BQ3Q43CD","Best value wet food",g,"85g pouches."),("Felix As Good As It Looks, 40 pouches","B0DPJC2Y3S","Best for fussy cats",g,"Fish flavours, 85g pouches."),("IAMS Senior chicken, 3kg","B07H5V7MP4","Best for older cats",o,"Dry."),("Royal Canin Indoor Appetite Control, 2kg","B00GWF7CKS","Best for indoor cats that beg",o,"Dry."),("Lily's Kitchen chicken, 2kg","B0763DZ8SJ","Best treat",o,"Dry, grain free.")],
[("Is wet or dry food better for cats?","Both are fine if the pack says 'complete'. Wet food helps cats that don't drink much. Dry is cheaper and can be left out."),("How much should I feed my cat?","Follow the guide on the pack for your cat's weight, and cut back if you feed both wet and dry. Your vet can check if your cat is a healthy weight."),("How do I switch foods?","Mix in a bit more of the new one each day over about a week."),("Can cats eat dog food?","Not as their normal diet. Cats need taurine and more protein than dog food gives them."),("My cat has stopped eating. What should I do?","Call your vet if your cat hasn't eaten for a day. It can become serious quickly.")],
[("Best dog food","best-dog-food-uk"),("Best dog bed","best-dog-bed-uk")])
best("best-pyjamas-uk","Pyjamas",f"for men, the CityComfort fleece set ({P('B07NVQVD2T')}) is our pick, and for women the Amazon Essentials cotton-blend set ({P('B08XQXJPST')}). The cheapest here is a men's cotton set at {P('B0FDB9D197')}. Prices change with size and colour",
[("CityComfort fleece set (men's)","B07NVQVD2T","Best for men",g,"Warm and soft."),("Amazon Essentials cotton modal set (women's)","B08XQXJPST","Best for women",g,"Button-up top, long trousers."),("Jahetuul cotton set (men's)","B0FDB9D197","Cheapest",g,"Long sleeves, checked bottoms with pockets."),("Daisy Dreamer hooded fleece (women's)","B07HQT5K5B","Warmest",o,"Fluffy."),("SWOMOG satin set (women's)","B07WGQCC4C","Best satin",o,"Silky feel at a low price.")],
[("Which fabric is best?","Cotton breathes and washes well all year. Fleece is warmest but can make you sweat. Satin feels cool and smooth."),("What size should I buy?","Your normal size, or one up if you like them loose. Cotton can shrink a little, so wash it at 30 degrees."),("Is satin the same as silk?","No. Satin at this price is polyester. It's shiny and easy to wash, but it doesn't breathe like silk.")],
[("Best slippers","best-slippers-uk"),("Best socks","best-socks-uk"),("Best bedding","best-bedding-uk")])
best("best-wallet-uk","Wallets",f"the Visconti Shield ({P('B074N5HRR8')}) is our pick: real leather with room for notes, cards and coins. The URAQT card holder is the cheapest here at {P('B016DFCN6O')}, and the Roulens ladies' purse is {P('B08K8R2XB1')}",
[("Visconti Shield leather","B074N5HRR8","Best overall",g,"Six card slots, notes and a coin pocket."),("URAQT card holder","B016DFCN6O","Cheapest",g,"Slim, six card slots."),("Roulens ladies' purse","B08K8R2XB1","Best purse",g,"Lots of card slots and a zipped coin pocket."),("Tommy Hilfiger Eton","B00X0W9Y6Q","Best designer gift",o,"Leather with a coin pocket."),("Fossil Ingram","B018ZMVPQC","Best for lots of cards",o,"Flip-out ID window."),("Ridge","B01M5J3NB1","Best slim metal",o,"Cards and a few notes, no coins.")],
[("Do I need RFID blocking?","It's nice to have, not essential. Contactless theft from a pocket is rare, and banks usually refund it."),("How many cards should it hold?","Count what you use each week. Most people need six or fewer."),("How do I look after leather?","Keep it dry, don't overfill it, and rub in a little leather balm once or twice a year.")],
[("Best jeans","best-jeans-uk"),("Best watch","best-watch-uk")])
best("best-chest-of-drawers-uk","Chests of Drawers",f"the Vida Designs Trega five-drawer ({P('B0GF3M2WP3')}) is our pick for a bedroom. The Coleshome fabric unit is the cheapest here at {P('B0FJRVNHL3')}, and the Blisswood oak and rattan tallboy is {P('B0GTWGN47N')}",
[("Vida Designs Trega 5-drawer","B0GF3M2WP3","Best overall",g,"White, 90 x 66 x 36cm."),("Vida Designs Trega 4-drawer","B0GF3K4Y31","Best small wooden one",g,"White, 74 x 66 x 36cm."),("Coleshome tall, 4 fabric drawers","B0FJRVNHL3","Cheapest",g,"Narrow, for tight spaces."),("SONGMICS 7 fabric drawers","B08Z7LD1R1","Best for lots of small things",o,"Metal frame, light to move."),("Blisswood oak and rattan, 5 drawers","B0GTWGN47N","Best looking",o,"Tallboy with wooden knobs.")],
[("Do I need to fix it to the wall?","Yes, always, and above all if children live in or visit your home. Drawers can tip over if a child climbs them. Use the strap in the box, or buy an anti-tip kit."),("Are fabric drawers any good?","They're cheap, light and quick to build. They suit socks, T-shirts and toys. Pick wood for heavy jumpers and jeans."),("How long does it take to build?","Allow one to two hours for a wooden one, and half an hour for a fabric one.")],
[("Best bed frame","best-bed-frame-uk"),("Best home storage","best-home-storage-uk"),("Best desk","best-desk-uk")])
best("best-batteries-uk","Batteries",f"Energizer AA, 24 for {P('B0132XVLDG')}, are our pick. If you get through a lot, 100 Amazon Basics AAs are {P('B01B8R6PF2')}, and rechargeable eneloop pro are {P('B09ZL8R2DN')} for four",
[("Energizer AA, 24 pack","B0132XVLDG","Best overall",g,"Alkaline."),("Amazon Basics AA, 100 pack","B01B8R6PF2","Cheapest each",g,"Alkaline, 10-year shelf life."),("Duracell Plus AA, 24 pack","B093C9B1HK","Best for toys and controllers",o,"Alkaline."),("Duracell Plus AAA, 24 pack","B094YMYM5G","Best AAA",g,"For remotes."),("eneloop pro AA, 4 pack","B09ZL8R2DN","Best rechargeable",g,"You'll need a charger."),("Duracell CR2032, 8 pack","B06VW5BH2K","Best coin battery",o,"For car keys and AirTags.")],
[("Are rechargeable batteries worth it?","Yes for toys, controllers and torches. For clocks and remotes, which use very little power, ordinary ones make more sense."),("Are coin batteries dangerous?","Yes, to children. If a child may have swallowed one, call 999 or go straight to A&E, even if they seem fine. Keep spares locked away."),("Can I mix old and new batteries?","No. It can make them leak. Change the whole set together and don't mix brands."),("Where do I recycle them?","Most supermarkets have a battery bin near the door. Don't put them in your household rubbish, because they can start fires.")],
[("Household essentials","household-essentials-deals-uk"),("Power bank deals","power-bank-deals-uk")])
for s in NEW:
    f=f"content/posts/guide-{s}.json"; q=json.load(open(f)); q["date"]=q["updated"]="2026-12-25"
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
