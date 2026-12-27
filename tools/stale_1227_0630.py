# 27 Dec 06:30: product guides whose intro still carried a 1-19 December "checked" date. Rewritten from today's prices.
src=open("tools/pages_1226_2131.py").read(); src=src[:src.index("PC=")].replace("open(\"tools/new_pages_1226_1231.py\").read()","open(\"tools/new_pages_1226_1231.py\").read().replace('==\"2026-12-26\"','>=\"2026-12-26\"')"); exec(src)
AMZ="Amazon prices on each card refresh every morning."
SA="**Short answer (checked {{checked}}): "
def redo(s,title,seo,desc,short,cards=None,tail="",body=()):
    p=load(s); p["title"],p["seoTitle"],p["description"]=title,seo,desc
    p["intro"]=SA+short+"**\n\n"+(tail+" " if tail else "")+AMZ
    if cards: p["deals"]=[pcard(*c) for c in cards]
    for a,b in body:
        if a not in p["body"]: print("MISS",s,a[:60])
        p["body"]=p["body"].replace(a,b)
    p["updated"]="2026-12-27"; save(s,p)
redo("beats-deals-uk","Beats deals UK: headphones, earbuds and the Pill","Beats Deals UK Today: Studio Pro {{p:B0C95J98LV}}, Powerbeats Pro 2 {{p:B0DT4W6GGL}}","Beats deals on Amazon UK today: Studio Pro, Powerbeats Pro 2, Solo 4, Studio Buds+ and the Pill speaker, checked against the rest of December.",
 f"the best Beats deals on Amazon UK are the Studio Pro noise-cancelling headphones at {T('B0C95J98LV')} and the Powerbeats Pro 2 at {T('B0DT4W6GGL')}, both their lowest prices this December on our 27 December check. The cheapest Beats are the Solo Buds at {T('B0D3JHB24Q')}",
 [("Beats Studio Pro over-ear headphones","B0C95J98LV","Best Beats deal","Noise cancelling, 40-hour battery."),("Beats Powerbeats Pro 2","B0DT4W6GGL","Best for sport","Ear hooks and a heart-rate monitor."),("Beats Solo 4 on-ear headphones","B0CZPMXGSH","Best on-ear"),("Beats Studio Buds+","B0C384VMY2","Best small earbuds","Noise cancelling."),("Beats Pill speaker","B0D4XTCY6L","Best speaker"),("Beats Solo Buds","B0D3JHB24Q","Cheapest Beats","No noise cancelling.")])
redo("airpods-5-vs-airpods-pro-3","AirPods 5 vs AirPods Pro 3: which to buy","AirPods 5 vs AirPods Pro 3: Which to Buy? (UK Prices Today: {{p:B0HJB781TY}} vs {{p:B0FQF32239}})",load("airpods-5-vs-airpods-pro-3")["description"],
 f"buy the AirPods 5 ({T('B0HJB781TY')} on Amazon) unless you commute or fly a lot; then the AirPods Pro 3 ({T('B0FQF32239')}) are worth the extra money")
redo("ninja-double-stack-deals-uk","Ninja Double Stack deals UK: today's price and cheaper alternatives","Ninja Double Stack Deals UK Today: {{p:B0D3V52R7T}} on Amazon","Ninja Double Stack air fryer prices on Amazon UK today, which size to buy and the cheaper two-drawer alternatives.",
 f"the 7.6L Ninja Double Stack (SL300UK) is {T('B0D3V52R7T')} on Amazon and the bigger XL (SL400UK) is {T('B0CXTPK12L')}. If you'd rather spend less, the side-by-side Ninja Foodi Dual Zone AF300UK is {T('B08CN3G4N9')}",
 [("Ninja Double Stack 7.6L (SL300UK)","B0D3V52R7T","Best Double Stack deal","Stacked drawers take up less worktop."),("Ninja Double Stack XL 9.5L (SL400UK)","B0CXTPK12L","Best for big meals"),("Ninja Foodi Dual Zone 7.6L (AF300UK)","B08CN3G4N9","Best cheaper alternative","Same capacity, side by side.")])
redo("ghd-black-friday-deals-2026","ghd deals UK: Platinum+, Gold and Original prices today","ghd Deals UK Today: Gold {{p:B0CFFTMVJN}}, Platinum+ {{p:B0CFFXF7WB}}","ghd deals on Amazon UK today: straighteners, curlers and dryers, with how today's prices compare with the rest of December.",
 f"the best ghd deal on Amazon UK is the Gold straightener at {T('B0CFFTMVJN')}, its lowest price this December and down from £199. The Platinum+ is {T('B0CFFXF7WB')} (it was £186.99 in mid-December) and the Original is the cheapest at {T('B0CCW5862B')}",
 [("ghd Gold straightener","B0CFFTMVJN","Best ghd deal"),("ghd Platinum+ straightener","B0CFFXF7WB","Best for coloured hair"),("ghd Original straightener","B0CCW5862B","Cheapest ghd straightener"),("ghd Chronos Curve curling tong, 26mm","B0FM4KKJCS","Best for curls"),("ghd Helios hair dryer (Plum)","B084GMQT1X","Best dryer","It was £125.40 earlier in December."),("ghd Air hair dryer","B0CWH7H8GD","Cheapest ghd dryer"),("ghd Duet Style 2-in-1 hot air styler","B0BRYP7SWH","Dries and straightens")])
redo("coffee-machine-black-friday-deals-2026","Coffee machine deals UK: De'Longhi, Sage, Ninja and Nespresso","Coffee Machine Deals UK Today: Sage Barista Express {{p:B077YZXR1W}}","The best coffee machine deals on Amazon UK today: Sage, De'Longhi, Ninja, Philips and Nespresso, checked against the rest of December.",
 f"the best coffee machine deal on Amazon UK is the Sage Barista Express at {T('B077YZXR1W')}, down from £629 earlier in December. The compact Sage Bambino Plus is {T('B07Q2LS4XK')}, and for pods the Nespresso Vertuo Pop is {T('B0BB7KPPRH')}",
 [("Sage Barista Express","B077YZXR1W","Best deal","Built-in grinder."),("Sage Bambino Plus (Black Truffle)","B07Q2LS4XK","Best small espresso machine","Steams milk by itself."),("Sage Barista Pro","B07NPDSPKV","Best upgrade","Heats up faster than the Express."),("De'Longhi Magnifica Start","B0GPDP94CJ","Best automatic","Bean to cup at the press of a button."),("De'Longhi Dedica Style","B06X3Z9MF3","Best cheap espresso machine","You need ground coffee or a grinder."),("De'Longhi La Specialista Arte","B0BGSWZM69","Best De'Longhi with a grinder"),("Philips Baristina","B0GX6SV4Z7","Easiest to use","The milk frother is sold separately."),("Nespresso Vertuo Pop","B0BB7KPPRH","Best for pods")])
redo("le-creuset-black-friday-deals-2026","Le Creuset deals UK: the best prices today","Le Creuset Deals UK Today: Casseroles from {{p:B00YUYWGL8}}","Le Creuset deals on Amazon UK today: the cheapest casserole colours, and how the prices compare with the rest of December.",
 f"the best Le Creuset deals on Amazon UK are the 20cm round casserole in Caribbean at {T('B00YUYWGL8')} (it was £225.25 earlier in December) and the bigger 24cm in Bamboo at {T('B09TRHDJFH')}. A set of four stoneware mugs is {T('B0H9SP7NJQ')}",
 [("Le Creuset 24cm round casserole, Bamboo","B09TRHDJFH","Best Le Creuset deal","4.2L, the size that suits most families."),("Le Creuset 20cm round casserole, Caribbean","B00YUYWGL8","Best small casserole","2.4L."),("Le Creuset 27cm oval casserole, Nuit","B0HNP1F3SH","Best for a whole chicken","4.1L."),("Le Creuset 24cm round casserole, Volcanic","B00VA5H8AY","Best in classic orange","4.2L."),("Le Creuset stoneware mugs, set of 4, Cream","B0H9SP7NJQ","Best under £50","380ml each.")],"Prices change by colour, so check the colour on the listing before you buy.")
redo("shark-black-friday-deals-2026","Shark vacuum deals UK: today's Amazon prices","Shark Vacuum Deals UK Today: Robot {{p:B0HKNR8PLX}}, Cordless {{p:B0DSR14R6J}}","Shark vacuum deals on Amazon UK today: robot, cordless and the Glossi hair tool, with which prices are really lower.",
 f"the best Shark vacuum deals on Amazon UK are the PowerDetect Speed cordless at {T('B0H9YYWSJR')} and the Navigator robot vacuum and mop at {T('B0HKNR8PLX')}, both well down on earlier in December. The cheapest cordless is the PowerPro in navy at {T('B0DSR14R6J')}",
 [("Shark PowerDetect Speed cordless","B0H9YYWSJR","Best cordless deal","60-minute battery as listed."),("Shark Navigator 2-in-1 robot vacuum and mop","B0HKNR8PLX","Best robot deal","Empties itself into its base."),("Shark PowerPro cordless (Navy, IZ380UK)","B0DSR14R6J","Cheapest cordless"),("Shark Matrix Plus robot vacuum and mop","B0D6C16JC6","Best robot upgrade","Self-emptying, maps your home."),("Shark Glossi 2-in-1 hot tool","B0GJ6LSX8T","Hair tool")],"The Shark Stratos was £229 around Christmas and has gone back up, so wait for that one to drop.")
A=load("best-tablet-for-kids-uk")
redo("best-tablet-for-kids-uk","Best tablet for kids UK: which to buy","Best Tablet for Kids UK: Amazon Kids Tablet 8 {{p:B0FLB5ZSS2}}",A["description"].replace("Christmas 2026","2027"),
 f"the best tablet for kids under 10 is the Amazon Kids Tablet 8 at {T('B0FLB5ZSS2')}, because it comes with a tough case, a two-year worry-free guarantee and a year of Amazon Kids+. For reading, the Kindle Kids is {T('B0GP6R4X8R')}")
redo("airpods-pro-3-case-uk","Best AirPods Pro 3 cases UK: 7 picks from £4.99","Best AirPods Pro 3 Case UK: 7 Picks from {{p:B0FNBPKPQX}}",load("airpods-pro-3-case-uk")["description"],
 f"the Spigen Rugged Armor ({T('B0FCV8KYYK')}) is the best AirPods Pro 3 case for most people, the ESR MagSafe case ({T('B0FGXSSB1Y')}) is the pick if you charge on a MagSafe pad, and R-fun's silicone case ({T('B0FNBPKPQX')}) is the best cheap one",None,"Make sure you buy a case made for the **AirPods Pro 3 (2025)**: the shape changed, so AirPods Pro 2 cases don't fit properly.")

def sec(s,start,end,new):
    p=load(s); b=p["body"]; i=b.index(start); j=b.index(end,i+3) if end else len(b); p["body"]=b[:i]+new+b[j:]; save(s,p)
W="### Will the Ninja"
sec("ninja-double-stack-deals-uk","## Which Ninja","### Is the",f"""## Which Ninja air fryer should I buy?

- **Small kitchen, big family:** Ninja Double Stack XL ({P('B0CXTPK12L')}). Two drawers stacked, so it's narrow.
- **Small kitchen, up to four people:** Ninja Double Stack 7.6L ({P('B0D3V52R7T')}).
- **Lots of worktop:** Ninja Foodi Dual Zone AF300UK ({P('B08CN3G4N9')}) does the same job side by side.

""")
sec("ninja-double-stack-deals-uk","### Will the Ninja","See also:","### Will the Ninja Double Stack be cheaper in the January sales?\n\nIt could be: it was cheaper in Black Friday week. Compare today's price with its price history before you buy.\n\n")
sec("ghd-black-friday-deals-2026","Today the **Platinum+**","## Which ghd",f"Today the **Platinum+** is {P('B0CFFXF7WB')}, the **Helios** {P('B084GMQT1X')}, the **Gold** {P('B0CFFTMVJN')} and the **Original** {P('B0CCW5862B')}, so you can compare each one with its target.\n\n")
b=load("ghd-black-friday-deals-2026")["body"]; i=b.index("### Is it worth buying ghd straighteners before Christmas?"); j=b.index("\n#",i+5); p=load("ghd-black-friday-deals-2026"); p["body"]=(b[:i]+"### Should I buy ghd straighteners now?\n\nYes if today's price is at or below the target above. If it's well over, wait, because ghd prices drop several times a year.\n"+b[j:]).replace("Where is cheapest for ghd for Christmas?","Where is cheapest for ghd?").replace("The next big chance is usually Boxing Day. In recent years","The January sales are on now. In recent years"); save("ghd-black-friday-deals-2026",p)
p=load("coffee-machine-black-friday-deals-2026"); p["body"]=p["body"].replace("The next big sale is Boxing Day, too late for Christmas, so if a machine is at the target price above, buying now is sensible.","The January sales are on now, so if a machine is at the target price above, buying now is sensible."); save("coffee-machine-black-friday-deals-2026",p)
p=load("le-creuset-black-friday-deals-2026"); p["body"]=p["body"].replace(", it was £203.03 in Caribbean in late October, and it's £186.65 today.",", and we've seen it at £160.30 (Bamboo) and £186.65 (Caribbean) this December.").replace("under £160.","under £165."); save("le-creuset-black-friday-deals-2026",p)
sec("shark-black-friday-deals-2026","## When do Shark prices drop again?","### Are Shark's discounts real?","## When do Shark prices drop?\n\nBlack Friday and the Boxing Day and January sales are the big ones, when Amazon, Argos, Currys and Shark's own site tend to match each other. Prices also move in between, so check the price history.\n\n### Will Shark vacuums be cheaper later in January?\n\nSome may be. The Stratos dropped to £229 for a few days around Christmas, then went back up, so a good price doesn't always last.\n\n")
sec("best-tablet-for-kids-uk","## Which to buy","### What is",f"""## Which to buy

- **Ages 3 to 9:** Amazon Kids Tablet 8 ({P('B0FLB5ZSS2')}). Kid-proof case, guarantee and Kids+ content.
- **Reading only:** Kindle Kids ({P('B0GP6R4X8R')}).
- **Older children who want Google apps:** a Samsung or Lenovo tablet. Check today's price on the cards below.

""")
sec("beats-deals-uk","## Which to buy","### Are Beats",f"""## Which to buy

- **Noise cancelling:** Beats Studio Pro ({P('B0C95J98LV')}).
- **For the gym:** Powerbeats Pro 2 ({P('B0DT4W6GGL')}).
- **On-ear:** Solo 4 ({P('B0CZPMXGSH')}).
- **Speaker:** Beats Pill ({P('B0D4XTCY6L')}).

""")
p=load("airpods-5-vs-airpods-pro-3"); p["body"]=p["body"].replace("AirPods 5, £109.",f"AirPods 5 ({P('B0HJB781TY')}).").replace("AirPods Pro 3, £189.",f"AirPods Pro 3 ({P('B0FQF32239')}).").replace("Yes, on Amazon UK at £189 (7 Dec 2026).",f"Yes, on Amazon UK at {P('B0FQF32239')}."); save("airpods-5-vs-airpods-pro-3",p)
# --- sweep: "- **Pick:** Name, £X" bullets whose £X is exactly one card's stored Amazon price become live prices
import glob,re
n=0; files=set()
for f in glob.glob("content/posts/guide-*.json"):
    p=json.load(open(f))
    if p.get("archived"): continue
    m={}
    for d in p.get("deals") or []:
        a=re.search(r"/dp/(\w{10})",d.get("url") or "")
        if a and isinstance(d.get("price"),(int,float)): m.setdefault(f"£{d['price']:g}" if d["price"]==int(d["price"]) else f"£{d['price']:.2f}",set()).add(a.group(1))
    out=[]
    for l in p["body"].split("\n"):
        if l.startswith("- **") and "{{p:" not in l and not re.search(r"was|RRP|aim|lowest|target|last|Black Friday|under £|above £|from £|\\d{1,2} (Nov|Dec)",l,re.I):
            for v in re.findall(r"£\d[\d,]*(?:\.\d\d)?",l):
                s_=m.get(v.replace(",",""))
                if s_ and len(s_)==1: l=re.sub(re.escape(v)+r"(?![\d.]\d)","{{p:"+next(iter(s_))+"}}",l,count=1); n+=1; files.add(f)
        out.append(l)
    nb="\n".join(out)
    if nb!=p["body"]: p["body"]=nb; json.dump(p,open(f,"w"),indent=2,ensure_ascii=False)
print("ok; live prices put into",n,"bullets on",len(files),"guides")
