# 11 Dec 2026 (generator copied from 1210): pages for today's hot topics (Google autocomplete UK: secret santa for men/work, best gifts for 1/2 year olds,
# 6 year old girl; ChatGPT landing on Apple Watch). Prices are live tokens {{p:ASIN}} so text stays in step with the cards.
import json
T="Amazon price refreshed every morning."
A=lambda a:f"https://www.amazon.co.uk/dp/{a}"
def page(slug,title,seo,desc,short,buy,faqs,see,deals,tags=("christmas",)):
    ds=[{"name":n,"retailer":"Amazon","price":p,"url":A(a),"verdict":v,"verdictLevel":l,"note":f"{note} {T}"} for (n,a,p,v,l,note) in deals]
    body="## Which to buy\n\n"+"\n".join(f"- {b}" for b in buy)+"\n\n"+"\n\n".join(f"### {q}\n\n{a}" for q,a in faqs)+"\n\nSee also: "+", ".join(f"[{t}](/guides/{s}/)" for t,s in see)+"."
    p={"type":"guide","date":"2026-12-11","updated":"2026-12-11","slug":slug,"tags":list(tags),"title":title,"seoTitle":seo,"description":desc,
       "intro":f"**Short answer (checked {{{{checked}}}}): {short}**\n\nAmazon prices on each card refresh every morning.","body":body,"deals":ds}
    json.dump(p,open(f"content/posts/guide-{slug}.json","w"),indent=2,ensure_ascii=False)
P=lambda a:"{{p:"+a+"}}"


K=("christmas","kids")
C={
"lego_mc":("LEGO Minecraft Chicken Farm 21585","B0FPXDBPSZ",13.49),
"lego_hp":("LEGO Harry Potter Flying Ford Anglia 76424","B0CFW21MG7",8.99),
"lego_tech":("LEGO Technic 1966 Ford GT40 MKII 42223","B0FPXDNT2N",44.74),
"lego_fr":("LEGO Friends Creative Flower Shop 42693","B0FPXFGX19",18.74),
"lego_flow":("LEGO Botanicals Wildflower Bouquet 10313","B00BLHX6J8",37.99),
"etb":("Pokémon TCG 30th Celebration Elite Trainer Box","B0H8SV3WJ8",44.99),
"poke":("Pokémon TCG booster pack bundle","B0BZZ8ZNQ8",12.99),
"bey":("Beyblade X Sneak Attack battle set with stadium","B0G7KXGVSR",29.99),
"rubik":("Rubik's Cube, the original 3x3","B092W8MTSV",9.99),
"gpswatch":("Kids 4G GPS smart watch with video call","B0HHMVGV22",49.99),
"kidtab":("Amazon Kids Tablet 8 (newest gen, ages 6+)","B0FL9S3163",124.99),
"skate":("Xootz 17-inch mini skateboard","B0C2YT25QH",11.39),
"hover":("6.5-inch hoverboard with Bluetooth speaker","B0DQ7H881Y",119.51),
"nerfpro":("Nerf Pro Torrent dart blaster","B0CSLN9Y74",66.51),
"fc26":("EA Sports FC 26 (PS5)","B0FGKC8PKQ",32.47),
"instax":("instax mini 12 instant camera","B0BV6JGPTG",68.98),
"squish":("Squishmallows Christmas 5-inch 4-pack","B0G26R6JV9",16.99),
"hairgem":("Hair gem stamper kit","B0DZCHHLVQ",13.99),
"makeup":("Kids washable make-up set with mirror","B0HKFR5YL3",11.19),
"jlab":("JLab Pop Party mini Bluetooth speaker","B0F39HFT56",14.99),
"mic":("Wireless Bluetooth karaoke microphone","B08CRHB6NM",12.74),
"hpbooks":("Harry Potter paperback box set 1–7","1546172882",55.59),
"diamond":("Diamond painting kits, 9 pack","B0DCY8ZHLC",19.99),
"sew":("Sew Amazing kids' sewing machine kit","B086QW7GBN",26.99),
"skates":("Nattork adjustable kids' roller skates","B0DCFYS8PF",32.29),
"owala":("Owala FreeSip insulated bottle","B0FJN3BTPV",31.99),
"stanley":("Stanley Quencher H2.0 1.18L tumbler","B0F8C5XZLK",31.5),
"jbl":("JBL GO 4 Bluetooth speaker","B0CX5BN16V",29.99),
"teenskin":("Sakura teen skincare set, 5 pieces","B0BS3HCJB1",12.59),
"bathbomb":("Bath bombs gift set, 12 pieces","B08G57M582",8.49),
"echospot":("Amazon Echo Spot smart alarm clock","B0C2GGRBZR",44.99),
"whisky":("Whisiskey whisky glass gift set","B0BVX2VC5H",16.99),
"beer":("Hobsons craft beer gift set, 6 x 500ml","B0924NJTVN",21.33),
"bbq":("Grilliance 30-piece BBQ tool set","B09QXFVQTR",18.98),
"carvac":("Cordless handheld car vacuum","B0HDB8BFQK",23.79),
"beanie":("Bluetooth beanie hat","B07RRW9XC4",19.91),
"slipm":("VeraCosy men's corduroy slippers","B0DK572TD6",11.99),
"jomalone":("Jo Malone Myrrh & Tonka candle","B0CSHGTJVQ",50.71),
"sdj":("Sol de Janeiro Livin' A Vida Cheirosa mist set","B0HJB76L94",39),
"sisgift":("Funny 'sister' gift set, 4 pieces","B0HHR3J58F",7.99),
"brogift":("Funny 'brother' coaster","B0HCN6QFYX",5.99),
"firetv":("Amazon Fire TV Stick 4K Plus","B0F7ZFCZNL",39.99),
"airpods":("Apple AirPods 4 with ANC","B0DGHYDYJL",129),
"kindle":("Kindle Paperwhite (2024)","B0CFPWLGF2",199.99),
"walkie":("Kids walkie talkies, rechargeable 2-pack","B0CH9NS2VH",22.99),
"drone":("Q1 mini drone with camera (8–12)","B0F3JBCF7L",38.24),
"goal":("Pop-up kids football goal","B0DT6CBGXD",29.99),
"slime":("iKidiki slime making kit","B0D8PRL2BR",16.99),
"science":("50+ science experiments kit","B0BHLHQ91M",14.99),
"bracelet":("Bracelet making kit, 66 pieces","B0BN2SLWY1",13.98),
"diary":("Password diary with lock","B0D8PNCR9F",24.99),
"nail":("Tacobear kids' nail art kit","B0D97VQ7MJ",29.99),
"kidizoom":("VTech KidiZoom Smart Watch MAX","B0C6Q8CV8V",37.49),
"lipbalm":("Lip balm making kit (8+)","B0967XW5XX",13.29),
"spaset":("Sanctuary Spa Signature Treats set","B0CW1W968T",15),
"hotchoc":("Hotel Chocolat Selectors Collection","B0HGYMSZ9X",24.97),
}
def cards(spec):
  out=[]
  for k,label,verdict,note in spec:
    n,a,p=C[k]; out.append((n,a,p,label,verdict,note))
  return out
def kid(slug,who,age,seo,picks,lead,faqs,see,tags=K):
  names=", ".join(C[k][0].split(" (")[0] for k,*_ in picks[:6])
  t=f"Gifts for {age} year old {who} UK 2026"
  page(slug,t,seo,f"Gifts for {age} year old {who} on Amazon UK: {names}. Prices checked every morning.",lead(P),
    [f"**{l}:** {C[k][0]}." for k,l,_,_ in picks],faqs,see,cards(picks),tags)
kid("gifts-for-7-year-old-girls-uk","girls",7,"Best Gifts for 7 Year Old Girls UK 2026: 8 Ideas She'll Love (Prices Checked Today)",
 [("hairgem","Hair fun","great","Gem stamper for hair."),("bracelet","Crafty","great","Charms in a gift box."),("squish","Cuddly","good","Four Christmas mini Squishmallows."),("lego_fr","Builder","good","7+ build."),("makeup","Pretend pamper","good","Washable."),("slime","Messy fun","good","Everything included."),("mic","Singer","good","Bluetooth karaoke mic."),("kidizoom","Big gift","great","Camera and games, no SIM.")],
 lambda P:f"top picks for a 7 year old girl are a hair gem stamper kit ({P('B0DZCHHLVQ')}), a bracelet making kit ({P('B0BN2SLWY1')}) or LEGO Friends ({P('B0FPXFGX19')}); the big gift is a VTech KidiZoom smartwatch ({P('B0C6Q8CV8V')}).",
 [("What do 7 year old girls want for Christmas 2026?","Craft and beauty kits, Squishmallows, LEGO Friends and a first smartwatch top most lists.")],
 [("best gifts for 7 year olds","best-gifts-for-7-year-olds-2026"),("gifts for 8 year old girls","gifts-for-8-year-old-girls-uk"),("best gifts for 6 year old girls","best-gifts-for-6-year-old-girls-2026")])
kid("gifts-for-8-year-old-boys-uk","boys",8,"Best Gifts for 8 Year Old Boys UK 2026: 8 Ideas He'll Love (Prices Checked Today)",
 [("bey","Battle toy","great","Stadium plus two tops."),("lego_mc","Minecraft fan","great","Small 7+ build."),("poke","Pokémon fan","good","Includes an ultra rare."),("drone","Gadget","good","Designed for 8–12."),("walkie","Outdoors","great","Long range."),("skate","Active","good","17-inch mini board."),("rubik","Under £10","good","The original 3x3."),("kidtab","Big gift","great","Kids tablet with parental controls.")],
 lambda P:f"the hottest gift for an 8 year old boy this year is Beyblade X ({P('B0G7KXGVSR')}); under £15, LEGO Minecraft is {P('B0FPXDBPSZ')} and a Pokémon bundle {P('B0BZZ8ZNQ8')}; the big gift is the Amazon Kids Tablet 8 ({P('B0FL9S3163')}).",
 [("What do 8 year old boys want for Christmas 2026?","Beyblade X, Pokémon cards, LEGO Minecraft and a first tablet or drone."),("Is Beyblade X good for 8 year olds?","Yes, it's aimed at 8+ and the battle set includes the stadium.")],
 [("best toys for 8 year olds","best-toys-for-8-year-olds-2026"),("gifts for 8 year old girls","gifts-for-8-year-old-girls-uk"),("gifts for 10 year old boys","gifts-for-10-year-old-boys-uk")])
kid("gifts-for-8-year-old-girls-uk","girls",8,"Best Gifts for 8 Year Old Girls UK 2026: 8 Ideas She'll Love (Prices Checked Today)",
 [("sew","Maker","great","Real sewing machine kit."),("skates","Active","good","Adjustable to 4 sizes."),("diamond","Crafty","good","9 diamond art kits."),("lipbalm","Pamper","good","Make three balms."),("squish","Cuddly","good","Christmas 4-pack."),("lego_fr","Builder","good","7+ build."),("jlab","Music","good","Tiny Bluetooth speaker."),("instax","Big gift","great","Prints photos instantly.")],
 lambda P:f"top gifts for an 8 year old girl are a kids' sewing machine kit ({P('B086QW7GBN')}), roller skates ({P('B0DCFYS8PF')}) or a lip balm making kit ({P('B0967XW5XX')}); the big gift is an Instax Mini 12 ({P('B0BV6JGPTG')}).",
 [("What do 8 year old girls want for Christmas 2026?","Make-it-yourself kits (sewing, lip balm, diamond art), roller skates, Squishmallows and an instant camera.")],
 [("best toys for 8 year olds","best-toys-for-8-year-olds-2026"),("gifts for 7 year old girls","gifts-for-7-year-old-girls-uk"),("gifts for 10 year old girls","gifts-for-10-year-old-girls-uk")])
kid("gifts-for-9-year-old-boys-uk","boys",9,"Best Gifts for 9 Year Old Boys UK 2026: 8 Ideas (Prices Checked Today)",
 [("etb","Pokémon fan","good","30th celebration ETB."),("bey","Battle toy","great","Stadium included."),("fc26","Football gamer","good","PS5 disc."),("goal","Football mad","good","Pop-up garden goal."),("drone","Gadget","good","Camera drone 8–12."),("lego_hp","Under £10","great","Harry Potter Ford Anglia."),("gpswatch","Big gift","good","GPS watch with video call."),("nerfpro","Nerf fan","good","Pro blaster, 150 FPS.")],
 lambda P:f"the most-wanted gifts for a 9 year old boy are a Pokémon Elite Trainer Box ({P('B0H8SV3WJ8')}), Beyblade X ({P('B0G7KXGVSR')}) and EA FC 26 ({P('B0FGKC8PKQ')}); under £10, LEGO Harry Potter Flying Ford Anglia is {P('B0CFW21MG7')}.",
 [("What do 9 year old boys want for Christmas 2026?","Pokémon, Beyblade X, EA FC 26 and football kit, plus a first GPS watch for walking to school."),("Is the Nerf Pro OK at 9?","Nerf Pro is rated 14+; pick it only for older 9 year olds with supervision, otherwise go for Elite 2.0.")],
 [("gifts for 8 year old boys","gifts-for-8-year-old-boys-uk"),("gifts for 10 year old boys","gifts-for-10-year-old-boys-uk"),("gifts for 9 year old girls","gifts-for-9-year-old-girls-uk")])
kid("gifts-for-9-year-old-girls-uk","girls",9,"Best Gifts for 9 Year Old Girls UK 2026: 8 Ideas (Prices Checked Today)",
 [("instax","Big gift","great","Instant camera."),("diary","Secrets","good","Password lock."),("nail","Pamper","good","Peel-off polish."),("sew","Maker","great","Sewing machine kit."),("skates","Active","good","Adjustable."),("hpbooks","Reader","great","All seven books."),("jlab","Music","good","Mini speaker."),("bathbomb","Under £10","good","12 bath bombs.")],
 lambda P:f"the big gift for a 9 year old girl is an Instax Mini 12 ({P('B0BV6JGPTG')}); for readers, the Harry Potter box set is {P('1546172882')}; under £25, a password diary is {P('B0D8PNCR9F')}.",
 [("What do 9 year old girls want for Christmas 2026?","Instant cameras, diaries, pamper and craft kits, roller skates and book box sets.")],
 [("gifts for 8 year old girls","gifts-for-8-year-old-girls-uk"),("gifts for 10 year old girls","gifts-for-10-year-old-girls-uk"),("gifts for 9 year old boys","gifts-for-9-year-old-boys-uk")])
kid("gifts-for-12-year-old-boys-uk","boys",12,"Best Gifts for 12 Year Old Boys UK 2026: 8 Ideas (Prices Checked Today)",
 [("fc26","Gamer","great","EA Sports FC 26 PS5."),("lego_tech","Builder","great","Technic GT40."),("jbl","Music","great","JBL GO 4."),("hover","Big gift","good","Hoverboard with speaker."),("nerfpro","Nerf fan","good","Pro blaster (14+ rated)."),("etb","Pokémon collector","good","30th ETB."),("stanley","Trendy","good","Stanley Quencher."),("rubik","Under £10","good","Speed-cube starter.")],
 lambda P:f"top gifts for a 12 year old boy are EA Sports FC 26 ({P('B0FGKC8PKQ')}), LEGO Technic Ford GT40 ({P('B0FPXDNT2N')}) and a JBL GO 4 speaker ({P('B0CX5BN16V')}); the big gift is a hoverboard ({P('B0DQ7H881Y')}).",
 [("What do 12 year old boys want for Christmas 2026?","Games (FC 26), LEGO Technic, a Bluetooth speaker and trendy kit like a Stanley cup.")],
 [("gifts for teenage boys","gifts-for-teenage-boys-2026"),("gifts for 10 year old boys","gifts-for-10-year-old-boys-uk"),("gifts for 12 year old girls","gifts-for-12-year-old-girls-uk")])
kid("gifts-for-12-year-old-girls-uk","girls",12,"Best Gifts for 12 Year Old Girls UK 2026: 8 Ideas (Prices Checked Today)",
 [("stanley","Trendy","great","Stanley Quencher 1.18L."),("owala","Trendy","good","Owala FreeSip."),("teenskin","Skincare","good","Gentle 5-piece set."),("instax","Big gift","great","Instant camera."),("jbl","Music","great","JBL GO 4."),("lego_flow","Builder","good","Botanicals bouquet."),("diamond","Crafty","good","Diamond art kits."),("bathbomb","Under £10","good","12 bath bombs.")],
 lambda P:f"the most-wanted gifts for a 12 year old girl are a Stanley Quencher ({P('B0F8C5XZLK')}) or Owala bottle ({P('B0FJN3BTPV')}), a teen skincare set ({P('B0BS3HCJB1')}) and an Instax Mini 12 ({P('B0BV6JGPTG')}).",
 [("What do 12 year old girls want for Christmas 2026?","Stanley and Owala bottles, gentle skincare, instant cameras and LEGO flowers.")],
 [("gifts for teenage girls","gifts-for-teenage-girls-2026"),("gifts for 10 year old girls","gifts-for-10-year-old-girls-uk"),("gifts for 12 year old boys","gifts-for-12-year-old-boys-uk")])
G=("christmas",)
kid("christmas-gifts-for-uncle-uk","",0,"",[],None,[],[]) if False else None
page("christmas-gifts-for-uncle-uk","Christmas gifts for your uncle UK 2026",
 "Christmas Gifts for Uncles UK 2026: 7 Ideas He'll Use (Prices Checked Today)",
 "Christmas gifts for an uncle on Amazon UK: whisky glass set, craft beer gift set, BBQ tool set, cordless car vacuum, Bluetooth beanie, slippers, Fire TV Stick 4K Plus. Prices checked every morning.",
 f"the safest gift for an uncle is a whisky glass set ({P('B0BVX2VC5H')}) or a craft beer gift set ({P('B0924NJTVN')}); for gadget fans, a Fire TV Stick 4K Plus is {P('B0F7ZFCZNL')}.",
 [f"**{l}:** {C[k][0]}." for k,l in [("whisky","Whisky drinker"),("beer","Beer fan"),("bbq","BBQ king"),("carvac","Car proud"),("beanie","Dog walker"),("slipm","Cosy"),("firetv","Telly fan")]],
 [("What do you buy an uncle for Christmas?","Something for his hobby: a drink he likes, BBQ or car kit, or a streaming stick."),("How much should I spend on an uncle?","£15–£40 is typical.")],
 [("Christmas gifts for men","christmas-gifts-for-men-2026"),("Christmas gifts for your aunt","christmas-gifts-for-aunt-uk"),("gifts for brother","christmas-gifts-for-brother-uk")],
 cards([("whisky","Whisky","great","Glasses plus stones."),("beer","Beer","good","6 craft beers."),("bbq","BBQ","good","30 pieces in a case."),("carvac","Car","good","Cordless."),("beanie","Walker","good","Headphones in a hat."),("slipm","Cosy","good","Corduroy slip-ons."),("firetv","Telly","great","4K streaming.")]),G)
page("christmas-gifts-for-brother-uk","Christmas gifts for your brother UK 2026",
 "Christmas Gifts for Brother UK 2026: 8 Ideas from £6 (Prices Checked Today)",
 "Christmas gifts for a brother on Amazon UK: JBL GO 4, EA FC 26, Fire TV Stick 4K Plus, LEGO Technic, whisky glasses, Bluetooth beanie, funny brother coaster. Prices checked every morning.",
 f"good gifts for a brother are a JBL GO 4 speaker ({P('B0CX5BN16V')}), EA Sports FC 26 ({P('B0FGKC8PKQ')}) or LEGO Technic ({P('B0FPXDNT2N')}); as a stocking joke, a funny 'brother' coaster is {P('B0HCN6QFYX')}.",
 [f"**{l}:** {C[k][0]}." for k,l in [("jbl","Music"),("fc26","Gamer"),("lego_tech","Builder"),("firetv","Telly"),("whisky","Drinks"),("beanie","Outdoors"),("brogift","Joke gift")]],
 [("What should I get my brother for Christmas?","Match his hobby: games, music, LEGO or drinks; add a jokey brother gift for the stocking.")],
 [("Christmas gifts for men","christmas-gifts-for-men-2026"),("Christmas gifts for sister","christmas-gifts-for-sister-uk"),("gifts for teenage boys","gifts-for-teenage-boys-2026")],
 cards([("jbl","Music","great","Pocket speaker."),("fc26","Gamer","good","PS5 disc."),("lego_tech","Builder","great","Ford GT40."),("firetv","Telly","great","4K Plus."),("whisky","Drinks","good","Glass set."),("beanie","Outdoors","good","Bluetooth hat."),("airpods","Big gift","good","AirPods 4 ANC."),("brogift","Joke","good","Funny coaster.")]),G)
page("christmas-gifts-for-sister-uk","Christmas gifts for your sister UK 2026",
 "Christmas Gifts for Sister UK 2026: 8 Ideas She'll Love (Prices Checked Today)",
 "Christmas gifts for a sister on Amazon UK: Sol de Janeiro mist set, Jo Malone candle, Stanley Quencher, Owala bottle, Hotel Chocolat, Sanctuary Spa, Kindle Paperwhite, funny sister gift set. Prices checked every morning.",
 f"the gifts sisters ask for most are a Sol de Janeiro mist set ({P('B0HJB76L94')}), a Stanley Quencher ({P('B0F8C5XZLK')}) or a Jo Malone candle ({P('B0CSHGTJVQ')}); under £25, Hotel Chocolat Selectors is {P('B0HGYMSZ9X')}.",
 [f"**{l}:** {C[k][0]}." for k,l in [("sdj","Smells amazing"),("jomalone","Treat"),("stanley","Trendy"),("owala","Trendy alt"),("hotchoc","Chocolate"),("spaset","Pamper"),("kindle","Reader"),("sisgift","Joke gift")]],
 [("What should I get my sister for Christmas?","Fragrance (Sol de Janeiro), a nice candle, a Stanley or Owala bottle, or a Kindle if she reads.")],
 [("Christmas gifts for women","christmas-gifts-for-women-2026"),("Christmas gifts for brother","christmas-gifts-for-brother-uk"),("Christmas gifts for her under £50","christmas-gifts-for-her-under-50")],
 cards([("sdj","Fragrance","great","Limited-edition mist set."),("jomalone","Treat","good","Myrrh & Tonka."),("stanley","Trendy","great","1.18L Quencher."),("owala","Trendy","good","FreeSip."),("hotchoc","Chocolate","great","Selectors box."),("spaset","Pamper","good","Vegan set."),("kindle","Reader","great","Paperwhite."),("sisgift","Joke","good","Funny sister set.")]),G)
