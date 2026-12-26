# 26 Dec 13:25 (owner: "not only focus on ChatGPT we need all other AIs and Google to be improving too").
# Evidence: Bing impressions 18-24 Dec went from 0 to 206 (positions 1-10), Copilot citations 39 in 7 days: january-sales 22, tv 6, boxing-day-sales 6, argos 3.
# Bing's most-shown pages: currys (53, pos 8.8), boxing-day-sales (40), prime free trial (11), january-sales (10, pos 3.8). They were weeks out of date. Slugs unchanged.
import json,re
D=json.load(open("data/amz-prices.json"))
def load(s): return json.load(open(f"content/posts/guide-{s}.json"))
def save(s,p):
    p["updated"]="2026-12-26"; json.dump(p,open(f"content/posts/guide-{s}.json","w"),indent=2,ensure_ascii=False)
P=lambda a:"{{p:%s}}"%a
def card(n,a,v,note=""):
    r=D["asin="+a]; assert r["at"][:10]=="2026-12-26",(a,r["at"]); assert not re.search("renewed|refurb",r["title"],re.I),a
    h=[x for x in r["h"] if len(x)<3 or x[2]==a]; dec=[x[1] for x in h if x[0]>="2026-12-01"]; real=r["p"]<=min(dec)+.005 and max(dec)>=r["p"]*1.02
    return {"name":n,"retailer":"Amazon","price":r["p"],"url":f"https://www.amazon.co.uk/dp/{a}","verdict":v,"verdictLevel":"great" if real else "good","note":((f"The lowest price at our December checks; it was as high as £{max(dec):.2f}. ".replace(".00.",".") if real else "")+note+" Amazon price refreshed every morning.").strip()}
BDL="[Boxing Day price check](/boxing-day-price-check-2026/)"
TVS=[card("Samsung 65-inch U8000H 4K TV","B0GYZQXH2Y","Best big TV deal"),card("Samsung 55-inch S83H OLED TV","B0GYZKRK7N","Best picture")]

p=load("january-sales-2027-uk")
p["title"]="January sales 2027 UK: what's on now, when they end and what's really cheaper"
p["seoTitle"]="January Sales 2027 UK: What's On Now, End Dates & Real Deals"
p["description"]="The January sales 2027 have started in the UK. Which shops are on now, when each sale ends, what's worth buying, and Amazon prices that are really lower."
see=p["body"][p["body"].index("See also: "):]
p["intro"]=(f"**Short answer (checked {{{{checked}}}}): the January sales 2027 have already started. John Lewis, Next, Argos and Currys were all on sale online by Boxing Day, 26 December 2026. John Lewis's sale ends on Sunday 31 January 2027. Most other shops haven't given an end date.**\n\n"
 f"Not every sale price is a real saving. On 26 December we compared 1,753 Amazon products with their own December prices: 2% were clearly cheaper and 41% cost more. The cards below are ones that really had dropped, such as the DREAME L50 Ultra AE robot vacuum at {P('B0GT1X2B1P')} and the Garmin Venu 3 at {P('B0CDC6H66Y')}.")
p["body"]=f"""## Which January sales are on now?

| Shop | Started | Ends |
|---|---|---|
| John Lewis | Online on 24 December 2026 | Sunday 31 January 2027 |
| Next | Online from 4pm on 24 December; shops from 27 December in Scotland and 28 December elsewhere | Not announced |
| Argos | Online before Christmas, up to 50% off | Not announced |
| Currys | On now, called New Year Epic Deals | Not announced |
| Marks & Spencer | Online, on now | Not announced |
| Amazon | No named January sale; single products drop day by day | No end date |

Checked on 26 December 2026 against the shops' own dates as reported by [TechRadar](https://www.techradar.com/seasonal-sales/the-currys-boxing-day-sale-is-live-ive-found-the-24-best-deals-on-tvs-laptops-apple-dyson-headphones-coffee-machines-and-more), [T3](https://www.t3.com/live/news/boxing-day-deals-live-26-dec) and [Stock Watch](https://stock-watch.co.uk/guides/boxing-day-sales-uk).

## Key dates

- **Monday 28 December 2026:** Boxing Day bank holiday. Many shops that were shut on Boxing Day reopen by now.
- **Friday 1 January 2027:** New Year's Day. Some shops add new cuts.
- **Mid-January:** many sales start to wind down, with last cuts on what's left.
- **Sunday 31 January 2027:** John Lewis's sale ends.

## What's worth buying in the January sales?

- **Clothes, coats and boots:** the biggest cuts of the season.
- **Bedding, towels and homeware:** the classic January buys.
- **Mattresses and furniture:** often discounted now.
- **TVs:** last year's models are cleared before new ones arrive in spring.
- **Christmas decorations, cards and wrapping:** cheap now for next year.

Toys, Apple products and new games rarely get cheaper in January than they were on Black Friday.

## Are January sales cheaper than Black Friday?

Usually not for tech. We tracked the same Amazon products in Black Friday week and on Boxing Day, and most cost more after Christmas. See the [full table](/guides/boxing-day-vs-black-friday-prices-uk/).

## How do I know if a January deal is real?

Ignore the 'was' price. Look at what the item cost a week or two ago. For Amazon, paste the link into our [price checker](/amazon-price-checker/), or look it up in our {BDL}.

## FAQs

### When do the January sales 2027 start?

They've started. Most big UK shops began online between 24 and 26 December 2026.

### When do the January sales end?

It depends on the shop. John Lewis says 31 January 2027. Many others wind down from the middle of January without giving a date.

### When does the Amazon January sale start?

Amazon doesn't run a sale with that name. Prices on single products change every day, so check the one you want. Our [Amazon price drops page](/amazon-price-drops-today/) lists today's.

### Should I buy a TV before or after Christmas?

After Christmas is fine for bigger and dearer sets, which are often cut in January. Cheap 4K TVs barely move. See [today's TV prices](/guides/boxing-day-tv-deals-uk/).

### Can I use a gift card in the sales?

Yes. Check its expiry date and compare the price with other shops first. Here's [what to buy with an Amazon gift card](/guides/what-to-buy-with-amazon-gift-card-uk/).

"""+see.replace("prices to beat","prices").replace("See also: ",f"See also: {BDL}, [Currys sale](/guides/currys-black-friday-2026/), [Argos sale](/guides/argos-black-friday-2026/), ",1)
p["deals"]=[card("DREAME L50 Ultra AE robot vacuum and mop","B0GT1X2B1P","Best real cut"),card("Garmin Venu 3, 45mm","B0CDC6H66Y","Best fitness watch deal"),TVS[0],card("ghd Gold straightener","B0CFFTMVJN","Best hair deal"),card("Google Pixel 10 Pro","B0FHL2XPXS","Best phone deal"),card("Samsung Galaxy Buds4 Pro","B0G58R6868","Best earbuds deal"),card("nutribullet 600 Series","B01N27W15O","Best kitchen deal"),card("Le Creuset 20cm round casserole","B00YUYWGL8","Best cookware deal"),TVS[1],card("Dyson Airwrap i.d., Ceramic Apricot","B0GSN7VKQD","Best Dyson deal","Other colours can cost more.")]
save("january-sales-2027-uk",p)

p=load("currys-black-friday-2026")
p["title"]="Currys sale: New Year Epic Deals, price promise and what Amazon charges"
p["seoTitle"]="Currys January Sale 2027: New Year Epic Deals, Dates & Price Match"
p["description"]="The Currys Boxing Day and January sale is on now, called New Year Epic Deals. What's reduced, how the price promise works, and today's Amazon prices to compare."
p["intro"]=(f"**Short answer (checked 26 December 2026): the Currys Boxing Day sale is on now, under the name New Year Epic Deals, with up to 40% off. Currys hasn't given an end date. Last winter its New Year deals were still running on 28 January.**\n\n"
 f"Check the price on Amazon before you buy, because Currys has a price promise (see below). Today on Amazon ({{{{checked}}}}), the Samsung 65-inch U8000H is {P('B0GYZQXH2Y')}, the MacBook Neo is {P('B0GR6DBM61')} and the Dyson Supersonic is {P('B0FK5BWGGK')}.")
p["body"]="""## What's in the Currys sale?

TechRadar's list on 26 December 2026 has up to 40% off some LG and AEG appliances, laptops from £179, up to £500 off Sage and Ninja kitchen machines, and up to £80 off iPads. See its [full list](https://www.techradar.com/seasonal-sales/the-currys-boxing-day-sale-is-live-ive-found-the-24-best-deals-on-tvs-laptops-apple-dyson-headphones-coffee-machines-and-more).

## How long does the Currys sale last?

Currys hasn't published an end date. It used the same New Year Epic Deals name in January 2026, and those deals were still on at the end of the month, so there's no need to rush for most things. Popular TVs and laptops can still sell out.

## How does Currys price match?

When we last checked its terms in November, Currys's Price Promise matched other UK shops' prices, in store or online, before you buy or up to seven days after. Marketplace sellers and members-only prices don't count. Read the current terms on its website, then show staff the cheaper price.

## Is Currys cheaper than Amazon?

Sometimes. It's worth two minutes to check. Look for the exact model number, because TVs and laptops with similar names can be very different. The cards on this page show Amazon's price today.

## FAQs

### Is the Currys Boxing Day sale on now?

Yes. It was live online on 26 December 2026.

### Does Currys have a January sale?

Yes. It's called New Year Epic Deals and has already started.

### When is Currys Black Friday 2027?

Black Friday 2027 is Friday 26 November. In 2026 Currys started its Black Friday deals on 28 October, so expect an early start again.

### Can I return a Christmas present to Currys?

See our [Christmas returns guide](/guides/christmas-returns-2026-uk/) for each shop's deadline.

See also: [January sales 2027](/guides/january-sales-2027-uk/), [Boxing Day TV deals](/guides/boxing-day-tv-deals-uk/), [Boxing Day laptop deals](/guides/boxing-day-laptop-deals-uk/), [Argos sale](/guides/argos-black-friday-2026/), [Boxing Day price check](/boxing-day-price-check-2026/)."""
p["deals"]=[TVS[0],TVS[1],card("Apple MacBook Neo 13-inch","B0GR6DBM61","Cheapest new MacBook"),card("Dyson Supersonic, Prussian Blue","B0FK5BWGGK","Compare with Currys"),card("Hisense 3S Series 8kg washing machine","B08DMV1GLD","Best washing machine"),card("Beko 50/50 frost-free fridge freezer","B0HGY97B9C","Best fridge freezer"),card("Samsung Galaxy S26 FE, 128GB","B0HB9ZY2CR","Best phone deal")]
save("currys-black-friday-2026",p)

p=load("argos-black-friday-2026")
p["title"]="Argos sale: Boxing Day and January 2027 deals, dates and returns"
p["seoTitle"]="Argos January Sale 2027: What's On, Dates & Real Deals"
p["description"]="The Argos Boxing Day and January sale is on now with up to 50% off. What's reduced, when it ends, returns, and today's Amazon prices to compare."
p["intro"]=(f"**Short answer (checked 26 December 2026): the Argos sale is on now, with up to 50% off thousands of products and new deals added each week. Argos hasn't given an end date. Last winter many of its offers ran to about 15 January.**\n\n"
 f"Some 'was' prices are higher than an item has sold for lately, so compare first. Today on Amazon ({{{{checked}}}}), the Garmin Forerunner 165 is {P('B0CT3SGHXL')}, the nutribullet 600 is {P('B01N27W15O')} and a Nintendo Switch 2 Pro Controller is {P('B0F3JR79YY')}.")
p["body"]="""## What's in the Argos sale?

Toys, homeware, furniture, kitchen gadgets and tech, with new lines added every week. You can sort the sale page by saving or by price.

## When does the Argos sale end?

Argos hasn't said. Its sale page showed no end date when it was checked on 25 December 2026. TechRadar reported last winter that many offers ran to 15 January.

## Can I return things bought for Christmas?

Yes. Argos's 2026 Christmas policy says anything bought between 23 September and 25 December 2026 can go back until 31 January 2027, unused and in its original packaging. Sale items bought after Christmas follow the normal rules.

## How do I check an Argos deal is real?

Search for the exact product on Amazon and one other shop. If they all charge about the same, the 'was' price isn't telling you much.

## FAQs

### Is there an Argos Boxing Day sale?

Yes, it's on now.

### Does Argos have a January sale?

Yes. The sale that started before Christmas carries on into January.

See also: [January sales 2027](/guides/january-sales-2027-uk/), [Currys sale](/guides/currys-black-friday-2026/), [Boxing Day gaming deals](/guides/boxing-day-gaming-deals-uk/), [Christmas returns](/guides/christmas-returns-2026-uk/), [Boxing Day price check](/boxing-day-price-check-2026/)."""
p["deals"]=[card("Garmin Forerunner 165, 43mm","B0CT3SGHXL","Compare with Argos"),card("nutribullet 600 Series","B01N27W15O","Best kitchen deal"),card("Nintendo Switch 2 Pro Controller","B0F3JR79YY","Best gaming deal"),card("Monopoly with storage tray","B0DMW6778N","Best family game"),card("Shark SpeedStyle Pro hair dryer","B0DD4HX69Z","Best Shark dryer")]
save("argos-black-friday-2026",p)

p=load("tv-black-friday-deals-2026")
p["title"]="TV deals UK: best 4K, QLED and OLED prices today"
p["seoTitle"]="TV Deals UK Today: Boxing Day & January Sale Prices"
p["description"]="The best TV deals in the UK today on Amazon: a 65-inch Samsung at {{p:B0GYZQXH2Y}}, a Hisense 55-inch 4K, and OLED from {{p:B0GYZKRK7N}}. Checked every morning."
p["intro"]=(f"**Short answer (checked {{{{checked}}}}): the best big TV deal on Amazon UK is the Samsung 65-inch U8000H at {P('B0GYZQXH2Y')}. The cheapest good 55-inch is the Hisense E6 at {{{{d:0}}}}, and the best picture for the money is Samsung's 55-inch S83H OLED at {{{{d:2}}}}.**\n\n"
 "The Boxing Day and January sales are on. TVs over £600 are the ones most likely to be cut again in January. Cheap 4K sets rarely move much, so buy when the price suits you. Amazon prices on each card refresh every morning.")
b=p["body"]; b=b.replace("## Which TV to buy for Christmas","## Which TV to buy")
i=b.index("## Will a TV arrive before Christmas?"); j=b.index("### What is the best TV deal in the UK right now?"); k=b.index("### What size TV should I buy?")
b=b[:i]+f"""## Is it better to buy a TV before or after Christmas?

After Christmas is usually fine, and better for big or premium sets. Shops clear last year's OLED and Mini LED models from Boxing Day until the new ones arrive in spring. Budget 4K TVs cost about the same either side of Christmas. Our [Boxing Day TV page](/guides/boxing-day-tv-deals-uk/) shows what each set has cost this month.

### What is the best TV deal in the UK right now?

On Amazon today, the Samsung 65-inch U8000H at {P('B0GYZQXH2Y')} for size, the Hisense 55-inch at {{{{d:0}}}} for price, and the Samsung S83H OLED at {{{{d:2}}}} for picture quality.

"""+b[k:]
b=b.replace("[Christmas deals live today](/guides/black-friday-2026-live-deals-uk/)","[January sales 2027](/guides/january-sales-2027-uk/)"); p["body"]=b
p["deals"].append(TVS[0]); save("tv-black-friday-deals-2026",p)

p=load("amazon-prime-free-trial-black-friday-2026")
p["title"]="Amazon Prime free trial UK: 30 days free for the January sales"
p["seoTitle"]="Amazon Prime Free Trial UK: 30 Days Free & How to Cancel"
p["description"]="How to get Amazon's 30-day Prime free trial in the UK, what it includes, what it costs after (£8.99 a month) and how to cancel before you pay."
p["intro"]="**Short answer: Amazon gives new Prime members in the UK a 30-day free trial. Start it when you have a few things to order, and cancel before it ends to pay nothing. After that Prime costs £8.99 a month or £95 a year.**\n\nA trial started on Boxing Day runs to about 25 January, which covers most of the January sales. Costs are from Amazon's own Prime page, checked on 10 December 2026. Amazon decides who can have the offer, and it shows on your account when you click through."
b=p["body"]; i=b.index("## What Prime costs after the trial"); j=b.index("## What to buy with it")
rest=b[j:]; m=rest.index("### Can I get the Prime free trial more than once?")
p["body"]="""## What do you get in the free trial?

- **Free fast delivery** on Prime items, with no minimum spend.
- **Prime Video**, with adverts.
- **Amazon Music and Prime Reading.**
- **Prime-only deals**, when there are any.

## When should I start it?

When you're about to use it. The 30 days start as soon as you sign up, so wait until you have a few orders to place. If you got an Amazon gift card for Christmas, this is a good moment.

"""+b[i:j]+"""## What to buy with it

Our [Amazon Boxing Day page](/guides/amazon-boxing-day-sale-2026/) lists prices that have really dropped, and [Amazon price drops](/amazon-price-drops-today/) is updated every morning.

### Is the Prime free trial really free?

Yes, if you cancel before the 30 days are up. Set a reminder a couple of days early.

"""+rest[m:]
save("amazon-prime-free-trial-black-friday-2026",p); print(p["body"][-1500:])
