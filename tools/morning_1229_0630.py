# 29 Dec 06:30: overnight genuine cuts on their landers: YPOO exercise bike £119.99 (£159.99 every day 22-28 Dec), Citysports walking pad, Inofia double mattress.
src=open("tools/morning_1228_0630.py").read(); exec(src[:src.index("V8=")].replace('U="2026-12-28"','U="2026-12-29"'))
YB="B0GVJK81PM"; WP="B0DN5LCDCM"; IM="B0F1X6LHK8"
for a,m in ((YB,125),(WP,80),(IM,175)): assert row(a)[0]<m,(a,row(a))
p=load("best-exercise-bike-uk")
bike=pcard("YPOO magnetic exercise bike",YB,"Price cut today","It was £159.99 at every check from 22 to 28 December. Adjustable magnetic resistance.")
p["deals"]=[bike]+[d for d in p["deals"] if YB not in d["url"]]
p["intro"]=SA+"{{below:%s:130|the best buy today is the YPOO magnetic bike at {{p:%s}}, down from £159.99 on 28 December.|the YPOO magnetic bike is {{p:%s}}.}} The Merach magnetic bike ({{p:B0D9XM6ZV7}}) is our pick if you want a sturdier one, a 5-in-1 folding bike ({{p:B0H28QGKZ7}}) is the easiest to store, and the Schwinn 510u ({{p:B089GK8LMF}}) has a proper console with 16 resistance levels.**"%(YB,YB,YB)+"\n\n"+p["intro"].split("\n\n",1)[1]
p["updated"]=U; save("best-exercise-bike-uk",p)
p=load("best-walking-pad-uk"); a="is the cheapest here and still has a 6% incline."; assert a in p["intro"]
p["intro"]=p["intro"].replace(a,"is the cheapest here{{below:%s:85|, down from £94.99 on 28 December,|}} and has a 6%% incline."%WP); p["updated"]=U; save("best-walking-pad-uk",p)
p=load("best-mattress-uk"); a="The Zinus hybrid double is {{p:B0H7VZ5CQ1}},"; assert a in p["intro"]
p["intro"]=p["intro"].replace(a,"The Inofia 12-inch hybrid double is {{p:%s}}{{below:%s:180| (it was £189.99 from 25 to 28 December)|}}, the Zinus hybrid double is {{p:B0H7VZ5CQ1}},"%(IM,IM)); p["updated"]=U; save("best-mattress-uk",p)
