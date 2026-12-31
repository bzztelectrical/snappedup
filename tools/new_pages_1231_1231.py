# 31 Dec 12:31: three gaps from the demand board (data/demand.json): rose in early January last year and we had no page.
exec(open("tools/_hdr1218b.py").read())
g,o="great","good"
def cat(slug,name,low,short,after,picks,faqs,see,tags):
    page(slug,f"{name} deals UK: today's best prices and which to buy",f"{name} Deals UK: From {P(low)} Today (Checked {{{{checked}}}})",f"{name} deals on Amazon UK, checked {{{{checked}}}}: which to buy, from {P(low)}.",short,picks,faqs,see,tags)
    f=f"content/posts/guide-{slug}.json"; d=json.load(open(f)); d["intro"]=f"**Short answer (checked {{{{checked}}}}): {short}**\n\n{after}"; json.dump(d,open(f,"w"),indent=2,ensure_ascii=False)
SZ="Prices differ by size and colour, so pick your size on Amazon to see yours."
cat("action-camera-deals-uk","Action camera","B01HPXH29Q",
f"the best action camera deal for most people is the DJI Osmo Action 5 Pro at {P('B0DS2DF5S5')} on Amazon UK. It films in 4K, does well in low light and lasts up to 4 hours a charge, as listed. For a cheap first camera, the AKASO EK7000 is {P('B01HPXH29Q')}.",
f"Want a GoPro? The HERO13 Black is {P('B0DCQVQDQ7')} from a marketplace seller on Amazon today. [Wex](https://www.wexphotovideo.com/blog/features/best-compact-camera-buying-guide-2015-which-is-best/) listed it at £329 when we checked on 31 December 2026, so compare before you buy.",
[("DJI Osmo Action 5 Pro Essential Combo","B0DS2DF5S5","Best for most people",g,"4K video and a big sensor for low light. Sold by Amazon."),
("AKASO EK7000","B01HPXH29Q","Best cheap one",g,"4K at 30 frames a second. Fine for holidays, less good in the dark."),
("DJI Osmo Action 6 Standard Combo","B0FM3X3DW5","Best newest model",o,"8K video and a bigger sensor than the 5 Pro."),
("Insta360 GO 3S motorcycle helmet bundle","B0GSRBJYR4","Best tiny one",o,"Small enough to wear or fit in a helmet."),
("Insta360 X5 Essentials Bundle","B0DZCC9383","Best 360 camera",o,"Films all around you, so you choose the angle later."),
("GoPro HERO13 Black","B0DCQVQDQ7","Compare other shops first",o,"5.3K video and swappable lenses. Sold by a marketplace seller today.")],
[("Is GoPro still the best action camera?","It's one of the best, but not always the best value. Reviewers at [Engadget](https://engadget.com/cameras/best-action-camera-130017459.html) rate the HERO13 top overall and the Osmo Action 5 Pro better in low light."),
("Do I need 8K video?","No, for most people. 4K looks sharp on any home TV, and the files are much smaller."),
("What else do I need to buy?","A microSD card, and a mount for your helmet, bike or chest. Check which card speed the maker recommends.")],
[("GoPro deals","gopro-deals-uk"),("Camera deals","camera-deals-uk"),("DJI Mini 4K vs Mini 4 Pro","dji-mini-4k-vs-mini-4-pro-uk")],("tech",))
cat("winter-gloves-deals-uk","Winter glove","B0BS6YR9YT",
f"the best winter gloves for everyday use are The North Face Etip at {P('B09TPTTDP1')} on Amazon UK, because you can use your phone with them on. For rain and cycling, get the waterproof Sealskinz Harling at {P('B0DD48K1X9')}. The cheapest warm pair here is Bonnin's Thinsulate-lined gloves at {P('B0BS6YR9YT')}.",
SZ+" For snow and skiing, choose gloves that say waterproof, not water-resistant.",
[("The North Face Etip gloves","B09TPTTDP1","Best for every day",g,"Works with a phone screen. For cold, dry days."),
("Sealskinz Harling waterproof gloves","B0DD48K1X9","Best for rain and cycling",g,"Waterproof, and made for cycling."),
("Bonnin men's Thinsulate-lined gloves","B0BS6YR9YT","Best cheap warm pair",g,"Lined with 3M Thinsulate for warmth."),
("ATERCEL waterproof ski gloves","B0CB2R3YD6","Best for snow",g,"Waterproof and Thinsulate-lined, and they work with a phone, as listed."),
("Karrimor thermal gloves","B0C4SXHFYS","Best for walking",o,"Light, with a printed grip."),
("Youtelit rechargeable heated gloves","B0H1W2D8MT","Best if your hands get very cold",o,"Three heat settings, as listed. From a small brand, so check recent reviews."),
("The North Face Montana mitts","B0FXW2HH7H","Best for bitter cold",o,"Mitts are warmer than gloves. Insulated and waterproof.")],
[("Which gloves are warmest?","Mitts, because your fingers share their heat. Next are thick gloves with a lining such as Thinsulate."),
("What size gloves do I need?","Measure around your palm, without the thumb, and use the brand's size chart. Tight gloves feel colder."),
("Are heated gloves worth it?","For long spells outside, such as fishing or dog walking, they can be. Charge them the night before.")],
[("Snow essentials","snow-essentials-uk"),("Snow boot deals","snow-boots-deals-uk"),("Best winter jackets","best-winter-jacket-uk"),("Walking boots","best-walking-boots-uk")],("winter",))
cat("snow-boots-deals-uk","Snow boot","B0GL88KQJN",
f"for women, the best-value snow boots are the Mountain Warehouse Ohio at {P('B08TW43N3Y')} on Amazon UK, and the Columbia Minx Shorty IV at {P('B0CLWCXSFF')} are the better pair for regular use. For men, the Columbia Bugaboot III are {P('B0CLWFSS6C')}. For children, Trespass Luca boots are {P('B0GL88KQJN')}.",
SZ+" Only need boots for a few days of snow a year? Buy a cheap pair, or put ice grips on the boots you have.",
[("Mountain Warehouse Ohio women's snow boots","B08TW43N3Y","Best value for women",g,"A simple snow boot from a UK outdoor shop."),
("Columbia Minx Shorty IV women's snow boots","B0CLWCXSFF","Best for women",g,"A short boot from a big outdoor brand."),
("Columbia Bugaboot III men's snow boots","B0CLWFSS6C","Best for men",g,"Waterproof, and made for snow."),
("Trespass Luca kids' snow boots","B0GL88KQJN","Best for children",g,"Cheap enough for one winter's wear."),
("Sorel Joan of Arctic women's snow boots","B07KJZ8ZSW","Best tall boots",o,"Tall and waterproof."),
("Hanani men's fur-lined winter boots","B0GXVFL8TR","Best cheap pair for men",o,"Waterproof with a warm lining, as listed. From a small brand, so check recent reviews."),
("Muck Boot Arctic Sport II ankle boots","B09ZMKK6WR","Best for mud and slush",o,"Fleece-lined, waterproof and easy to pull on.")],
[("What's the difference between snow boots and walking boots?","Snow boots are warmer and simpler to pull on. Walking boots support your ankles better on long or rocky walks."),
("Should snow boots be a size bigger?","Try your normal size first with thick socks on. Go up half a size if your toes feel squashed."),
("Do snow boots stop you slipping on ice?","They help on snow, but no rubber sole grips well on sheet ice. For ice, use clip-on grips.")],
[("Snow essentials","snow-essentials-uk"),("Winter glove deals","winter-gloves-deals-uk"),("Best walking boots","best-walking-boots-uk"),("Best winter jackets","best-winter-jacket-uk")],("winter",))
for s,t in [("gopro-deals-uk","**Not set on GoPro?** See [action camera deals](/guides/action-camera-deals-uk/) from DJI, Insta360 and AKASO."),("camera-deals-uk","**Filming sport or holidays?** See [action camera deals](/guides/action-camera-deals-uk/)."),("snow-essentials-uk","**Keep warm too:** [winter gloves](/guides/winter-gloves-deals-uk/) and [snow boots](/guides/snow-boots-deals-uk/)."),("best-walking-boots-uk","**Expecting snow?** See [snow boot deals](/guides/snow-boots-deals-uk/) and [winter gloves](/guides/winter-gloves-deals-uk/)."),("best-winter-jacket-uk","**Finish the outfit:** [winter gloves](/guides/winter-gloves-deals-uk/) and [snow boots](/guides/snow-boots-deals-uk/).")]:
    f=f"content/posts/guide-{s}.json"; d=json.load(open(f)); b=d["body"]; i=b.rfind("See also:"); d["body"]=b[:i]+t+"\n\n"+b[i:] if i>0 else b+"\n\n"+t; json.dump(d,open(f,"w"),indent=2,ensure_ascii=False)
x=json.load(open("data/demand.json"))
for r in x["terms"]:
    q={"snow boots":"snow-boots-deals-uk","winter gloves":"winter-gloves-deals-uk","action camera":"action-camera-deals-uk"}.get(r["term"])
    if q: r["page"]=q; r["status"]="TO TEST"
json.dump(x,open("data/demand.json","w"),ensure_ascii=False,indent=1); print(NEW)
