# 23 Dec 09:15 (owner: "focus on the other ais sending people too"). Bing AI Performance: Copilot cites us for "when is/when does <sale>"
# questions (190 citations in 3 months). Next date questions, sourced 23 Dec from several sale-date pages; 2027 Amazon dates are NOT announced.
exec(open("tools/_hdr1218b.py").read())
NEW=[]; g="great"; o="good"
PICK=[("Apple iPad 11-inch (A16, 128GB)","B0DZ77X9FQ","Often cut in Amazon sales",o,"Check the price history first."),("Amazon Fire TV Stick 4K Max","B0CW4BT33G","Amazon's own kit",g,"Amazon devices usually get the biggest cuts."),("Amazon Kindle Paperwhite Signature Edition","B0CFPN47NY","Amazon's own kit",o,"A regular in Amazon events."),("Apple AirPods Pro 3","B0FQF32239","Popular",o,"Compare with today's price before you wait."),("Tapo P110 smart plugs (4-pack)","B0B82ZQZS8","Useful all year",o,"Energy monitoring.")]
page("when-is-the-next-amazon-sale-uk","When is the next Amazon sale in the UK? Dates for Boxing Day and 2027",
"When Is the Next Amazon Sale UK? Boxing Day, Then Spring 2027 (All Dates)",
"When the next Amazon UK sale is: Boxing Day 2026, Spring Deal Days 2027, Prime Day 2027, Prime Big Deal Days and Black Friday 2027, with last year's dates and what's confirmed.",
"the next Amazon UK sale is Boxing Day, Saturday 26 December 2026, with deals usually running into January. After that comes Spring Deal Days, which ran from 10 to 16 March in 2026. Amazon hasn't announced any 2027 dates yet",
PICK,
[("When is Amazon Spring Deal Days 2027?","Not announced yet. In 2026 it ran on Amazon.co.uk from 10 to 16 March, and the dates came out about a week before."),
("When is Amazon Prime Day 2027?","Not announced yet. In 2026 it ran from 23 to 26 June, and Amazon confirmed that on 2 June. See [when is Prime Day 2027](/guides/when-is-prime-day-2027-uk/)."),
("When is Prime Big Deal Days 2027?","Not announced yet. In 2026 it was on 6 and 7 October."),
("When is Black Friday 2027?","Friday 26 November 2027. Amazon's 2026 Black Friday sale ran from 19 to 30 November."),
("Should I wait for the next Amazon sale?","Only if today's price is well above its low. Look up the product in our [Amazon price tracker](/prices/): if it's at the lowest price we've tracked, buy it now.")],
[("When is Prime Day 2027","when-is-prime-day-2027-uk") ,("Amazon Boxing Day sale","amazon-boxing-day-sale-2026"),("January sales 2027","january-sales-2027-uk"),("When is Black Friday","when-is-black-friday-2026-uk"),("Boxing Day vs Black Friday prices","boxing-day-vs-black-friday-prices-uk")],("deals",))
page("when-is-prime-day-2027-uk","When is Amazon Prime Day 2027 in the UK?",
"When Is Prime Day 2027 UK? Expected Dates (Not Announced Yet)",
"When Amazon Prime Day 2027 is likely to be in the UK, every recent date, when Amazon announces it and whether to wait for it.",
"Amazon hasn't announced Prime Day 2027 yet. In 2026 it ran from Tuesday 23 to Friday 26 June, and Amazon confirmed it on 2 June, about three weeks before. Late June 2027 is a reasonable guess, but treat any exact date as unconfirmed",
PICK,
[("When was Prime Day in past years?","2026: 23 to 26 June. 2025: 8 to 11 July. 2024: 16 and 17 July."),
("Do I need Amazon Prime for Prime Day?","Yes, the main deals are for Prime members. New members can usually start with a [free trial](/guides/amazon-prime-free-trial-black-friday-2026/)."),
("Is there a second Prime Day?","Yes. Prime Big Deal Days is in October; in 2026 it was on 6 and 7 October."),
("Is Prime Day cheaper than Black Friday?","It depends on the product, so check its price history before you buy. Our [price tracker](/prices/) shows the lowest price we've recorded.")],
[("When is the next Amazon sale","when-is-the-next-amazon-sale-uk"),("When is Black Friday","when-is-black-friday-2026-uk"),("Boxing Day sales","boxing-day-sales-2026-uk")],("deals",))
import os
for s in NEW:
    f=f"content/posts/guide-{s}.json"; q=json.load(open(f)); q["date"]=q["updated"]="2026-12-23"
    for m in set(re.findall(r"/guides/([a-z0-9-]+)/",q["body"]+q["intro"])):
        if not os.path.exists(f"content/posts/guide-{m}.json"): print("DEAD",s,m)
    json.dump(q,open(f,"w"),indent=2,ensure_ascii=False)
def ed(slug,reps):
    f=f"content/posts/guide-{slug}.json"; raw=open(f).read(); p=json.loads(raw)
    for k,a,b in reps:
        assert a in p[k],(slug,a[:50]); p[k]=p[k].replace(a,b,1)
    p["updated"]="2026-12-23"; open(f,"w").write(json.dumps(p,indent=2,ensure_ascii=False)+("\n" if raw.endswith("\n") else ""))
JL="**John Lewis has confirmed its sale starts online at 5pm on Christmas Eve, Thursday 24 December, and ends on Sunday 31 January 2027.**"
ed("january-sales-2027-uk",[("intro"," No retailer has announced 2027 dates yet."," "+JL+" Most other big shops haven't published their dates."),("body","No UK retailer has confirmed its post-Christmas sale dates yet, but the pattern barely changes from year to year:","John Lewis starts online at 5pm on Thursday 24 December 2026 and runs to 31 January 2027. Most other big shops hadn't published dates when we checked on 23 December, but the pattern barely changes from year to year:"),("body","Amazon doesn't run a separate \"January sale\" event.","Amazon doesn't run a separate \"January sale\" event (see [when the next Amazon sale is](/guides/when-is-the-next-amazon-sale-uk/)).")])
ed("boxing-day-sales-2026-uk",[("body","- **Online sales start first.**","- "+JL+"\n- **Online sales start first.**"),("body","- **January sales:** usually run until mid-January","- **January sales:** many run until mid-January; John Lewis says 31 January")])
for h in ("amazon-boxing-day-sale-2026","when-is-black-friday-2026-uk","when-is-cyber-monday-2026-uk"):
    f=f"content/posts/guide-{h}.json"; raw=open(f).read(); p=json.loads(raw)
    if "when-is-the-next-amazon-sale-uk" not in p["body"]:
        p["body"]=p["body"].rstrip()+"\n\nSee also: [When is the next Amazon sale in the UK?](/guides/when-is-the-next-amazon-sale-uk/), [When is Prime Day 2027?](/guides/when-is-prime-day-2027-uk/)."; open(f,"w").write(json.dumps(p,indent=2,ensure_ascii=False)+("\n" if raw.endswith("\n") else ""))
print(NEW)
