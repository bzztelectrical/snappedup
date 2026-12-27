# 27 Dec 06:30 review. Bing UK searches (3 months): 2027 calendar 50.3K, blinds 7.8K, iron 4.6K, rug 3.7K, binoculars 3.6K, radiator 3.1K, telescope 3.1K, freezer 2.8K.
# Also sized: safe 4.6K, shelves 3K (bookcase page), hoodie 2.9K, oven 2.9K, golf clubs 2.7K, mascara 2.5K, cot 2.3K, ladder 2.1K, tent 1.9K, shredder 1.9K, towels 1.7K, hot tub 1.4K; mirror 60.4K is the newspaper.
exec(open("tools/_hdr1218b.py").read())
import os, sys
NEW=[]
NEWP = {
"B0H51TGN2T":(6.99,"Giftinghouse Family Calendar Planner 2027 UK Month to View, 5 Columns, A4","51kk4Fvit-L"),
"B0DK3XRCYV":(6.99,"Giftinghouse Luxury Desk Calendar 2027, Jan to Dec, Month to View","51-T4VS+jbL"),
"1806482347":(6.99,"Seasons Slim 2027 Calendar, Slimline Wall Calendar, Avonside","51YLIFkOvXL"),
"1806482150":(6.64,"Puppies Slim 2027 Calendar, Slimline Wall Calendar, Avonside","41kFXsXmUQL"),
"B0H5L84L6J":(12.99,"Countryside Calendar 2027, 12 Month Wall Calendar","51uTGYPdNIL"),
"B0C5RXXW5X":(19.99,"Black Blackout Roller Blinds 120cm Width x 160cm Length","21fGlrj3HdL"),
"B082BG81TS":(9.94,"PVC Venetian Blind, Easy Fit, Trimmable","41hh56gaiUL"),
"B0C1P3BJBC":(19.99,"Day Night Blind Long Drop Taupe 060cm x 210cm","31K6eDKIkZL"),
"B0HN81F62D":(25.99,"Lister Cartwright No Drill Blackout Plain Roller Blind, Grey, 46W x 160H cm","31ZFIePBAfL"),
"B0DH53VT64":(30,"Barnes Blinds Ara Blackout Roman Blind, Natural 61cm","41er9pHdtIL"),
"B0F87XB2GX":(5.09,"Travel Portable Blackout Blind Stick On 145x100cm","41cEjuiFymL"),
"B00K8S8OXO":(37.2,"Russell Hobbs Power Steam Ultra Steam Iron, 3100W, 210g Steam Shot, 20630","41T5a4h2JLL"),
"B0BLP9X6L5":(199,"Tefal ProExpress Protect Steam Generator Iron, 7.5 Bar","41ULSbOAJ3L"),
"B0BS745W9C":(44.99,"Philips Azur 7000 Series Steam Iron, 2800W, 250g Boost","416rUmwVOjL"),
"B07B12SYMM":(21,"Tower CeraGlide Cordless Steam Iron, 2400W, Purple","31ng+SytJYL"),
"B099X5J9PP":(59.99,"Russell Hobbs Steam Generator Iron, 1.3L Removable Water Tank, 2400W","41PkZTwjFZL"),
"B00SL7AXWE":(15.49,"Russell Hobbs Dual Voltage Steam Glide Travel Iron, 830W, 22470","312tfI4iO0L"),
"B0DS2DNT87":(12.99,"Swan SI12052AQ Steam Iron with Ceramic Soleplate","31zgxkrpd+L"),
"B0F59HF5ZT":(79.99,"Sour Lemon Large Rug 200x300cm, Washable, Grey, Anti Slip","51ETp+stERL"),
"B0DT1G6MK1":(14.99,"OHS Vintage Printed Washable Rug, Small","51uc-EuZwGL"),
"B0F5WQ1DC5":(26.99,"Homaxy Fluffy Washable Rug 120 x 160 cm, Dark Grey, Anti Slip","51TYWXdW0bL"),
"B0BX6J73C7":(16.14,"MOKANI Outdoor Rug Waterproof 120x180cm, Reversible","61Lkzi5xG9L"),
"B09XV4QLDH":(19.99,"Hallway Runner Rug Grey 60x120cm Non Slip, Rubber Backed","61EBpiWts8L"),
"B087CPKJ26":(64.99,"Hontry High Power 8x42 Binoculars, Green, Waterproof and Fogproof","31AIlzCIouL"),
"B07Q1GHB5X":(25.99,"Hontry 10x25 Compact Binoculars","51BizclPgaL"),
"B0CCVFTSWB":(7.89,"OSDUE 4x30 Binoculars for Kids","51z+KKU7xYL"),
"B08L6942FF":(110,"Olympus 8-16x40 S Zoom Binoculars","41Jz-65d4zL"),
"B004KM82GS":(49.99,"Celestron 71340 Outland X 8x25 Compact Binoculars","312Ue2JlfTL"),
"B0HKTCN61Z":(84.99,"De'Longhi RadiaS Easytronic Oil-Filled Radiator 2000W","31STd4yoJcL"),
"B08BCRYWHG":(29.49,"Russell Hobbs 650W Oil Filled Radiator, 5 Fin, Black","3171PHy-vwL"),
"B09P2S1QZ6":(79.99,"PureMate Oil Filled Radiator, 2500W, 11 Fin","41A4wlQzBDL"),
"B08T7844LT":(43.34,"Telescope 80mm Aperture 600mm Refractor for Kids and Beginners","41RvLIetRGL"),
"B000GUFOC8":(1499,"Celestron NexStar 8SE Computerised Telescope","41lgjsOalCL"),
"B0DTWFM794":(39.99,"NASA Lunar Telescope for Kids with 90x Magnification and Tabletop Tripod","412us3-ai8L"),
"B07VY3CDG7":(137,"Celestron 22035 Travel Scope DX 70mm Portable Refractor Telescope with Backpack","41CPODvnHPL"),
"B0CPLYRB9B":(79.99,"Prodex Table Top Mini Freezer with Lock, 33 Litre, White","21xyAWrrcFL"),
"B0GXL6BPH4":(123.3,"Hoover Freestanding Chest Freezer, 100L, White","21TI+xR6zgL"),
"B0FFH61W61":(209.98,"HYE Upright Freezer 168L, White","21iYv+ETm4L"),
"B0GX77VBB7":(199,"Hisense 198L Chest Freezer with Lockable Lid","210mqzlICBL"),
"B0CZPCQ763":(199,"Russell Hobbs Under Counter Freezer 91 Litre 55cm Wide","214fChpT-CL"),
}
if "inject" in sys.argv:  # run after the price bot has finished, so the two don't edit data/amz-prices.json at once
    raw=open("data/amz-prices.json").read(); pr=json.loads(raw); lines=raw.split("\n",2); ind=(len(lines[1])-len(lines[1].lstrip())) if len(lines)>1 and lines[1].strip() else None; n=0
    for a,(p,t,im) in NEWP.items():
        if "asin="+a in pr: continue
        pr["asin="+a]={"p":p,"at":"2026-12-27T06:40:00.000Z","title":t,"img":f"https://m.media-amazon.com/images/I/{im}._SL500_.jpg","asin":a,"h":[["2026-12-27",p,a]]}; n+=1
    open("data/amz-prices.json","w").write(json.dumps(pr,ensure_ascii=False,indent=ind,separators=None if ind else (",",":"))+("\n" if raw.endswith("\n") else "")); print("injected",n); sys.exit()
for a,(p,t,im) in NEWP.items(): BY[a]={"p":p,"at":"2026-12-27T06:40","title":t,"asin":a}
T={a:(v["p"],v["title"]) for a,v in BY.items() if v.get("p")}
def best(slug, thing, short, picks, faqs, see, tags=("home",)):
    lead, cheap = picks[0][1], min(picks, key=lambda x: T[x[1]][0])[1]
    seo = f"Best {thing} UK: Top Picks from {P(cheap)} (Prices Checked {{{{checked}}}})"
    faqs = faqs + [("How did you choose these?", "By today's Amazon UK price, the features on each listing and how well known the model is. We haven't lab-tested them; we track the prices every morning so you can see what each one really costs.")]
    page(slug, f"Best {thing} UK: which to buy and today's prices", seo, f"The best {' '.join(w if w in ('WiFi','SD','SSDs','PCs','USB','TVs') else w[0].lower()+w[1:] for w in thing.split())} to buy in the UK, with today's Amazon prices from {P(cheap)}: our top pick, the cheapest worth having and the upgrade.", short, picks, faqs, see, tags)
g="great"; o="good"





best("2027-calendar-uk","2027 Calendars",f"the Giftinghouse family calendar with five columns ({P('B0H51TGN2T')}) is our pick for busy homes, an A1 year planner for the wall is {P('B0HJP7SLXH')} and the cheapest is a slim puppies calendar at {P('1806482150')}. The full 2027 calendar and UK bank holidays are further down this page, free to use",
[("Giftinghouse family calendar, 5 columns, A4","B0H51TGN2T","Best for families",g,"One column per person."),("A1 year wall planner","B0HJP7SLXH","Best for planning the whole year",g,"59.4 x 84.1cm."),("Giftinghouse desk calendar","B0DK3XRCYV","Best for a desk",g,"Month to view, flips over."),("Puppies slim calendar","1806482150","Cheapest",g,"Fits a narrow bit of wall."),("Seasons slim calendar","1806482347","Best for a small kitchen",o,"Travel and nature photos."),("Countryside wall calendar","B0H5L84L6J","Best photos",o,"Month to view."),("Boxclever Press family calendar, 6 columns","B0HFX79QX6","Best for bigger families",o,"One more column.")],
[("When are the bank holidays in 2027?","In England and Wales: Friday 1 January, Friday 26 March (Good Friday), Monday 29 March (Easter Monday), Monday 3 May, Monday 31 May, Monday 30 August, Monday 27 December and Tuesday 28 December. Scotland has 1 and 4 January, 26 March, 3 May, 31 May, 2 August, 30 November and 27 and 28 December. Northern Ireland has the same as England and Wales plus 17 March and 12 July. GOV.UK has the official list."),("When is Easter 2027?","Easter Sunday is 28 March 2027. Good Friday is 26 March and Easter Monday is 29 March."),("When do the clocks change in 2027?","They go forward an hour on Sunday 28 March and back an hour on Sunday 31 October."),("Do calendars get cheaper in January?","Usually, as shops clear their stock, but the popular designs sell out. If you need a certain layout, buy it when you see it.")],
[("2027 diaries and planners","2027-diary-and-planner-uk"),("Best desk","best-desk-uk"),("Valentine's Day 2027","valentines-day-2027-uk"),("Mother's Day 2027","mothers-day-2027-uk")])
best("best-blinds-uk","Blinds",f"for a bedroom, a 120cm blackout roller blind is {P('B0C5RXXW5X')} and a no-drill one from Lister Cartwright starts at {P('B0HN81F62D')}. The cheapest here is a trimmable PVC Venetian blind at {P('B082BG81TS')}. Prices change with the size",
[("Blackout roller blind, 120 x 160cm","B0C5RXXW5X","Best for bedrooms",g,"Blocks most light."),("Lister Cartwright no-drill blackout roller","B0HN81F62D","Best for renters",g,"Clamps on, so there are no holes."),("PVC Venetian blind, trimmable","B082BG81TS","Cheapest",g,"Wipes clean, good for kitchens and bathrooms."),("Day and night blind, 60 x 210cm","B0C1P3BJBC","Best for privacy",o,"Striped layers let you change the light."),("Barnes blackout Roman blind, 61cm","B0DH53VT64","Best looking",o,"Soft fabric folds."),("Stick-on travel blackout blind","B0F87XB2GX","Best for trips and nurseries",o,"145 x 100cm, no fitting.")],
[("How do I measure for a blind?","For inside the recess, measure the width in three places and use the smallest. For outside, add about 5cm each side to cut down light at the edges."),("Do blackout blinds block all the light?","The fabric does, but light still gets in round the sides. Fit it outside the recess, or add curtains, for a darker room."),("Are blind cords safe with children?","Loose cords are a strangling risk. Choose a cordless blind for a child's room, or fix the cord to the wall with the safety device that comes with it, and keep cots away from the window."),("Can I cut a blind to size?","Many roller and PVC blinds can be trimmed. Check that the listing says 'trimmable' first.")],
[("Best curtains","best-curtains-uk"),("Best bed frame","best-bed-frame-uk"),("Best duvet","best-duvet-uk")])
best("best-iron-uk","Irons",f"the Russell Hobbs Power Steam Ultra ({P('B00K8S8OXO')}) is our pick for most homes. The Swan ceramic iron is the cheapest at {P('B0DS2DNT87')}, and if you iron a lot the Russell Hobbs steam generator is {P('B099X5J9PP')}",
[("Russell Hobbs Power Steam Ultra, 3100W","B00K8S8OXO","Best overall",g,"210g steam shot, ceramic plate."),("Swan Pro Steam, ceramic","B0DS2DNT87","Cheapest",g,"Anti-drip."),("Tower CeraGlide, corded or cordless","B07B12SYMM","Best cordless",g,"2400W, 360ml tank."),("Russell Hobbs steam generator, 1.3L","B099X5J9PP","Best for big piles",g,"Separate tank, so you refill less."),("Philips Azur 7000, 2800W","B0BS745W9C","Smoothest upgrade",o,"250g steam boost."),("Russell Hobbs travel iron","B00SL7AXWE","Best for travel",o,"Works on UK and US voltage."),("Tefal ProExpress Protect","B0BLP9X6L5","Best steam power",o,"7.5 bar steam generator.")],
[("Steam iron or steam generator?","A steam iron suits a few shirts a week. A steam generator has a bigger tank and stronger steam, so it's quicker for a family's washing, but it takes up more room."),("What should I look for?","Steam output matters more than watts. Look for a steam shot of 180g or more, and a ceramic or stainless steel plate that glides."),("Can I use tap water?","Most irons are fine with tap water. In a hard water area, use the anti-limescale setting often or mix in distilled water if the manual allows it."),("How do I clean the plate?","Let it cool, then wipe it with a damp cloth and a little bicarbonate of soda paste. Don't scrape it.")],
[("Heated clothes airer deals","heated-clothes-airer-deals-uk"),("Best washing machine","best-washing-machine-uk"),("Household essentials","household-essentials-deals-uk")])
best("best-rug-uk","Rugs",f"the Homaxy washable fluffy rug (120 x 160cm, {P('B0F5WQ1DC5')}) is our pick for bedrooms and small living rooms. A big 200 x 300cm washable rug is {P('B0F59HF5ZT')}, and the cheapest here is a small washable one from OHS at {P('B0DT1G6MK1')}",
[("Homaxy fluffy washable rug, 120 x 160cm","B0F5WQ1DC5","Best overall",g,"Soft pile, anti-slip."),("Sour Lemon washable rug, 200 x 300cm","B0F59HF5ZT","Best for big living rooms",g,"Grey, anti-slip."),("OHS vintage washable rug, small","B0DT1G6MK1","Cheapest",g,"Printed, easy to wash."),("Rubber-backed hallway runner, 60 x 120cm","B09XV4QLDH","Best for halls",g,"Non-slip and hard wearing."),("MOKANI outdoor rug, 120 x 180cm","B0BX6J73C7","Best for patios",o,"Waterproof and reversible.")],
[("What size rug do I need?","In a living room, the front legs of the sofa should sit on it, which usually means 160 x 230cm or 200 x 300cm. Beside a bed, 60 x 110cm or a runner works."),("How do I stop a rug slipping?","Choose one with a rubber back, or put a non-slip pad under it. That matters most in halls and near stairs."),("Can I wash it in the machine?","Only if the label says so. Bigger washable rugs may be too heavy for a home machine, so check yours can take the weight.")],
[("Best sofa","best-sofa-uk"),("Best TV unit","best-tv-unit-uk"),("Best bedside table","best-bedside-table-uk"),("Best curtains","best-curtains-uk")])
best("best-binoculars-uk","Binoculars",f"the Hontry 8x42 ({P('B087CPKJ26')}) is our pick for birdwatching and walks. The Celestron Outland X 8x25 ({P('B004KM82GS')}) fits in a pocket, and for children the OSDUE pair is the cheapest here at {P('B0CCVFTSWB')}",
[("Hontry 8x42","B087CPKJ26","Best overall",g,"Waterproof and fogproof as listed."),("Celestron Outland X 8x25","B004KM82GS","Best pocket pair",g,"Small and light."),("Hontry 10x25 compact","B07Q1GHB5X","Best cheap adult pair",g,"For concerts and trips."),("OSDUE 4x30 for kids","B0CCVFTSWB","Cheapest, and best for children",g,"Low power, easy to hold."),("Olympus 8-16x40 S Zoom","B08L6942FF","Best zoom",o,"Goes up to 16x, steadier on a tripod.")],
[("What do the numbers mean?","In 8x42, things look eight times closer and each front lens is 42mm wide. Wider lenses let in more light."),("8x or 10x?","8x is steadier and shows a wider view, so it's better for most people. 10x gets closer but shakes more in your hands."),("What's best for birdwatching?","8x42 is the usual choice. 10x42 gets you closer, but it's harder to hold still."),("Can I use them for stars?","Yes, 7x50 or 10x50 are good for the Moon and star clusters. Never look at the Sun through binoculars.")],
[("Best telescope","best-telescope-uk"),("Camera deals","camera-deals-uk"),("Best backpack","best-backpack-uk")],("tech",))
best("best-telescope-uk","Telescopes",f"the Celestron Travel Scope DX 70mm ({P('B07VY3CDG7')}) is our pick for beginners, because it comes from a proper telescope maker and packs into a backpack. For children, the NASA Lunar Telescope is {P('B0DTWFM794')}, the cheapest here",
[("Celestron Travel Scope DX 70mm","B07VY3CDG7","Best for beginners",g,"Tripod and backpack included."),("NASA Lunar Telescope for Kids","B0DTWFM794","Best for children, and cheapest",g,"Up to 90x, tabletop tripod."),("80mm refractor for beginners","B08T7844LT","Biggest lens for the money",o,"600mm focal length, lesser-known brand."),("Seestar S30 Plus smart telescope","B0HMW9GDGJ","Best for photos",o,"Finds and photographs objects from an app."),("Celestron NexStar 8SE","B000GUFOC8","Best serious upgrade",o,"8-inch mirror, finds objects by itself.")],
[("What can I see with a beginner's telescope?","The Moon's craters, Jupiter and its four big moons, and Saturn's rings on a clear night. Galaxies look like faint smudges, not like the photos on the box."),("What matters most?","The width of the lens or mirror (aperture), not the magnification. Ignore boxes that promise 500x."),("Is it safe to look at the Sun?","No. Looking at the Sun through a telescope without a proper solar filter over the front can blind you. Watch children closely in the daytime."),("Would binoculars be better?","Often, yes. A 10x50 pair is cheaper, easier to use and good for the Moon.")],
[("Best binoculars","best-binoculars-uk"),("Camera deals","camera-deals-uk")],("tech",))
best("best-oil-filled-radiator-uk","Oil Filled Radiators",f"the Russell Hobbs 2kW with nine fins ({P('B07V3FPGPP')}) is our pick for a bedroom or living room. The small Russell Hobbs 650W is the cheapest here at {P('B08BCRYWHG')}, and the De'Longhi RadiaS Easytronic is {P('B0HKTCN61Z')}",
[("Russell Hobbs 2kW, 9 fins","B07V3FPGPP","Best overall",g,"Adjustable thermostat."),("Russell Hobbs 650W, 5 fins","B08BCRYWHG","Cheapest, and best for small rooms",g,"For rooms up to about 10 sq m as listed."),("EMtronics 2kW, 9 fins","B0CRVSKMRH","Cheapest full size",g,"White."),("De'Longhi RadiaS Easytronic, 2kW","B0HKTCN61Z","Best controls",o,"Electronic temperature control."),("PureMate 2.5kW, 11 fins","B09P2S1QZ6","Best for bigger rooms",o,"Three power settings.")],
[("How much does an oil filled radiator cost to run?","A 2kW radiator uses up to 2 units (kWh) of electricity for each hour it's heating. Multiply that by the unit rate on your bill. Once the room is warm the thermostat switches it on and off, so it uses less."),("Is it cheaper than central heating?","For one room for a few hours, it can be. For the whole home, gas central heating is usually cheaper, because gas costs less per unit than electricity."),("Is it safe to leave on overnight?","Fire services advise turning portable heaters off before you go to sleep. Keep it a metre from curtains and bedding, never dry clothes on it, and plug it straight into the wall, not an extension lead."),("Oil filled radiator or fan heater?","A fan heater warms you in minutes. An oil filled radiator is slower but quieter, and stays warm after it switches off.")],
[("Electric heater deals","electric-heater-deals-uk"),("Heated throw deals","heated-throw-deals-uk"),("Dehumidifier deals","dehumidifier-deals-uk")])
best("best-freezer-uk","Freezers",f"the Hisense 198L chest freezer ({P('B0GX77VBB7')}) is our pick for space. Under a worktop, the Russell Hobbs 91L is {P('B0CZPCQ763')}, and the cheapest here is a small table-top one from Prodex at {P('B0CPLYRB9B')}",
[("Hisense 198L chest freezer","B0GX77VBB7","Best for big shops",g,"Lockable lid."),("Hoover 100L chest freezer","B0GXL6BPH4","Best small chest freezer",g,"Listed as suitable for garages and outbuildings."),("Prodex table-top, 33L","B0CPLYRB9B","Cheapest",g,"Four-star, with a lock."),("Russell Hobbs under-counter, 91L","B0CZPCQ763","Best under a worktop",o,"Three drawers, 55cm wide."),("HYE upright, 168L","B0FFH61W61","Best upright",o,"About 143cm tall.")],
[("Chest or upright?","A chest freezer costs less for the space and holds the cold better. An upright is easier to organise and takes up less floor."),("Can I keep a freezer in the garage?","Only if the listing or manual says it's suitable for outbuildings. Many stop working properly when it gets very cold."),("How long can food stay frozen?","It stays safe at -18C, but quality drops over time. The Food Standards Agency says to follow the instructions on the label."),("What size do I need?","As a rough guide, allow about 50 litres per person, or more if you batch cook.")],
[("Best fridge","best-fridge-uk"),("Best dishwasher","best-dishwasher-uk"),("Best washing machine","best-washing-machine-uk")])
# the calendar page also carries the calendar itself
q=json.load(open("content/posts/guide-2027-calendar-uk.json"))
q["title"]="2027 calendar UK: bank holidays, the full year, and the best ones to buy"; q["seoTitle"]="2027 Calendar UK With Bank Holidays (and Calendars From {{p:1806482150}})"
q["description"]="The full 2027 calendar for the UK, month by month, with every bank holiday, Easter and clock change, plus the best wall, family and desk calendars to buy today."
GR="### January 2027\n\n| Mon | Tue | Wed | Thu | Fri | Sat | Sun |\n|---|---|---|---|---|---|---|\n|   |   |   |   | 1 | 2 | 3 |\n| 4 | 5 | 6 | 7 | 8 | 9 | 10 |\n| 11 | 12 | 13 | 14 | 15 | 16 | 17 |\n| 18 | 19 | 20 | 21 | 22 | 23 | 24 |\n| 25 | 26 | 27 | 28 | 29 | 30 | 31 |\n\n### February 2027\n\n| Mon | Tue | Wed | Thu | Fri | Sat | Sun |\n|---|---|---|---|---|---|---|\n| 1 | 2 | 3 | 4 | 5 | 6 | 7 |\n| 8 | 9 | 10 | 11 | 12 | 13 | 14 |\n| 15 | 16 | 17 | 18 | 19 | 20 | 21 |\n| 22 | 23 | 24 | 25 | 26 | 27 | 28 |\n\n### March 2027\n\n| Mon | Tue | Wed | Thu | Fri | Sat | Sun |\n|---|---|---|---|---|---|---|\n| 1 | 2 | 3 | 4 | 5 | 6 | 7 |\n| 8 | 9 | 10 | 11 | 12 | 13 | 14 |\n| 15 | 16 | 17 | 18 | 19 | 20 | 21 |\n| 22 | 23 | 24 | 25 | 26 | 27 | 28 |\n| 29 | 30 | 31 |   |   |   |   |\n\n### April 2027\n\n| Mon | Tue | Wed | Thu | Fri | Sat | Sun |\n|---|---|---|---|---|---|---|\n|   |   |   | 1 | 2 | 3 | 4 |\n| 5 | 6 | 7 | 8 | 9 | 10 | 11 |\n| 12 | 13 | 14 | 15 | 16 | 17 | 18 |\n| 19 | 20 | 21 | 22 | 23 | 24 | 25 |\n| 26 | 27 | 28 | 29 | 30 |   |   |\n\n### May 2027\n\n| Mon | Tue | Wed | Thu | Fri | Sat | Sun |\n|---|---|---|---|---|---|---|\n|   |   |   |   |   | 1 | 2 |\n| 3 | 4 | 5 | 6 | 7 | 8 | 9 |\n| 10 | 11 | 12 | 13 | 14 | 15 | 16 |\n| 17 | 18 | 19 | 20 | 21 | 22 | 23 |\n| 24 | 25 | 26 | 27 | 28 | 29 | 30 |\n| 31 |   |   |   |   |   |   |\n\n### June 2027\n\n| Mon | Tue | Wed | Thu | Fri | Sat | Sun |\n|---|---|---|---|---|---|---|\n|   | 1 | 2 | 3 | 4 | 5 | 6 |\n| 7 | 8 | 9 | 10 | 11 | 12 | 13 |\n| 14 | 15 | 16 | 17 | 18 | 19 | 20 |\n| 21 | 22 | 23 | 24 | 25 | 26 | 27 |\n| 28 | 29 | 30 |   |   |   |   |\n\n### July 2027\n\n| Mon | Tue | Wed | Thu | Fri | Sat | Sun |\n|---|---|---|---|---|---|---|\n|   |   |   | 1 | 2 | 3 | 4 |\n| 5 | 6 | 7 | 8 | 9 | 10 | 11 |\n| 12 | 13 | 14 | 15 | 16 | 17 | 18 |\n| 19 | 20 | 21 | 22 | 23 | 24 | 25 |\n| 26 | 27 | 28 | 29 | 30 | 31 |   |\n\n### August 2027\n\n| Mon | Tue | Wed | Thu | Fri | Sat | Sun |\n|---|---|---|---|---|---|---|\n|   |   |   |   |   |   | 1 |\n| 2 | 3 | 4 | 5 | 6 | 7 | 8 |\n| 9 | 10 | 11 | 12 | 13 | 14 | 15 |\n| 16 | 17 | 18 | 19 | 20 | 21 | 22 |\n| 23 | 24 | 25 | 26 | 27 | 28 | 29 |\n| 30 | 31 |   |   |   |   |   |\n\n### September 2027\n\n| Mon | Tue | Wed | Thu | Fri | Sat | Sun |\n|---|---|---|---|---|---|---|\n|   |   | 1 | 2 | 3 | 4 | 5 |\n| 6 | 7 | 8 | 9 | 10 | 11 | 12 |\n| 13 | 14 | 15 | 16 | 17 | 18 | 19 |\n| 20 | 21 | 22 | 23 | 24 | 25 | 26 |\n| 27 | 28 | 29 | 30 |   |   |   |\n\n### October 2027\n\n| Mon | Tue | Wed | Thu | Fri | Sat | Sun |\n|---|---|---|---|---|---|---|\n|   |   |   |   | 1 | 2 | 3 |\n| 4 | 5 | 6 | 7 | 8 | 9 | 10 |\n| 11 | 12 | 13 | 14 | 15 | 16 | 17 |\n| 18 | 19 | 20 | 21 | 22 | 23 | 24 |\n| 25 | 26 | 27 | 28 | 29 | 30 | 31 |\n\n### November 2027\n\n| Mon | Tue | Wed | Thu | Fri | Sat | Sun |\n|---|---|---|---|---|---|---|\n| 1 | 2 | 3 | 4 | 5 | 6 | 7 |\n| 8 | 9 | 10 | 11 | 12 | 13 | 14 |\n| 15 | 16 | 17 | 18 | 19 | 20 | 21 |\n| 22 | 23 | 24 | 25 | 26 | 27 | 28 |\n| 29 | 30 |   |   |   |   |   |\n\n### December 2027\n\n| Mon | Tue | Wed | Thu | Fri | Sat | Sun |\n|---|---|---|---|---|---|---|\n|   |   | 1 | 2 | 3 | 4 | 5 |\n| 6 | 7 | 8 | 9 | 10 | 11 | 12 |\n| 13 | 14 | 15 | 16 | 17 | 18 | 19 |\n| 20 | 21 | 22 | 23 | 24 | 25 | 26 |\n| 27 | 28 | 29 | 30 | 31 |   |   |"
q["body"]=q["body"].replace("See also:","## 2027 calendar, month by month\n\n"+GR+"\n\nSee also:",1)
json.dump(q,open("content/posts/guide-2027-calendar-uk.json","w"),indent=2,ensure_ascii=False)
for s in NEW:
    f=f"content/posts/guide-{s}.json"; q=json.load(open(f)); q["date"]=q["updated"]="2026-12-27"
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
