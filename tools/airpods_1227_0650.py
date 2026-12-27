# 27 Dec: AirPods 4 with ANC fell from £129 to £95.25 overnight. Lead with it on the two Apple landers and its own page.
src=open("tools/stale_1227_0630.py").read(); exec(src[:src.index('redo("beats')])
Q="B0DGHYDYJL"; assert row(Q)[0]<100
card=pcard("Apple AirPods 4 with Active Noise Cancellation",Q,"Best AirPods deal","It was £129 at every check from 13 to 26 December.")
p=load("boxing-day-apple-deals-uk"); p["deals"]=[card]+[d for d in p["deals"] if Q not in d["url"]]
a="the Apple Watch Ultra 4 is {{p:B0HJBB82TZ}}"; assert a in p["intro"]
p["intro"]=p["intro"].replace(a,f"the AirPods 4 with noise cancelling are {P(Q)}, after £129 for most of December, and the Apple Watch Ultra 4 is {{{{p:B0HJBB82TZ}}}}",1); p["updated"]="2026-12-27"; save("boxing-day-apple-deals-uk",p)
p=load("airpods-black-friday-deals-2026"); D2={d["url"][-10:]:d for d in p["deals"]}
for k in ("intro","body"):
    for i,d in enumerate(p["deals"]): p[k]=p[k].replace("{{d:%d}}"%i,"{{p:%s}}"%d["url"][-10:])
for k in ("seoTitle","description"): p[k]=p.get(k) and __import__("re").sub(r"\{\{d:(\d+)\}\}",lambda m:"{{p:%s}}"%p["deals"][int(m.group(1))]["url"][-10:],p[k])
p["seoTitle"]="AirPods Deals UK Today: AirPods 4 ANC {{p:B0DGHYDYJL}}, AirPods 5 {{p:B0HJB781TY}}, Pro 3 {{p:B0FQF32239}}"
p["deals"]=[card]+p["deals"]
p["intro"]=SA+f"the best AirPods deal on Amazon UK is the AirPods 4 with noise cancelling at {T(Q)}, after £129 for most of December. The newer AirPods 5 are {T('B0HJB781TY')} and the AirPods Pro 3 are {T('B0FQF32239')}, against Apple's £219.** Buy the Pro 3 for commutes, flights and the gym. If the AirPods 5 are only a few pounds more than the AirPods 4, buy the AirPods 5.\n\n"+AMZ
p["updated"]="2026-12-27"; save("airpods-black-friday-deals-2026",p)
p=load("airpods-4-deals-uk"); p["seoTitle"]="AirPods 4 Deals UK: With Noise Cancelling {{p:B0DGHYDYJL}} Today"
p["intro"]=SA+f"the AirPods 4 with noise cancelling are {T(Q)} on Amazon UK, after £129 for most of December, so they're the ones to buy. The AirPods 4 without it were £99 at our last check. The newer AirPods 5 are {T('B0HJB781TY')}.**\n\n"+AMZ
p["deals"]=[card]+[d for d in p["deals"] if Q not in d["url"]]; p["updated"]="2026-12-27"; save("airpods-4-deals-uk",p)
