# 28 Dec 06:30: overnight genuine cuts (below every December price we have for that exact product) on their landers; undo Ultra 4 and CRISPi Sage.
src=open("tools/stale_1227_0630.py").read(); exec(src[:src.index('redo("beats')])
import re
U="2026-12-28"; IN=lambda a,l,x,y="": f"{{{{below:{a}:{l}|{x}|{y}}}}}"
V8="B0GX6VQ15Y"; V8O="B0C144B7XQ"; V8A="B0CMDFZ213"; TS7="B0G2KT2579"; BP="B07C78HWM5"; NU="B0CSDWRT8N"; EU="B0FM2WLPMX"; SL="B0DT4F2NM9"; PS="B0CHMPJB3Y"; RM="B0HF5FJ2S6"; PX="B0FHL2XPXS"
for a,m in ((V8,220),(TS7,420),(BP,205),(NU,110),(EU,215),(SL,65),(PS,60)): assert row(a)[0]<m,(a,row(a))
C={V8:pcard("Dyson V8 Cyclone cordless vacuum",V8,"Price cut","It was £259 on Boxing Day and £287.40 in mid-December. Up to 60 minutes a charge."),
 TS7:pcard("Tineco Floor One S7 Master wet and dry vacuum",TS7,"Price cut today","It was £599 on Boxing Day, and £439 at its lowest in December before now."),
 BP:pcard("Bissell ProHeat 2X Revolution Pet Pro carpet cleaner",BP,"Price cut today","It was £270 on Boxing Day, and £211.47 at its lowest in December before now."),
 NU:pcard("nutribullet Ultra 1200W blender",NU,"Price cut today","It was £129 at our checks from 17 to 25 December."),
 EU:pcard("Eufy E21 baby monitor with 4K camera",EU,"Price cut today","It was £249 at every check from 23 to 27 December."),
 SL:pcard("Soundcore Liberty 5 noise-cancelling earbuds",SL,"Price cut today","It was £95 from 24 to 27 December."),
 PS:pcard("Philips Electric Shaver 3000 Series",PS,"Price cut today","It was £119.99 from 23 to 27 December, and about £48 to £50 before that.")}
def put(s,cards,intro=None,seo=None,at=0):
    p=load(s)
    for k in ("intro","body","seoTitle","description"):
        if p.get(k): p[k]=re.sub(r"\{\{d:(\d+)\}\}",lambda m:"{{p:%s}}"%p["deals"][int(m.group(1))]["url"][-10:],p[k])
    cs=[C[c] for c in cards]; p["deals"]=[d for d in p["deals"] if d["url"][-10:] not in cards]; p["deals"][at:at]=cs
    if intro: p["intro"]=SA+intro+"\n\n"+p["intro"].split("\n\n",1)[1]
    if seo: p["seoTitle"]=seo
    p["updated"]=U; save(s,p)
put("dyson-v8-deals-uk",[V8],f"the best Dyson V8 deal on Amazon UK is the V8 Cyclone at {T(V8)}{IN(V8,220,', after £259 on Boxing Day and £287.40 in mid-December')}.** It runs for up to 60 minutes on a charge. The V8 Origin is {T(V8O)} and the V8 Absolute {T(V8A)}.","Dyson V8 Deals UK Today: V8 Cyclone {{p:%s}}, Origin {{p:%s}}"%(V8,V8O))
put("boxing-day-dyson-deals-uk",[V8],f"the best Dyson price cut on Amazon UK is the V8 Cyclone at {T(V8)}{IN(V8,220,', after £259 on Boxing Day')}. The Ball Animal Origin upright is {T('B0HDSQYQCL')} and the V10 Konical {T('B0GR6CYS31')}.**","Boxing Day Dyson Deals UK 2026: V8 Cyclone {{p:%s}} Today"%V8)
p=load("boxing-day-vacuum-deals-uk"); a="the best Boxing Day vacuum deals on Amazon UK are the Dyson V10 Konical"; assert a in p["intro"]
put("boxing-day-vacuum-deals-uk",[V8])
p=load("boxing-day-vacuum-deals-uk"); p["intro"]=p["intro"].replace(a,f"the best vacuum deals on Amazon UK are the Dyson V8 Cyclone at {T(V8)}, the Dyson V10 Konical",1); save("boxing-day-vacuum-deals-uk",p)
put("tineco-deals-uk",[TS7],f"the best Tineco deal on Amazon UK is the Floor One S7 Master at {T(TS7)}{IN(TS7,430,', after £599 on Boxing Day')}. The cheapest is the Floor One S5 at {T('B09WYMYKRZ')}, and the top one, the S9 Artist Steam, is {T('B0H5BSVYJC')}.**","Tineco Deals UK Today: S7 Master {{p:%s}}, S5 {{p:B09WYMYKRZ}}"%TS7)
put("wet-dry-vacuum-deals-uk",[TS7],f"the best floor cleaner deal on Amazon UK is the Tineco Floor One S7 Master at {T(TS7)}{IN(TS7,430,', after £599 on Boxing Day')}. For a small home, the Dyson PencilWash is {T('B0GJTLT2LM')}, and the Dyson Clean+Wash Hygiene, which dries its own roller, is {T('B0GYXZ65YR')}.** The Dreame H14 is {T('B0D3RM9PGF')}.")
put("bissell-deals-uk",[BP],f"the best Bissell deal on Amazon UK is the ProHeat 2X Revolution Pet Pro carpet cleaner at {T(BP)}{IN(BP,210,', after £270 on Boxing Day')}. For stains and sofas, the Little Green is {T('B0D6RSDL6X')}, and the cheapest is the Little Green Mini at {T('B0GKGQNPW5')}.**","Bissell Deals UK Today: ProHeat 2X {{p:%s}}, Little Green {{p:B0D6RSDL6X}}"%BP)
put("best-carpet-cleaner-uk",[BP],at=1)
put("nutribullet-deals-uk",[NU],f"the best nutribullet deal on Amazon UK is the Ultra 1200W at {T(NU)}{IN(NU,115,', after £129 for most of December')}. The 600 Series is {T('B06XBS3CT7')} and the cheapest is the Portable Blender at {T('B0D265KTK9')}.**","nutribullet Deals UK Today: Ultra {{p:%s}}, 600 Series {{p:B06XBS3CT7}}"%NU)
put("best-baby-monitor-uk",[EU],at=2)
p=load("best-baby-monitor-uk"); p["intro"]=p["intro"].replace("is the premium one with a 4K camera**","is the premium one with a 4K camera"+IN(EU,215,", down from £249")+".**"); save("best-baby-monitor-uk",p)
put("soundcore-deals-uk",[SL],f"the best Soundcore deal on Amazon UK is the Liberty 5 noise-cancelling earbuds at {T(SL)}{IN(SL,70,', after £95 on Boxing Day')}. The cheapest are the P20i at {T('B0BTYCRJSS')}, and the Space One headphones are {T('B0C6KFZC9Z')}.**","Soundcore Deals UK Today: Liberty 5 {{p:%s}}, P20i {{p:B0BTYCRJSS}}"%SL)
put("electric-shaver-deals-uk",[PS],at=1)
# Amazon sale page: strongest true cuts first
p=load("amazon-boxing-day-sale-2026"); i=p["intro"]; j=i.index("{{below:B0HF5FJ2S6:700|"); k=i.index("}}:",j)+3
p["intro"]=i[:j]+f"The best ones now: the Dyson V8 Cyclone at {T(V8)} (£259 on Boxing Day), the Tineco S7 Master floor cleaner at {T(TS7)} (£599 on Boxing Day) and the Roomba Max 775 at {T(RM)} (£799 on Boxing Day). Also good:"+i[k:]
p["seoTitle"]="Amazon Sale UK: Real Price Cuts Today, Boxing Day to New Year (Checked {{checked}})"
new=[C[V8],C[TS7]]+[d for d in p["deals"] if RM in d["url"] or PX in d["url"]]+[C[BP],C[NU]]
na={d["url"][-10:] for d in new}|{"B0DK258XN4"}; p["deals"]=new+[d for d in p["deals"] if d["url"][-10:] not in na]; p["updated"]=U; save("amazon-boxing-day-sale-2026",p)
# January sales page
p=load("january-sales-2027-uk"); p["deals"]=[C[V8],C[TS7]]+[d for d in p["deals"] if d["url"][-10:] not in (V8,TS7)]; p["updated"]=U; save("january-sales-2027-uk",p)
# CRISPi: Sage is £129 again, Cyberspace Blue is the one to buy
SG="B0DK258XN4"; BL="B0DK253CM2"
cb=pcard("Ninja CRISPi 3.8L glass air fryer (Cyberspace Blue)",BL,"Best for one or two people","The colours are the same air fryer, so buy whichever is cheaper.")
for s in ("boxing-day-ninja-deals-uk","air-fryer-deals-uk","boxing-day-air-fryer-deals-uk","ninja-black-friday-deals-2026"):
    p=load(s); a=f"the Ninja CRISPi glass air fryer is {T(SG)} in Sage."; assert a in p["intro"],s
    p["intro"]=p["intro"].replace(a,f"the Ninja CRISPi glass air fryer is {T(BL)} in Cyberspace Blue."); p["deals"]=[cb if SG in d["url"] else d for d in p["deals"]]; p["updated"]=U; save(s,p)
p=load("ninja-crispi-deals-uk"); p["seoTitle"]="Ninja CRISPi Deals UK Today: {{p:%s}} in Blue, {{p:%s}} in Sage"%(BL,SG)
a=p["intro"][p["intro"].index("the Ninja CRISPi 3.8L is"):p["intro"].index("It suits one or two")]
p["intro"]=p["intro"].replace(a,f"the Ninja CRISPi 3.8L is {T(BL)} on Amazon UK in Cyberspace Blue and {T(SG)} in Sage.** They're the same air fryer, so buy the cheaper colour. ")
p["deals"]=[cb]+[d for d in p["deals"] if BL not in d["url"] and SG not in d["url"]]+[pcard("Ninja CRISPi 3.8L glass air fryer (Sage)",SG,"Same air fryer in Sage","Only if it's as cheap as the blue one.")]; p["updated"]=U; save("ninja-crispi-deals-uk",p)
# Apple Watch Ultra 4: the £627.56 offer has ended (£749 on 28 Dec)
UL="B0HJBB82TZ"
p=load("boxing-day-apple-deals-uk"); i=p["intro"]; j=i.index("{{below:B0HJBB82TZ:9999|"); k=i.index("sold out.}}",j)+len("sold out.}}")
p["intro"]=i[:j]+IN(UL,700,"The best cut is the Apple Watch Ultra 4 at {{p:%s}} against a full price of £749."%UL,"The Apple Watch Ultra 4, £627.56 on Boxing Day, is back to about full price.")+i[k:]; p["updated"]=U; save("boxing-day-apple-deals-uk",p)
p=load("apple-watch-ultra-4-deals-uk"); i=p["intro"]; j=i.index("{{below:B0HJBB82TZ:9999|"); k=i.index("The black one is",j)
p["intro"]=i[:j]+IN(UL,700,"the Apple Watch Ultra 4 in natural titanium is {{p:%s}} on Amazon UK, against a full price of £749."%UL,"the Apple Watch Ultra 4 is back to {{p:%s}} on Amazon UK. It was £627.56 on Boxing Day, so if you're not in a hurry, wait for another drop."%UL)+" "+i[k:]
p["seoTitle"]="Apple Watch Ultra 4 Deals UK: {{p:%s}} Today (It Was £627.56)"%UL; p["updated"]=U; save("apple-watch-ultra-4-deals-uk",p)
p=load("apple-watch-deals-uk"); i=p["intro"]; j=i.index("{{below:B0HJBB82TZ:9999|"); k=i.index("}} ",i.index("sold out",j)); 
p["intro"]=i[:j]+IN(UL,700,"The Ultra 4 is {{p:%s}}, against a full price of £749."%UL,"The Ultra 4 is back to full price after its Boxing Day cut.")+i[k+2:]; p["updated"]=U; save("apple-watch-deals-uk",p)
