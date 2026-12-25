# 25 Dec 21:31 pulse. Bing UK searches (3 months, sized 16:45): curtains 11.3K, washing machine 6.4K, dishwasher 6.4K, fridge 5.6K, greenhouse 4.9K, toilet roll 4.2K.
# Left out: blinds 8.4K and rugs 3.9K (no well-known brand came up at Amazon today).
exec(open("tools/_hdr1218b.py").read())
import os, sys
NEW=[]
NEWP = {
"B01CNV25VU":(10.38,"PONY DANCE Blackout Curtains, Grey, 2 Panels, 46 x 54 Inch","41q2syth4cL"),
"B06Y2N6ZSH":(10.16,"Deconovo Thermal Door Curtain Grey Blackout, 52 x 84 inch, 1 Panel","41l+LbEQIFL"),
"B00VWMGLVM":(12.31,"Deconovo Blackout Curtains Thermal Black, 46 x 54 inch, 1 Pair","31MIJZwWpnL"),
"B0DNZ1RF98":(22.04,"Amazon Basics 100% Blackout Curtains, Eyelet, 2 Panels, 132 x 213 cm, Dark Grey","411uv7EXoRL"),
"B0FQJFMQ5F":(7.99,"Zdada Net Curtains 45 Drop, White Voile, 1 Panel","41nYzMiZ6fL"),
"B08DMV1GLD":(279,"Hisense 3S Series WF3S8043BT3 8kg Washing Machine 1400 rpm, Titanium, A Rated","41oeAdcLqbL"),
"B0CZS3TD2B":(429,"Bosch Series 2 WGE03408GB Washing Machine, 8kg, 1400rpm, A Rated, White","318uxnQYKvL"),
"B0CMTHZXW5":(389,"Samsung Series 5 WW80CGC04DABEU ecobubble Washing Machine, 8kg 1400rpm","41TjCGD6AHL"),
"B0FLF4WTC9":(249,"Beko B300 8kg 1200rpm Washing Machine - BW1O3821W","41w6tDPzfuL"),
"B0DHKWTGN1":(259.99,"COMFEE' 8kg Washing Machine Energy Class A 1400rpm Slim White","41UJNQCRqAL"),
"B0C4YFCHKJ":(264,"Russell Hobbs Freestanding Washing Machine, 8kg, 1400 rpm, Black, RH814W111B","41k5sTv1NrL"),
"B0CZS2YRMQ":(399,"Bosch Series 2 SMS26AW08G Freestanding Dishwasher, 60cm, White","31FJ-79cHwL"),
"B0C2HFTV6Y":(269,"Hisense HS622E90WUK Freestanding Standard Dishwasher, White","21biUFSFOGL"),
"B0DHCP94D1":(229.99,"COMFEE' Table Top Dishwasher, No Plumbing Needed","31GUwUvIJkL"),
"B0HJ8Y23CM":(249,"Russell Hobbs RH60DW00E2W 12 Place Settings Dishwasher Freestanding White","31OwWuUa2uL"),
"B0BX2BWCTV":(259,"Hisense HS523E15WUK Slimline 10 Places Freestanding Dishwasher White","21r1yvsyVaL"),
"B0HGY97B9C":(299,"Beko Fridge Freezer 50/50 Total No Frost - White - CCNE4552W","11s7GkuZVsL"),
"B0CLRWXRF4":(386,"Hisense RB390N4WBE 60cm 60/40 Fridge Freezer, 304 litre, Water Dispenser, Black","21ufaNexWCL"),
"B0CZPC15HS":(199,"Russell Hobbs Under Counter Larder Fridge 127 Litre, Black","21SJxRNjaFL"),
"B0GXW1BQX5":(139.99,"COMFEE' 93L Under Counter Fridge with Cooler Box, White","41I28kfW1GL"),
"B0D2RMX466":(849,"Samsung Series 7 French Style Fridge Freezer, Ice Dispenser, Black, RF50C532EB1","21+d9LRtklL"),
"B0D8BKXCCG":(29.99,"AstroAI Mini Fridge 4 Litre / 6 Can, AC+DC, Black","31Qi2vxUymL"),
"B0D6NNG1FG":(12.5,"Andrex Ultimate Quilt Toilet Roll - 24 Toilet Rolls, 3-Ply","517Q6MYGoYL"),
"B0D7RR21ZK":(9.98,"Cushelle Simply Soft Toilet Roll 24 Standard Rolls","51YZ8zAF2KL"),
"B07MP759KJ":(31.99,"Who Gives A Crap 100% Recycled Toilet Roll, Box of 24, 3-Ply, 400 Sheets","41hgh8DGCRL"),
"B08KHBYPJB":(5.24,"by Amazon Super Soft Toilet Tissue, 3-ply, 9 Rolls, 200 Sheets per Roll","41l9O0JWAsL"),
"B07MLXRPM5":(38.24,"Christow Large Walk In Greenhouse, 4 Shelves, Reinforced Cover, Steel Frame","51cIU0Gob8L"),
"B07MC525L7":(25.49,"Christow Mini Greenhouse 4 Tier, Reinforced Cover","51KyDpP9+YL"),
"B0HCYP6ZDF":(169.98,"Aoxun 6x4FT Walk-In Polycarbonate Greenhouse, Aluminium Frame","51kNrdrjA9L"),
}
if "inject" in sys.argv:  # run after the price bot has finished, so the two don't edit data/amz-prices.json at once
    raw=open("data/amz-prices.json").read(); pr=json.loads(raw); lines=raw.split("\n",2); ind=(len(lines[1])-len(lines[1].lstrip())) if len(lines)>1 and lines[1].strip() else None; n=0
    for a,(p,t,im) in NEWP.items():
        if "asin="+a in pr: continue
        pr["asin="+a]={"p":p,"at":"2026-12-25T21:36:00.000Z","title":t,"img":f"https://m.media-amazon.com/images/I/{im}._SL500_.jpg","asin":a,"h":[["2026-12-25",p,a]]}; n+=1
    open("data/amz-prices.json","w").write(json.dumps(pr,ensure_ascii=False,indent=ind,separators=None if ind else (",",":"))+("\n" if raw.endswith("\n") else "")); print("injected",n); sys.exit()
for a,(p,t,im) in NEWP.items(): BY[a]={"p":p,"at":"2026-12-25T21:36","title":t,"asin":a}
T={a:(v["p"],v["title"]) for a,v in BY.items() if v.get("p")}
def best(slug, thing, short, picks, faqs, see, tags=("home",)):
    lead, cheap = picks[0][1], min(picks, key=lambda x: T[x[1]][0])[1]
    seo = f"Best {thing} UK: Top Picks from {P(cheap)} (Prices Checked {{{{checked}}}})"
    faqs = faqs + [("How did you choose these?", "By today's Amazon UK price, the features on each listing and how well known the model is. We haven't lab-tested them; we track the prices every morning so you can see what each one really costs.")]
    page(slug, f"Best {thing} UK: which to buy and today's prices", seo, f"The best {' '.join(w if w in ('WiFi','SD','SSDs','PCs') else w[0].lower()+w[1:] for w in thing.split())} to buy in the UK, with today's Amazon prices from {P(cheap)}: our top pick, the cheapest worth having and the upgrade.", short, picks, faqs, see, tags)
g="great"; o="good"





DEL="Check the listing for delivery to your room, fitting and taking your old one away. These cost extra or aren't offered on some listings."
best("best-washing-machine-uk","Washing Machines",f"the Hisense 3S Series 8kg ({P('B08DMV1GLD')}) is our pick: A rated with a 1,400rpm spin. The Beko B300 is the cheapest here at {P('B0FLF4WTC9')}, and the Bosch Series 2 ({P('B0CZS3TD2B')}) is the one to buy to keep for years",
[("Hisense 3S Series, 8kg","B08DMV1GLD","Best overall",g,"1,400rpm, A rated, Wi-Fi."),("Beko B300, 8kg","B0FLF4WTC9","Cheapest",g,"1,200rpm, so clothes come out a little wetter."),("COMFEE' slim, 8kg","B0DHKWTGN1","Best for small spaces",g,"48cm deep, 1,400rpm, A rated."),("Russell Hobbs RH814W111B, 8kg","B0C4YFCHKJ","Best cheap black one",o,"1,400rpm, 15 programmes."),("Samsung Series 5 ecobubble, 8kg","B0CMTHZXW5","Best for cool washes",o,"1,400rpm, works with SmartThings."),("Bosch Series 2, 8kg","B0CZS3TD2B","Best upgrade",o,"1,400rpm, A rated, quiet motor.")],
[("What size drum do I need?","7 to 8kg suits most homes of up to four people. Go for 9kg or more for a big family or a king-size duvet."),("Does spin speed matter?","A faster spin leaves clothes drier, so they dry quicker. 1,400rpm is a good middle. Use a slower spin for delicates."),("Will it fit?","Most are 60cm wide and 85cm high, but the depth varies. Leave about 5cm behind for the hoses."),("Do they deliver and fit it?",DEL)],
[("Best dishwasher","best-dishwasher-uk"),("Best fridge","best-fridge-uk"),("Household essentials","household-essentials-deals-uk")])
best("best-dishwasher-uk","Dishwashers",f"the Hisense HS622E90W ({P('B0C2HFTV6Y')}) is our pick for a full-size dishwasher. The COMFEE' table-top is the cheapest here at {P('B0DHCP94D1')} and needs no plumbing, and the Bosch Series 2 ({P('B0CZS2YRMQ')}) is the upgrade",
[("Hisense HS622E90W, full size","B0C2HFTV6Y","Best overall",g,"60cm wide, E rated."),("Russell Hobbs, 12 places","B0HJ8Y23CM","Cheapest full size",g,"60cm wide."),("Hisense HS523E15W slimline","B0BX2BWCTV","Best slimline",g,"10 places, 30-minute quick wash."),("COMFEE' table-top","B0DHCP94D1","Best for renters and tiny kitchens",g,"Fill the tank by hand or plumb it in."),("Bosch Series 2 SMS26AW08G","B0CZS2YRMQ","Best upgrade",o,"12 places, 46dB, uses 9.5L a wash.")],
[("Slimline or full size?","Slimline is 45cm wide and holds around 10 place settings. If you have 60cm, buy full size: it often costs about the same."),("Do dishwashers save money?","A full load on eco usually uses less water than washing the same dishes by hand. Run it full, and skip rinsing first."),("Do I need salt?","Yes in hard-water areas, even with all-in-one tablets. It keeps limescale off the machine and your glasses."),("Do they deliver and fit it?",DEL)],
[("Best washing machine","best-washing-machine-uk"),("Best fridge","best-fridge-uk")])
best("best-fridge-uk","Fridges and Fridge Freezers",f"the Beko 50/50 frost-free fridge freezer ({P('B0HGY97B9C')}) is our pick for most homes. If you only need a fridge, the COMFEE' under-counter is {P('B0GXW1BQX5')}. The smallest here is the AstroAI mini at {P('B0D8BKXCCG')}, which is for drinks and skincare, not food",
[("Beko 50/50 fridge freezer","B0HGY97B9C","Best overall",g,"Frost free, so no defrosting."),("COMFEE' under-counter, 93L","B0GXW1BQX5","Best cheap fridge",g,"Small ice box."),("Russell Hobbs larder fridge, 127L","B0CZPC15HS","Best under-counter with no ice box",g,"Black, the door opens either way."),("Hisense 60/40 with water dispenser, 304L","B0CLRWXRF4","Best for families",o,"186cm tall, no plumbing."),("Samsung Series 7 French style","B0D2RMX466","Best big one",o,"Ice dispenser."),("AstroAI mini, 4L","B0D8BKXCCG","Cheapest",o,"Holds six cans. Not cold enough to be trusted with food.")],
[("What size fridge do I need?","Allow about 100 to 150 litres of fridge space for one or two people, and 200 or more for a family of four."),("What does frost free mean?","Air moves round the freezer to stop ice building up, so you don't have to defrost it."),("What temperature should it be?","5C or below for the fridge and minus 18C for the freezer, according to the Food Standards Agency."),("Can I plug it in straight away?","Stand it upright for a few hours first if it was carried on its side. The manual gives the exact time."),("Do they deliver and fit it?",DEL)],
[("Best washing machine","best-washing-machine-uk"),("Best dishwasher","best-dishwasher-uk")])
best("best-curtains-uk","Curtains",f"Deconovo thermal blackout curtains ({P('B00VWMGLVM')} a pair) are our pick for a bedroom. If you need total darkness, the Amazon Basics 100% blackout pair is {P('B0DNZ1RF98')}. A Deconovo thermal door curtain is {P('B06Y2N6ZSH')}. Prices change with size and colour",
[("Deconovo thermal blackout pair, 46 x 54in","B00VWMGLVM","Best overall",g,"Eyelet, lots of sizes and colours."),("PONY DANCE blackout pair, 46 x 54in","B01CNV25VU","Best cheap pair",g,"Eyelet, grey."),("Amazon Basics 100% blackout pair, 132 x 213cm","B0DNZ1RF98","Darkest",g,"Eyelet, full length."),("Deconovo thermal door curtain, 52 x 84in","B06Y2N6ZSH","Best for a draughty door",g,"One panel."),("Zdada white voile, 45in drop","B0FQJFMQ5F","Cheapest, and best for privacy",o,"One panel. Lets the light in.")],
[("How wide should curtains be?","Together they should be about one and a half to two times the width of your pole, so they hang in folds and don't leave gaps."),("Do thermal curtains really work?","They cut draughts and slow heat loss through the glass at night. Close them at dusk, and don't let them cover a radiator."),("Are blackout curtains fully dark?","The fabric can be, but light still gets in round the edges. Hang the pole wider and higher than the window to help."),("Are there safety rules for blinds and cords?","Yes. Loose cords can strangle a young child, so choose cordless ones or fix the cord out of reach.")],
[("Best bedding","best-bedding-uk"),("Best bed frame","best-bed-frame-uk"),("Cheapest way to keep warm","cheapest-way-to-keep-warm-uk")])
best("best-greenhouse-uk","Greenhouses",f"the Christow walk-in ({P('B07MLXRPM5')}) is our pick for a small garden. The Christow four-tier mini is the cheapest here at {P('B07MC525L7')} and fits a patio, and a 6 x 4ft polycarbonate one is {P('B0HCYP6ZDF')}",
[("Christow walk-in, 4 shelves","B07MLXRPM5","Best overall",g,"Steel frame, plastic cover."),("Christow 4-tier mini","B07MC525L7","Cheapest, and best for a patio",g,"Zipped cover."),("Aoxun 6 x 4ft polycarbonate","B0HCYP6ZDF","Best to last",o,"Aluminium frame, roof vent and a lockable door.")],
[("Will it blow away?","A plastic one can, easily. Put it against a wall, peg or tie it down, and keep heavy pots on the bottom shelves. Take the cover off before a storm."),("When should I start sowing?","Many seeds can go in from late February or March under cover. Tomatoes and peppers like an early start on a warm windowsill first."),("Do I need planning permission?","Usually not for a small garden greenhouse, but check with your council if you're in a listed building or a flat."),("Plastic, polycarbonate or glass?","Plastic covers are cheap and last a few years. Polycarbonate is tougher and holds heat better. Glass lets in the most light, but costs more and can break.")],
[("Best home storage","best-home-storage-uk")])
best("best-toilet-roll-uk","Toilet Rolls",f"Cushelle, 24 rolls for {P('B0D7RR21ZK')}, is our pick for price and softness. Amazon's own three-ply is {P('B08KHBYPJB')} for nine, and Who Gives A Crap ({P('B07MP759KJ')} for 24) has 400 sheets on each roll, twice as many as the Amazon ones",
[("Cushelle Simply Soft, 24 rolls","B0D7RR21ZK","Best overall",g,"Soft, standard rolls."),("by Amazon Super Soft, 9 rolls","B08KHBYPJB","Cheapest pack",g,"Three-ply, 200 sheets a roll."),("Andrex Ultimate Quilts, 24 rolls","B0D6NNG1FG","Softest",g,"Three-ply, thick."),("Who Gives A Crap recycled, 24 rolls","B07MP759KJ","Best recycled",o,"Three-ply, 400 sheets a roll.")],
[("How do I compare packs?","Look at the price per 100 sheets on Amazon or the shelf label, not the number of rolls. Sheets per roll vary a lot."),("Is recycled toilet roll rough?","Good brands aren't. It's usually a bit less fluffy than quilted paper."),("Can I flush wet wipes?","No, even if the pack says flushable. They block pipes, so put them in the bin.")],
[("Household essentials","household-essentials-deals-uk"),("Best batteries","best-batteries-uk")])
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
