# 27 Dec 12:31: new genuine cuts (Roomba Max 775, Ninja CRISPi Sage) on the busy pages; fix stale lines on top landers.
src=open("tools/stale_1227_0630.py").read(); exec(src[:src.index('redo("beats')])
import re
U="2026-12-27"; SG="B0DK258XN4"; BL="B0DK253CM2"
assert row(SG)[0]<105 and row(BL)[0]<105
W="It was £129 to £139 in Sage from 23 to 26 December, but Cyberspace Blue has been £99.99 since the 23rd. Good for one or two people."
crispi=pcard("Ninja CRISPi 3.8L glass air fryer (Sage)",SG,"Price cut today",W)
p=load("ninja-crispi-deals-uk")
p["seoTitle"]="Ninja CRISPi Deals UK: {{p:%s}} Today in Sage, {{p:%s}} in Blue"%(SG,BL)
p["intro"]=SA+f"the Ninja CRISPi 3.8L is {T(SG)} on Amazon UK in Sage and {T(BL)} in Cyberspace Blue.** {{{{below:{SG}:110|The Sage one was £129 on Boxing Day, so it has now caught up with the blue. |}}}}It suits one or two people; families should look at the CRISPi DualZone ({T('B0HFP3WMHX')}) or a Ninja Double Stack.\n\n"+AMZ
p["deals"]=[crispi]+[d for d in p["deals"] if SG not in d["url"]]
p["body"]=p["body"].replace("### What is the Ninja CRISPi?","### What is a good price for the CRISPi 3.8L?\n\nAbout £100. Our December checks: Cyberspace Blue {{range:%s}}, Sage {{range:%s}}. The colours are the same air fryer, so buy whichever is cheaper.\n\n### What is the Ninja CRISPi?"%(BL,SG),1)
p["updated"]=U; save("ninja-crispi-deals-uk",p)
# busy Ninja and air fryer pages
def toP(p):
    for k in ("intro","body","seoTitle","description"):
        if p.get(k): p[k]=re.sub(r"\{\{d:(\d+)\}\}",lambda m:"{{p:%s}}"%p["deals"][int(m.group(1))]["url"][-10:],p[k])
for s in ("boxing-day-ninja-deals-uk","air-fryer-deals-uk","boxing-day-air-fryer-deals-uk","ninja-black-friday-deals-2026"):
    p=load(s); toP(p)
    p["deals"]=[d for d in p["deals"] if SG not in d["url"] and BL not in d["url"]]; p["deals"].insert(1,crispi)
    p["intro"]=p["intro"].replace(" For a smaller kitchen, the glass CRISPi air fryer is {{p:%s}}."%SG,"")
    i=p["intro"]; k=i.index("**",i.index("**")+2)
    p["intro"]=i[:k].rstrip(". ")+f". For one or two people, the Ninja CRISPi glass air fryer is {T(SG)} in Sage.**"+i[k+2:]
    p["updated"]=U; save(s,p)
p=load("boxing-day-air-fryer-deals-uk")
for d in p["deals"]:
    if d.get("verdict")=="Wait for the sale": d["verdict"]="Wait for a lower price"
save("boxing-day-air-fryer-deals-uk",p)
RM="B0HF5FJ2S6"
p=load("amazon-boxing-day-sale-2026")
new=[pcard("iRobot Roomba Max 775 Combo robot vacuum",RM,"Price cut today","It was £799 at our checks from 23 to 26 December."),crispi,pcard("Mobvoi under-desk walking pad","B0DRHVSHQY","Cheaper again today","It was £139.99 on 24 December.")]
na={d["url"][-10:] for d in new}; p["deals"]=new+[d for d in p["deals"] if d["url"][-10:] not in na]
a="The best we've found:"; assert a in p["intro"]
p["intro"]=p["intro"].replace(a,f"{{{{below:{RM}:700|New on 27 December: the Roomba Max 775 robot vacuum at {T(RM)}, after £799 on Boxing Day. Also good|The best we've found}}}}:",1).replace("Each was below the lowest price we saw from 1 to 24 December.","When we added them, each was below its lowest price at our checks from 1 to 24 December.")
p["updated"]=U; save("amazon-boxing-day-sale-2026",p)
# LEGO Star Wars (the X-Wing cut to £48.52 had sold out by 12:37, so it isn't listed)
p=load("lego-star-wars-deals-uk"); toP(p)
p["body"]=p["body"].replace("Jango Fett Helmet, £51.99","Jango Fett Helmet, {{p:B0DHSBVRFM}}")
for d in p["deals"]: d["note"]=d["note"].replace("Amazon price checked 7 Dec 2026.","Amazon price refreshed every morning.")
p["updated"]=U; save("lego-star-wars-deals-uk",p)
# iPad and Apple landers
p=load("boxing-day-ipad-deals-uk"); a=" If it's for yourself, waiting costs nothing; check this page on 26 December."; assert a in p["body"]
p["body"]=p["body"].replace(a,"The standard iPad was £372.37 at its lowest in December. If today's price is well above that and you're not in a hurry, wait."); p["updated"]=U; save("boxing-day-ipad-deals-uk",p)
Q="B0DGHYDYJL"; A5="B0HJB781TY"; P3="B0FQF32239"
# AirPods 4 ANC went £129 -> £95.25 (05:45) -> £169 (11:50): AirPods 5 lead again unless it drops back under £105
ap=pcard("Apple AirPods 4 with Active Noise Cancellation",Q,"Only if it's under £109","Amazon's price keeps moving: £129 on Boxing Day, £95.25 early on 27 December and £169 by midday. The newer AirPods 5 cost less when it's high.")
ap["verdictLevel"]="wait"
WH=f"{{{{below:{Q}:105|The older AirPods 4 with noise cancelling are down to {T(Q)}, so they're the cheapest good pair today.|Skip the AirPods 4 with noise cancelling at {T(Q)}: the newer AirPods 5 cost less.}}}}"
p=load("airpods-black-friday-deals-2026")
p["seoTitle"]="AirPods Deals UK Today: AirPods 5 {{p:%s}}, Pro 3 {{p:%s}}"%(A5,P3)
p["intro"]=SA+f"the best AirPods for most people are the AirPods 5 at {T(A5)} on Amazon UK. The AirPods Pro 3 are {T(P3)}, against Apple's £219.** Buy the Pro 3 for commutes, flights and the gym. {WH}\n\n"+AMZ
p["deals"]=[d for d in p["deals"] if Q not in d["url"]]+[ap]; p["updated"]=U; save("airpods-black-friday-deals-2026",p)
p=load("airpods-4-deals-uk"); p["seoTitle"]="AirPods 4 Deals UK: Today's Price {{p:%s}} vs AirPods 5 {{p:%s}}"%(Q,A5)
p["intro"]=SA+f"the AirPods 4 with noise cancelling are {T(Q)} on Amazon UK and the newer AirPods 5 are {T(A5)}. {WH}** Amazon's AirPods 4 price has moved between £95 and £169 in the last two days, so check it before you pay.\n\n"+AMZ
p["deals"]=[d for d in p["deals"] if A5 in d["url"]]+[d for d in p["deals"] if Q not in d["url"] and A5 not in d["url"]]+[ap]; p["updated"]=U; save("airpods-4-deals-uk",p)
p=load("boxing-day-apple-deals-uk"); a="the AirPods 4 with noise cancelling are {{p:%s}}, after £129 for most of December, and the Apple Watch Ultra 4 is"%Q; assert a in p["intro"]
p["intro"]=p["intro"].replace(a,"the best cut is the Apple Watch Ultra 4 at").replace("against a full price of £749, and the SE 3 is",f"against a full price of £749. The AirPods 5 are {T(A5)} and the Apple Watch SE 3 is")
p["deals"]=sorted([d for d in p["deals"] if Q not in d["url"]],key=lambda d:"B0HJBB82TZ" not in d["url"])+[ap]; p["updated"]=U; save("boxing-day-apple-deals-uk",p)
p=load("apple-deals-uk")
p["deals"]=[d for d in p["deals"] if Q not in d["url"]]
if not any(A5 in d["url"] for d in p["deals"]): p["deals"].insert(2,pcard("Apple AirPods 5",A5,"Earbuds","Noise cancelling, open fit."))
p["intro"]=p["intro"].replace("AirPods 4 with ANC {{p:%s}}"%Q,"AirPods 5 {{p:%s}}"%A5)
p["body"]=p["body"].replace("Apple AirPods 4 with Active Noise Cancellation","Apple AirPods 5").replace("Black Friday and Prime Day, then the Boxing Day sale.","Usually Black Friday and Prime Day, though single products get cut at other times."); p["updated"]=U; save("apple-deals-uk",p)
p=load("apple-watch-deals-uk")
for d in p["deals"]:
    if d["url"].endswith("B0FQFNPWC8"): d["note"]=d["note"].replace("£319 until 9 December. ","It was £269 the week before Christmas. ")
p["updated"]=U; save("apple-watch-deals-uk",p)
p=load("google-pixel-watch-4-deals-uk")
p["intro"]=p["intro"].rstrip()+"\n\n**Check the seller on the 45mm.** Its Amazon price has jumped around, so if it looks far cheaper than the 41mm, make sure it's new and sold by Amazon or Google before you buy."
p["updated"]=U; save("google-pixel-watch-4-deals-uk",p)
