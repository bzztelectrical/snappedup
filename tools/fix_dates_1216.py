import json
def edit(s, **k):
    f = f"content/posts/guide-{s}.json"; p = json.load(open(f)); p.update(updated="2026-12-16", **k); json.dump(p, open(f, "w"), indent=2, ensure_ascii=False)
NEXT = "The next big sales are the [Boxing Day sales](/guides/boxing-day-sales-2026-uk/) from 26 December and the [January sales](/guides/january-sales-2027-uk/)."
edit("when-is-black-friday-2026-uk", seoTitle="When Is Black Friday UK? 26 Nov 2027 (2026 Dates & Recap)", title="When is Black Friday in the UK? 2027 date, plus what happened in 2026",
 description="Black Friday 2027 is Friday 26 November in the UK. When each shop's sale started in 2026, when they ended, and which sales come next.",
 intro=f"**The next Black Friday is Friday 26 November 2027, and Cyber Monday is 29 November 2027.** Black Friday 2026 was on Friday 27 November, and most UK sales ended on Cyber Monday, 30 November.\n\nShops start long before the day itself. In 2026 Currys, Boots and AO went live on 28 October, Argos on 30 October, Very on 2 November, John Lewis on 17 November and Amazon on 19 November. Use those dates as a guide for 2027. {NEXT}")
edit("when-is-cyber-monday-2026-uk", seoTitle="When Is Cyber Monday UK? 29 Nov 2027 (and 2026 Recap)", title="When is Cyber Monday in the UK? 2027 date, and is it cheaper than Black Friday?",
 description="Cyber Monday 2027 is Monday 29 November in the UK. What happened in 2026, whether it beats Black Friday, and which sales come next.",
 intro=f"**The next Cyber Monday is 29 November 2027, three days after Black Friday (26 November 2027).** Cyber Monday 2026 was on 30 November. For most products it wasn't cheaper than Black Friday: shops mostly kept the same prices running, then ended their sales that night.\n\n{NEXT} Prices on the cards below are today's on Amazon, not Cyber Monday's.")
f = "content/posts/guide-when-is-cyber-monday-2026-uk.json"; p = json.load(open(f))
p["body"] = p["body"].replace("As of Cyber Monday (30 November), no major UK retailer has run a separate Cyber Monday event; for most, today is simply the last day of the Black Friday sale.", "In 2026 no major UK retailer ran a separate Cyber Monday event. For most it was simply the last day of the Black Friday sale.").replace("is due to run to Tuesday 1 December", "ran to Tuesday 1 December")
for d in p["deals"]: d.setdefault("pricedOn", "2026-11-30")
json.dump(p, open(f, "w"), indent=2, ensure_ascii=False)
f = "content/posts/guide-when-is-black-friday-2026-uk.json"; p = json.load(open(f))
p["body"] = p["body"].replace("## Which Black Friday 2026 sales have started?\n\n**Already live (confirmed):**", "## When did each shop's Black Friday 2026 sale start?").replace("- **Earliest retailer sales:** already live at Currys", "- **Earliest retailer sales:** Currys").replace("Argos (from 30 October) and Very", "then Argos (30 October) and Very")
json.dump(p, open(f, "w"), indent=2, ensure_ascii=False)
f = "content/posts/guide-amazon-black-friday-2026-uk.json"; p = json.load(open(f))
for d in p["deals"]: d.setdefault("pricedOn", "2026-11-26")
p["updated"] = "2026-12-16"
p["intro"] = p["intro"].split("\n\n")[0] + f"\n\nThe cards below show what the sale's best sellers cost on Amazon today, re-checked every morning. {NEXT}"
p["body"] = p["body"].replace("When does Amazon Black Friday 2026 start?", "When did Amazon Black Friday 2026 start?").replace("When do Amazon Black Friday deals start in 2026?", "When did Amazon Black Friday deals start in 2026?").replace("Black Friday Week started on Thursday 19 November and runs to", "Black Friday Week started on Thursday 19 November and ran to").replace("says Black Friday Week runs from", "said Black Friday Week would run from")
json.dump(p, open(f, "w"), indent=2, ensure_ascii=False)
