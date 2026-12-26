# 26 Dec 16:31 pulse. ChatGPT first: laptop, Fitbit, vacuum pages. Bing/Copilot: Boots and Very rolled forward at the same slugs, John Lewis page, next-Amazon-sale page.
import re
src=open("tools/new_pages_1226_1231.py").read(); exec(src[:src.index('mk("apple-watch-ultra-4-deals-uk"')])
src=open("tools/bing_pages_1226.py").read(); exec(src[src.index("def load"):src.index("TVS=[")])
def ed(s,subs,**kw):
    p=load(s)
    for a,b in subs:
        hit=0
        for k in ("title","seoTitle","description","intro","body"):
            if a in (p.get(k) or ""): p[k]=p[k].replace(a,b); hit=1
        if not hit: print("MISS",s,a[:70])
    p.update(kw); save(s,p)
# --- ChatGPT landers
p=load("fitbit-deals-uk")
p["intro"]=f"**Short answer (checked {{{{checked}}}}): the best Fitbit for most people is the Charge 6 at {P('B0CHN2F11G')} on Amazon UK. If you don't want a screen, the Fitbit Air is {P('B0GHSNQKXX')}.** The Inspire 3 and Versa 4 come and go on Amazon, so check their cards for the latest price.\n\nAmazon prices on each card refresh every morning."
p["body"]=p["body"].replace("- **Cheapest:** Inspire 3.\n","- **Simplest:** Inspire 3, when it's in stock."+"\n"); p["title"]="Fitbit deals UK: today's best prices"; p["seoTitle"]="Fitbit Deals UK Today: Charge 6 {{p:B0CHN2F11G}}, Fitbit Air {{p:B0GHSNQKXX}}"
o={"B0CHN2F11G":0,"B0GHSNQKXX":1}; p["deals"].sort(key=lambda x:o.get(x["url"][-10:],2)); save("fitbit-deals-uk",p)
p=load("laptop-deals-uk"); i=p["intro"].index("the best laptop deal for most people is"); j=p["intro"].index("our pick of the cheaper Windows laptops")
e=p["intro"].index("**",j); p["intro"]=p["intro"][:i]+f"the cheapest new MacBook is the MacBook Neo at {P('B0GR6DBM61')}, and it's the best buy for most people who want a Mac. The best Windows deal is the ASUS Vivobook 15, on its card below. A MacBook Air M4 is {P('B0F5ZMPCV4')}, and a Chromebook starts at {P('B0H6FP5DM5') if 'asin=B0H6FP5DM5' in D else 'under £300'}."+p["intro"][e:]
if not any(x["url"].endswith("B0GR6DBM61") for x in p["deals"]): p["deals"].insert(0,card("Apple MacBook Neo 13-inch (A18 Pro)","B0GR6DBM61","Cheapest new MacBook"))
save("laptop-deals-uk",p); print(p["intro"][:700])
p=load("boxing-day-laptop-deals-uk"); p["seoTitle"]="Boxing Day Laptop Deals UK 2026: MacBook Neo {{p:B0GR6DBM61}}, Windows & Chromebook"; save("boxing-day-laptop-deals-uk",p)
p=load("boxing-day-vacuum-deals-uk"); new=[card("Shark Stratos cordless IZ400UK","B0B42KZTH2","Best cordless deal"),card("Dyson V10 Konical with auto-empty dock","B0GR5PGML1","Best Dyson deal"),card("DREAME L50 Ultra AE robot vacuum and mop","B0GT1X2B1P","Best robot deal"),card("Dyson Clean+Wash Hygiene","B0GYXZ65YR","Best hard floor cleaner")]
u={x["url"][-10:] for x in new}; p["deals"]=new+[x for x in p["deals"] if x["url"][-10:] not in u]
i=p["intro"]; k=i.index("**",i.index("**")+2); p["intro"]=f"**Short answer (checked {{{{checked}}}}): the best Boxing Day vacuum deals on Amazon UK are the Shark Stratos cordless at {P('B0B42KZTH2')}, the Dyson V10 Konical with its auto-empty dock at {P('B0GR5PGML1')} and the DREAME L50 Ultra AE robot at {P('B0GT1X2B1P')}. All three were at their lowest December price on 26 December.**"+i[k+2:]; save("boxing-day-vacuum-deals-uk",p); print(p["intro"][:700])
# --- Bing / Copilot
BEAUTY=[card("ghd Gold straightener","B0CFFTMVJN","Best straightener deal"),card("Clinique Healthy Skin Routine gift set (very dry to dry)","B0H4MQXXF5","Best skincare set"),card("Philips OneBlade Hybrid","B0BY5G7Z6H","Best shaving deal"),card("Sol de Janeiro Cheirosa 68 mist, 90ml","B0B1HB719V","Best body mist"),card("Weleda Skin Food","B000ORV3NC","Best cheap moisturiser"),card("Maybelline Sky High mascara","B08WR5CPNB","Best make-up deal"),card("Charlotte Tilbury Matte Revolution, Pillow Talk","B071CWB3CL","Best lipstick deal")]
p=load("boots-black-friday-2026")
p["title"]="Boots sale: Boxing Day and January 2027 dates and deals"; p["seoTitle"]="Boots January Sale 2027: Dates, When It Ends & Best Deals"
p["description"]="The Big Boots Sale is on now with up to 50% off. When it started, when it ends, what's reduced, and today's Amazon prices on the same kinds of things."
p["intro"]=f"**Short answer (checked 26 December 2026): the Big Boots Sale is on now, online and in shops, with up to 50% off. It started on 24 December and Boots says it has no end date and runs while stocks last. Last year's lasted until 31 January.**\n\nCompare before you buy. Today on Amazon ({{{{checked}}}}), the ghd Gold straightener is {P('B0CFFTMVJN')}, a Clinique skincare set is {P('B0H4MQXXF5')} and the Philips OneBlade is {P('B0BY5G7Z6H')}."
p["body"]="""## What's in the Boots sale?

Gift sets, skincare, make-up, perfume, and electrical beauty and health. Christmas gift sets are usually the best buy, because many are half price.

## When does the Boots sale end?

Boots gives no end date on its [sale page](https://www.boots.com/sale). It runs until things sell out. Last winter's sale also began on 24 December and ran to 31 January.

## How do I get the most from it?

- **Use your Advantage Card.** You still collect points on sale items.
- **Check the size.** Compare the price per 100ml, because gift sets often hold travel sizes.
- **Look at the date.** Skincare keeps for 6 to 12 months once it's open, so don't stock up on too much.

## FAQs

### Is the Boots Boxing Day sale on now?

Yes. It started on 24 December 2026.

### Does Boots have a January sale?

Yes. The Big Boots Sale carries straight on into January.

### Are Star Gifts still on?

They're a Christmas offer. For half-price gift sets now, look in the main sale.

See also: [Boxing Day beauty deals](/guides/boxing-day-beauty-deals-uk/), [Boxing Day hair deals](/guides/boxing-day-hair-deals-uk/), [perfume deals](/guides/perfume-deals-uk/), [January sales 2027](/guides/january-sales-2027-uk/), [Boxing Day price check](/boxing-day-price-check-2026/)."""
p["deals"]=BEAUTY; save("boots-black-friday-2026",p)
HOME=[card("Shark Stratos cordless vacuum","B0B42KZTH2","Best vacuum deal"),card("Sage Barista Express","B077YZXR1W","Best coffee machine deal"),card("Ninja Foodi Dual Zone 7.6L air fryer","B08CN3G4N9","Best air fryer deal"),card("Le Creuset 24cm casserole, Volcanic","B00VA5H8AY","Best cookware deal"),card("Smeg retro jug blender","B0CGVTXHCH","Best looking"),card("Philips Hue starter kit","B0FJY1PGK7","Best smart lights deal"),card("Carmen fleece heated throw","B09JSY9FLX","Best for keeping warm")]
p=load("very-black-friday-2026")
p["title"]="Very sale: Boxing Day and January 2027 deals"; p["seoTitle"]="Very January Sale 2027: What's On & How It Compares With Amazon"
p["description"]="The Very Boxing Day sale is on now with up to 60% off. What's reduced, what to watch with 'was' prices and credit, and today's Amazon prices to compare."
p["intro"]=f"**Short answer (checked 26 December 2026): the Very sale is on now, with up to 60% off selected products. Very hasn't given an end date that we can find.**\n\nCheck Amazon before you order. Today ({{{{checked}}}}), the Shark Stratos cordless vacuum is {P('B0B42KZTH2')}, the Sage Barista Express is {P('B077YZXR1W')} and the Ninja Dual Zone air fryer is {P('B08CN3G4N9')}."
p["body"]="""## What's in the Very sale?

Mostly clothes, shoes and homeware, with some tech, toys and beauty. Standard delivery is free on orders of £75 or more, not counting large items.

## Is it a real saving?

Some 'was' prices at Very are higher than other shops have charged lately. Search for the exact product on Amazon and one other shop before you buy.

## FAQs

### Is the Very Boxing Day sale on now?

Yes. It was live before Christmas and is still on.

### Do I have to buy on credit at Very?

No. You can pay by card. If you use a Very account, check the interest rate, because it can cost far more than you saved.

### Does Very have a January sale?

Its winter sale usually carries on after Christmas, so there's no need to wait for a new one.

See also: [January sales 2027](/guides/january-sales-2027-uk/), [Boxing Day kitchen deals](/guides/boxing-day-kitchen-deals-uk/), [Currys sale](/guides/currys-black-friday-2026/), [Argos sale](/guides/argos-black-friday-2026/), [Boxing Day price check](/boxing-day-price-check-2026/)."""
p["deals"]=HOME; save("very-black-friday-2026",p)
ed("when-is-the-next-amazon-sale-uk",[("When is the next Amazon sale in the UK? Dates for Boxing Day and 2027","When is the next Amazon sale in the UK? All the 2027 dates"),("Boxing Day, Then Spring 2027 (All Dates)","Spring 2027 & All the Dates"),("When the next Amazon UK sale is: Boxing Day 2026, Spring Deal Days 2027,","When the next Amazon UK sale is: Spring Deal Days 2027,"),
 ("the next Amazon UK sale is Boxing Day, Saturday 26 December 2026, with deals usually running into January. After that comes Spring Deal Days, which ran from 10 to 16 March in 2026. Amazon hasn't announced any 2027 dates yet**","the next named Amazon UK sale should be Spring Deal Days in March 2027. It ran from 10 to 16 March in 2026, and Amazon hasn't announced the 2027 dates yet. Until then, single prices drop every day: some products hit their lowest December price on Boxing Day.** See [today's price drops](/amazon-price-drops-today/)."),
 ("### When is Amazon Spring Deal Days 2027?","### Does Amazon have a January sale?\n\nNot one with a name. Prices on single products change daily, so check the one you want in our [price checker](/amazon-price-checker/).\n\n### When is Amazon Spring Deal Days 2027?")])
BDS=BD+[("January sales 2027","january-sales-2027-uk")]
def cards_to(slug,cs):
    p=load(slug); p["deals"]=cs; save(slug,p)
def picks(cs): return [(c["name"],c["url"][-10:],c["verdict"],c["verdictLevel"],"x") for c in cs]
mk("boxing-day-beauty-deals-uk","Boxing Day beauty deals UK 2026: what's really cheaper","Boxing Day Beauty Deals UK 2026: ghd, Clinique & More (Checked {{checked}})","Boxing Day beauty deals on Amazon UK that are really cheaper: ghd, Clinique, Philips, Maybelline and Charlotte Tilbury, checked against December.",
 f"the best beauty deals we've found on Amazon are the ghd Gold straightener at {P('B0CFFTMVJN')}, a Clinique skincare set at {P('B0H4MQXXF5')} and Weleda Skin Food at {P('B000ORV3NC')}",picks(BEAUTY),
 [HOW,("Which shops have beauty sales on now?","Boots, John Lewis and most big brands' own sites. See our [Boots sale page](/guides/boots-black-friday-2026/)."),("How do I avoid fake beauty products online?","Buy where the page says 'dispatched from and sold by Amazon', or from the brand's own store. Be wary of a price far below everyone else's.")],BDS+[("Boxing Day hair deals","boxing-day-hair-deals-uk")],("beauty","boxing-day")); cards_to("boxing-day-beauty-deals-uk",BEAUTY)
KIT=[HOME[1],HOME[2],HOME[3],card("Ninja CRISPi glass air fryer","B0DK253CM2","Best small air fryer"),card("Ninja Combi 12-in-1","B0CYLS4SHB","Best multi-cooker"),card("Sage Bambino Plus","B07Q2LS4XK","Best small coffee machine"),card("nutribullet 600 Series","B01N27W15O","Best blender deal"),HOME[4]]
mk("boxing-day-kitchen-deals-uk","Boxing Day kitchen deals UK 2026: Ninja, Sage, Le Creuset","Boxing Day Kitchen Deals UK 2026: Ninja, Sage & Le Creuset (Checked {{checked}})","Boxing Day kitchen deals on Amazon UK that are really cheaper: Ninja, Sage, Le Creuset, Smeg and nutribullet, checked against December.",
 f"the best kitchen deals we've found on Amazon are the Sage Barista Express at {P('B077YZXR1W')}, the Ninja Foodi Dual Zone air fryer at {P('B08CN3G4N9')} and the Le Creuset 24cm casserole at {P('B00VA5H8AY')}",picks(KIT),
 [HOW,("Is a Le Creuset worth it?","If you cook stews, bread and roasts often, yes: it's cast iron and made to last for decades. A cheaper cast iron pot cooks much the same."),("Which size air fryer do I need?","About 4 litres for one or two people. 7 to 8 litres with two drawers suits a family.")],BDS+[("Boxing Day air fryer deals","boxing-day-air-fryer-deals-uk"),("Boxing Day coffee machine deals","boxing-day-coffee-machine-deals-uk")],("home","boxing-day")); cards_to("boxing-day-kitchen-deals-uk",KIT)
JL=[HOME[3],HOME[1],card("Samsung 55-inch S83H OLED TV","B0GYZKRK7N","Best TV deal"),card("Dyson Supersonic, Prussian Blue","B0FK5BWGGK","Best Dyson hair deal"),card("Dyson V12 Detect Slim Absolute","B0B1PCD8SN","Best light Dyson"),HOME[4]]
mk("john-lewis-january-sale-2027-uk","John Lewis January sale 2027: dates, what's reduced and how to compare","John Lewis January Sale 2027: Start & End Dates, Best Buys","The John Lewis winter sale is on now and ends on Sunday 31 January 2027. What's reduced, shop opening, returns, and Amazon prices to compare.",
 f"the John Lewis winter sale is on now. It started online on 24 December 2026 and ends on Sunday 31 January 2027, with up to 50% off. Compare tech and kitchen prices first: on Amazon today, the Le Creuset 24cm casserole is {P('B00VA5H8AY')} and the Samsung 55-inch S83H OLED TV is {P('B0GYZKRK7N')}",picks(JL),
 [("When does the John Lewis sale end?","Sunday 31 January 2027."),("Are John Lewis shops open on Boxing Day?","Most are closed on 26 December 2026. Trafford and Stratford City were due to open, and the rest from 27 December. Check your branch online before you travel."),("What's best to buy in the John Lewis sale?","Bedding, towels, clothes and homeware usually have the biggest cuts. TVs are worth a look because John Lewis includes a longer guarantee, so check the length on the product page."),("Is John Lewis cheaper than Amazon?","Sometimes. Check the exact model number at both, and count the guarantee and delivery as part of the price.")],[("January sales 2027","january-sales-2027-uk"),("Currys sale","currys-black-friday-2026"),("Argos sale","argos-black-friday-2026"),("Boots sale","boots-black-friday-2026")],("deals","boxing-day")); cards_to("john-lewis-january-sale-2027-uk",JL)
p=load("january-sales-2027-uk"); a="[Currys sale](/guides/currys-black-friday-2026/)"
if "john-lewis-january" not in p["body"]: p["body"]=p["body"].replace(a,"[John Lewis sale](/guides/john-lewis-january-sale-2027-uk/), [Boots sale](/guides/boots-black-friday-2026/), [Very sale](/guides/very-black-friday-2026/), "+a,1).replace("| Marks & Spencer | Online, on now | Not announced |","| Boots | 24 December, up to 50% off | No end date; while stocks last |\n| Very | Before Christmas, up to 60% off | Not announced |\n| Marks & Spencer | Online, on now | Not announced |"); save("january-sales-2027-uk",p)
