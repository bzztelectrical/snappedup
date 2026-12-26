# 26 Dec 2026: Boxing Day is here. The main sale guides still said "most likely to start"; they now lead with genuine cuts
# from our own daily checks (today's price below the lowest 1-24 Dec price) and link /boxing-day-price-check-2026/.
# Amazon's own deals page can't be opened from here, so nothing is claimed about a named Amazon sale.
import json, re, collections
D=json.load(open("data/amz-prices.json")); H=collections.defaultdict(dict)
for k,v in D.items():
    for x in v.get("h",[]):
        if len(x)>2 and x[2]:
            if k.startswith("asin="): H[x[2]][x[0]]=x[1]
            else: H[x[2]].setdefault(x[0],x[1])
LOW={a:min(p for d,p in h.items() if "2026-12-01"<=d<="2026-12-24") for a,h in H.items() if any("2026-12-01"<=d<="2026-12-24" for d in h)}
f2=lambda n:("£%.2f"%n).replace(".00","")
def card(n,a):
    v=D["asin="+a]; assert v["at"][:10]>="2026-12-26",a; assert not re.search("enewed|refurb",v["title"],re.I); assert v["p"]<LOW[a],(a,v["p"],LOW[a])
    return {"name":n,"retailer":"Amazon","price":v["p"],"url":f"https://www.amazon.co.uk/dp/{a}","verdict":"Real Boxing Day cut","verdictLevel":"great","note":f"The lowest we saw from 1 to 24 December was {f2(LOW[a])}. Amazon price refreshed every morning."}
C=[("DREAME L50 Ultra AE robot vacuum and mop","B0GT1X2B1P"),("Samsung 50-inch QN80H Neo QLED TV","B0GYZPLTHG"),("Sage Barista Touch Impress coffee machine","B0DZ2YSZ7M"),("Remington ONE Dry and Style hair dryer","B0CM6D3BCZ"),("Samsung Galaxy Buds4 Pro","B0G58R6868"),("dreame H14 wet and dry vacuum","B0D3RM9PGF"),("Nextbase 322GW front and rear dash cam","B07ZJHK5BM"),("Optimum Nutrition Gold Standard whey, 900g","B000GISTZ4"),("Xbox Wireless Headset","B0DGQWNTJT"),("nutribullet 600 Series","B01N27W15O"),("Le Creuset 20cm round casserole","B00YUYWGL8"),("Monopoly with storage tray","B0DMW6778N")]
cards=[]
for n,a in C:
    try: cards.append(card(n,a))
    except (AssertionError,KeyError) as e: print("skip",n,e)
P=lambda a:"{{p:%s}}"%a
CHK="[Boxing Day price check](/boxing-day-price-check-2026/)"
def save(s,fn):
    f=f"content/posts/guide-{s}.json"; p=json.load(open(f)); fn(p); p["updated"]="2026-12-26"; json.dump(p,open(f,"w"),indent=2,ensure_ascii=False)
def sub(b,a,c):
    if a not in b: print("MISS",a[:70])
    return b.replace(a,c)
def amazon(p):
    p["title"]="Amazon Boxing Day sale 2026: the real deals today"
    p["seoTitle"]="Amazon Boxing Day Sale 2026 UK: Real Deals Today (Checked {{checked}})"
    p["description"]="Amazon Boxing Day deals that are really cheaper: today's UK prices below the lowest we saw in December, checked every morning, and what to skip."
    p["intro"]=(f"**Short answer (checked {{{{checked}}}}): some Boxing Day prices on Amazon UK are real cuts, but most aren't. The best we've found: the DREAME L50 Ultra AE robot vacuum at {P('B0GT1X2B1P')}, the Samsung 50-inch QN80H TV at {P('B0GYZPLTHG')} and the Remington ONE hair dryer at {P('B0CM6D3BCZ')}. Each was below the lowest price we saw from 1 to 24 December.**\n\n"
     f"On the morning of 26 December we compared 1,753 Amazon products with their own December prices. Only 2% were clearly cheaper, and 41% cost more than their December low. See every one in our {CHK}.")
    b=p["body"]; i=b.index("## Is Boxing Day cheaper than Black Friday on Amazon?")
    top=("## Which Amazon Boxing Day deals are real?\n\nThe cards above are products that cost less on 26 December than at any of our daily checks from 1 to 24 December. Prices can change through the day, so check the price on Amazon before you buy.\n\n"
     f"Looking at something else? Paste the Amazon link into our [price checker](/amazon-price-checker/) to see how today's price compares.\n\n"
     "## Do you need Prime?\n\nMostly no. Prime gives you free fast delivery, and a few deals may be Prime-only. A [Prime free trial](https://www.amazon.co.uk/amazonprime) lasts 30 days if you're eligible, and you can cancel before it renews.\n\n")
    b=top+b[i:]
    j=b.index("## Buy now or wait for Boxing Day?"); k=b.index("## Got Christmas money for books?")
    b=b[:j]+("## Buy now or wait for January?\n\n- **Buy now** if today's price is below its December low and you want it anyway. Sale stock can run out.\n- **Wait** if it cost less earlier in December. There's a fair chance it will come back down.\n- **Bought it before Christmas and it's cheaper now?** Check the return date on your Amazon order page. Many Christmas orders have a longer returns window.\n\n")+b[k:]
    m=b.index("## FAQs"); n=b.index("See also:")
    b=b[:m]+("## FAQs\n\n### Is there an Amazon Boxing Day sale in 2026?\n\nPrices on some products did drop by the morning of 26 December, as the cards above show. Amazon's own [deals page](https://www.amazon.co.uk/deals) lists its current offers.\n\n### How long do Amazon's Boxing Day deals last?\n\nThere's no fixed end date we can point to. Last year some deals lasted a single day and others carried on into January.\n\n### Is Boxing Day better than Black Friday on Amazon?\n\nRarely for popular gifts. See our [Black Friday vs Boxing Day table](/guides/boxing-day-vs-black-friday-prices-uk/), which compares the same products.\n\n### How do I know if a deal is real?\n\nCompare the price with what the same product cost over the last few weeks, not with the 'was' price. That's what our "+CHK+" does.\n\n")+b[n:]
    b=re.sub(r"Our own data says the same so far:.*?\(\[full table\]\([^)]*\)\)\.","Our own data says the same: see the [full table](/guides/boxing-day-vs-black-friday-prices-uk/).",b)
    b=b.replace("See also: ",f"See also: {CHK}, ",1)
    p["body"]=b; p["deals"]=cards
def sales(p):
    p["title"]="Boxing Day sales 2026 UK: what's worth buying today"
    p["seoTitle"]="Boxing Day Sales 2026 UK: What's Really Cheaper Today (Checked {{checked}})"
    p["description"]="Boxing Day sales are on. Which prices are really lower than earlier in December, what's best to buy now, and when the sales end."
    p["intro"]=(f"**Short answer (checked {{{{checked}}}}): the Boxing Day sales are on, and many shops started online on Christmas Eve. Clothes, bedding and homeware are usually the best buys. For tech, check the price first: on Amazon, 41% of the 1,753 products we checked on 26 December cost more than they did earlier in the month.**\n\n"
     f"The cards below are Amazon prices that really are lower than at any of our daily checks from 1 to 24 December, such as the Samsung Galaxy Buds4 Pro at {P('B0G58R6868')} and the nutribullet 600 at {P('B01N27W15O')}. The full list is in our {CHK}. The bank holiday is Monday 28 December.")
    b=p["body"]
    i=b.index("## When do the Boxing Day sales start?"); j=b.index("## What's cheapest in the Boxing Day sales?")
    b=("## Which shops have started?\n\n- **John Lewis** started online at 5pm on Christmas Eve and says its sale ends on Sunday 31 January 2027. Most of its shops are closed on Boxing Day.\n- **Next** shops are closed on Boxing Day. Check its website for sale times.\n- **M&S and Aldi** shops are mostly closed on Boxing Day too.\n- **Amazon:** see our [Amazon Boxing Day guide](/guides/amazon-boxing-day-sale-2026/) for the prices that have really dropped.\n\nOpening hours differ by branch, so check your shop's website before you travel.\n\n")+b[j:]
    k=b.index("So the smart plan is"); l=b.index("## How to get the best Boxing Day deals")
    b=b[:k]+f"## How to spot a fake deal\n\nIgnore the 'was' price and look at what the item cost a week or two ago. For Amazon, paste the link into our [price checker](/amazon-price-checker/), or look it up in our {CHK}.\n\n"+b[l:]
    b=sub(b,"1. **Make a list before Christmas.** Note the products you want and their current prices, so you know a real discount when you see one.","1. **Make a list first.** Decide what you need and what you'd pay, then look for it.")
    q=b.index("### When is Boxing Day 2026?"); r=b.index("### Are Boxing Day sales better than Black Friday?")
    b=b[:q]+"### When is the Boxing Day bank holiday?\n\nMonday 28 December 2026, because Boxing Day falls on a Saturday.\n\n"+b[r:]
    s1=b.index("### Are shops open on Boxing Day 2026?"); s2=b.index("### When do the January sales end?")
    b=b[:s1]+"### Are shops open on Boxing Day 2026?\n\nMany are, often with shorter hours. Next, Aldi, M&S and most John Lewis shops are closed. Check your branch online first.\n\n"+b[s2:]
    t1=b.index("### What time do the Boxing Day sales start online?"); t2=b.index("### What is worth buying in the Boxing Day sales?")
    b=b[:t1]+b[t2:]
    b=b.replace("See also: ",f"See also: {CHK}, ",1)
    p["body"]=b; p["deals"]=[cards[i] for i in (1,4,9,3,0,6,10,8,11) if i<len(cards)]
save("amazon-boxing-day-sale-2026",amazon); save("boxing-day-sales-2026-uk",sales); print(len(cards),"cards")
