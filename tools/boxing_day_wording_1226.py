# 26 Dec: Boxing Day guides still said "wait for Boxing Day". Also apple-watch-deals-uk (top landing page) led with a 20 Dec price.
import json,re
def ed(s,subs,fields=("title","seoTitle","description","intro","body")):
    f=f"content/posts/guide-{s}.json"; p=json.load(open(f))
    for a,b in subs:
        hit=False
        for k in fields:
            if a in (p.get(k) or ""): p[k]=p[k].replace(a,b); hit=True
        if not hit: print("MISS",s,"|",a[:80])
    p["updated"]="2026-12-26"; json.dump(p,open(f,"w"),indent=2,ensure_ascii=False)
CK="See which prices really dropped in our [Boxing Day price check](/boxing-day-price-check-2026/)."
import glob
for f in glob.glob("content/posts/guide-boxing-day-*.json"):
    p=json.load(open(f)); o=json.dumps(p)
    for k in ("title","seoTitle","description","intro","body"):
        t=p.get(k) or ""
        t=re.sub(r"Boxing Day is Saturday 26 December 2026, and many shops put their sale prices online from Christmas Eve\.( Amazon hasn't announced a named Boxing Day sale this year \(checked 16 December\), so judge| Judge) each price against what it cost before Christmas\. That's what this page is for\.","The Boxing Day sales are on. Judge each price against what it cost before Christmas. "+CK,t)
        t=t.replace("the prices to beat","today's prices checked").replace("Prices to Beat","Today's Prices").replace("## The prices to beat on Boxing Day","## Today's prices against December's")
        t=t.replace("\"Worth buying\" is the lowest price we'd recorded by 16 December, so a Boxing Day \"deal\" above it isn't one.","The last figure on each line is the lowest price we'd recorded by 16 December. A Boxing Day \"deal\" above it isn't one.")
        t=re.sub(r"\*\*Worth buying on Boxing Day at (£[\d,.]+) or less\.\*\*",r"**A real deal at \1 or less.**",t)
        t=t.replace("today's price and what to expect","today's prices").replace("what to pay on 26 December","what to pay")
        p[k]=t
    if json.dumps(p)!=o: p["updated"]="2026-12-26"; json.dump(p,open(f,"w"),indent=2,ensure_ascii=False)
ed("boxing-day-air-fryer-deals-uk",[("the one to wait for is the Ninja CRISPi PRO XL: it's {{p:B0G8K46DDM}} today but was £159.99 earlier this month. If you need an air fryer now, the 8-litre Instant Vortex Dual is {{p:B0DMDZW5BJ}} and hasn't moved since we started checking.","the 8-litre Instant Vortex Dual is {{p:B0DMDZW5BJ}} and the Ninja Double Stack 7.6L is {{p:B0D3V52R7T}} today. The Ninja CRISPi PRO XL is {{p:B0G8K46DDM}}; it was £159.99 earlier this month, so wait if it's above that.")])
ed("boxing-day-coffee-machine-deals-uk",[("Wait for the Sage Bambino Plus: it's {{p:B07Q2LS4XK}} today but was £359 this month.","The Sage Bambino Plus is {{p:B07Q2LS4XK}}; the lowest we'd seen by 16 December was £359.")])
ed("boxing-day-vacuum-deals-uk",[("The one to wait for is the V10 Konical with its auto-empty dock: it's {{p:B0GR5PGML1}} today but was £394 earlier this month.","The V10 Konical with its auto-empty dock is {{p:B0GR5PGML1}}; the lowest we'd seen by 16 December was £394."),("## Which is the safer wait?","## Which could still drop?"),(" The V8 Origin and PowerPro Pet are already at or near their lowest.","")])
ed("boxing-day-headphones-deals-uk",[("Beats Studio Pro are the standout at {{p:B0C95J98LV}} on Amazon today, down from £159 on 14 December. Sony's WH-1000XM5 are {{p:B09Y2MYL5C}} and the XM6 {{p:B0F2TT8Q7M}}: neither has moved since 7 December, so any cut on Boxing Day is a real one.","Beats Studio Pro are {{p:B0C95J98LV}} on Amazon today; they were £159 on 14 December. Sony's WH-1000XM5 are {{p:B09Y2MYL5C}} and the XM6 {{p:B0F2TT8Q7M}}."),("Wait for the Sony and Bose pairs if you can: their prices have been steady all month, and they usually join the big sales.","For Sony and Bose, compare today's price with the range above.")])
ed("boxing-day-ninja-deals-uk",[("The SLUSHi and Dual Zone are dearer than earlier this month, so they're the ones to watch on Boxing Day; the deal check above each pick shows which are below their recent high today","The SLUSHi and Dual Zone have both been cheaper this month. The deal check above each pick shows which are below their recent high today"),("**Watch on Boxing Day:**","**Has been cheaper:**")])
ed("apple-watch-deals-uk",[
 ("the best Apple Watch deal on Amazon UK today is the Series 11 46mm at {{p:B0FQFM22W2}}, which is now cheaper than the smaller 42mm ({{p:B0FQFNPWC8}}, back up from £269 last week). The cheapest Apple Watch is the SE 3 40mm at {{p:B0HJ9VKGVW}}, and the new Series 12 starts at {{p:B0HJBD17FW}}.","the cheapest new Apple Watch on Amazon UK today is the SE 3 40mm at {{p:B0HJ9VKGVW}}, and it's our pick for most people. The Series 11 42mm is {{p:B0FQFNPWC8}}, and the newest Series 12 starts at {{p:B0HJBD17FW}}."),
 ("Buy the Series 11 if it's a main watch for an adult. Buy the SE 3 for a first watch, a teenager or someone who mainly wants notifications and workouts. Prices are moving day to day this week, so check the card before you buy.","The Series 11 adds an always-on screen and the ECG app, but it was £269 the week before Christmas, so today isn't its best price. If you're spending that much, compare it with the newer Series 12. Prices are moving day to day, so check on Amazon before you buy."),
 ("| Series 11, 46mm | {{p:B0FQFM22W2}} | Most adults who want a bigger screen |\n",""),
 (" That's why it has the best discount.",""),
 ("The Series 11 46mm at {{p:B0FQFM22W2}}. Odd as it sounds, the bigger Series 11 costs less than the 42mm ({{p:B0FQFNPWC8}}) today, so pick the 46mm unless you have small wrists.","The SE 3 40mm at {{p:B0HJ9VKGVW}} is the cheapest new one. We haven't seen a price on Amazon for the new 46mm Series 11 since 20 December."),
 ("The Series 11. It adds an always-on display, the ECG app and a brighter screen to what the SE 3 does, and costs far less than the Series 12.","The SE 3 for most people. The Series 11 adds an always-on display, the ECG app and a brighter screen, and is worth it when it drops below £280."),
 ("The Series 11, unless battery life matters most to you. The Series 12 lasts longer but starts at {{p:B0HJBD17FW}}.","Check the gap first. The Series 11 42mm is {{p:B0FQFNPWC8}} and the Series 12 42mm is {{p:B0HJBD17FW}} today. The Series 12 lasts longer between charges, so it's worth paying a little more for.")])
f="content/posts/guide-apple-watch-deals-uk.json"; p=json.load(open(f)); D={x["url"][-10:]:x for x in p["deals"]}
order=["B0HJ9VKGVW","B0FQFNPWC8","B0HJBD17FW","B0HJBN5H87","B0HJBHN45P","B0HJBB82TZ"]
D["B0HJ9VKGVW"].update(verdict="Best for most people",verdictLevel="great"); D["B0FQFNPWC8"].update(verdict="Been cheaper this month",verdictLevel="good")
p["deals"]=[D[a] for a in order]; p["seoTitle"]="Apple Watch Deals UK Today: SE 3 {{p:B0HJ9VKGVW}}, Series 11 {{p:B0FQFNPWC8}} (Checked {{checked}})"
json.dump(p,open(f,"w"),indent=2,ensure_ascii=False)
