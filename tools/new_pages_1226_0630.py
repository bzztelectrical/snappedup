# 26 Dec 06:30 review. Bing UK searches (3 months): usb stick 11.1K, ssd 7.8K, toothpaste 4.2K, dining table 3.9K, razor 3.7K, deodorant 3.1K, foundation 3.1K.
# Also sized: ipad 38.3K, laptop 22.4K, microphone 18K, speakers 12.8K, webcam 7.6K, hard drive 6.8K, router 5K, protein powder 5K, treadmill 4.1K, moisturiser 2.6K, hair straighteners 2.6K (all covered);
# cot 2.5K, weights 1.9K, ironing board 1.7K, phone case 1.6K, rowing machine 1.4K, sat nav 1.2K, pram 1.2K, soundbar 1.1K, steam iron 1K, car seat 900.
exec(open("tools/_hdr1218b.py").read())
import os, sys
NEW=[]
NEWP = {
"B015CH1PJU":(19.99,"SanDisk 128GB Ultra Flair USB 3.0 Flash Drive","31ZClWSgLzL"),
"B0GYQ5Y4W5":(8.88,"Kingston 64GB Exodia USB Flash Drive 3.2 Gen 1 Black","217UOiWr09L"),
"B09R2CF1K2":(48.99,"Samsung USB Type-C 256GB 400MB/s USB 3.1 Flash Drive","31n3IHIdoYL"),
"B01EZ0X55C":(22.99,"SanDisk Ultra 128 GB Dual Type-C USB 3.1 Flash Drive, Silver","21b8CQH30yL"),
"B07K34Z48S":(16.99,"SIMMAX USB Flash Drives 3 Pack 32GB","413TYJGDiGL"),
"B0CCN9NHTC":(149.99,"Crucial BX500 SATA SSD 1TB, 2.5 inch","31zjjsOHdLL"),
"B0H3C6XHGK":(149.99,"Samsung SSD 990, Internal M.2 NVMe SSD, 1TB, PCIe 4.0","31RoTZx0JIL"),
"B0BG83287J":(212.99,"Crucial P3 Plus 1TB PCIe 4.0 NVMe M.2 SSD","31Jn2ib0TxL"),
"B0DBR9RZLV":(88,"Kingston NV3 NVMe PCIe 4.0 Internal SSD 500GB M.2 2280","31Lb7RQF9SL"),
"B0GMWYYRQL":(179,"SANDISK Extreme Portable SSD 1TB, Up to 2000MB/s (New Model)","41UpTn5oveL"),
"B0G4XV27SV":(13.52,"Colgate Total Original Toothpaste 125ml x 4","51wdwA3Z7HL"),
"B000LNIRC4":(2.09,"Sensodyne Gentle Whitening Toothpaste, 75 ml","41YjBTNj8kL"),
"B073T148SZ":(7.99,"Oral-B Original Gum and Enamel Repair Toothpaste, 75ml","411PCCwLgCL"),
"B0F4DZ4S8N":(3.4,"Colgate Total Whitening Toothpaste 125ml","41PMTXEHOcL"),
"B08R9CWLY1":(2.3,"Arm & Hammer Advance White Pro Toothpaste 75ml","41fAMfZK2rL"),
"B06X9NWGBX":(11.99,"Gillette Fusion5 Men's Razor, Handle & 2 Blade Refills","411NEtUyQRL"),
"B0GF9LSZN6":(5.66,"Wilkinson Sword Hydro 5 Razor for Men, Handle Plus 1 Refill","4167QW6hgeL"),
"B000M45WKW":(2.37,"BIC 1 Sensitive Disposable Razors for Men, Pack of 20","517IZVIbcGL"),
"B0GTF6Q2GY":(27.49,"Estrid Shaver Starter Set, Women's Razor Set, 2 Replacement Blades, Wall Mount","31Q6EyiiWcL"),
"B079FFWFWT":(9.49,"Gillette Venus ComfortGlide Women's Razor with 3 Refill Cartridges","41eOMylBNPL"),
"B0DXLBZF4Q":(54.99,"Philips OneBlade Hybrid 360 Electric Shaver for Face & Body","4177kRFp5gL"),
"B0GSTRR7GS":(159.95,"GRAVFORCE Extendable Dining Table 4-6 Seater, 120-160cm, Walnut","51q+S-WfAqL"),
"B0HP9V4GZT":(179.99,"4 Seater Dining Table and Chairs Set, 120x80cm High-Gloss","5108hFAYEyL"),
"B0GSV4HHH5":(139.95,"GRAVFORCE Extendable Dining Table 4-6 Seater, 120-160cm, Natural","51pDAihzasL"),
"B0DP69GB4S":(45.99,"HOMCOM Mobile Drop Leaf Table for 4-6, Rustic Brown, 120 x 80 x 73 cm","41jS817-QCL"),
"B0BWFSBLYB":(12,"Sure Men Invisible Ice Fresh 48hr Anti-Perspirant Spray 6x 200 ml","31NzGHx79CL"),
"B0BXF4N5M9":(10.13,"Dove Women Powder Soft 48hr Anti-Perspirant Spray 6x 150 ml","41g6NKFFRQL"),
"B01B4V5RSI":(2.47,"Mitchum Men 48HR Protection Roll-On, Ice Fresh, 100 ml","310hJeeREYL"),
"B013XCGVF4":(1.6,"NIVEA MEN Black and White Original Roll-On Antiperspirant, 50 ml","31Ty6bhheCL"),
"B0DTQ8G1KZ":(14,"Wild Refillable Natural Deodorant 3 Pack of Refills","41sVHfjMNqL"),
"B01G45AY3M":(7.59,"Maybelline Fit Me Matte and Poreless Foundation, 30ml","31rHbapF50L"),
"B0193XMDCW":(9.59,"L'OREAL Paris True Match Liquid Foundation SPF 17","21nIiKk8SQL"),
"B0C7N36SRY":(7.2,"Rimmel Lasting Finish 35Hr Foundation, SPF20","31uGaOUqVJL"),
"B0GFGLQT9W":(29.62,"Estée Lauder Double Wear Stay-in-Place Foundation, 30 ml","31iFwAqdaPL"),
"B0FZCGRBM3":(8.9,"NYX Professional Makeup Foundation Make 'EM Wonder","31nr0ef6m9L"),
}
if "inject" in sys.argv:  # run after the price bot has finished, so the two don't edit data/amz-prices.json at once
    raw=open("data/amz-prices.json").read(); pr=json.loads(raw); lines=raw.split("\n",2); ind=(len(lines[1])-len(lines[1].lstrip())) if len(lines)>1 and lines[1].strip() else None; n=0
    for a,(p,t,im) in NEWP.items():
        if "asin="+a in pr: continue
        pr["asin="+a]={"p":p,"at":"2026-12-26T07:46:00.000Z","title":t,"img":f"https://m.media-amazon.com/images/I/{im}._SL500_.jpg","asin":a,"h":[["2026-12-26",p,a]]}; n+=1
    open("data/amz-prices.json","w").write(json.dumps(pr,ensure_ascii=False,indent=ind,separators=None if ind else (",",":"))+("\n" if raw.endswith("\n") else "")); print("injected",n); sys.exit()
for a,(p,t,im) in NEWP.items(): BY[a]={"p":p,"at":"2026-12-26T07:46","title":t,"asin":a}
T={a:(v["p"],v["title"]) for a,v in BY.items() if v.get("p")}
def best(slug, thing, short, picks, faqs, see, tags=("home",)):
    lead, cheap = picks[0][1], min(picks, key=lambda x: T[x[1]][0])[1]
    seo = f"Best {thing} UK: Top Picks from {P(cheap)} (Prices Checked {{{{checked}}}})"
    faqs = faqs + [("How did you choose these?", "By today's Amazon UK price, the features on each listing and how well known the model is. We haven't lab-tested them; we track the prices every morning so you can see what each one really costs.")]
    page(slug, f"Best {thing} UK: which to buy and today's prices", seo, f"The best {' '.join(w if w in ('WiFi','SD','SSDs','PCs','USB','TVs') else w[0].lower()+w[1:] for w in thing.split())} to buy in the UK, with today's Amazon prices from {P(cheap)}: our top pick, the cheapest worth having and the upgrade.", short, picks, faqs, see, tags)
g="great"; o="good"





best("best-usb-stick-uk","USB Sticks",f"the SanDisk Ultra Flair 128GB ({P('B015CH1PJU')}) is our pick: metal, small and quick. The Kingston Exodia 64GB is the cheapest here at {P('B0GYQ5Y4W5')}, and the SanDisk Dual ({P('B01EZ0X55C')}) fits phones and laptops with USB-C",
[("SanDisk Ultra Flair 128GB","B015CH1PJU","Best overall",g,"USB 3.0, reads at up to 150MB/s."),("Kingston Exodia 64GB","B0GYQ5Y4W5","Cheapest",g,"USB 3.2 Gen 1."),("SanDisk Ultra Dual 128GB","B01EZ0X55C","Best for phones",g,"USB-C at one end, normal USB at the other."),("SIMMAX 32GB, 3 pack","B07K34Z48S","Best multipack",o,"Three colours, good for school."),("Samsung USB-C 256GB","B09R2CF1K2","Fastest",o,"Reads at up to 400MB/s.")],
[("What size do I need?","32GB holds thousands of documents. For photos and films, go for 128GB or more."),("Why are some huge USB sticks so cheap?","Many are fake. A 2TB stick for a few pounds will usually lose your files once its real, smaller space is full. Stick to known brands sold by Amazon."),("Is a USB stick safe for backups?","Not as your only copy, because they're easy to lose and can fail. Keep a second copy on a drive or in the cloud."),("Which plug do I need?","USB-A is the older rectangular one. USB-C is the small oval one on newer laptops, tablets and phones.")],
[("Best micro SD card","best-micro-sd-card-uk"),("Best external hard drive","best-external-hard-drive-uk"),("Best SSD","best-ssd-uk")],("tech",))
best("best-ssd-uk","SSDs",f"the Samsung 990 1TB ({P('B0H3C6XHGK')}) is our pick for most newer PCs and laptops. For an older computer, the Crucial BX500 1TB is {P('B0CCN9NHTC')}. The cheapest here is the Kingston NV3 500GB at {P('B0DBR9RZLV')}",
[("Samsung 990 1TB (M.2 NVMe)","B0H3C6XHGK","Best overall",g,"PCIe 4.0, up to 7,150MB/s."),("Crucial BX500 1TB (2.5-inch SATA)","B0CCN9NHTC","Best for older computers",g,"Up to 540MB/s, far quicker than a hard drive."),("Kingston NV3 500GB (M.2 NVMe)","B0DBR9RZLV","Cheapest",g,"PCIe 4.0, up to 5,000MB/s."),("SanDisk Extreme Portable 1TB","B0GMWYYRQL","Best portable",g,"Plugs in by USB-C, up to 2,000MB/s, drop resistant."),("Crucial P3 Plus 1TB (M.2 NVMe)","B0BG83287J","Another option",o,"PCIe 4.0. The Samsung is usually the better buy, so compare prices.")],
[("Which type fits my computer?","Newer machines take a small M.2 NVMe stick. Older ones take a 2.5-inch SATA drive. Search your model name with 'SSD type', or check the manual, before you buy."),("Will an SSD speed up an old laptop?","Yes, more than almost any other upgrade if it still has a hard drive. It starts up and opens programs much faster."),("Do I need the fastest one?","Not for everyday use. You'd struggle to notice the difference between NVMe drives outside big file copies."),("Can I use one in a PS5?","Yes, an M.2 NVMe drive that's PCIe 4.0 with a heatsink. Sony recommends 5,500MB/s or faster.")],
[("Samsung SSD deals","samsung-ssd-deals-uk"),("Best external hard drive","best-external-hard-drive-uk"),("Best desktop PC","best-desktop-pc-uk")],("tech",))
best("best-toothpaste-uk","Toothpastes",f"Colgate Total ({P('B0G4XV27SV')} for four big tubes) is our pick for every day. For sensitive teeth, Sensodyne Gentle Whitening is {P('B000LNIRC4')}, the cheapest tube here",
[("Colgate Total Original, 4 x 125ml","B0G4XV27SV","Best overall",g,"Fluoride, big tubes."),("Sensodyne Gentle Whitening, 75ml","B000LNIRC4","Best for sensitive teeth",g,"Also the cheapest here."),("Colgate Total Whitening, 125ml","B0F4DZ4S8N","Best single big tube",g,"Lifts surface stains."),("Arm & Hammer Advance White Pro, 75ml","B08R9CWLY1","Best with baking soda",o,"Fresh, slightly salty taste."),("Oral-B Gum and Enamel Repair, 75ml","B073T148SZ","Best for gums",o,"Pricier. See a dentist if your gums bleed.")],
[("How much fluoride should toothpaste have?","The NHS says adults should use one with at least 1,350ppm fluoride. The number is on the tube."),("Do whitening toothpastes work?","They can remove surface stains from tea, coffee and smoking. They don't change the natural colour of your teeth."),("Should I rinse after brushing?","No. Spit it out and leave the rest on your teeth, or you wash the fluoride away."),("What about children?","Check the age on the tube. The NHS says children under 3 need just a smear and ages 3 to 6 a pea-sized blob.")],
[("Electric toothbrush deals","electric-toothbrush-deals-uk"),("Electric toothbrush heads","electric-toothbrush-heads-deals-uk")],("beauty",))
best("best-razor-uk","Razors",f"for men, the Wilkinson Sword Hydro 5 ({P('B0GF9LSZN6')}) is our pick for value, and for women the Gillette Venus ComfortGlide ({P('B079FFWFWT')} with three refills). Twenty BIC disposables are the cheapest here at {P('B000M45WKW')}",
[("Wilkinson Sword Hydro 5 (men's)","B0GF9LSZN6","Best for men",g,"Five blades, one refill."),("Gillette Venus ComfortGlide (women's)","B079FFWFWT","Best for women",g,"Built-in moisture bars, three refills."),("BIC 1 Sensitive, 20 pack","B000M45WKW","Cheapest",g,"Single blade, disposable."),("Gillette Fusion5","B06X9NWGBX","Closest shave",o,"Five blades, two refills."),("Estrid starter set (women's)","B0GTF6Q2GY","Best gift set",o,"Five blades, wall mount, vegan strips."),("Philips OneBlade 360","B0DXLBZF4Q","Best electric",o,"Trims, edges and shaves stubble.")],
[("How often should I change the blade?","After about five to ten shaves, or as soon as it tugs."),("How do I stop shaving rash?","Shave after a warm shower, use gel, go with the hair and don't press. A single-blade razor can help if you get ingrown hairs."),("Which costs least over a year?","Look at the price of the refills, not the handle. That's where the money goes.")],
[("Philips OneBlade deals","philips-oneblade-deals-uk"),("Electric shaver deals","electric-shaver-deals-uk")],("beauty",))
best("best-deodorant-uk","Deodorants",f"Mitchum roll-on ({P('B01B4V5RSI')}) is our pick if you sweat a lot. For sprays, six cans of Sure for Men are {P('B0BWFSBLYB')} and six of Dove for Women are {P('B0BXF4N5M9')}. The NIVEA MEN roll-on is the cheapest here at {P('B013XCGVF4')}",
[("Mitchum Men Ice Fresh roll-on, 100ml","B01B4V5RSI","Best for heavy sweating",g,"Antiperspirant, 48 hours as listed."),("Dove Powder Soft (women's), 6 x 150ml","B0BXF4N5M9","Best spray for women",g,"Antiperspirant, 48 hours as listed."),("Sure Invisible Ice (men's), 6 x 200ml","B0BWFSBLYB","Best spray for men",g,"Made to leave fewer marks."),("NIVEA MEN Black and White roll-on, 50ml","B013XCGVF4","Cheapest",g,"Made to leave fewer stains."),("Wild natural refills, 3 pack","B0DTQ8G1KZ","Best refillable",o,"Aluminium free. You need the Wild case.")],
[("Deodorant or antiperspirant?","Deodorant covers smell. Antiperspirant also cuts down sweat. If you want to stay dry, look for 'antiperspirant' on the label."),("When should I put antiperspirant on?","At night on dry skin works best, because you sweat less while you sleep."),("Is aluminium in deodorant harmful?","Cancer Research UK says there's no good evidence that deodorants cause cancer."),("What if I sweat far more than normal?","Speak to a pharmacist or GP, who can suggest stronger treatments.")],
[("Aftershave deals","aftershave-deals-uk"),("Perfume deals","perfume-deals-uk")],("beauty",))
best("best-foundation-uk","Foundations",f"Maybelline Fit Me Matte and Poreless ({P('B01G45AY3M')}) is our pick for normal to oily skin. L'Oréal True Match ({P('B0193XMDCW')}) is better if you want a natural finish, and Estée Lauder Double Wear is {P('B0GFGLQT9W')}. Prices change with the shade",
[("Maybelline Fit Me Matte and Poreless","B01G45AY3M","Best overall",g,"Medium coverage, matte."),("L'Oréal Paris True Match","B0193XMDCW","Best natural finish",g,"With hyaluronic acid, lots of shades."),("Rimmel Lasting Finish 35Hr","B0C7N36SRY","Cheapest full coverage",g,"SPF20."),("NYX Make 'Em Wonder","B0FZCGRBM3","Best soft matte",o,"Up to 24 hours as listed."),("Estée Lauder Double Wear","B0GFGLQT9W","Best long wear",o,"Up to 36 hours as listed.")],
[("How do I find my shade?","Test it on your jawline in daylight and pick the one that disappears. If you're between two, choose the lighter one in winter."),("Matte or dewy?","Matte suits oily skin. Dewy or hydrating suits dry skin."),("Is the SPF in foundation enough?","No. You'd need far more than you'd ever wear, so put sun cream on first."),("How long does it keep once opened?","Look for the little open jar symbol. It's usually 12 to 24 months.")],
[("Best moisturiser","best-moisturiser-uk"),("Best shampoo","best-shampoo-uk")],("beauty",))
best("best-dining-table-uk","Dining Tables",f"the GRAVFORCE extendable table ({P('B0GSV4HHH5')}) is our pick for most homes: 120cm day to day and 160cm for guests. The HOMCOM drop-leaf is the cheapest here at {P('B0DP69GB4S')}, and a set with four chairs is {P('B0HP9V4GZT')}",
[("GRAVFORCE extendable, natural","B0GSV4HHH5","Best overall",g,"120 to 160cm, seats 4 to 6."),("HOMCOM drop-leaf on wheels","B0DP69GB4S","Cheapest, and best for small rooms",g,"Folds away, 120 x 80cm open."),("Table with four chairs, high gloss","B0HP9V4GZT","Best set",o,"120 x 80cm. Needs building."),("GRAVFORCE extendable, walnut","B0GSTRR7GS","Same table, darker",o,"120 to 160cm.")],
[("What size table do I need?","Allow about 60cm of table edge for each person. 120cm seats four and 160cm seats six."),("How much space should I leave round it?","About 90cm on each side, so people can pull out a chair and walk behind."),("Are chairs included?","Only when the listing says so. Check the photos and the 'what's in the box' list.")],
[("Best sofa","best-sofa-uk"),("Best chest of drawers","best-chest-of-drawers-uk"),("Best desk","best-desk-uk")])
for s in NEW:
    f=f"content/posts/guide-{s}.json"; q=json.load(open(f)); q["date"]=q["updated"]="2026-12-26"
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
