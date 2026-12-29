# 29 Dec 09:30: "<popular product> deals uk" pages: biggest Bing categories (mattress 128.9K, camera 69.9K, monitor 14.7K, hoover 6.8K) (see GROWTH_LOG, rival review).
exec(open("tools/_hdr1218b.py").read())
import os
g,o="great","good"
def cat(slug,name,short,picks,faqs,see,tags=("home",)):
    page(slug,f"{name} deals UK: today's best prices compared",f"{name} Deals UK Today: Prices Compared (Checked {{{{checked}}}})",f"{name} deals on Amazon UK today, compared by price and % off.",short,picks,faqs,see,tags)
cat("monitor-deals-uk","Monitor",f"the Dell P2425H 24-inch at {P('B0CZ7N3RH8')} is a good one for work. For games, the LG UltraGear 27-inch QHD is {P('B0FWQ8GJP6')}, and the AOC 34-inch curved ultrawide is {P('B0GWDZGT4T')}",
[("Dell P2425H, 24-inch","B0CZ7N3RH8","Best for work",g,"Full HD, made for office use."),("Dell 27 Gaming Monitor","B0GGRHTZQ5","Cheapest here",g,"27-inch gaming screen."),("LG UltraGear 27G610A, 27-inch QHD","B0FWQ8GJP6","Best for most gamers",g,"QHD at 200Hz as listed."),("MSI MAG 275QF, 27-inch","B0D1R9TMX7","Best value QHD",o,"Compare it with the LG on the day."),("AOC CU34G4AD, 34-inch ultrawide","B0GWDZGT4T","Best ultrawide",g,"Curved, for games or two windows side by side."),("Samsung Odyssey 32-inch G55H","B0HG2R7DX3","Best big curved screen",o,"QHD at 180Hz as listed.")],
[("What size monitor should I buy?","24 inches suits Full HD and small desks. 27 inches is the sweet spot for QHD. Go to 32 or an ultrawide if you like two windows side by side."),("Do I need 144Hz or more?","For fast games, yes, if your PC or console can run them that quickly. For work and films, 60 to 100Hz is fine."),("When are monitors cheapest?","Black Friday, Prime Day and the January sales. The table shows the lowest price we've recorded.")],
[("Best monitor","best-monitor-uk"),("Gaming monitor deals","gaming-monitor-deals-uk"),("Best monitor arm","best-monitor-arm-uk"),("Laptop deals","laptop-deals-uk")],("tech",))
cat("mattress-deals-uk","Mattress",f"the Emma Original double at {P('B0HK5SNJBY')} is our pick for most people. The Zinus double is {P('B0H7VZ5CQ1')}, and the Simba Hybrid Pro double is {P('B076PLV4Z7')}",
[("Emma Original, double","B0HK5SNJBY","Best for most people",g,"Foam, 22cm deep as listed."),("Zinus, double","B0H7VZ5CQ1","Cheapest double here",g,"A simple budget choice."),("Inofia, double","B0F1X6LHK8","Best cheap step up",o,"Double size."),("Dormeo Memory Deluxe, double","B00Y2AW1E2","Best memory foam",o,"Medium to soft as listed."),("Silentnight Mirapocket 1000","B0066KUMT2","Best with pocket springs",o,"Check the size before you buy."),("Simba Hybrid Pro, double","B076PLV4Z7","Best top-end pick",o,"Springs and foam, 28cm deep as listed.")],
[("Is it cheaper to buy a mattress on Amazon or direct?","Mattress brands run sales on their own sites almost all year, so check both. Buying direct often comes with a longer home trial."),("Foam, springs or hybrid?","Foam moves less when your partner turns over. Pocket springs feel bouncier and cooler. A hybrid mixes both and costs more."),("Which size is a UK double?","135 x 190cm. A king is 150 x 200cm and a single 90 x 190cm.")],
[("Best mattress","best-mattress-uk"),("Best mattress topper","best-mattress-topper-uk")])
cat("vacuum-cleaner-deals-uk","Vacuum cleaner",f"the Dyson V8 Cyclone is our cordless pick at {P('B0GX6VQ15Y')}. If you'd rather plug in, the Henry HVR160 is {P('B079976RXR')} and the Dyson Ball Animal Origin {P('B0HDSQYQCL')}",
[("Dyson V8 Cyclone","B0GX6VQ15Y","Best cordless",g,"Up to 60 minutes as listed."),("Henry HVR160","B079976RXR","Best plug-in for most homes",g,"Bagged, 6 litres."),("Dyson Ball Animal Origin","B0HDSQYQCL","Best for carpets",g,"Corded upright."),("Shark corded upright, pet model","B07WQH7TJ4","Best for pet hair",o,"Corded upright."),("Vax Blade 4 Classic Plus","B0DVGSKZVR","Cheapest cordless here",g,"For smaller homes and quick cleans."),("Shark PowerPro Cordless","B0DSR14R6J","Best value Shark",g,"A full-size stick vacuum.")],
[("Corded or cordless?","Corded never runs out and suits bigger homes with lots of carpet. Cordless is easier for stairs and quick cleans, but the battery wears over the years."),("Bagged or bagless?","Bags keep dust shut away, which helps if it makes you sneeze, but you have to keep buying them."),("When are vacuums cheapest?","Black Friday, Boxing Day and Prime Day. The table shows the lowest price we've recorded.")],
[("Best hoover","best-hoover-uk"),("Cordless vacuum deals","cordless-vacuum-deals-uk"),("Robot vacuum deals","robot-vacuum-deals-uk"),("Dyson deals","dyson-deals-uk")])
cat("camera-deals-uk","Camera",f"for a first proper camera, the Canon EOS R100 is {P('B0C65KGFTM')} and the Canon EOS R50 with a lens is {P('B0BWS15F7Y')}. For video, the DJI Osmo Pocket 3 is {P('B0CG19QXWD')}, and for instant prints the Instax Mini 12 is {P('B0BV6JGPTG')}",
[("Canon EOS R100","B0C65KGFTM","Best first proper camera",g,"Mirrorless. Check whether a lens is included."),("Canon EOS R50 with 18-45mm lens","B0BWS15F7Y","Best step up",g,"Small, with a lens in the box."),("DJI Osmo Pocket 3","B0CG19QXWD","Best for video",g,"Pocket size, with a steady gimbal."),("Panasonic Lumix TZ99","B0DQYCXLT9","Best travel zoom",o,"Compact with a long zoom."),("Instax Mini 12","B0BV6JGPTG","Best for instant prints",g,"Film costs extra.")],
[("Is a camera better than my phone?","For zoom, moving subjects and low light, yes. For everyday snaps, a recent phone is often just as good."),("Body only or with a lens?","If it's your first camera, buy a kit with a lens. A body on its own can't take a photo."),("When are cameras cheapest?","Black Friday and the January sales, and brands such as Canon also run cashback offers, so check those too.")],
[("Best camera","best-camera-uk"),("Instax Mini deals","instax-mini-camera-deals-uk"),("Polaroid deals","polaroid-camera-deals-uk")],("tech",))
for s in NEW:
    f=f"content/posts/guide-{s}.json"; q=json.load(open(f)); q["date"]=q["updated"]="2026-12-29"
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
