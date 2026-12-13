# 13 Dec 2026 (generator copied from 1212): pages for today's hot topics (Google autocomplete UK: secret santa for men/work, best gifts for 1/2 year olds,
# 6 year old girl; ChatGPT landing on Apple Watch). Prices are live tokens {{p:ASIN}} so text stays in step with the cards.
import json
T="Amazon price refreshed every morning."
A=lambda a:f"https://www.amazon.co.uk/dp/{a}"
def page(slug,title,seo,desc,short,buy,faqs,see,deals,tags=("christmas",)):
    ds=[{"name":n,"retailer":"Amazon","price":p,"url":A(a),"verdict":v,"verdictLevel":l,"note":f"{note} {T}"} for (n,a,p,v,l,note) in deals]
    body="## Which to buy\n\n"+"\n".join(f"- {b}" for b in buy)+"\n\n"+"\n\n".join(f"### {q}\n\n{a}" for q,a in faqs)+"\n\nSee also: "+", ".join(f"[{t}](/guides/{s}/)" for t,s in see)+"."
    p={"type":"guide","date":"2026-12-13","updated":"2026-12-13","slug":slug,"tags":list(tags),"title":title,"seoTitle":seo,"description":desc,
       "intro":f"**Short answer (checked {{{{checked}}}}): {short}**\n\nAmazon prices on each card refresh every morning.","body":body,"deals":ds}
    json.dump(p,open(f"content/posts/guide-{slug}.json","w"),indent=2,ensure_ascii=False)
P=lambda a:"{{p:"+a+"}}"


C={
"ipad":("Apple iPad 11-inch (A16, 128GB, Wi-Fi)","B0DZ77X9FQ",412.97),
"air":("Apple iPad Air 11-inch (M4, 128GB, Wi-Fi)","B0GQVR53CK",669),
"mini":("Apple iPad mini (A17 Pro, 128GB, Wi-Fi)","B0FH2X4BHH",409.01),
"a9":("Samsung Galaxy Tab A9+ (64GB)","B0FBX6FDL6",167.99),
"s10p":("Samsung Galaxy Tab S10+ (256GB)","B0DDQK87TM",529),
"pusbc":("Apple Pencil (USB-C)","B0CL7DZXB2",59),
"ppro":("Apple Pencil Pro","B0D3J7CKFR",99),
"kpw":("Kindle Paperwhite (16GB, 2024)","B0CFPWLGF2",199.99),
"ksig":("Kindle Paperwhite Signature Edition (32GB)","B0GV6CHW6V",229.99),
"kbase":("Kindle (16GB, 2024)","B0CP31T5M6",134.99),
"fhd":("Fire TV Stick HD (newest gen)","B0DJGCX6Q2",19.99),
"f4k":("Fire TV Stick 4K Plus","B0F7ZFCZNL",39.99),
"f4kmax":("Fire TV Stick 4K Max (newest gen)","B0CW4BT33G",59.99),
"dot":("Echo Dot (newest gen)","B0GMKJ3T9X",49.99),
"spot":("Echo Spot smart alarm clock","B0C2GGRBZR",44.99),
"show8":("Echo Show 8 (newest gen)","B0DTQFN969",199.99),
"mumhamper":("Pamper hamper for mum (spa candle set)","B0C9H8QS98",10.99),
"gown":("Brentfords women's teddy dressing gown","B0HGRP8X49",15.99),
"kindlemum":("Kindle (16GB, 2024)","B0CP31T5M6",134.99),
"hotchoc":("Hotel Chocolat Selectors Collection","B0HGYMSZ9X",24.97),
"sanct":("Sanctuary Spa Signature Treats set","B0CW1W968T",15),
"yankee":("Yankee Candle Christmas votives set","B0FH63DNM8",13.45),
"oneblade":("Philips OneBlade Hybrid 360","B0DXLBZF4Q",34.99),
"trim7":("Philips Beard Trimmer 7000","B0F71NBL52",54.99),
"jameson":("Jameson Irish whiskey 1L","B002E2K2E6",27),
"glasses":("Whisiskey whisky glass gift set","B0BVX2VC5H",16.99),
"prov1":("Titleist Pro V1 golf balls, 3-ball sleeve","B0DVCHXKHX",18.49),
"airtag":("Apple AirTag (2nd generation)","B0GJTCB2QM",20.5),
}
def cards(spec): return [(C[k][0],C[k][1],C[k][2],l,v,n) for k,l,v,n in spec]
def bul(spec): return [f"**{l}:** {C[k][0]}." for k,l,*_ in spec]
T=("tech",); G=("christmas",)
s=[("ipad","Most people","good","A16, USB-C Pencil."),("air","Power users","great","M4, Pencil Pro, Apple Intelligence."),("pusbc","Pencil for iPad","great","Works with both."),("ppro","Pencil for Air","good","Air only.")]
page("ipad-vs-ipad-air-uk","iPad vs iPad Air UK 2026: which should you buy?",
 "iPad vs iPad Air UK 2026: Is the Air Worth the Extra? (Prices Checked {{checked}})",
 "iPad (A16) vs iPad Air (M4): chip, Apple Intelligence, Apple Pencil support and today's Amazon UK prices compared.",
 f"on Amazon UK today the iPad 11-inch (A16) is {P('B0DZ77X9FQ')} and the new iPad Air 11-inch (M4) is {P('B0GQVR53CK')}. Buy the iPad for streaming, browsing and schoolwork; pay for the Air only if you want Apple Intelligence, Apple Pencil Pro support or a much faster chip for drawing, editing or games.",
 bul(s),
 [("What's the difference between the iPad and the iPad Air?","The Air has the much faster M4 chip, supports Apple Intelligence and the Apple Pencil Pro; the iPad's A16 does neither."),("Is the iPad Air worth it for students?","Only for heavy note-taking with the Pencil Pro or creative apps; for most schoolwork the iPad is enough."),("Which is better value right now?","Check the gap: at today's prices it's shown above. If the gap is under about £150, the Air is the better long-term buy.")],
 [("iPad vs iPad mini","ipad-vs-ipad-mini-uk"),("iPad deals UK","ipad-deals-uk"),("Apple Pencil deals","apple-pencil-deals-uk")],cards(s),T)
s=[("ipad","Apple","good","Best apps, long updates."),("a9","Budget Android","great","Big screen, low price."),("s10p","Premium Android","good","S Pen in the box."),("mini","Small Apple","great","iPad mini A17 Pro.")]
page("ipad-vs-samsung-galaxy-tab-uk","iPad vs Samsung Galaxy Tab UK 2026",
 "iPad vs Samsung Galaxy Tab UK 2026: Which Tablet to Buy? (Prices Checked {{checked}})",
 "iPad (A16) vs Samsung Galaxy Tab A9+ and Tab S10+: price, apps, pen support and today's Amazon UK prices compared.",
 f"on Amazon UK today the iPad (A16) is {P('B0DZ77X9FQ')}, the Samsung Galaxy Tab A9+ is {P('B0FBX6FDL6')} and the Galaxy Tab S10+ (with S Pen) is {P('B0DDQK87TM')}. Pick the iPad if the family uses iPhones; pick the Tab A9+ for the cheapest good big-screen tablet; the S10+ if you want a pen included.",
 bul(s),
 [("Is an iPad or Samsung tablet better for kids?","For a cheap, tough family tablet the Tab A9+ in a case is hard to beat; the iPad has better apps and lasts longer with updates."),("Does the Samsung come with a pen?","The Tab S10+ includes the S Pen; the Tab A9+ does not support it."),("Which works best with an iPhone?","The iPad: AirDrop, iMessage and shared apps.")],
 [("Samsung Galaxy Tab deals","samsung-galaxy-tab-deals-uk"),("best tablet for kids","best-tablet-for-kids-uk"),("iPad vs iPad Air","ipad-vs-ipad-air-uk")],cards(s),T)
s=[("kbase","Cheapest","good","6-inch, light."),("kpw","Best value","great","7-inch, waterproof."),("ksig","Premium","good","32GB, auto light, wireless charging.")]
page("kindle-paperwhite-vs-signature-edition-uk","Kindle Paperwhite vs Signature Edition UK 2026",
 "Kindle Paperwhite vs Signature Edition UK: Worth the Extra? (Prices Checked {{checked}})",
 "Kindle Paperwhite vs Paperwhite Signature Edition (and the basic Kindle): storage, light sensor, wireless charging and today's Amazon UK prices.",
 f"today the Kindle Paperwhite (16GB) is {P('B0CFPWLGF2')} and the Signature Edition (32GB) is {P('B0GV6CHW6V')}; the basic Kindle is {P('B0CP31T5M6')}. Most readers should buy the Paperwhite: the Signature only adds more storage, an auto-adjusting light and wireless charging.",
 bul(s),
 [("Is the Kindle Paperwhite Signature Edition worth it?","Only if you'll use wireless charging or keep lots of audiobooks; for reading, the standard Paperwhite is the same screen."),("Paperwhite or basic Kindle?","Paperwhite: bigger screen, waterproof, warm light. The basic Kindle is fine for light readers.")],
 [("Kindle vs Kindle Paperwhite","kindle-vs-kindle-paperwhite"),("Kindle vs Kobo","kindle-vs-kobo-uk"),("Kindle deals","kindle-black-friday-deals-2026")],cards(s),T)
s=[("fhd","HD TV / cheapest","good","1080p, fine for older TVs."),("f4k","Most people","great","4K, Wi-Fi 6, Dolby Vision."),("f4kmax","Best","good","Faster, Wi-Fi 6E, Ambient mode.")]
page("fire-tv-stick-hd-vs-4k-vs-4k-max-uk","Fire TV Stick HD vs 4K Plus vs 4K Max UK",
 "Fire TV Stick HD vs 4K Plus vs 4K Max UK: Which to Buy? (Prices Checked {{checked}})",
 "Fire TV Stick HD vs 4K Plus vs 4K Max: picture, speed, Wi-Fi and today's Amazon UK prices compared.",
 f"today the Fire TV Stick HD is {P('B0DJGCX6Q2')}, the 4K Plus {P('B0F7ZFCZNL')} and the 4K Max {P('B0CW4BT33G')}. Buy the 4K Plus for any 4K TV; the HD only for an older HD TV; the 4K Max if you want the fastest menus and Wi-Fi 6E.",
 bul(s),
 [("Do I need the 4K Max?","Only for the fastest menus and Wi-Fi 6E; the 4K Plus plays the same 4K picture."),("Is the HD stick OK for a 4K TV?","It works, but it can't show 4K; spend the extra on the 4K Plus.")],
 [("Fire TV Stick deals","fire-tv-stick-deals-uk"),("Fire TV Stick vs Roku","fire-tv-stick-vs-roku-uk"),("Echo Dot vs Echo Show","echo-dot-vs-echo-show-uk")],cards(s),T)
s=[("dot","Music + Alexa","great","Best-value speaker."),("spot","Bedside","good","Alarm clock with screen."),("show8","Screen","good","8.7-inch screen, video calls.")]
page("echo-dot-vs-echo-show-uk","Echo Dot vs Echo Show UK 2026",
 "Echo Dot vs Echo Spot vs Echo Show 8 UK: Which Echo? (Prices Checked {{checked}})",
 "Echo Dot vs Echo Spot vs Echo Show 8: speaker, screen, video calls and today's Amazon UK prices compared.",
 f"today the Echo Dot is {P('B0GMKJ3T9X')}, the Echo Spot {P('B0C2GGRBZR')} and the Echo Show 8 {P('B0DTQFN969')}. Get the Dot for music and Alexa; the Spot for a bedside clock; the Show 8 for video calls, recipes and a doorbell or camera view.",
 bul(s),
 [("Echo Dot or Echo Show?","Dot if you just want music and voice; Show if you want to see things: video calls, camera feeds, recipes."),("Is the Echo Show 8 on offer?","Its price today is above; our price page shows the lowest we've tracked.")],
 [("Echo Dot deals","echo-dot-deals-uk"),("Echo Show deals","echo-show-deals-uk"),("Fire TV Stick HD vs 4K vs 4K Max","fire-tv-stick-hd-vs-4k-vs-4k-max-uk")],cards(s),T)
s=[("gown","Cosy","great","Teddy dressing gown."),("sanct","Pamper","great","Sanctuary Spa set."),("hotchoc","Chocolate","good","Selectors box."),("yankee","Candles","good","Christmas votives."),("kindlemum","Reader","good","Kindle 16GB."),("mumhamper","Under £15","good","Spa candle hamper.")]
page("last-minute-christmas-gifts-for-mum-uk","Last-minute Christmas gifts for mum UK 2026",
 "Last-Minute Christmas Gifts for Mum UK 2026: Fast Prime Delivery (Prices Checked Today)",
 "Last-minute Christmas gifts for mum on Amazon UK with fast Prime delivery: dressing gown, Sanctuary Spa set, Hotel Chocolat, Yankee Candle, Kindle, pamper hamper. Prices checked every morning.",
 f"a last-minute gift mum will love: a teddy dressing gown ({P('B0HGRP8X49')}), a Sanctuary Spa set ({P('B0CW1W968T')}) or Hotel Chocolat Selectors ({P('B0HGYMSZ9X')}). Check the delivery date shown on Amazon before you order.",
 bul(s),
 [("What's the last day to order from Amazon for Christmas?","It varies by item and postcode: Amazon shows the delivery date before you pay, and Prime items usually arrive next day. See our Christmas last posting dates page."),("What if it won't arrive in time?","Send an Amazon gift card by email, which arrives instantly.")],
 [("Christmas gifts for mum","christmas-gifts-for-mum-2026"),("Christmas last posting dates","christmas-last-posting-dates-2026-uk"),("last-minute gifts for dad","last-minute-christmas-gifts-for-dad-uk")],cards(s),G)
s=[("oneblade","Grooming","great","OneBlade 360."),("trim7","Beard","good","Trimmer 7000."),("jameson","Whiskey","good","Jameson 1L."),("glasses","Whisky fan","good","Glass set + stones."),("prov1","Golfer","good","Pro V1 sleeve."),("airtag","Always losing keys","great","AirTag.")]
page("last-minute-christmas-gifts-for-dad-uk","Last-minute Christmas gifts for dad UK 2026",
 "Last-Minute Christmas Gifts for Dad UK 2026: Fast Prime Delivery (Prices Checked Today)",
 "Last-minute Christmas gifts for dad on Amazon UK with fast Prime delivery: Philips OneBlade 360, beard trimmer, Jameson, whisky glasses, Titleist Pro V1, AirTag. Prices checked every morning.",
 f"a last-minute gift dad will use: Philips OneBlade 360 ({P('B0DXLBZF4Q')}), an AirTag for his keys ({P('B0GJTCB2QM')}) or Jameson 1L ({P('B002E2K2E6')}). Check the delivery date shown on Amazon before you order.",
 bul(s),
 [("What's the last day to order from Amazon for Christmas?","It depends on the item and your postcode; Amazon shows the delivery date before you pay. See our Christmas last posting dates page."),("Out of time?","An Amazon gift card by email arrives instantly.")],
 [("Christmas gifts for dad","christmas-gifts-for-dad-2026"),("last-minute gifts for him","last-minute-christmas-gifts-for-him-uk"),("last-minute gifts for mum","last-minute-christmas-gifts-for-mum-uk")],cards(s),G)
