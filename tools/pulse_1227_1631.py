# 27 Dec 16:31: pages that led with a product Amazon had no price for today now lead with one you can buy.
src=open("tools/stale_1227_0630.py").read(); exec(src[:src.index('redo("beats')])
U="2026-12-27"; IN=lambda a,x,y: f"{{{{below:{a}:9999|{x}|{y}}}}}"   # first text while Amazon shows a price, second when it doesn't
UL="B0HJBB82TZ"; UB="B0HJB9X6GK"; S12="B0HJBD17FW"; SE="B0HJ9VKGVW"; A5="B0HJB781TY"
p=load("boxing-day-apple-deals-uk"); a="the best cut is the Apple Watch Ultra 4 at {{p:%s}} against a full price of £749. The AirPods 5 are {{p:%s}} and the Apple Watch SE 3 is {{p:%s}}."%(UL,A5,SE); assert a in p["intro"]
p["intro"]=p["intro"].replace(a,IN(UL,"the best cut is the Apple Watch Ultra 4 at {{p:%s}} against a full price of £749."%UL,"the titanium Apple Watch Ultra 4, the best cut of the sale at £627.56, has no Amazon price at the moment, so it may be sold out.")+f" The AirPods 5 are {T(A5)} and the Apple Watch SE 3 is {T(SE)}.")
p["updated"]=U; save("boxing-day-apple-deals-uk",p)
p=load("apple-watch-ultra-4-deals-uk")
p["seoTitle"]="Apple Watch Ultra 4 Deals UK: Today's Prices and the £627.56 Offer"
p["intro"]=SA+IN(UL,"the Apple Watch Ultra 4 in natural titanium is {{p:%s}} on Amazon UK, against a full price of £749."%UL,"the £627.56 offer on the natural titanium Apple Watch Ultra 4 has no Amazon price at the moment, so it may be sold out. Tap its card below to see if it's back.")+f" The black one is {T(UB)}. If you don't need the bigger battery or dive features, the Series 12 starts at {T(S12)}.**\n\n"+AMZ
p["updated"]=U; save("apple-watch-ultra-4-deals-uk",p)
S11="B0FQFNPWC8"; C11="B0FQGBJTLV"
p=load("apple-watch-series-11-deals-uk")
p["seoTitle"]="Apple Watch Series 11 Deals UK: Today's Prices vs Series 12 {{p:%s}}"%S12
p["intro"]=SA+IN(S11,"the Apple Watch Series 11 (GPS, 42mm) is {{p:%s}} on Amazon UK, and it was £269 the week before Christmas."%S11,"Amazon has no price for the 42mm GPS Series 11 at the moment.")+f" The 42mm with cellular is {T(C11)}. The newer Series 12 starts at {T(S12)}, so compare the two before you buy.** We haven't seen a new 46mm GPS Series 11 on Amazon since 20 December.\n\n"+AMZ
if not any(C11 in d["url"] for d in p["deals"]): p["deals"].insert(1,pcard("Apple Watch Series 11 GPS + Cellular 42mm (Space Grey)",C11,"Cheapest Series 11 in stock","Works without your iPhone nearby if you add a mobile plan."))
p["updated"]=U; save("apple-watch-series-11-deals-uk",p)
p=load("apple-watch-deals-uk"); i=p["intro"]
for a,b in ((" The Series 11 42mm is {{p:%s}}, and the newest Series 12 starts at {{p:%s}}. The Ultra 4 is {{p:%s}}, against a full price of £749."%(S11,S12,UL)," The newest Series 12 starts at {{p:%s}}. "%S12+IN(S11,"The Series 11 42mm is {{p:%s}}."%S11,"Amazon has no price for the Series 11 42mm at the moment.")+" "+IN(UL,"The Ultra 4 is {{p:%s}}, against a full price of £749."%UL,"The cheap Ultra 4 offer may be sold out.")),("so today isn't its best price. If you're spending that much, compare it","so £319 isn't its best price. If you're spending that much, compare it")):
    assert a in i,a; i=i.replace(a,b)
p["intro"]=i; p["seoTitle"]="Apple Watch Deals UK Today: SE 3 {{p:%s}}, Series 12 {{p:%s}} (Checked {{checked}})"%(SE,S12); p["updated"]=U; save("apple-watch-deals-uk",p)
PW="B0CFPWLGF2"; SG="B0CFPN47NY"; KD="B0CFPHTQFP"; CS="B0CX8MQF7R"
p=load("kindle-paperwhite-deals-uk")
p["seoTitle"]="Kindle Paperwhite Deals UK Today: What's in Stock and Prices"
p["intro"]=SA+IN(PW,f"the Kindle Paperwhite is {T(PW)} on Amazon UK today.","Amazon has no price for the standard Kindle Paperwhite at the moment, so it may be out of stock.")+f" The Paperwhite Kids is {T(KD)}, with the same 7-inch size of screen, and the 2024 Kindle Colorsoft with a colour screen is {T(CS)}.** "+IN(SG,"The 2024 Signature Edition is {{p:%s}}."%SG,"The 2024 Signature Edition has no price either; the newest one is {{p:B0GV6CHW6V}}.")+"\n\n"+AMZ
if not any(CS in d["url"] for d in p["deals"]): p["deals"].insert(1,pcard("Kindle Colorsoft 16GB (2024)",CS,"Best alternative in stock","A colour screen for not much more than a Paperwhite."))
p["updated"]=U; save("kindle-paperwhite-deals-uk",p)
PX="B0FHL2XPXS"; P10="B0FHJNDQBR"; PA="B0GGCDV1Q1"
p=load("google-pixel-deals-uk"); p["title"]="Google Pixel deals UK: Pixel 10, 10 Pro and 10a prices today"; p["seoTitle"]="Google Pixel Deals UK Today: Pixel 10 Pro {{p:%s}}, Pixel 10 {{p:%s}}"%(PX,P10)
p["intro"]=SA+f"the best Google Pixel deal on Amazon UK is the Pixel 10 Pro at {T(PX)}{{{{below:{PX}:560|, after £649.99 up to Christmas Day|}}}}. The Pixel 10 is {T(P10)}. "+IN(PA,"The Pixel 10a is {{p:%s}}."%PA,"The cheaper Pixel 10a has no Amazon price at the moment.")+"**\n\n"+AMZ
o={d["url"][-10:]:d for d in p["deals"]}; o[PX].update(verdict="Best Pixel deal",note="It was £649.99 at our checks from 22 to 25 December. Amazon price refreshed every morning."); o[P10].update(verdict="Best for less")
p["deals"]=[o[PX],o[P10],o[PA]]; p["updated"]=U; save("google-pixel-deals-uk",p)
H="B0F1DP6R3X"; p=load("huawei-watch-deals-uk"); o=[d for d in p["deals"] if H in d["url"]][0]; o.update(verdict="Price cut today",note="It was £99.99 at our checks from 22 to 26 December. Other colours cost more. Amazon price refreshed every morning.")
p["deals"]=[o]+[d for d in p["deals"] if d is not o]
p["intro"]=SA+f"the best Huawei watch deal on Amazon UK is the Watch Fit 4 at {T(H)}{{{{below:{H}:90|, after £99.99 on Boxing Day|}}}}. The Band 10 is the cheapest at {T('B0DX2M6W5X')}.**\n\n"+AMZ
p["updated"]=U; save("huawei-watch-deals-uk",p)
p=load("amazon-boxing-day-sale-2026")
if not any(PX in d["url"] for d in p["deals"]): p["deals"].insert(1,pcard("Google Pixel 10 Pro, 128GB (Obsidian)",PX,"Price cut","It was £649.99 at our checks from 22 to 25 December."))
p["updated"]=U; save("amazon-boxing-day-sale-2026",p)
