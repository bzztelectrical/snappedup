# 14 Dec 2026 (generator copied from 1213): pages for today's hot topics (Google autocomplete UK: secret santa for men/work, best gifts for 1/2 year olds,
# 6 year old girl; ChatGPT landing on Apple Watch). Prices are live tokens {{p:ASIN}} so text stays in step with the cards.
import json
T="Amazon price refreshed every morning."
A=lambda a:f"https://www.amazon.co.uk/dp/{a}"
def page(slug,title,seo,desc,short,buy,faqs,see,deals,tags=("christmas",)):
    ds=[{"name":n,"retailer":"Amazon","price":p,"url":A(a),"verdict":v,"verdictLevel":l,"note":f"{note} {T}"} for (n,a,p,v,l,note) in deals]
    body="## Which to buy\n\n"+"\n".join(f"- {b}" for b in buy)+"\n\n"+"\n\n".join(f"### {q}\n\n{a}" for q,a in faqs)+"\n\nSee also: "+", ".join(f"[{t}](/guides/{s}/)" for t,s in see)+"."
    p={"type":"guide","date":"2026-12-14","updated":"2026-12-14","slug":slug,"tags":list(tags),"title":title,"seoTitle":seo,"description":desc,
       "intro":f"**Short answer (checked {{{{checked}}}}): {short}**\n\nAmazon prices on each card refresh every morning.","body":body,"deals":ds}
    json.dump(p,open(f"content/posts/guide-{slug}.json","w"),indent=2,ensure_ascii=False)
P=lambda a:"{{p:"+a+"}}"


C={
"aw_id":("Dyson Airwrap i.d. multi-styler","B0CV7FZ7ND",479),
"aw_long":("Dyson Airwrap Complete Long","B0B49K5WXT",420.9),
"flex":("Shark FlexStyle 5-in-1 air styler","B0DQ5YDZ53",199.99),
"revlon":("Revlon One-Step volumiser","B0D98N6SD9",25.99),
"wand":("BaByliss Air Wand","B0DFH7HLM9",79.99),
"remone":("Remington ONE Dry and Style","B0CM6D3BCZ",76),
"q3s":("Meta Quest 3S 128GB (Resident Evil 4 included)","B09MJRCXHN",286.99),
"elite":("Meta Quest Elite Strap","B0CD15C641",48.95),
"kiwi":("KIWI design K4 head strap","B0D3TGPT5F",32.29),
"dock":("Charging dock for Quest 3S","B0FKRX5STB",28.07),
"qcase":("Digicharge hard carry case for Quest 3S","B0BLWD433J",19.99),
"band":("Upeak sport strap for Apple Watch","B091T1SYC4",6.99),
"loop":("Apple Sport Loop (42mm)","B0HJ9YQ28T",49),
"nylon":("Nylon loop strap for Apple Watch","B0DMSHMDJ8",6.98),
"awcase":("Hard case with screen protector, Series 11 46mm (2-pack)","B0DFY7TP8Y",6.49),
"awchg":("USB-C magnetic Apple Watch charger","B0FDGXYC7N",5.6),
"jbl":("JBL GO 4 Bluetooth speaker","B0CX5BN16V",29.99),
"stanley":("Stanley Quencher H2.0 1.18L","B0F8C5XZLK",31.5),
"instax":("instax mini 12 instant camera","B0BV6JGPTG",69.97),
"skin":("Sakura teen skincare set","B0BS3HCJB1",12.59),
"fc26":("EA Sports FC 26 (PS5)","B0FGKC8PKQ",31.99),
"poke":("Pokémon TCG booster bundle","B0BZZ8ZNQ8",12.99),
"gown":("Brentfords women's teddy dressing gown","B0HGRP8X49",15.99),
"sanct":("Sanctuary Spa Signature Treats set","B0CW1W968T",15),
"hotchoc":("Hotel Chocolat Selectors Collection","B0HGYMSZ9X",25.01),
"sdj":("Sol de Janeiro Livin' A Vida Cheirosa mist set","B0HJB76L94",39),
"owala":("Owala FreeSip insulated bottle","B0FJN3BTPV",31.99),
}
def cards(spec): return [(C[k][0],C[k][1],C[k][2],l,v,n) for k,l,v,n in spec]
def bul(spec): return [f"**{l}:** {C[k][0]}." for k,l,*_ in spec]
T=("tech",); B=("beauty",); G=("christmas",)
s=[("aw_id","Dyson","good","Best results, most money."),("aw_long","Dyson (long hair)","good","Longer barrels."),("flex","Shark","great","Most of the Dyson look for less."),("wand","Budget all-in-one","good","Dry, straighten, style.")]
page("dyson-airwrap-vs-shark-flexstyle-uk","Dyson Airwrap vs Shark FlexStyle UK 2026",
 "Dyson Airwrap vs Shark FlexStyle UK: Is Dyson Worth Double? (Prices Checked {{checked}})",
 "Dyson Airwrap i.d. vs Shark FlexStyle 5-in-1: curls, drying, attachments and today's Amazon UK prices compared.",
 f"today the Dyson Airwrap i.d. is {P('B0CV7FZ7ND')} and the Shark FlexStyle 5-in-1 is {P('B0DQ5YDZ53')}. The Shark gets most people most of the way for less than half the price; pay for the Dyson if you curl your hair often and want the gentlest heat and the most polished finish.",
 bul(s),
 [("Is the Shark FlexStyle as good as the Dyson Airwrap?","For drying and smoothing it's close; the Dyson's curls hold better and it's quieter. Most reviewers call the Shark the best-value alternative."),("Which is better for long hair?","Dyson's Complete Long has longer barrels made for it; the Shark works but needs more passes."),("Will the Airwrap be cheaper on Boxing Day?","Possibly: our price page tracks it daily and shows the lowest we've seen.")],
 [("Dyson Airwrap deals","dyson-airwrap-deals-uk"),("Shark FlexStyle deals","shark-flexstyle-deals-uk"),("Dyson Airwrap alternatives","dyson-airwrap-alternatives-uk")],cards(s),B)
s=[("flex","Closest to Dyson","great","5-in-1 air styler."),("wand","All-in-one","good","Dry, straighten and style."),("remone","Dryer + brushes","good","4 attachments."),("revlon","Under £30","great","Classic volumiser brush.")]
page("dyson-airwrap-alternatives-uk","Dyson Airwrap alternatives UK 2026",
 "Best Dyson Airwrap Alternatives UK 2026: From £26 (Prices Checked {{checked}})",
 "Cheaper Dyson Airwrap alternatives on Amazon UK: Shark FlexStyle, BaByliss Air Wand, Remington ONE Dry and Style, Revlon One-Step. Prices checked every morning.",
 f"the closest Dyson Airwrap alternative is the Shark FlexStyle ({P('B0DQ5YDZ53')}); the BaByliss Air Wand is {P('B0DFH7HLM9')} and the Revlon One-Step volumiser {P('B0D98N6SD9')}. The Dyson Airwrap i.d. itself is {P('B0CV7FZ7ND')} today.",
 bul(s),
 [("What is the best dupe for the Dyson Airwrap?","The Shark FlexStyle: same Coanda-style curling barrels and a rotating dryer head, at a fraction of the price."),("Is the Revlon One-Step a good alternative?","For a smooth blow-dry with volume, yes; it doesn't curl like an Airwrap.")],
 [("Dyson Airwrap vs Shark FlexStyle","dyson-airwrap-vs-shark-flexstyle-uk"),("Dyson Airwrap deals","dyson-airwrap-deals-uk"),("hair straightener deals","hair-straightener-deals-uk")],cards(s),B)
s=[("q3s","The headset","great","Quest 3S 128GB."),("elite","Comfort upgrade","good","Official strap."),("kiwi","Cheaper comfort","great","K4 head strap."),("dock","Charging","good","Dock for headset and controllers."),("qcase","Carry case","good","Hard case.")]
page("meta-quest-3s-accessories-uk","Best Meta Quest 3S accessories UK 2026",
 "Best Meta Quest 3S Accessories UK 2026: Straps, Docks, Cases (Prices Checked {{checked}})",
 "Meta Quest 3S accessories on Amazon UK: Elite Strap, KIWI K4 head strap, charging dock and carry case. Prices checked every morning.",
 f"the one Quest 3S accessory everyone should buy is a better strap: the KIWI K4 is {P('B0D3TGPT5F')} and Meta's Elite Strap {P('B0CD15C641')}. Add a charging dock ({P('B0FKRX5STB')}) so it's always ready; the headset itself is {P('B09MJRCXHN')} today.",
 bul(s),
 [("Do I need a new strap for the Quest 3S?","Not to start, but the standard strap gets uncomfortable after 30 minutes; a halo or Elite-style strap fixes it."),("Does the Quest 3S need a case?","Only if it travels; the lenses scratch easily.")],
 [("Meta Quest 3S deals","meta-quest-3s-deals-uk"),("gifts for gamers","gifts-for-gamers-uk"),("gaming headsets","gaming-headset-deals-uk")],cards(s),T)
s=[("band","Cheapest","great","Silicone sport strap."),("nylon","Comfiest cheap","good","Nylon loop."),("loop","Official","good","Apple Sport Loop."),("awcase","Protection","good","Case + screen protector."),("awchg","Spare charger","good","USB-C magnetic.")]
page("apple-watch-straps-uk","Best Apple Watch straps and accessories UK 2026",
 "Best Apple Watch Straps & Accessories UK 2026: From £6 (Prices Checked {{checked}})",
 "Apple Watch straps and accessories on Amazon UK: cheap sport bands, nylon loops, Apple's Sport Loop, protective cases and a spare USB-C charger. Prices checked every morning.",
 f"a sport strap for Apple Watch is {P('B091T1SYC4')} and a nylon loop {P('B0DMSHMDJ8')}; Apple's own Sport Loop is {P('B0HJ9YQ28T')}. A case with screen protector ({P('B0DFY7TP8Y')}) is worth it if you work with your hands.",
 bul(s),
 [("Do cheap Apple Watch straps fit?","Yes if you match the size: 42/44/45/46mm straps fit the bigger watches, 38/40/41/42mm (new) the smaller ones; check the listing."),("Is a spare charger worth it?","Yes for a desk or travel bag; make sure it's USB-C and supports your model.")],
 [("Apple Watch deals","apple-watch-deals-uk"),("Apple Watch SE 3 vs Series 11","apple-watch-se-3-vs-series-11"),("Apple deals today","apple-deals-uk")],cards(s),T)
s=[("jbl","Music","great","JBL GO 4."),("stanley","Trendy","good","Stanley Quencher."),("instax","Big gift","great","Instax Mini 12."),("skin","Skincare","good","Gentle teen set."),("fc26","Gamer","good","EA FC 26 PS5."),("poke","Collector","good","Pokémon bundle.")]
page("last-minute-christmas-gifts-for-teens-uk","Last-minute Christmas gifts for teens UK 2026",
 "Last-Minute Christmas Gifts for Teens UK 2026: Fast Prime Delivery (Prices Checked Today)",
 "Last-minute Christmas gifts for teenagers on Amazon UK with fast Prime delivery: JBL GO 4, Stanley Quencher, Instax Mini 12, teen skincare, EA FC 26, Pokémon cards. Prices checked every morning.",
 f"last-minute gifts teens actually want: a JBL GO 4 speaker ({P('B0CX5BN16V')}), a Stanley Quencher ({P('B0F8C5XZLK')}) or an Instax Mini 12 ({P('B0BV6JGPTG')}). Check the delivery date on Amazon before you order.",
 bul(s),
 [("What if it won't arrive in time?","An Amazon e-gift card arrives by email instantly and teens usually prefer choosing."),("What's the last day to order?","Amazon shows the delivery date before you pay; Prime items usually arrive next day.")],
 [("gifts for teenage boys","gifts-for-teenage-boys-2026"),("gifts for teenage girls","gifts-for-teenage-girls-2026"),("last-minute Christmas gifts","last-minute-christmas-gifts-uk")],cards(s),G)
s=[("gown","Cosy","great","Teddy dressing gown."),("sanct","Pamper","great","Sanctuary Spa set."),("hotchoc","Chocolate","good","Selectors box."),("sdj","Fragrance","good","Sol de Janeiro mist set."),("owala","Trendy","good","Owala FreeSip.")]
page("last-minute-christmas-gifts-for-her-uk","Last-minute Christmas gifts for her UK 2026",
 "Last-Minute Christmas Gifts for Her UK 2026: Fast Prime Delivery (Prices Checked Today)",
 "Last-minute Christmas gifts for her on Amazon UK with fast Prime delivery: teddy dressing gown, Sanctuary Spa, Hotel Chocolat, Sol de Janeiro, Owala. Prices checked every morning.",
 f"last-minute gifts she'll love: a teddy dressing gown ({P('B0HGRP8X49')}), a Sanctuary Spa set ({P('B0CW1W968T')}) or a Sol de Janeiro mist set ({P('B0HJB76L94')}). Check the delivery date on Amazon before you order.",
 bul(s),
 [("What if it won't arrive in time?","An Amazon e-gift card arrives by email instantly; print it and put it in a card."),("What's the last day to order?","Amazon shows the delivery date before you pay; Prime items usually arrive next day.")],
 [("last-minute gifts for wife","last-minute-christmas-gifts-for-wife-uk"),("Christmas gifts for her under £50","christmas-gifts-for-her-under-50"),("last-minute gifts for mum","last-minute-christmas-gifts-for-mum-uk")],cards(s),G)
