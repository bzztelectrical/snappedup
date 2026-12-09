# 9 Dec growth run: Boxing Day / January sales pages rewritten for the searches that peak 20 Dec–5 Jan.
# Old copy still talked about "this weekend's Black Friday prices". Now: today's Amazon price (live tokens) vs the
# Black Friday price we recorded on 28–29 Nov (dated, sourced from the earlier version of these pages).
import json
def ed(slug, fn):
    fp = f"content/posts/guide-{slug}.json"; p = json.load(open(fp)); fn(p); p["updated"] = "2026-12-09"
    open(fp, "w").write(json.dumps(p, indent=2, ensure_ascii=False))
def rep(s, a, b):
    assert a in s, a[:60]; return s.replace(a, b)

def bd(p):
    p["title"] = "Boxing Day sales 2026 UK: start dates, what to buy and the prices to beat"
    p["seoTitle"] = "Boxing Day Sales 2026 UK: When They Start & What's Worth Buying"
    p["description"] = "When do the Boxing Day sales 2026 start? Saturday 26 December (many online on Christmas Eve/Day), with the bank holiday on Monday 28th. What's worth buying, and Amazon's prices today to compare against."
    p["intro"] = ("**The Boxing Day sales 2026 start on Saturday 26 December, with many shops going live online on Christmas Eve or Christmas Day. "
      "Boxing Day falls on a Saturday this year, so the bank holiday moves to Monday 28 December and you get a three-day sale weekend.**\n\n"
      "Boxing Day is best for clothing, homeware, bedding and leftover Christmas stock. For tech, vacuums and kitchen appliances it usually only matches Black Friday. "
      "The cards below show Amazon's price today ({{checked}}) for the big-ticket items people wait for, refreshed every morning, so you can see on 26 December whether the sale price is really lower.")
    b = p["body"]
    b = rep(b, "No UK retailer had announced its 2026 dates by 29 November, and most don't until mid-December.", "Most UK retailers confirm their Boxing Day plans only in the last week or two before Christmas, so treat the pattern below as a guide and check each shop's site from 24 December.")
    b = b.replace("So the smart plan is to buy tech and appliances before Cyber Monday ends on 30 November, using our brand guides on the [Black Friday hub](/black-friday/), and save clothi", "So the smart plan is to buy Christmas presents now, compare big tech against the prices below on 26 December, and save clothi")
    b = b.replace("The deal cards above are what Amazon was charging on 28 and 29 November", "The deal cards above show what Amazon is charging today, re-checked every morning,")
    b = b.replace(" Black Friday and Cyber Monday end on 30 November this year.", "")
    b = b.replace(" See [when is Black Friday 2026 UK](/guides/when-is-black-friday-2026-uk/) for this year's dates.", "")
    b += ("\n\n### What time do the Boxing Day sales start online?\n\nMost big retailers switch their websites to sale prices late on Christmas Eve, overnight, or early on Christmas Day; Amazon's Boxing Day deals were live on the morning of 26 December last year. Check from the evening of 24 December."
          "\n\n### What is worth buying in the Boxing Day sales?\n\nClothing, coats and boots, bedding and homeware, Christmas decorations and wrapping (often half price), and last year's TVs and laptops being cleared. Popular gifts such as AirPods, LEGO and Kindles rarely drop below their Black Friday prices."
          "\n\nSee also: [Amazon Boxing Day sale 2026](/guides/amazon-boxing-day-sale-2026/), [January sales 2027](/guides/january-sales-2027-uk/), [last-minute Christmas gifts](/guides/last-minute-christmas-gifts-uk/).")
    p["body"] = b
ed("boxing-day-sales-2026-uk", bd)

def abd(p):
    p["seoTitle"] = "Amazon Boxing Day Sale 2026 UK: Start Date, Prime & Prices to Watch"
    p["description"] = "When does the Amazon Boxing Day sale 2026 start? Most likely the morning of Saturday 26 December. Do you need Prime, what was discounted last year, and Amazon's prices today to compare against."
    p["intro"] = ("**Amazon's Boxing Day sale 2026 is most likely to start on the morning of Saturday 26 December, as it did last year, and run into the New Year.** Amazon hasn't announced its plans yet; it usually confirms December events only a few days ahead, and we'll update this page when it does.\n\n"
      "Last year most Boxing Day prices matched Black Friday rather than beat it. The cards below are Amazon's prices today ({{checked}}), re-checked every morning, so on 26 December you can see at a glance whether the 'deal' is really lower: the LEGO Classic Brick Box is {{d:0}}, the Fire TV Stick 4K {{d:1}} and AirPods Pro 3 {{d:9}} today. "
      "For other shops, see our [Boxing Day sales 2026 guide](/guides/boxing-day-sales-2026-uk/).")
    b = p["body"]
    b = b.replace("A useful habit: note the price on Black Friday, then check again on 26 December", "A useful habit: note today's price from the cards on this page, then check again on 26 December")
    b += "\n\nSee also: [January sales 2027](/guides/january-sales-2027-uk/), [Amazon price drops today](/amazon-price-drops-today/), [last-minute Christmas gifts](/guides/last-minute-christmas-gifts-uk/)."
    p["body"] = b
ed("amazon-boxing-day-sale-2026", abd)

def jan(p):
    p["seoTitle"] = "January Sales 2027 UK: Start Dates, What Drops & Prices to Beat"
    p["description"] = "When do the January sales 2027 start in the UK? Most begin on Boxing Day (26 Dec 2026) or the 27th and run to mid-January. What drops most, and Amazon's prices today to compare against."
    p["intro"] = ("**The UK January sales 2027 will most likely start on Boxing Day, Saturday 26 December 2026, or the day after, and run until about mid-January.** Most big stores start their post-Christmas sales on 26 or 27 December. No retailer has announced 2027 dates yet.\n\n"
      "January prices often only match Black Friday: in last year's sales, TechRadar found several big-ticket items had been cheaper in November. The cards below show Amazon's price today ({{checked}}), re-checked every morning, and the Black Friday price we recorded on 28 November, so you can judge any January 'deal'.\n\n"
      "- **Ninja Foodi Dual Zone AF300UK air fryer:** {{d:1}} today (£119.99 on 28 November)\n"
      "- **Amazon Kindle (16GB):** {{d:0}} today (£119.99 on 28 November)\n"
      "- **LG B6 65-inch OLED TV:** {{d:10}} today (£1,259.10 on 28 November)\n\n"
      "See also our [Amazon Boxing Day sale 2026 guide](/guides/amazon-boxing-day-sale-2026/) and our [Christmas gift guides](/christmas-gifts/).")
    b = p["body"]
    b = b.replace("Waiting until January only makes sense for things that aren't discounted this weekend,", "Waiting until January only makes sense for things that aren't discounted now,")
    b = b.replace("**Note this weekend's price", "**Note today's price")
    b = b.replace("For anything already cheap this Black Friday weekend, buying now is usually the safer bet", "For anything already at or near its Black Friday price, buying now is usually the safer bet")
    b += "\n\nSee also: [Boxing Day sales 2026](/guides/boxing-day-sales-2026-uk/), [Amazon price drops today](/amazon-price-drops-today/)."
    p["body"] = b
ed("january-sales-2027-uk", jan)

def aud(p):
    p["seoTitle"] = "Audible Deal UK: 99p a Month for 3 Months + £10 Bonus (Ends 17 Dec)"
ed("audible-free-trial-deals-uk", aud)
print("ok")
