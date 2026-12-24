# 24 Dec 12:31 pulse. Bing UK searches (3 months): microphone 18K, vitamin d 13.1K, xbox controller 12.6K, magnesium 8.7K, sofa bed 8.1K, collagen 7.4K,
# bedding 3.9K, walking boots 2.9K, moisturiser 2.6K, cat tree 1.7K. Not built: sunglasses 4.1K and bbq 3.3K (spring), bookcase 1.6K, floor lamp 1.5K, bedside table 1.4K,
# bean bag 1.3K. NHS facts: vitamin D 10mcg/day, max 100mcg; magnesium 300/270mg, 400mg supplement ceiling. 4,000 IU tablets left out on purpose.
exec(open("tools/_hdr1218b.py").read())
import os, sys
NEW=[]
NEWP = {
"B00N1YPXW2":(64.99,'Logitech G Blue Yeti USB Microphone for Recording, Streaming, Gaming, Black',"31oBXLr5ymL"),
"B0D9MCK4R8":(78.58,'HyperX Quadcast 2 USB Microphone for Gaming, Streaming and Podcasting',"31v2asog0qL"),
"B084P1CXFD":(85.98,'RODE NT-USB Mini Versatile Studio-quality Condenser USB Microphone',"41PJUsYMcsL"),
"B0CTJ7PVN1":(249,'Shure MV7+ USB-C & XLR Podcast Dynamic Microphone - Black',"41VBDk7OHSL"),
"B08KFL3SFV":(48.99,'HyperX SoloCast USB Condenser Gaming Microphone, Tap-to-mute Sensor',"31bLH8AlWwL"),
"B0DDL8WGH5":(82,'DJI Mic Mini (2 TX + 1 RX + Charging Case)',"31KzYDU8pvL"),
"B003VQZC3U":(3.63,'Vitabiotics Ultra Vitamin D3 1000IU, 96 Tablets',"41ym-i4jZDL"),
"B00AWNART4":(6.35,'BetterYou Vitamin D3 3000 IU Oral Spray Supplement',"31KgLEpRCLL"),
"B08F5GBD9X":(6.99,'Vitamin D 1000iu - 1 Year Supply, 365 Easy-Swallow Vitamin D Tablets',"41pEDE5UgwL"),
"B0HKWKF82H":(7.99,'Holland & Barrett Vitamin D3 1000 I.U 25ug 240 Tablets',"31VHIn-MOzL"),
"B0CCSPDBWC":(9.99,'Zipvit Magnesium Glycinate 2000mg with Vitamin B6, 120 Tablets',"41rt862wGsL"),
"B0C9VVCL12":(9.99,'Nutrition Geeks Magnesium Glycinate 3-in-1 Complex 1800mg, 120 Vegan Capsules',"41lhOgRCEVL"),
"B08BTXFQ4F":(15.98,'Magnesium Citrate Capsules 1480mg - 240 Capsules',"41OZjMb1wZL"),
"B0GR9QVPDX":(11.19,'Solgar Magnesium Glycinate High Bioavailability, 60 Vegetable Capsules',"41iOX4nKf9L"),
"B00477782K":(8.46,'BetterYou Magnesium Bath Flakes 1kg',"41B8rj-QOfL"),
"B0C8NRHCRT":(18.99,'VitaBright Bovine Collagen Powder 500g',"413SpU5CpeL"),
"B0CKMN49WQ":(35.98,'Vital Proteins Collagen Peptides Powder, Unflavoured, 587g',"41+k8VQtuRL"),
"B07J65XBVS":(28,'Hunter & Gather Grass-Fed Collagen Powder 400g',"41kVhzuJPYL"),
"B079C336Y3":(19.49,'Pure Marine Collagen Capsules - 120 Capsules - 1200mg',"41ufH5kGMqL"),
"B07Q6YSGF9":(18.97,'Wellgard Pure Collagen Powder, Unflavoured, Halal, 400g',"41q2fsDYw3L"),
"B0GN7GWQC4":(369.99,'2 Seater Sofa Bed with USB & Type-C Charging Ports, 3 in 1 Convertible',"5125O7gtQHL"),
"B0GVQNQ549":(89.99,'JUOIFIP Folding Sofa Bed, Convertible Sleeper Chair with Pillow',"51pzOjEm+yL"),
"B0C43FHJWL":(139.99,'Yaheetech Fabric 3-in-1 Convertible 2 Seater Sofa Bed, Black',"41Hfuk7Lw7L"),
"B0HRYLVRZR":(89.99,'4ft6 Double Solid Wooden Futon Sofa Bed Base',"519mbca+SWL"),
"B0GF872HRQ":(99.99,'Panana Sofa Bed, Fabric Click Clack Sofa Bed',"41XrsrClToL"),
"B094W9QLRG":(18.39,'Silentnight Supersoft Duvet Set',"41JHTgJzwIL"),
"B07W8RHMPJ":(16.93,'Sleepdown Teddy Fleece Duvet Cover Quilt Bedding Set, King',"41ggU24y4vL"),
"B0FSZZZRZ4":(22.99,'Bedsure Double Duvet Cover Set - Seersucker Bedding, White, 200x200 cm',"41eqT4Jqa8L"),
"B075JGKFJ6":(7.99,'Utopia Bedding Double Fitted Sheet, White, Deep Pocket 35cm',"41XMVv+YCXL"),
"B0DQWGC665":(14.29,'Amazon Basics 3-Piece Brushed Microfibre Double Duvet Set',"31-6XdIetfL"),
"B0772SXKRV":(64.97,"Berghaus Women's Exped Trek 2.0 Walking Boots","311Eo8a1YUL"),
"B00LIJ1ZJC":(39.61,"Karrimor Men's Bodmin Mid Iv Weathertite Hiking Boots","416y8zGiK2S"),
"B082YV28WT":(89,'Merrell Mens Waterproof Walking Boots Moab Adventure Mid PLR WP',"41ab-kFwoYL"),
"B0H62V6VH4":(31.99,'Mountain Warehouse Rapid Mens Waterproof Walking Boots',"31+BRpmSLdL"),
"B076VSNRHT":(47.5,'HI-TEC Mens Eurotrek Lite Waterproof Walking Boots, Dark Brown',"31csk06XJTL"),
"B09WJ7D9SP":(13.6,'Cetaphil Moisturising Body Cream Tub 453g',"416vnP0uN-L"),
"B01LZUCVV5":(8.73,'Neutrogena Hydro Boost Water Gel 50ml',"41qCwVPEppL"),
"B077YSLPTX":(5.95,'NIVEA Soft Moisturising Cream for Face, Body and Hands, 500 ml',"41YfLRaaxUL"),
"B0038HRRFS":(4,'E45 Cream 125g Moisturiser for Dry & Sensitive Skin',"31FYmlI+NtL"),
"B0C6Y5DYN1":(10.49,'Aveeno Face Calm+Restore Oat Gel Moisturiser 50ml',"31EZ7861ifL"),
"B07N74F8NP":(11.4,'The Ordinary Natural Moisturizing Factors + HA',"311eObdItUL"),
"B08F4444HM":(19.99,'PowerA Wired Controller For Xbox Series X & S',"41uoc9xDYJL"),
"B0FHHFBDNQ":(89.99,'GameSir G7 Pro Wired Controller for Xbox Series X and S',"41wVlkWI1CL"),
"B09YLP7H7M":(54.99,'Feandrea Cat Tree, 165 cm Large Cat Tower',"4133ZtepxyL"),
"B07QPZ92JZ":(34.99,'PawHut Floor to Ceiling Cat Tree 230-260cm',"31EC3DAOaFL"),
"B08XTMNMMZ":(32.99,'Feandrea Cat Tree Tower, 137.7 cm',"41+6MMDRFgL"),
}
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



best("best-microphone-uk","Microphones",f"the Logitech G Blue Yeti ({P('B00N1YPXW2')}) is our pick for most people: plug it in by USB and record. The FIFINE K669B is the cheapest here at {P('B06XQ39XCY')}, and the DJI Mic Mini ({P('B0DDL8WGH5')}) is the wireless one for filming",
[("Logitech G Blue Yeti","B00N1YPXW2","Best overall",g,"USB, for recording, streaming and calls."),("FIFINE K669B","B06XQ39XCY","Cheapest",g,"USB condenser, metal body."),("HyperX SoloCast","B08KFL3SFV","Best for small desks",g,"USB, tap to mute."),("HyperX QuadCast 2","B0D9MCK4R8","Best for streaming",o,"On-board controls, LED lighting."),("RODE NT-USB Mini","B084P1CXFD","Best for voice work",o,"Compact USB condenser."),("DJI Mic Mini (2 transmitters)","B0DDL8WGH5","Best wireless",g,"For phones and cameras, with charging case."),("Shure MV7+","B0CTJ7PVN1","Best for podcasts",o,"Dynamic, USB-C and XLR.")],
[("USB or XLR?","USB for nearly everyone: it plugs straight into a computer. XLR needs an audio interface, so it only makes sense if you're building a studio."),("Condenser or dynamic?","A condenser picks up more detail and more of the room. A dynamic mic ignores background noise better, which helps in an untreated or noisy room."),("What's the biggest improvement I can make?","Get closer: about 10 to 20cm from your mouth makes more difference than spending more.")],
[("Best webcam","best-webcam-uk"),("Gaming headset deals","gaming-headset-deals-uk"),("Best desk lamp","best-desk-lamp-uk")],("tech",))
best("best-vitamin-d-uk","Vitamin D",f"a simple 1,000 IU (25 microgram) tablet is plenty for most adults. The one-year pack of 365 is {P('B08F5GBD9X')}, and Vitabiotics Ultra D3 is the cheapest to buy at {P('B003VQZC3U')} for 96",
[("Vitamin D3 1,000 IU, 365 tablets","B08F5GBD9X","Best overall",g,"One-year supply."),("Vitabiotics Ultra Vitamin D3 1,000 IU, 96 tablets","B003VQZC3U","Cheapest",g,"Well-known brand."),("Holland & Barrett D3 1,000 IU, 240 tablets","B0HKWKF82H","Best high-street brand",o,"25 micrograms a tablet."),("BetterYou D3 3,000 IU oral spray","B00AWNART4","Best if you hate tablets",o,"Stronger than you need for a basic top-up, so read the label.")],
[("How much vitamin D do I need?","The NHS says adults and children over 4 need 10 micrograms (400 IU) a day, and that everyone should consider a supplement in autumn and winter."),("Can you take too much?","Yes. The NHS says not to take more than 100 micrograms (4,000 IU) a day, because too much over time can harm your bones, kidneys and heart. That limit covers adults and children from 11. For ages 1 to 10 it's 50 micrograms (2,000 IU)."),("Is D3 better than D2?","D3 is generally better at raising your levels. Many D3 products come from lanolin, so check the label if you're vegan."),("Who should ask a doctor first?","Anyone with kidney problems, high calcium or a medical condition, and anyone who's been given a dose by their GP. Pregnant women should stick to the advice from their midwife.")],
[("Best magnesium","best-magnesium-supplement-uk"),("Best protein powder","best-protein-powder-uk")],("home","fitness"))
best("best-xbox-controller-uk","Xbox Controllers",f"the official Xbox Wireless Controller in Carbon Black ({P('B0F2NC69KK')}) is the one to buy. The wired PowerA is the cheapest at {P('B08F4444HM')}, and the Elite Series 2 Core ({P('B0B9GJLV2D')}) is the upgrade",
[("Xbox Wireless Controller, Carbon Black","B0F2NC69KK","Best overall",g,"Works with Series X and S, One, PC and phones."),("PowerA Wired Controller","B08F4444HM","Cheapest",g,"Wired, for Series X and S, One and PC."),("Xbox Wireless Controller, Robot White","B0F2NCQYTX","Best in white",o,"Same controller, different colour."),("Xbox Wireless Controller, Shock Blue","B0F2N6R6WS","Best colour",o,"Same controller, different colour."),("Xbox Wireless Controller + USB-C cable","B0F2Q8S4HN","Best for PC",o,"Cable in the box."),("GameSir G7 Pro","B0FHHFBDNQ","Best for no stick drift",o,"TMR sticks. Wired on Xbox."),("Xbox Elite Series 2 Core","B0B9GJLV2D","Premium",g,"Adjustable sticks and triggers.")],
[("Do Xbox One controllers work on Series X and S?","Yes. Controllers made for Xbox One work on Series X and S, and the newer ones work on Xbox One."),("Does the Xbox controller come with a battery?","The standard one uses AA batteries. For recharging you need the Play and Charge Kit or rechargeable AAs."),("Which colour is cheapest?","It changes. Colours are priced separately on Amazon, so it's worth checking two or three.")],
[("PS5 DualSense controller deals","dualsense-controller-deals-uk"),("Gaming headset deals","gaming-headset-deals-uk"),("Best gaming chair","best-gaming-chair-uk")],("tech",))
best("best-magnesium-supplement-uk","Magnesium Supplements",f"the Nutrition Geeks 3-in-1 magnesium complex ({P('B0C9VVCL12')}) is our pick for value: 120 capsules. Solgar's glycinate is {P('B0GR9QVPDX')} for 60",
[("Nutrition Geeks 3-in-1 complex, 120 capsules","B0C9VVCL12","Best overall",g,"Glycinate, citrate and malate."),("Zipvit Glycinate with B6, 120 tablets","B0CCSPDBWC","Best with B6",o,"Check the daily amount on the label."),("Solgar Magnesium Glycinate, 60 capsules","B0GR9QVPDX","Best-known brand",o,"Chelated."),("Magnesium Citrate, 240 capsules","B08BTXFQ4F","Biggest pack",o,"Four-month supply."),("BetterYou Magnesium Bath Flakes 1kg","B00477782K","Best for a soak",g,"For the bath, not to swallow.")],
[("Do I need a magnesium supplement?","Most people get enough from food such as nuts, wholemeal bread and spinach. The NHS puts the daily need at 300mg for men and 270mg for women aged 19 to 64."),("How much is safe?","The NHS says 400mg or less a day from supplements is unlikely to cause harm. More than that can cause diarrhoea."),("Does it help you sleep?","The evidence is limited. Some people find it helpful, but don't rely on it for long-term sleep problems: see your GP."),("Who should check first?","Ask your GP or pharmacist if you have kidney disease, are pregnant, or take regular medicine. Magnesium can stop some antibiotics and other tablets working properly.")],
[("Best vitamin D","best-vitamin-d-uk"),("Best creatine","best-creatine-uk")],("home","fitness"))
best("best-sofa-bed-uk","Sofa Beds",f"the Yaheetech 3-in-1 two-seater ({P('B0C43FHJWL')}) is our pick for a spare room. The Panana click-clack is {P('B0GF872HRQ')}, and a single fold-out chair bed is {P('B0GVQNQ549')}",
[("Yaheetech 3-in-1 two-seater","B0C43FHJWL","Best overall",g,"Fabric, three back positions."),("Panana fabric click-clack","B0GF872HRQ","Best cheap sofa bed",g,"Folds flat."),("Folding single chair bed","B0GVQNQ549","Best for one guest",g,"Foam, with a pillow."),("Solid pine double futon base","B0HRYLVRZR","Best frame",o,"Listed as the base, so check if you need a mattress."),("2-seater with USB ports","B0GN7GWQC4","Best for small lounges",o,"Three-in-one corner sleeper.")],
[("Can you sleep on a sofa bed every night?","These are made for guests. For every night, look for a full mattress at least 12cm thick on a proper frame."),("What should I measure?","The room with the bed open, plus your doorways and stairs. The open length is the number people forget."),("How do I make one more comfortable?","A mattress topper hides the join and makes the biggest difference. See [the best mattress toppers](/guides/best-mattress-topper-uk/).")],
[("Best mattress topper","best-mattress-topper-uk"),("Best duvet","best-duvet-uk"),("Best bedding","best-bedding-uk")])
best("best-collagen-uk","Collagen",f"Wellgard's unflavoured 400g powder ({P('B07Q6YSGF9')}) is our pick, with VitaBright's bigger 500g tub close behind at {P('B0C8NRHCRT')}. Don't expect miracles: the evidence is still limited",
[("Wellgard Collagen Powder 400g","B07Q6YSGF9","Best overall and cheapest",g,"Unflavoured, halal."),("VitaBright Bovine Collagen 500g","B0C8NRHCRT","Biggest tub for the money",g,"50 servings."),("Marine collagen, 120 capsules","B079C336Y3","Best capsules",o,"From fish."),("Hunter & Gather Grass-Fed 400g","B07J65XBVS","Best grass-fed",o,"Types 1 and 3."),("Vital Proteins Collagen Peptides 587g","B0CKMN49WQ","Best-known brand",o,"Unflavoured.")],
[("Does collagen work?","Some studies suggest small improvements in skin hydration and joint comfort, but many are small or paid for by manufacturers. Treat it as optional."),("Bovine or marine?","Bovine comes from cattle and marine from fish. Neither is vegetarian, and marine isn't safe if you have a fish allergy."),("Is it a protein powder?","It's protein, but not a complete one, so whey or a plant blend is better for building muscle. See [the best protein powders](/guides/best-protein-powder-uk/)."),("Who should check first?","Ask your GP or midwife if you're pregnant, breastfeeding or have a medical condition.")],
[("Best protein powder","best-protein-powder-uk"),("Best moisturiser","best-moisturiser-uk")],("beauty",))
best("best-bedding-uk","Bedding Sets",f"the Silentnight Supersoft duvet set ({P('B094W9QLRG')}) is our pick, and the Amazon Basics three-piece double is the cheapest set at {P('B0DQWGC665')}. For winter, the Sleepdown teddy fleece set in king is {P('B07W8RHMPJ')}",
[("Silentnight Supersoft duvet set","B094W9QLRG","Best overall",g,"Easy-care microfibre."),("Amazon Basics double duvet set","B0DQWGC665","Cheapest set",g,"Brushed microfibre, 3 pieces."),("Sleepdown teddy fleece set (king)","B07W8RHMPJ","Warmest",g,"With pillowcases."),("Bedsure seersucker double set","B0FSZZZRZ4","Best looking",o,"200 x 200cm, no ironing needed."),("Utopia fitted sheet (double)","B075JGKFJ6","Best cheap sheet",g,"35cm deep.")],
[("What size duvet cover do I need?","In the UK a single is 135 x 200cm, a double 200 x 200cm, a king 230 x 220cm and a super king 260 x 220cm."),("Cotton or microfibre?","Cotton breathes better and suits hot sleepers. Microfibre is cheaper, dries faster and needs less ironing."),("How do I pick the right fitted sheet?","Measure how deep your mattress is, including any topper, and choose a sheet at least that deep.")],
[("Best duvet","best-duvet-uk"),("Best pillow","best-pillow-uk"),("Best weighted blanket","best-weighted-blanket-uk")])
best("best-moisturiser-uk","Moisturisers",f"CeraVe Moisturising Cream 454g ({P('B07CHPWFXK')}) is our pick for dry skin on the face and body. E45 is the cheapest at {P('B0038HRRFS')}, and Neutrogena Hydro Boost ({P('B01LZUCVV5')}) suits oily skin",
[("CeraVe Moisturising Cream 454g","B07CHPWFXK","Best overall",g,"For dry to very dry skin."),("E45 Cream 125g","B0038HRRFS","Cheapest",g,"Perfume free."),("NIVEA Soft 500ml","B077YSLPTX","Best big tub",g,"Face, body and hands."),("Neutrogena Hydro Boost Water Gel 50ml","B01LZUCVV5","Best for oily skin",o,"Oil-free gel."),("Aveeno Calm + Restore Oat Gel 50ml","B0C6Y5DYN1","Best for sensitive skin",o,"Light gel."),("The Ordinary Natural Moisturizing Factors + HA","B07N74F8NP","Best under make-up",o,"Light."),("Cetaphil Moisturising Cream 453g","B09WJ7D9SP","Best alternative to CeraVe",o,"With niacinamide.")],
[("Gel or cream?","Gels feel lighter and suit oily or combination skin. Creams hold more moisture in and suit dry skin."),("When should I put it on?","Straight after washing, while your skin is slightly damp. In the day, finish with SPF 30 or higher."),("Is there anything to be careful of?","Creams like these can soak into clothes and bedding and make them catch fire more easily, so keep away from flames and wash fabrics often. See a pharmacist or GP if a rash doesn't settle.")],
[("Best collagen","best-collagen-uk"),("Best beard trimmer","best-beard-trimmer-uk")],("beauty",))
best("best-walking-boots-uk","Walking Boots",f"the HI-TEC Eurotrek Lite ({P('B076VSNRHT')}) is our pick for value: waterproof and made for regular walks. The Mountain Warehouse Rapid is the cheapest at {P('B0H62V6VH4')}, and the Merrell Moab ({P('B082YV28WT')}) is the step up. Prices change with size and colour",
[("HI-TEC Eurotrek Lite (men's)","B076VSNRHT","Best overall",g,"Waterproof."),("Mountain Warehouse Rapid (men's)","B0H62V6VH4","Cheapest",g,"Waterproof."),("Karrimor Bodmin Mid IV (men's)","B00LIJ1ZJC","Best cheap big name",o,"Weathertite lining."),("Berghaus Expeditor Trek 2.0 (women's)","B0772SXKRV","Best for women",g,"Leather, waterproof lining."),("Merrell Moab Adventure Mid (men's)","B082YV28WT","Best for long days",o,"Waterproof, Vibram sole.")],
[("What size should I buy?","Try them with your walking socks. You want to wiggle your toes and have about a thumb's width in front, so many people go up half a size."),("Do walking boots need breaking in?","Leather ones do. Wear them round the house and on short walks before a long day out."),("Boots or shoes?","Boots support your ankles and keep mud out. Shoes are lighter and fine for good paths.")],
[("Best head torch","best-head-torch-uk"),("Best running shoes","best-running-shoes-uk"),("Best travel mug","best-travel-mug-uk")],("fitness",))
best("best-cat-tree-uk","Cat Trees",f"the Feandrea 138cm cat tree ({P('B08XTMNMMZ')}) is our pick for most homes: four scratching posts and two perches. For a big cat or two cats, the 165cm Feandrea is {P('B09YLP7H7M')}",
[("Feandrea 137.7cm cat tree","B08XTMNMMZ","Best overall",g,"4 scratching posts, 2 perches, cave."),("HOMIDEC 145cm cat tree","B0D5HSL19K","Cheapest",g,"Scratching posts."),("PawHut floor-to-ceiling 230 to 260cm","B07QPZ92JZ","Best for climbers",o,"5 tiers, fits between floor and ceiling."),("Feandrea 165cm cat tree","B09YLP7H7M","Best for two cats",g,"2 perches, 2 caves, ramp.")],
[("How do I stop a cat tree tipping over?","Use the wall strap if there is one, put it on a flat floor, and choose a wide base for a heavy cat."),("Where should I put it?","By a window in a room you use. Cats like to be high up and near people."),("How do I get my cat to use it?","Leave a blanket that smells of them on a perch, and use treats or catnip for the first few days.")],
[("Best dog bed","best-dog-bed-uk"),("Household essentials","household-essentials-deals-uk")],("home",))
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
