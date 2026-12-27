# 27 Dec 21:31: more landers that led with a product Amazon has no price for (or a renewed one) now lead with something new and in stock.
src=open("tools/stale_1227_0630.py").read(); exec(src[:src.index('redo("beats')])
U="2026-12-27"; IN=lambda a,x,y: f"{{{{below:{a}:9999|{x}|{y}}}}}"
def lead(s,intro,seo=None,desc=None,first=(),title=None):
    p=load(s); p["intro"]=SA+intro+"\n\n"+AMZ
    if seo: p["seoTitle"]=seo
    if desc: p["description"]=desc
    if title: p["title"]=title
    f=[d for a in first for d in p["deals"] if a in d["url"]]; p["deals"]=f+[d for d in p["deals"] if d not in f]
    p["updated"]=U; save(s,p)
G="B0H25M1QJS"; BO="B0FN4BNPVL"; MC="B0DCPC2N86"; AB="B0D67G5Y6T"; RED="B094WRT8PD"
p=load("ps5-black-friday-deals-2026"); 
for d in p["deals"]:
    if "B0D6BZ7HHW" in d["url"]: d["url"]=d["url"].replace("B0D6BZ7HHW",AB); d["price"]=row(AB)[0]
    if RED in d["url"]: d["verdict"]="Best when it's in stock"
save("ps5-black-friday-deals-2026",p)
lead("ps5-black-friday-deals-2026",f"the best PS5 deals on Amazon UK today are games: Call of Duty: Black Ops 7 at {T(BO)}, Minecraft at {T(MC)} and Astro Bot at {T(AB)}. GTA 6 is {T(G)} (code in the box).** "+IN(RED,"The DualSense controller in Cosmic Red is {{p:%s}}."%RED,"The DualSense controller in Cosmic Red, £37.67 on 26 December, has no Amazon price at the moment.")+" Consoles only appear in small drops at other shops: see our [PS5 stock page](/guides/ps5-stock-uk/).","PS5 Deals UK Today: GTA 6 {{p:%s}}, Black Ops 7 {{p:%s}}"%(G,BO),first=(BO,AB,MC,G))
p=load("boxing-day-ps5-deals-uk")
for d in p["deals"]:
    if "B0D6BZ7HHW" in d["url"]: d["url"]=d["url"].replace("B0D6BZ7HHW",AB); d["price"]=row(AB)[0]
save("boxing-day-ps5-deals-uk",p)
lead("boxing-day-ps5-deals-uk",f"on Amazon UK today, Call of Duty: Black Ops 7 is {T(BO)}, Minecraft {T(MC)} and Astro Bot {T(AB)}.** "+IN(RED,"The DualSense controller is {{p:%s}}."%RED,"The £37.67 DualSense controller has no Amazon price at the moment, so it may be sold out.")+" Games and controllers are where the PS5 savings are.","Boxing Day PS5 Deals UK 2026: From {{p:%s}} Today (Checked {{checked}})"%BO,first=(BO,AB,MC))
p=load("ps5-stock-uk"); a="a DualSense controller is {{p:%s}}, Black Ops 7"%RED; assert a in p["intro"]; p["intro"]=p["intro"].replace(a,"Black Ops 7"); p["updated"]=U; save("ps5-stock-uk",p)
DW="B094WLFGD3"; GP="B09QD41ZTJ"; CT="B0DHY8DC6R"; ED="B0HL8TWPPR"
lead("dualsense-controller-deals-uk",IN(DW,"the cheapest PS5 DualSense controller on Amazon UK is {{p:%s}}."%DW,"the cheapest DualSense colours, £37.67 on 26 December, have no Amazon price at the moment, so they may be sold out.")+f" Galactic Purple is {T(GP)} and Chroma Teal {T(CT)}. The pro version, the DualSense Edge, is {T(ED)}.** If you're not in a hurry, wait: these controllers have dropped to about half that several times this month.","PS5 DualSense Controller Deals UK: Today's Prices by Colour",first=(DW,) if row(DW) and False else ())
M5="B0GR19VZ4T"; M4="B0F5ZMPCV4"; NEO="B0GR6DBM61"; M515="B0GR12PT91"
lead("macbook-air-deals-uk",f"the cheapest new MacBook Air on Amazon UK today is the 13-inch M5 at {T(M5)}, and the 15-inch M5 is {T(M515)}. On a tighter budget, the MacBook Neo starts at {T(NEO)}.** The 13-inch M4 is {T(M4)} at the moment.","MacBook Air Deals UK Today: New M5 from {{p:%s}} (Checked {{checked}})"%M5,first=(M5,M515))
VP="B0BB7KK5Y6"; VP2="B0BB7KPPRH"; VN="B092W97RH8"; VL="B0C78KHF43"
p=load("nespresso-deals-uk")
if not any(VP2 in d["url"] for d in p["deals"]): p["deals"].insert(0,pcard("Nespresso Vertuo Pop by De'Longhi",VP2,"Cheapest Nespresso in stock","The small Vertuo machine. Amazon sells each colour at its own price."))
save("nespresso-deals-uk",p)
lead("nespresso-deals-uk",f"the cheapest new Nespresso machine on Amazon UK is the Vertuo Pop at {T(VP2)}. The Vertuo Next, with a bigger tank, is {T(VN)}, and the Vertuo Lattissima with a built-in milk frother is {T(VL)}.** The price changes by colour, so check them all.","Nespresso Deals UK Today: Vertuo Pop {{p:%s}}, Vertuo Next {{p:%s}}"%(VP2,VN),first=(VP2,))
MG="B00400OMU0"; BP="B07Q2LS4XK"
p=load("boxing-day-coffee-machine-deals-uk")
for d in p["deals"]:
    if d.get("verdict")=="Wait for the sale": d["verdict"]="Compare the price history"
    if VP in d["url"]: d["url"]=d["url"].replace(VP,VP2); d["price"]=row(VP2)[0]
p["intro"]=SA+f"the best coffee machine cut on Amazon UK is the Sage Bambino Plus at {T(BP)}. The De'Longhi Magnifica S is the cheapest bean-to-cup worth having at {T(MG)}, and the cheapest Nespresso is the Vertuo Pop at {T(VP2)}.**\n\n"+p["intro"].split("\n\n",1)[1]
p["updated"]=U; save("boxing-day-coffee-machine-deals-uk",p)
D="B0GMKJ3T9X"; DM="B0DKLH4NPS"; E8="B0DTQFN969"; E5="B09B2R18PG"; E11="B0DTQM7MHB"; SP="B0C2GGRBZR"
lead("echo-dot-deals-uk",f"the Echo Dot is {T(D)} on Amazon UK and the bigger-sounding Echo Dot Max is {T(DM)}.** For music, the Dot Max is the one to buy. The Echo Spot alarm clock is {T(SP)}, and if you want a screen the Echo Show 5 is {T(E5)}. Amazon hasn't said when its December device sale ends.","Echo Dot Deals UK Today: Dot {{p:%s}}, Dot Max {{p:%s}}"%(D,DM))
lead("echo-show-deals-uk",IN(E8,"the best Echo Show deal is the Echo Show 8 at {{p:%s}}."%E8,"the Echo Show 11 is the best one in stock, because the Echo Show 8 (£114.99 in the sale) has no Amazon price at the moment.")+f" The Echo Show 11 is {T(E11)}, the Echo Show 5 is {T(E5)} and the Echo Spot alarm clock is {T(SP)}.**","Echo Show Deals UK Today: Show 5 {{p:%s}}, Show 11 {{p:%s}}"%(E5,E11))
PW="B0CFPWLGF2"; KN="B0G4SM81G1"; PK="B0CFPL588V"; CS="B0CX8MQF7R"; SC="B0FC254WQH"
lead("kindle-black-friday-deals-2026",f"the best Kindle deals in stock on Amazon UK are the newest basic Kindle at {T(KN)}, the Paperwhite Kids at {T(PK)} and the colour Kindle Colorsoft (2024) at {T(CS)}.** "+IN(PW,"The standard Paperwhite is {{p:%s}}."%PW,"The standard Paperwhite, £134.99 in the sale, has no Amazon price at the moment, so it may be out of stock.")+f" Skip the older 2024 basic Kindle: at {T('B0CP31T5M6')} it costs more than the newer model.","Kindle Deals UK Today: Kindle {{p:%s}}, Colorsoft {{p:%s}}"%(KN,CS),first=(KN,PK,CS))
SW="B0HPFMF49X"; MKB="B0HLP9TSYK"
lead("nintendo-switch-2-console-deals-uk",f"the Nintendo Switch 2 console is {T(SW)} on Amazon UK.** "+IN(MKB,"The Mario Kart World bundle is {{p:%s}}: it only saves money if it costs less than the console plus the download game."%MKB,"The Mario Kart World bundle has no Amazon price at the moment, so it may be out of stock."))
