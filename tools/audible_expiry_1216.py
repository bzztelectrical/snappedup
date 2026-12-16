# The Audible 99p offer ends 17 Dec 2026 23:59. These pages now switch themselves to the standard 30-day trial on 18 Dec.
import json, glob, re
U = lambda a, b: "{{until:2026-12-17|" + a + "|" + b + "}}"
def edit(s, fn):
    f = f"content/posts/guide-{s}.json"; p = json.load(open(f)); fn(p); json.dump(p, open(f, "w"), indent=2, ensure_ascii=False)
def a(p):
    p["updated"] = "2026-12-16"
    p["title"] = U("Audible deal UK: £0.99 a month for 3 months, ends 17 December", "Audible free trial UK: how it works, the price after and how to cancel")
    p["seoTitle"] = U("Audible Deal UK: 99p a Month for 3 Months (Ends 17 Dec)", "Audible Free Trial UK 2027: 30 Days Free, Price & How to Cancel")
    p["description"] = U("Audible UK offer: £0.99 a month for 3 months plus a £10 bonus for eligible members, ending 17 December. The price after, and how to cancel.", "Audible free trial UK: 30 days and one audiobook to keep, two for Prime members. Who can get it, what it costs after and how to cancel.")
    p["intro"] = U("**Short answer: Audible is £0.99 a month for your first three months, plus a £10 Audible bonus, for eligible members. The offer ends at 11:59pm on Thursday 17 December 2026.** After three months it renews at the normal monthly price unless you cancel, so set a reminder if you only want the offer.", "**Short answer: new Audible members in the UK can get a 30-day free trial with one audiobook to keep, or two if you're a Prime member.** After that it renews at £5.99 a month (Standard) or £8.99 a month (Premium) unless you cancel. The 99p-a-month Christmas offer ended on 17 December 2026.") + "\n\nAudible decides who's eligible, usually people who haven't had a membership or trial in the last 12 months. The exact offer shows when you sign in."
    b = p["body"]
    i = b.index("## Audible's Black Friday deal 2026"); j = b.index("### Do I keep my Audible books", i)
    b = b[:i] + U("## Audible's 99p offer, ending 17 December", "## When Audible runs cheaper offers") + "\n\n" + U("Eligible members pay **£0.99 a month for three months** and get a £10 Audible bonus. Last day: **Thursday 17 December 2026**. That's £2.97 in total if you cancel before it renews.", "In late 2026 eligible members could join for 99p a month for three months, and there was a similar offer the year before. Both came around Black Friday. There's no such offer now, so the free trial is the best way in.") + "\n\n" + b[j:]
    b = b.replace(", especially at £0.99 a month for the first three months", "").replace(", like last year's Black Friday deal", "")
    b = re.sub(r"If you're buying one this season.*?\Z", "Our [Kindle deals guide](/guides/kindle-black-friday-deals-2026/) has today's prices, and [new Kindle: what to do first](/guides/new-kindle-what-to-do-first-uk/) covers setting one up.", b, flags=re.S)
    p["body"] = b
    p["deals"] = [d for d in p["deals"] if "free trial" not in d["name"]]
    for d in p["deals"]:
        d["noDate"] = True
    p["deals"].insert(1, {"name": "Audible 30-day free trial", "retailer": "Amazon", "price": 0, "url": "https://www.amazon.co.uk/hz/audible/mlp", "verdict": "Free trial", "verdictLevel": "great", "note": "One audiobook to keep, or two for Prime members. Renews monthly unless you cancel.", "from": "2026-12-18", "noDate": True, "ticker": False})
edit("audible-free-trial-deals-uk", a)
def v(p):
    b = p["body"]
    p["description"] = U("Audible vs Kindle Unlimited in the UK: prices, what you get, who each suits, and today's offers (Audible 99p a month to 17 Dec, KU 30 days free).", "Audible vs Kindle Unlimited in the UK: what each costs, what you get, who each one suits and how the two 30-day free trials work.")
    p["intro"] = re.sub(r"Right now Audible is .*?and Kindle Unlimited has", lambda m: U("Right now Audible is £0.99 a month for three months plus a £10 bonus for eligible members (until 17 December), and", "Audible has a 30-day free trial for new members, and") + " Kindle Unlimited has", p["intro"])
    p["intro"] = re.sub(r"Trying both before Christmas costs under £3\. Below are.*?help you choose\.", "Below are the two offers, Kindles to read on, earbuds to listen with, and a straight comparison to help you choose.", p["intro"])
    b = b.replace("The Black Friday offer (£0.99 a month for three months, plus a £10 bonus for eligible members, until 17 December) is the cheapest it gets.", U("The offer running until 17 December (£0.99 a month for three months, plus a £10 bonus for eligible members) is the cheapest it gets.", "New members can usually get 30 days free."))
    b = b.replace("- **Offer now:** Audible £0.99 a month for three months plus a £10 bonus (eligible members, until 17 December). Kindle Unlimited 30 days free.", "- **Offer now:** Audible " + U("£0.99 a month for three months plus a £10 bonus (eligible members, until 17 December)", "30 days free for new members") + ". Kindle Unlimited 30 days free.")
    b = b.replace("because the Audible offer is £2.97 for three months and the Kindle Unlimited trial is free", U("because the Audible offer is £2.97 for three months and the Kindle Unlimited trial is free", "because both have a free trial"))
    b = b.replace("Today's Amazon prices (TechRadar, 25 November) are good:", "Today's Amazon prices are on the cards above. In short:")
    b = re.sub(r" (at|for) £(119\.99|134\.99|314\.99)\b", "", b).replace("is the better screen for only £15 more", "has the better, bigger screen")
    p["body"] = b
edit("audible-vs-kindle-unlimited-uk", v)
n = 0
for f in glob.glob("content/posts/guide-*.json"):
    p = json.load(open(f)); ch = False
    for d in p.get("deals") or []:
        if re.search(r"£0\.99|99p", d["name"]) and "udible" in d["name"] and "until" not in d: d["until"] = "2026-12-17"; ch = True
    for k in ("intro", "body"):
        out = []
        for para in p[k].split("\n"):
            ss = re.split(r"(?<=[.!?])\s+(?=[A-Z*\[£{])", para)
            for i, t in enumerate(ss):
                if re.search(r"audible", t, re.I) and re.search(r"17 Dec|99p|£0\.99", t) and "until:" not in t and not re.search(r"[|}]", t) and p["slug"] not in ("audible-free-trial-deals-uk", "audible-vs-kindle-unlimited-uk", "black-friday-2026-live-deals-uk"):
                    pre = re.match(r"^(- |> )?(\*\*(?=[^*]*$))?", t).group(0)
                    bal = t[len(pre):]
                    ss[i] = pre + U(bal, "New Audible members can usually get a 30-day free trial: [how it works](/guides/audible-free-trial-deals-uk/)."); ch = True; n += 1
            out.append(" ".join(ss))
        p[k] = "\n".join(out)
    if ch: json.dump(p, open(f, "w"), indent=2, ensure_ascii=False)
print(n, "Audible sentences set to expire")
