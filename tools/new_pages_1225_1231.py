# 25 Dec 12:31 pulse. Bing UK searches (3 months): piano 31.9K, pc 22.2K, computer 17.6K, dog food 12.9K, guitar 10.9K, desk 10.3K, bed 10.2K.
# Also sized: jewellery 92.6K, paint 71.6K (the app/shops mostly), sofa 11.3K, cat food 9K, bike 8.2K, wallet 5.9K, chest of drawers 5.6K, batteries 5.3K, toilet roll 4.2K, dining table 3.9K, skateboard 3.9K, necklace 3.8K.
# Left out: refurbished PCs on 6th/7th gen Intel chips sold with Windows 11 (Microsoft doesn't support it on them).
exec(open("tools/_hdr1218b.py").read())
import os, sys
NEW=[]
NEWP = {
"B0F44GBD56":(332,'YAMAHA P-145BT Digital Piano, Black',"31HTMkyBBhL"),
"B091G1HSH2":(249,'Casio CDP-S110BK Digital Piano with 88 Weighted Keys, Black',"31ijwkeXKVL"),
"B0H99N832L":(625,'Roland FP-40 Portable Digital Piano, Black',"31ro8tqEQAL"),
"B091PD782Y":(185,'Casio CT-S1 Portable Piano keyboard Black',"31sw6dMukTL"),
"B0CY2RKF7Y":(159,'YAMAHA PSR-E383 Portable Keyboard, Black',"4155ybUYPjL"),
"B0C4PPPLVN":(89.99,'RockJam 61 Key Keyboard Piano Kit, Stand, Bench & Headphones',"41aDYkEkK5L"),
"B08CV95PBX":(360.7,'Donner Digital Piano Keyboard Weighted 88 Keys with Piano Stand',"41nQ8nVli8L"),
"B0CLVRL7YW":(149.99,'Alesis Recital Play 88-Key Piano Keyboard Bundle',"41LAwLM-zSL"),
"B0HFNR5N4D":(729.99,'WIWB Gaming PC Ryzen 5 5500, GeForce RTX 3050 8G, 16GB RAM, 512GB SSD',"51p0+JPR6NL"),
"B0FC2VFWD7":(489.15,'HP OmniDesk Slim Desktop Tower PC, Intel Core i5-14400, 8GB RAM, 512GB SSD',"21RxjWSBL2L"),
"B0GCCZQBMS":(399,'GEEKOM A5 2027 Mini PC, AMD Ryzen 7 7730U, 16GB RAM, 256GB SSD',"414fQqoKA1L"),
"B0FWKGHJC8":(279,'Beelink Mini PC Intel N150, Mini S13, Windows 11 Home, 16GB RAM 500GB',"51c9JNio8lL"),
"B0GBXNL17S":(629.99,'HP OmniStudio All-in-One Desktop PC, AMD Ryzen 5 40, 8GB RAM, 512GB SSD, 24 inch',"41-YFoQS5DL"),
"B0CWRFHPVC":(31.68,'James Wellbeloved Adult Wet Dog Food Lamb, Chicken & Rice Mega Pack 48x90g',"516IGW5GmIL"),
"B005ZS7RHG":(11.78,'Royal Canin Mini Adult Dog Food, 0.8 kg',"41PsoCy+QTL"),
"B003ZGEU70":(29.49,'Harringtons Complete Dry Adult Dog Food Turkey & Veg 15kg',"41dO-txopAL"),
"B0CW1T4X7H":(30.89,'Pedigree Complete Dog Dry Food with Poultry and Vegetable 12 kg',"41IiE4-TL-L"),
"B08533YB9N":(20.5,"Butcher's Wet Dog Food Tin Cans Grain Free Tripe Loaf 9.6kg (24 x 400g)","31YvvR1YRVL"),
"B07JD6VHXG":(6.89,"Lily's Kitchen Natural Adult Dog Food Wet Trays Classic Dinners Multipack","41uYQc5+SzL"),
"B002SPRZQW":(28.99,'BAKERS Superfoods Adult Dry Dog Food Beef with Vegetables 14kg Pack',"41XtEctVcFL"),
"B000WITGQO":(118.9,'YAMAHA F310 Acoustic Guitar 4/4 Size, Tobacco Brown Sunburst',"31Ar5aYmpsL"),
"B07FYBLG93":(189,'Fender CD-60S Dreadnought Acoustic Guitar, Solid Mahogany, Natural',"418bD+EB7qL"),
"B085MT4RCL":(244,'YAMAHA Pacifica 112VM Electric Guitar, Sonic Pink',"21fFVEc-KkL"),
"B0DTC82DD6":(125.35,'Squier by Fender Debut Stratocaster HT HSS Beginner Electric, Black',"314BUHs--5L"),
"B07PZQ2245":(58.99,'3rd Avenue Full Size 4/4 Acoustic Guitar Pack for Beginners',"51tqDMaSO8L"),
"B005LG2JN4":(109,'Yamaha C40II Full Size Classical Concert Guitar, Black',"31wJ6mX0lZL"),
"B091H5K6L2":(27.99,'VASAGLE Computer Desk, 80 x 50 x 76 cm',"416Jx4ijGpL"),
"B0FQMKSCVM":(69.99,'Mericonia L Shaped Desk, 120x110cm, Brown',"416amh4ZP-L"),
"B0DSFRPY4X":(67.99,'Coleshome Computer Desk with 8 Fabric Drawers, 120 x 48 cm, White',"41-WAMKyL6L"),
"B0FDB2VGD2":(48.99,'Coleshome L Shaped Gaming Desk for Small Space, 100x70 cm Black',"4164pE-V0bL"),
"B07R4Y1NH1":(76.49,'Vida Designs Milan Double Low Foot End Bed Frame, White, Solid Pine Wood',"41Hh0KRPtKL"),
"B0FSQJSJ6R":(145.99,'VASAGLE Double Bed Frame, Ottoman Bed with Lift-Up Storage, 135 x 190 cm',"41MhOX-cf8L"),
"B0FXM53VFL":(56.99,'Lutown-Teen Metal Double Bed Frame with Headboard and Footboard',"41iNSYbjX5L"),
"B0D5LZ1MP5":(109.99,'Zinus Maya 4ft6 Double Bed Frame Upholstered with Headboard, Dark Grey',"41mON7G5FLL"),
"B0G2S8JLS1":(39.99,'VASAGLE Single Bed Frame, Steel, with Slats and Headboard, 90 x 190 cm',"517pBDt3HCL"),
}
if "inject" in sys.argv:  # run after the price bot has finished, so the two don't edit data/amz-prices.json at once
    raw=open("data/amz-prices.json").read(); pr=json.loads(raw); lines=raw.split("\n",2); ind=(len(lines[1])-len(lines[1].lstrip())) if len(lines)>1 and lines[1].strip() else None; n=0
    for a,(p,t,im) in NEWP.items():
        if "asin="+a in pr: continue
        pr["asin="+a]={"p":p,"at":"2026-12-25T12:40:00.000Z","title":t,"img":f"https://m.media-amazon.com/images/I/{im}._SL500_.jpg","asin":a,"h":[["2026-12-25",p,a]]}; n+=1
    open("data/amz-prices.json","w").write(json.dumps(pr,ensure_ascii=False,indent=ind,separators=None if ind else (",",":"))+("\n" if raw.endswith("\n") else "")); print("injected",n); sys.exit()
for a,(p,t,im) in NEWP.items(): BY[a]={"p":p,"at":"2026-12-25T12:40","title":t,"asin":a}
T={a:(v["p"],v["title"]) for a,v in BY.items() if v.get("p")}
def best(slug, thing, short, picks, faqs, see, tags=("home",)):
    lead, cheap = picks[0][1], min(picks, key=lambda x: T[x[1]][0])[1]
    seo = f"Best {thing} UK: Top Picks from {P(cheap)} (Prices Checked {{{{checked}}}})"
    faqs = faqs + [("How did you choose these?", "By today's Amazon UK price, the features on each listing and how well known the model is. We haven't lab-tested them; we track the prices every morning so you can see what each one really costs.")]
    page(slug, f"Best {thing} UK: which to buy and today's prices", seo, f"The best {' '.join(w if w in ('WiFi','SD','SSDs','PCs') else w[0].lower()+w[1:] for w in thing.split())} to buy in the UK, with today's Amazon prices from {P(cheap)}: our top pick, the cheapest worth having and the upgrade.", short, picks, faqs, see, tags)
g="great"; o="good"





best("best-digital-piano-uk","Digital Pianos",f"the Yamaha P-145BT ({P('B0F44GBD56')}) is our pick for learning properly: 88 weighted keys that feel like a real piano. The Casio CDP-S110 does the same job for {P('B091G1HSH2')}, and the RockJam 61-key kit is the cheapest here at {P('B0C4PPPLVN')} with a stand, bench and headphones",
[("Yamaha P-145BT","B0F44GBD56","Best overall",g,"88 weighted keys."),("Casio CDP-S110","B091G1HSH2","Best cheap weighted piano",g,"88 weighted keys, slim."),("RockJam 61-key kit","B0C4PPPLVN","Cheapest, and best for young children",g,"Stand, bench and headphones included."),("Alesis Recital Play","B0CLVRL7YW","Cheapest with 88 keys",o,"Check the key feel: it isn't sold as fully weighted."),("Yamaha PSR-E383","B0CY2RKF7Y","Best keyboard for fun",g,"61 keys, 650 sounds."),("Casio CT-S1","B091PD782Y","Best small keyboard",o,"61 keys, simple to use."),("Donner 88-key with stand","B08CV95PBX","Best with furniture stand",o,"Weighted keys."),("Roland FP-40","B0H99N832L","Best upgrade",o,"Portable, weighted keys.")],
[("Do I need 88 keys?","For piano lessons and grades, yes in the end. A young child can start on 61 keys and move up later."),("What are weighted keys?","They push back like a real piano's, so your fingers get stronger and you learn to play loud and soft. Teachers nearly always recommend them."),("Can I use headphones?","Yes, all of these have a headphone socket or come with a pair, but check the plug size on the listing."),("What else will I need?","A stand, a stool at the right height and a sustain pedal. Many pianos come without a stand.")],
[("Best guitar for beginners","best-guitar-uk"),("Best headphones","best-headphones-uk")],("tech",))
best("best-desktop-pc-uk","Desktop PCs",f"the HP OmniDesk Slim ({P('B0FC2VFWD7')}) is our pick for home and office work. The Beelink Mini S13 is the cheapest here at {P('B0FWKGHJC8')} and small enough to sit behind a screen. For games, the WIWB with an RTX 3050 is {P('B0HFNR5N4D')}",
[("HP OmniDesk Slim","B0FC2VFWD7","Best overall",g,"Core i5-14400, 8GB memory, 512GB storage."),("Beelink Mini S13","B0FWKGHJC8","Cheapest",g,"Intel N150, 16GB memory. For web, email and Office."),("GEEKOM A5","B0GCCZQBMS","Best mini PC",g,"Ryzen 7 7730U, 16GB memory, 256GB storage."),("Apple Mac mini M6","B0HGGLYV4H","Best for Apple users",o,"16GB memory, 512GB storage."),("HP OmniStudio 24-inch","B0GBXNL17S","Best all-in-one",o,"The screen is built in."),("WIWB gaming PC","B0HFNR5N4D","Best cheap gaming PC",o,"Ryzen 5 5500, RTX 3050, 16GB memory. A small brand, so check the warranty.")],
[("How much memory do I need?","8GB is fine for browsing, email and Office. Go for 16GB if you keep lots of tabs open, edit photos or play games."),("Is a mini PC good enough?","For everyday work, yes. They're quiet, use little power and take up almost no space. They're not made for new games."),("Should I buy a cheap refurbished PC?","Check the processor first. Microsoft only supports Windows 11 on Intel's 8th generation chips and newer, or AMD Ryzen 2000 and newer, with a few exceptions. Older ones are often sold with it installed anyway, and may miss updates."),("Does it come with a screen?","Only an all-in-one does. Check if a keyboard and mouse are in the box too.")],
[("Best monitor","best-monitor-uk"),("Best keyboard","best-keyboard-uk"),("Mac mini deals","mac-mini-deals-uk"),("Best graphics card","best-graphics-card-uk")],("tech",))
best("best-dog-food-uk","Dog Food",f"Harringtons turkey and veg ({P('B003ZGEU70')} for 15kg) is our pick for value. For wet food, 24 tins of Butcher's tripe are {P('B08533YB9N')}",
[("Harringtons turkey and veg, 15kg","B003ZGEU70","Best overall",g,f"Dry."),("Bakers beef and veg, 14kg","B002SPRZQW","Best-known big bag",o,f"Dry."),("Pedigree poultry and veg, 12kg","B0CW1T4X7H","Another big bag",o,f"Dry."),("Butcher's tripe tins, 24 x 400g","B08533YB9N","Best value wet food",g,f"Grain free."),("James Wellbeloved pouches, 48 x 90g","B0CWRFHPVC","Best pouches",o,"Lamb, chicken and rice."),("Royal Canin Mini Adult, 0.8kg","B005ZS7RHG","Best for small dogs",o,f"Small kibble. A bigger bag is better value."),("Lily's Kitchen Classic Dinners","B07JD6VHXG","Best treat",o,"Wet trays. Cheapest way to try the brand.")],
[("How do I know it's a complete food?","Look for the word 'complete' on the pack. 'Complementary' means it's a treat or topper and shouldn't be the whole diet."),("How do I compare prices?","Divide the price by the kilos in the pack. Big bags of dry food are nearly always cheapest, but only buy what your dog will finish while it's fresh."),("Is wet or dry food better?","Either is fine if it's complete. Dry is cheaper per meal and easier to store. Wet has more water and suits fussy dogs."),("How do I change my dog's food?","Mix in a little more of the new food each day over about a week. Changing in one go often upsets their stomach."),("Is grain-free better?","Not for most dogs. Ask your vet before choosing it for an itch or a bad tummy, because the cause is often something else."),("How much should I feed?","Start with the guide on the pack for your dog's weight, then adjust. Your vet can tell you if your dog is the right weight.")],
[("Best dog bed","best-dog-bed-uk"),("Household essentials","household-essentials-deals-uk")])
best("best-guitar-uk","Guitars for Beginners",f"the Yamaha F310 ({P('B000WITGQO')}) is our pick for a first acoustic. The Squier Debut Stratocaster is {P('B0DTC82DD6')} if you want electric, and the 3rd Avenue pack is the cheapest here at {P('B07PZQ2245')} with a bag included",
[("Yamaha F310","B000WITGQO","Best first acoustic",g,"Full size, steel strings."),("3rd Avenue acoustic pack","B07PZQ2245","Cheapest",g,"Full size with a bag and lessons."),("Squier Debut Stratocaster","B0DTC82DD6","Best first electric",g,"Made by Fender. You'll need an amp."),("Yamaha C40II","B005LG2JN4","Best classical",o,"Nylon strings, easier on the fingers."),("Fender CD-60S","B07FYBLG93","Best acoustic upgrade",o,"Solid mahogany top."),("Yamaha Pacifica 112VM","B085MT4RCL","Best electric upgrade",o,"Will last you for years.")],
[("Is acoustic or electric easier to learn?","Electric is gentler on the fingers, but you need an amp. Acoustic is ready to play. Pick the one that sounds like the music you love, because you'll practise more."),("What size does a child need?","Roughly: half size for ages 5 to 8, three-quarter size for 8 to 11, and full size from about 11 or 12. The guitars here are full size."),("Will my fingers hurt?","A little for the first few weeks, until the skin hardens. Nylon strings are softest."),("What else will I need?","A tuner (a free phone app is fine), a few picks and a spare set of strings.")],
[("Best digital piano","best-digital-piano-uk"),("Best headphones","best-headphones-uk")],("home",))
best("best-desk-uk","Desks",f"the VASAGLE 80cm desk ({P('B091H5K6L2')}) is our pick for a small room, and the cheapest here. If you need storage, the Coleshome with eight fabric drawers is {P('B0DSFRPY4X')}",
[("VASAGLE computer desk, 80 x 50cm","B091H5K6L2","Best overall and cheapest",g,"Fits most small rooms."),("Coleshome with 8 fabric drawers, 120 x 48cm","B0DSFRPY4X","Best with storage",g,"White."),("Coleshome L-shaped, 100 x 70cm","B0FDB2VGD2","Best small corner desk",o,"Black, also good for gaming."),("Mericonia L-shaped, 120 x 110cm","B0FQMKSCVM","Best big corner desk",o,"Two hooks and room for sockets.")],
[("What size desk do I need?","80cm wide is enough for a laptop. Go for 120cm for a monitor and keyboard. A depth of 60cm or more keeps a big screen at a comfortable distance."),("What height should it be?","Most are 72 to 76cm. Your elbows should bend at about a right angle with your feet flat on the floor."),("Is a standing desk worth it?","If you work at it all day, it's nice to be able to change position. See our [standing desk picks](/guides/best-standing-desk-uk/).")],
[("Best standing desk","best-standing-desk-uk"),("Best desk lamp","best-desk-lamp-uk"),("Best monitor","best-monitor-uk")])
best("best-bed-frame-uk","Bed Frames",f"the Zinus Maya double ({P('B0D5LZ1MP5')}) is our pick: padded, with a headboard. The Lutown-Teen metal double is {P('B0FXM53VFL')}, and a VASAGLE single is the cheapest here at {P('B0G2S8JLS1')}. None of these include a mattress",
[("Zinus Maya (double)","B0D5LZ1MP5","Best overall",g,"Upholstered, dark grey."),("VASAGLE steel (single)","B0G2S8JLS1","Cheapest single",g,"Holds up to 250kg, as listed."),("Lutown-Teen metal (double)","B0FXM53VFL","Cheapest double",o,"Headboard and footboard."),("Vida Designs Milan (double)","B07R4Y1NH1","Best wooden",g,"Solid pine, white."),("VASAGLE ottoman (double)","B0FSQJSJ6R","Best with storage",o,"The mattress lifts up to give you storage underneath.")],
[("What size is a UK double?","135 x 190cm, also called 4ft6. A king is 150 x 200cm, so measure your mattress before you buy a frame."),("Do I need a box spring?","No. UK frames have slats and the mattress sits straight on them."),("How far apart should the slats be?","Check your mattress guarantee. Many foam mattresses need gaps of about 7cm or less."),("Is an ottoman bed a good idea?","Yes if you're short of space. It needs room above to open, and it's heavier to put together.")],
[("Best mattress","best-mattress-uk"),("Best bedding","best-bedding-uk"),("Best sofa bed","best-sofa-bed-uk")])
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
