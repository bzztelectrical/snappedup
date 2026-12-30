# 30 Dec 06:45: "<popular product> deals uk" pages: biggest Bing categories (shampoo 22.3K, skincare 3.3K, men's jackets, vitamins) (see GROWTH_LOG, rival review).
exec(open("tools/_hdr1218b.py").read())
import os
g,o="great","good"
def cat(slug,name,short,picks,faqs,see,tags=("home",)):
    page(slug,f"{name} deals UK: today's best prices compared",f"{name} Deals UK Today: Prices Compared (Checked {{{{checked}}}})",f"{name} deals on Amazon UK today, compared by price and % off.",short,picks,faqs,see,tags)
cat("shampoo-deals-uk","Shampoo",f"for dry hair, Aussie Miracle Moist 600ml is {P('B0GS3DXW8J')}. For dandruff, Head & Shoulders Classic Clean 750ml is {P('B0CXDDWRK2')} and Nizoral 100ml is {P('B0DQV8G9HR')}. For coloured or bleached hair, OLAPLEX No.4 is {P('B07D37PQGL')}",
[("Aussie Miracle Moist, 600ml","B0GS3DXW8J","Best for dry hair",g,"A big bottle."),("Head & Shoulders Classic Clean, 750ml","B0CXDDWRK2","Best for everyday dandruff",g,"Biggest bottle here."),("OGX Argan Oil of Morocco, 577ml","B09DDM36MW","Best for frizz",g,"Sulphate-free as listed."),("Nizoral Anti-Dandruff, 100ml","B0DQV8G9HR","Best when dandruff won't shift",o,"A medicated shampoo, so read the leaflet."),("OLAPLEX No.4, 250ml","B07D37PQGL","Best for bleached hair",o,"Small bottle, dearest per wash here."),("Redken All Soft","B08ZT9HCPS","Best salon brand",o,"For dry hair, with argan oil.")],
[("Are big bottles better value?","Usually, but not always. Compare the price per 100ml on the Amazon page, because offers can make two small bottles cheaper."),("What helps dandruff?","Start with an ordinary anti-dandruff shampoo for a few weeks. If it doesn't help, a pharmacist can suggest a medicated one."),("Is Subscribe & Save worth it?","It takes a bit more off things you buy regularly, and you can cancel. Check the price before each delivery, as it can change.")],
[("Best shampoo","best-shampoo-uk"),("Hair dryer deals","hair-dryer-deals-uk"),("Skincare deals","skincare-deals-uk")],("beauty",))
cat("skincare-deals-uk","Skincare",f"for dry skin, CeraVe moisturising cream 454g is {P('B07CHPWFXK')}. For oily skin, Neutrogena Hydro Boost gel is {P('B01LZUCVV5')}, and the COSRX snail mucin essence is {P('B00PBX3L7K')}",
[("CeraVe moisturising cream, 454g","B07CHPWFXK","Best for dry skin",g,"A big tub for face and body."),("Neutrogena Hydro Boost Water Gel, 50ml","B01LZUCVV5","Best for oily skin",g,"Light and oil-free as listed."),("Aveeno Calm + Restore Oat Gel, 50ml","B0C6Y5DYN1","Best for sensitive skin",g,"A light gel moisturiser."),("COSRX Snail 96 Mucin Essence, 100ml","B00PBX3L7K","Best Korean pick",g,"Goes on before moisturiser. Sold by COSRX."),("The Ordinary Natural Moisturizing Factors + HA","B07N74F8NP","Best simple everyday cream",o,"Check the size before you compare prices."),("Weleda Skin Food","B000ORV3NC","Best for very dry patches",g,"Thick and rich, so a little goes a long way.")],
[("Which moisturiser suits my skin?","Creams suit dry skin and gels suit oily skin. If yours stings easily, choose one without perfume and test a little on your arm first."),("How do I avoid fake skincare on Amazon?","Choose listings sold by Amazon or by the brand itself, and check the seller's name under the price before you buy."),("When is skincare cheapest?","Black Friday, Prime Day and Boxing Day. Basics like CeraVe also drop often through the year.")],
[("Best moisturiser","best-moisturiser-uk"),("Shampoo deals","shampoo-deals-uk"),("Perfume deals","perfume-deals-uk")],("beauty",))
cat("mens-jacket-deals-uk","Men's jacket",f"the Columbia Rugged Ridge fleece is {P('B0DK4MMJJ6')}. For rain, the Columbia Pouring Adventure III is {P('B0CPGL6F86')} and The North Face Antora {P('B0CNBPT6DG')}. For the cold, the Columbia Powder Lite II hooded jacket is {P('B0CN3XNQ36')}",
[("Columbia Rugged Ridge fleece","B0DK4MMJJ6","Best fleece",g,"Full zip, thick pile."),("Columbia Pouring Adventure III","B0CPGL6F86","Best cheap waterproof",g,"A light rain jacket."),("The North Face Antora","B0CNBPT6DG","Best everyday waterproof",o,"Waterproof and windproof as listed."),("Columbia Powder Lite II hooded","B0CN3XNQ36","Best for cold days",g,"Padded and light."),("Berghaus Deluge Pro 2.0","B0CRBFPJ18","Best for walking",g,"A waterproof shell to wear over a fleece.")],
[("Why does the price change when I pick a size?","Amazon prices each size and colour on its own. Tap your size first, then try the other colours, because one is often much cheaper."),("Waterproof or water resistant?","Waterproof jackets keep out steady rain. Water-resistant ones, including most padded jackets, only cope with a shower."),("When are coats cheapest?","January, when shops clear winter stock. The best sizes go first.")],
[("Best winter jacket","best-winter-jacket-uk"),("Best waterproof jacket","best-waterproof-jacket-uk"),("Best walking boots","best-walking-boots-uk")],("fashion",))
cat("vitamin-deals-uk","Vitamin",f"a year's supply of Nutrition Geeks vitamin D (365 tablets) is {P('B08F5GBD9X')}. Vitabiotics Ultra omega-3 is {P('B001FFLPS0')}, and Solgar magnesium glycinate, 60 capsules, is {P('B0GR9QVPDX')}",
[("Nutrition Geeks vitamin D 1000iu, 365 tablets","B08F5GBD9X","Best value vitamin D",g,"A year's supply at one a day."),("Vitabiotics Ultra omega-3","B001FFLPS0","Best omega-3 brand",g,"Fish oil, so not for vegetarians."),("Natures Aid omega-3 1000mg, 120 softgels","B07PKQQGRM","Best value omega-3",g,"Fish oil."),("Solgar magnesium glycinate, 60 capsules","B0GR9QVPDX","Best magnesium here",o,"Vegetable capsules."),("Vital Proteins collagen, 587g","B0CKMN49WQ","Best collagen powder",o,"Made from beef collagen.")],
[("Should I take vitamin D?","The [NHS](https://www.nhs.uk/conditions/vitamins-and-minerals/vitamin-d/) says everyone in the UK should consider a daily 10 microgram supplement in autumn and winter. 10 micrograms is 400 IU."),("Can vitamins clash with medicines?","Yes, some can. If you take medicine, are pregnant or have a health condition, ask a pharmacist before you start."),("How do I compare prices?","Work out the cost per day, not per pot. Check how many tablets make up one dose, as it's often two or three.")],
[("Best vitamin D","best-vitamin-d-uk"),("Best protein powder","best-protein-powder-uk")],("health",))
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
