# 8 Dec 2026: pages for today's hot topics (Google autocomplete UK: secret santa for men/work, best gifts for 1/2 year olds,
# 6 year old girl; ChatGPT landing on Apple Watch). Prices are live tokens {{p:ASIN}} so text stays in step with the cards.
import json
T="Amazon price refreshed every morning."
A=lambda a:f"https://www.amazon.co.uk/dp/{a}"
def page(slug,title,seo,desc,short,buy,faqs,see,deals,tags=("christmas",)):
    ds=[{"name":n,"retailer":"Amazon","price":p,"url":A(a),"verdict":v,"verdictLevel":l,"note":f"{note} {T}"} for (n,a,p,v,l,note) in deals]
    body="## Which to buy\n\n"+"\n".join(f"- {b}" for b in buy)+"\n\n"+"\n\n".join(f"### {q}\n\n{a}" for q,a in faqs)+"\n\nSee also: "+", ".join(f"[{t}](/guides/{s}/)" for t,s in see)+"."
    p={"type":"guide","date":"2026-12-08","updated":"2026-12-08","slug":slug,"tags":list(tags),"title":title,"seoTitle":seo,"description":desc,
       "intro":f"**Short answer (checked {{{{checked}}}}): {short}**\n\nAmazon prices on each card refresh every morning.","body":body,"deals":ds}
    json.dump(p,open(f"content/posts/guide-{slug}.json","w"),indent=2,ensure_ascii=False)
P=lambda a:"{{p:"+a+"}}"
page("secret-santa-gifts-for-men","Secret Santa gifts for men UK 2026 (under £15)",
 "Secret Santa Gifts for Men UK 2026: 6 Ideas Under £15 (Prices Checked Today)",
 "Secret Santa gifts for men on Amazon UK: Birra Moretti gift set, hot sauce set, funny mug, rechargeable hand warmers, socks and a gin tasting set. Prices checked every morning.",
 f"the safest Secret Santa for a man is a beer gift set ({P('B0CJVNQ1HQ')} for Birra Moretti with a glass) or a hot sauce gift set ({P('B0CJVC4XXZ')}); for a useful one, rechargeable hand warmers are {P('B0CG98CH4D')}.",
 ["**Beer drinker:** Birra Moretti gift set with pint glass.","**Likes it spicy:** 8-bottle hot sauce set.","**Office joker:** the 'Secretly wishing this was beer' mug.","**Cold commute:** rechargeable hand warmers (2-pack).","**Gin fan:** Ben Lomond 4-gin tasting set."],
 [("What's a good Secret Santa for a man at work?","Something consumable or useful: beer, hot sauce, a funny mug or hand warmers. Avoid clothes sizes and anything too personal."),("How much should you spend on Secret Santa?","Usually £10–£15; stick to the group's limit.")],
 [("Secret Santa gifts under £10","secret-santa-gifts-under-10"),("Secret Santa gifts for women","secret-santa-gifts-for-women"),("stocking fillers for men","stocking-fillers-for-men")],
 [("Birra Moretti lager gift set with pint glass","B0CJVNQ1HQ",9,"Safe bet","great","Beer and a branded glass."),
  ("Hot sauce gift set, 8 x 45ml","B0CJVC4XXZ",10.5,"Spicy","great","Eight hot sauces from mild to fiery."),
  ("'Secretly wishing this was beer' funny mug","B0F3PCBGXS",9.43,"Office joke","good","Gets used every day."),
  ("Lepwings rechargeable hand warmers, 2-pack","B0CG98CH4D",14.99,"Useful","great","Pocket warmers that double as power banks."),
  ("Caldodo men's smart socks","B0FKG1N1VP",11.99,"Socks","good","Proper cotton dress socks."),
  ("Ben Lomond gin tasting set, 4 x 5cl","B0G2STCHNJ",16.95,"Gin fan","good","Four Scottish gins to try.")])
page("secret-santa-gifts-for-work","Secret Santa gifts for work UK 2026: colleague-safe ideas",
 "Secret Santa Gifts for Work UK 2026: 7 Office-Safe Ideas Under £20",
 "Secret Santa gifts for work colleagues on Amazon UK: desk plants, scratch-off map, funny mug, hand warmers, hot sauce, desk organiser. Prices checked every morning.",
 f"the best office-safe Secret Santa gifts on Amazon are a set of faux desk plants ({P('B0DFJZFVHW')}), a funny mug ({P('B0F3PCBGXS')}) or rechargeable hand warmers ({P('B0CG98CH4D')}).",
 ["**Anyone:** faux succulent desk plants, set of 4.","**The joker:** funny mug.","**The cold one:** rechargeable hand warmers.","**The traveller:** scratch-off world map.","**The organiser:** 4-tier desk organiser.","**The foodie:** hot sauce gift set."],
 [("What's a good Secret Santa gift for a colleague you don't know?","Something for their desk or their commute: plants, a mug, hand warmers. Skip alcohol unless you know they drink."),("Is £10 enough?","Yes, most of these are £10–£17; set the limit first.")],
 [("Secret Santa gifts for men","secret-santa-gifts-for-men"),("Secret Santa gifts for women","secret-santa-gifts-for-women"),("Secret Santa under £10","secret-santa-gifts-under-10")],
 [("Faux succulent desk plants, set of 4","B0DFJZFVHW",9.99,"Anyone","great","No watering, brightens a desk."),
  ("'Secretly wishing this was beer' mug","B0F3PCBGXS",9.43,"Joker","good","Safe office humour."),
  ("Rechargeable hand warmers, 2-pack","B0CG98CH4D",14.99,"Cold office","great","Also charge a phone."),
  ("Envami scratch-off world map","B089NRZR43",16.99,"Traveller","good","Scratch off where you've been."),
  ("Quhombo 4-tier desk organiser","B0GT9C2NPT",20.39,"Organiser","good","Files and stationery in one."),
  ("Hot sauce gift set, 8 x 45ml","B0CJVC4XXZ",10.5,"Foodie","good","Eight sauces to try.")])
page("best-gifts-for-1-year-olds-2026","Best gifts for 1 year olds UK 2026",
 "Best Gifts for 1 Year Olds UK 2026: First Christmas Toys (Prices Checked Today)",
 "The best gifts for 1 year olds on Amazon UK: VTech First Steps walker, wooden stacker, shape sorter, Mega Bloks, Lamaze Freddie, Tippi balance bike. Prices checked every morning.",
 f"the best first-Christmas gift for a 1 year old is the VTech First Steps baby walker ({P('B0GWD63L7S')}); under £15, the Fisher-Price wooden ring stacker ({P('B0CMFRVGW9')}) and Mega Bloks bag ({P('B0083F2XCW')}) are classics.",
 ["**Learning to walk:** VTech First Steps baby walker.","**Under £15:** Fisher-Price wooden ring stacker, Owl & Fox shape sorter, Mega Bloks.","**Pram toy:** Lamaze Freddie the Firefly.","**Nearly walking:** Tippi balance bike (12–24 months)."],
 [("What do 1 year olds actually play with?","Things to push, stack, post and bang. Simple beats clever at this age."),("Is a balance bike OK at 1?","The Tippi is designed for 12–24 months; supervise and use it indoors first.")],
 [("best toys for 3 year olds","best-toys-for-3-year-olds-2026"),("best gifts for 2 year olds","best-gifts-for-2-year-olds-2026"),("stocking fillers for kids","stocking-fillers-for-kids")],
 [("VTech First Steps baby walker","B0GWD63L7S",28.48,"Best overall","great","Activity panel that becomes a push-along walker."),
  ("Fisher-Price wooden ring stacker","B0CMFRVGW9",14.98,"Classic","great","Ten wooden rings."),
  ("Owl & Fox wooden shape sorter","B0CL4Z88Y6",9.99,"Under £10","great","Montessori-style shape cube."),
  ("MEGA BLOKS First Builders big bag (60)","B0083F2XCW",7.49,"Under £10","great","Chunky bricks for little hands."),
  ("LAMAZE Freddie the Firefly","B000I2Q0F4",14,"Pram toy","good","Crinkly, clips to the pram."),
  ("Tippi baby balance bike (12–24 months)","B0FQCM5187",19.99,"Nearly walking","good","First ride-on.")],("christmas","kids"))
page("best-gifts-for-2-year-olds-2026","Best gifts for 2 year olds UK 2026",
 "Best Gifts for 2 Year Olds UK 2026: Toys They'll Play With (Prices Checked Today)",
 "The best gifts for 2 year olds on Amazon UK: Little Tikes Cozy Coupe, VTech Toot-Toot garage, Peppa Pig playset, Play-Doh, Mega Bloks. Prices checked every morning.",
 f"the big gift for a 2 year old is the Little Tikes Cozy Coupe ({P('B0DMFPR6RL')}); the VTech Toot-Toot Drivers garage is {P('B09YMKFB11')} and a Peppa Pig playset {P('B0G2T85XK4')}.",
 ["**Big present:** Little Tikes Cozy Coupe.","**Cars mad:** VTech Toot-Toot Drivers Fix & Fuel Garage.","**Peppa fans:** Peppa's Cabin Adventure playset.","**Messy play:** Play-Doh starter set.","**Builder:** Mega Bloks."],
 [("What's the most popular toy for 2 year olds?","Ride-ons like the Cozy Coupe and VTech Toot-Toot sets top the lists every Christmas."),("Is Play-Doh OK for 2 year olds?","Play-Doh says 2+; supervise, it's not for eating.")],
 [("best gifts for 1 year olds","best-gifts-for-1-year-olds-2026"),("best toys for 3 year olds","best-toys-for-3-year-olds-2026"),("Christmas gifts for kids under £20","christmas-gifts-for-kids-under-20")],
 [("Little Tikes Cozy Coupe ride-on car","B0DMFPR6RL",52.99,"Big present","good","The classic first car."),
  ("VTech Toot-Toot Drivers Fix & Fuel Garage","B09YMKFB11",50,"Cars mad","good","Three-level garage with sounds."),
  ("Peppa Pig Cabin Adventure playset","B0G2T85XK4",12.99,"Peppa fans","great","Fold-up house with two figures."),
  ("Play-Doh starter set","B00TPMDNSU",14.95,"Messy play","good","Colours and tools to start."),
  ("MEGA BLOKS First Builders big bag","B0083F2XCW",7.49,"Builder","great","60 chunky bricks.")],("christmas","kids"))
page("best-gifts-for-6-year-old-girls-2026","Best gifts for 6 year old girls UK 2026",
 "Best Gifts for 6 Year Old Girls UK 2026: LEGO, Squishmallows & More (Prices Checked Today)",
 "The best gifts for 6 year old girls on Amazon UK: LEGO Friends, LEGO Disney Princess, Sylvanian Families cottage, Hatchimals Alive, Crayola art case, light-up scooter, Squishmallows.",
 f"the best gifts for a 6 year old girl on Amazon right now are the LEGO Friends Glamping Cabin ({P('B0FPXFTCCG')}), the Sylvanian Families Red Roof Cosy Cottage ({P('B09S3ST9V7')}) and a Crayola Inspiration art case ({P('B08HG2B737')}).",
 ["**Builder:** LEGO Friends Glamping Cabin or LEGO Disney Princess Rapunzel's tower.","**Imaginative play:** Sylvanian Families Red Roof Cosy Cottage.","**Creative:** Crayola Inspiration art case (140 pieces).","**Wow moment:** Hatchimals Alive.","**Active:** light-up 3-wheel scooter.","**Cuddly:** 12-inch Squishmallow."],
 [("What are 6 year old girls into in 2026?","LEGO Friends and Disney, Squishmallows, craft kits and anything that lights up."),("What's a good gift under £15?","LEGO Disney Princess mini tower, a 12-inch Squishmallow or the LEGO Friends cabin.")],
 [("best gifts for 10 year olds","best-gifts-for-10-year-olds-2026"),("Squishmallows deals","squishmallows-deals-uk"),("Christmas gifts for kids under £20","christmas-gifts-for-kids-under-20")],
 [("LEGO Friends Nature Glamping Cabin 42682","B0FPXFTCCG",14.99,"Under £15","great","Small set, big play value."),
  ("LEGO Disney Princess Rapunzel's Mini Tower 43294","B0FPXDPKD7",13.5,"Disney","great","For 5+."),
  ("Sylvanian Families Red Roof Cosy Cottage","B09S3ST9V7",24.99,"Imaginative","good","Starter house with figures."),
  ("Crayola Inspiration Art Case (140 pieces)","B08HG2B737",16.92,"Creative","great","Pens, crayons, pencils, paper."),
  ("Hatchimals Alive Mystery Hatch","B0CSPMTYXC",46.89,"Wow moment","good","Hatching surprise toy."),
  ("Zoom Cruzer light-up 3-wheel scooter","B0FTMDX4CT",27.99,"Active","good","Ages 4–8, light-up wheels."),
  ("Squishmallows 12-inch","B0GTQ55CY4",14.99,"Cuddly","good","Collectable plush.")],("christmas","kids"))
page("apple-watch-se-3-vs-series-11","Apple Watch SE 3 vs Series 11: which to buy (UK, Christmas 2026)",
 "Apple Watch SE 3 vs Series 11: Which Should You Buy? (UK Prices Today)",
 "Apple Watch SE 3 or Series 11? Today's Amazon UK prices and the real differences: always-on display, health sensors, battery.",
 f"buy the SE 3 ({P('B0HJ9SC198')} on Amazon) for a first Apple Watch or a teenager; buy the Series 11 ({P('B0FQFNPWC8')}) if they want the always-on display and the extra health features.",
 ["**First Apple Watch, kids and teens:** SE 3.","**Health tracking and a nicer screen:** Series 11."],
 [("What's the difference between Apple Watch SE 3 and Series 11?","The Series 11 has a brighter always-on display, more health sensors (including blood-oxygen readings) and faster charging. The SE 3 covers fitness, notifications, Apple Pay and crash detection."),
  ("Does Apple Watch work with Android?","No, it needs an iPhone.")],
 [("Apple Watch deals","apple-watch-deals-uk"),("smartwatch deals","smartwatch-deals-uk"),("AirPods 5 vs Pro 3","airpods-5-vs-airpods-pro-3")],
 [("Apple Watch SE 3 (GPS, 40mm)","B0HJ9SC198",219,"Best value","good","Everything most people use."),
  ("Apple Watch Series 11 (GPS, 42mm)","B0FQFNPWC8",319,"Best features","good","Always-on display, more health sensors.")],("tech","christmas"))
print("ok")
