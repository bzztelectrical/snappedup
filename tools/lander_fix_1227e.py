# 27 Dec evening: stock-aware wording on two top-10 ChatGPT landers (WINNER FREEZE: no title/layout change, slugs kept).
import json
def ed(s, pairs, faq=None):
    f=f"content/posts/guide-{s}.json"; p=json.load(open(f))
    for fld,old,new in pairs:
        assert old in p[fld], (s,fld,old[:40]); p[fld]=p[fld].replace(old,new,1)
    if faq:
        q,a=faq; b=p["body"]; i=b.rfind("\n\nSee also:"); p["body"]=b[:i]+f"\n\n### {q}\n\n{a}"+b[i:]
    p["updated"]="2026-12-27"; json.dump(p,open(f,"w"),indent=2,ensure_ascii=False)
ed("apple-watch-deals-uk",[
 ("description","Series 11 {{p:B0FQFNPWC8}}, ","{{below:B0FQFNPWC8:9999|Series 11 {{p:B0FQFNPWC8}}, |}}"),
 ("intro","The Series 11 adds an always-on screen and the ECG app, but it was £269 the week before Christmas, so £319 isn't its best price.","{{below:B0FQFNPWC8:9999|The Series 11 adds an always-on screen and the ECG app, but it was £269 the week before Christmas, so {{p:B0FQFNPWC8}} isn't its best price.|The Series 11 adds an always-on screen and the ECG app, but Amazon has no price for it at the moment, so the Series 12 is the one to compare with.}}"),
 ("body","Check the gap first. The Series 11 42mm is {{p:B0FQFNPWC8}} and the Series 12 42mm is {{p:B0HJBD17FW}} today.","{{below:B0FQFNPWC8:9999|Check the gap first. The Series 11 42mm is {{p:B0FQFNPWC8}} and the Series 12 42mm is {{p:B0HJBD17FW}} today.|Amazon has no price for the Series 11 42mm today, so the Series 12 42mm at {{p:B0HJBD17FW}} is the one to buy if you want more than the SE 3.}}"),
],("Is the Apple Watch SE 3 good enough, or should I get the Series 12?","For most people the SE 3 at {{p:B0HJ9VKGVW}} is enough: it does notifications, workouts, sleep tracking and crash detection. Pay the extra for the Series 12 ({{p:B0HJBD17FW}}) if you want the always-on screen, the ECG app and longer battery life."))
ed("fire-tv-stick-deals-uk",[
 ("intro","The big change today is the Fire TV Stick 4K Max, cut to {{p:B0CW4BT33G}} on 19 December after £99.99 all last week.","The Fire TV Stick 4K Max is {{p:B0CW4BT33G}}, the price it has held since 19 December (it was £99.99 the week before)."),
 ("intro"," and the Fire TV Soundbar {{p:B0CWVZRMCX}}.**","{{below:B0CWVZRMCX:9999| and the Fire TV Soundbar {{p:B0CWVZRMCX}}.|. Amazon has no price for the Fire TV Soundbar at the moment.}}**"),
 ("body","- **Weak TV speakers:** add the Fire TV Soundbar ({{p:B0CWVZRMCX}}).","- **Weak TV speakers:** {{below:B0CWVZRMCX:9999|add the Fire TV Soundbar ({{p:B0CWVZRMCX}}).|the Fire TV Soundbar has no Amazon price at the moment; see [soundbar deals](/guides/soundbar-deals-uk/).}}"),
],("Which Fire TV Stick should I buy in 2027?","The 4K Select ({{p:B0CN41YQKQ}}) for most 4K TVs, the 4K Max ({{p:B0CW4BT33G}}) if you want the fastest one with Wi-Fi 6E, and the HD stick ({{p:B0DJGCX6Q2}}) for an older or smaller HD TV."))
print("ok")
