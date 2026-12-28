# 28 Dec 21:31: all-year DIY, baby and pet gaps (no Bing volumes tonight: lookup limit).
exec(open("tools/_hdr1218b.py").read())
import os, sys
NEW=[]
NEWP = {
"B0187EEUN8":(26.95,"Safety 1st SecureTech Gate, Baby Stair Gate 73-80 cm, White","21dHPnSDnsL"),
"B001KC05PW":(26.99,"Munchkin Lindam Sure Shut Porte Baby Stair Gate, Pressure Fit, White","31pzmdMF3lL"),
"B00BEWVWYG":(47.49,"BabyDan MultiDan Wooden Stair Gate, 60.5-102 cm, Screw-Mounted","41s3boZu6KL"),
"B0B65FV2ZV":(37.99,"PawHut Dog Gate Extra Wide 74-148cm, Pressure Mount","31d9g55IsdL"),
"B07HJDTMQC":(89.99,"Evolution Power Tools R185CCSX Circular Saw With 1020 mm Track","41TD+LlHhgL"),
"B0H8X9PSVM":(36.99,"DEKO 1200W Corded Circular Saw, 165mm","4139q7HC2IL"),
"B0CZHNWQCP":(71.39,"INGCO 20V 140mm Cordless Circular Saw with 4.0Ah Battery and Charger","41frvTjUBFL"),
"B0FQV9C2M1":(74,"Bosch Cordless Circular Saw EasyCirc 18V-48","41xVi67iYFL"),
"B0796WKZRD":(133.99,"Makita DSS611Z 18V LXT Circular Saw with Type 3 Case","51w8StFmtyL"),
"B013ERLQDK":(12.59,"STANLEY 16in Essential Lightweight Tool Box, STST1-75518","31lAqgOcR-L"),
"B08GBTM2GT":(27.99,"DEWALT IP54 TSTAK Tool Box with Metal Latches, DWST83346-1","51Lbhk8HBDL"),
"B07JR7TK6V":(69.99,"VonHaus Tool Chest, Lockable Metal Tool Box with 6 Drawers","41X1nCxUdKL"),
"B087JR65KJ":(113,"STANLEY Modular Rolling Storage Tool Box, STST83319-1, 3-in-1","41j+6QXJQPL"),
"B0993FV5SN":(155.17,"Milwaukee PACKOUT 2 Drawer Tool Box, Black","21+9EZOikoL"),
"B01M8JT6FT":(16.12,"rabbitgoo Dog Harness Large Dog, No Pull with Front Clip & Handle, L","41mMZY1oxiL"),
"B0DKJN2KT7":(22.89,"JULIUS-K9 IDC Powerharness, S, Black","41jp6gLC4CL"),
"B0CLB65P5L":(49.95,"Ruffwear Front Range Dog Harness, Red Canyon, Small","41B8b2M1V0L"),
"B0HFC59GPF":(5.05,"OSDUE Dog Harness and Leash Set, Mesh, XS, Cyan","41diinZebiL"),
}
if "inject" in sys.argv:  # run after the price bot has finished, so the two don't edit data/amz-prices.json at once
    raw=open("data/amz-prices.json").read(); pr=json.loads(raw); lines=raw.split("\n",2); ind=(len(lines[1])-len(lines[1].lstrip())) if len(lines)>1 and lines[1].strip() else None; n=0
    for a,(p,t,im) in NEWP.items():
        if "asin="+a in pr: continue
        pr["asin="+a]={"p":p,"at":"2026-12-28T21:45:00.000Z","title":t,"img":f"https://m.media-amazon.com/images/I/{im}._SL500_.jpg","asin":a,"h":[["2026-12-28",p,a]]}; n+=1
    open("data/amz-prices.json","w").write(json.dumps(pr,ensure_ascii=False,indent=ind,separators=None if ind else (",",":"))+("\n" if raw.endswith("\n") else "")); print("injected",n); sys.exit()
for a,(p,t,im) in NEWP.items(): BY[a]={"p":p,"at":"2026-12-28T21:45","title":t,"asin":a}
T={a:(v["p"],v["title"]) for a,v in BY.items() if v.get("p")}
def best(slug, thing, short, picks, faqs, see, tags=("home",)):
    lead, cheap = picks[0][1], min(picks, key=lambda x: T[x[1]][0])[1]
    seo = f"Best {thing} UK: Top Picks from {P(cheap)} (Prices Checked {{{{checked}}}})"
    faqs = faqs + [("How did you choose these?", "By today's Amazon UK price, the features on each listing and how well known the model is. We haven't lab-tested them; we track the prices every morning so you can see what each one really costs.")]
    page(slug, f"Best {thing} UK: which to buy and today's prices", seo, f"The best {' '.join(w if w in ('WiFi','SD','SSDs','PCs','USB','TVs') else w[0].lower()+w[1:] for w in thing.split())} to buy in the UK, with today's Amazon prices from {P(cheap)}: our top pick, the cheapest worth having and the upgrade.", short, picks, faqs, see, tags)
g="great"; o="good"





best("best-stair-gate-uk","Stair Gates",f"for doorways and the bottom of the stairs, the Safety 1st SecureTech ({P('B0187EEUN8')}) is our pick, because it needs no drilling. For the top of the stairs, choose the screw-fixed BabyDan MultiDan at {P('B00BEWVWYG')}. Measure your gap before you order",
[("Safety 1st SecureTech, 73-80cm","B0187EEUN8","Best for doorways, and cheapest",g,"Pressure fit, opens with one hand and has a double lock."),("BabyDan MultiDan, 60.5-102cm","B00BEWVWYG","Best for the top of the stairs",g,"Beech wood that screws to the wall."),("Lindam Sure Shut Porte","B001KC05PW","Best known alternative",g,"Pressure fit, from Munchkin."),("PawHut extra wide, 74-148cm","B0B65FV2ZV","Best for wide gaps and dogs",o,"Pressure fit with extensions. Sold as a dog gate, so check it suits your child.")],
[("Which gate is safe at the top of the stairs?","One that screws to the wall. Pressure-fit gates have a bar across the floor that you can trip over, and they can be pushed loose."),("When should I fit a stair gate?","Before your baby starts to crawl, often around six months."),("When should I take it down?","When your child can climb it or open it, often around two years. A child who climbs a gate can fall from higher up."),("What safety standard should I look for?","BS EN 1930, the standard for children's safety barriers. A gate made only for pets may not meet it."),("How do I measure?","Measure the gap at its narrowest point, at the skirting board and higher up, and compare both with the gate's range.")],
[("Best cot","best-cot-uk"),("Best baby monitor","best-baby-monitor-uk"),("Best pushchair","best-pushchair-uk")])
best("best-circular-saw-uk","Circular Saws",f"the Evolution R185CCSX ({P('B07HJDTMQC')}) is our pick, because it comes with a guide track and its blade cuts wood, metal and plastic. The cheapest is the DEKO corded saw at {P('B0H8X9PSVM')}, and a cordless one with its battery is {P('B0CZHNWQCP')}",
[("Evolution R185CCSX with track","B07HJDTMQC","Best overall",g,"Corded, with a track of just over 1m for straight cuts."),("DEKO 1200W corded, 165mm","B0H8X9PSVM","Cheapest",g,"Cuts up to 55mm deep as listed."),("Ingco 20V cordless, with battery","B0CZHNWQCP","Best cordless set",g,"Includes a 4Ah battery and a charger."),("Bosch EasyCirc 18V-48","B0FQV9C2M1","Best if you own Bosch 18V tools",o,"Check whether the listing includes a battery."),("Makita DSS611Z 18V, body only","B0796WKZRD","Best if you own Makita LXT tools",o,"Comes with a case, but no battery.")],
[("What size circular saw do I need?","A 165mm blade cuts most boards and worktops. Choose 185mm or bigger for thick timber."),("Corded or cordless?","Corded is cheaper and never runs flat. Cordless is easier outdoors, and best value if you already own batteries that fit."),("What does body only mean?","The saw comes without a battery or charger. It only makes sense if you own ones from the same range."),("What safety gear do I need?","Eye and ear protection and a dust mask. Clamp the wood, keep both hands on the saw, and unplug it or take out the battery before you change the blade.")],
[("Best cordless drill","best-cordless-drill-uk"),("Best tool box","best-tool-box-uk"),("Best chainsaw","best-chainsaw-uk")])
best("best-tool-box-uk","Tool Boxes",f"the DeWalt TSTAK ({P('B08GBTM2GT')}) is our pick, because it keeps out dust and splashes and stacks with others in the range. The cheapest is a 16-inch Stanley at {P('B013ERLQDK')}, and a metal chest with six drawers is {P('B07JR7TK6V')}",
[("DeWalt TSTAK, IP54","B08GBTM2GT","Best overall",g,"Metal latches, and it stacks."),("Stanley Essential 16-inch","B013ERLQDK","Best for home, and cheapest",g,"With a lift-out tray and small-parts organisers."),("VonHaus 6-drawer metal chest","B07JR7TK6V","Best for the garage",g,"Lockable, with drawers for small tools."),("Stanley 3-in-1 rolling box","B087JR65KJ","Best on wheels",o,"Holds up to 45kg, with a pull-out handle."),("Milwaukee Packout 2-drawer","B0993FV5SN","Best for trade use",o,"Fits the Packout stacking system.")],
[("What size tool box do I need?","16 inches holds a basic home kit. Measure your longest tool, often a saw or a level, and compare it with the inside length."),("Plastic or metal?","Plastic is lighter and won't rust. Metal is tougher and better for heavy tools that stay in one place."),("What does IP54 mean?","It limits dust getting in and copes with splashes. It isn't waterproof."),("Are stacking systems worth it?","Yes if you carry a lot of tools. Pick one brand and stay with it, because most don't fit each other.")],
[("Best cordless drill","best-cordless-drill-uk"),("Best circular saw","best-circular-saw-uk"),("Best ladder","best-ladder-uk")])
best("best-dog-harness-uk","Dog Harnesses",f"the Rabbitgoo no-pull harness ({P('B01M8JT6FT')}) is our pick, because it has a front clip that helps with pulling. The Julius-K9 IDC is the quick-to-fit one at {P('B0DKJN2KT7')}, and the padded Ruffwear Front Range is {P('B0CLB65P5L')}. Prices change by size",
[("Rabbitgoo no-pull harness","B01M8JT6FT","Best for dogs that pull",g,"Front and back clips, with a handle."),("Julius-K9 IDC Powerharness","B0DKJN2KT7","Best quick fit",g,"Goes over the head and has a handle and reflective trim."),("Osdue mesh harness and lead","B0HFC59GPF","Best for puppies, and cheapest",g,"Soft mesh, with a lead included."),("Ruffwear Front Range","B0CLB65P5L","Best for long walks",o,"Foam padded, and adjusts in four places.")],
[("How should a dog harness fit?","You should be able to slide two fingers under every strap. It shouldn't rub behind the front legs or press on the throat."),("How do I measure my dog?","Measure around the widest part of the chest, just behind the front legs, and use the brand's size chart."),("Is a harness better than a collar?","For many dogs, yes: it keeps pressure off the neck. That matters most for dogs that pull and for flat-faced breeds."),("Does my dog still need a collar and tag?","Yes. In the UK, a dog in a public place must wear a collar or harness with the owner's name and address on it."),("Do no-pull harnesses work?","A front clip turns the dog towards you when it pulls. It works best alongside training.")],
[("Best dog bed","best-dog-bed-uk"),("Best cat litter","best-cat-litter-uk")],("pets",))

for s in NEW:
    f=f"content/posts/guide-{s}.json"; q=json.load(open(f)); q["date"]=q["updated"]="2026-12-28"
    if not s.startswith(("best-","2027-")):
        n={"printer-ink-deals-uk":"Printer ink UK: today's cheapest prices for HP, Canon and Epson","household-essentials-deals-uk":"Household essentials UK: today's Amazon prices"}[s]
        q["title"]=n; q["seoTitle"]=q["seoTitle"].replace("Best ","",1).replace("Top Picks from","From")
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
