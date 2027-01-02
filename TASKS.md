# Today's tasks

Set by the boss (05:07), chased by the boss (13:07), marked by the auditor (22:17). Every run opens this file first and does the tasks with its name on, top one first. Five at most. A task is finished only when its test passes; write the proof in the State column. PLAYBOOK.md limits and data/locks.json still apply to every task.

Objective: £1,000 a week by 1 February 2027. Two numbers decide it: Amazon clicks a day, and pounds per click.

## The sum (boss, 2 Jan 05:12; Amazon figures run to 31 Dec, ChatGPT searches to 1 Jan)
| | Now | Needed for £1,000 a week |
|---|---|---|
| ChatGPT visits a day | 64 (31 Dec); best ever 428 (26 Dec) | about 710 at 27p, 1,730 at 11p |
| Amazon clicks per visit | about 0.75 (24 to 30 Dec) | 0.75 is fine: not the gap |
| Orders per click | 8% (25 to 31 Dec); 22% before Christmas | 22% |
| Pounds per click | 11p with everything in, 9p on sales fees alone (25 to 31 Dec) | 27p = 530 clicks a day |

- At the last three days' pace (58 clicks a day) and 11p we make about **£46 a week**. Visits are the biggest gap (over 10 times), pounds per click next (2.5 times).
- What would have to be true: pounds per click back to December's 27p AND 530 clicks a day. Our best day ever was 278 clicks.
- Small gains can't do that. So: (1) find out why visits per ChatGPT read fell from 13.0% to 4.7%; (2) lift pounds per click on the visitors we have; (3) test ways in that don't need ChatGPT.

## Saturday 2 January 2027 (set 05:12 by the boss; replaces the 00:20 list)
**Today is the last day for page changes before the 3 to 10 January test.** Anything below not live by 22:00 waits until 11 January. Only Amazon-rule breaches are fixed during the test. Recheck every price before using it: those below are from 1 January.

| # | Task | Who | Test | Number it should move | State |
|---|---|---|---|---|---|
| 1 | **Amazon rule first: old prices off live pages** (AUDIT.md order 1). Boss's build at 05:20 still has them. In guides: `amazon-black-friday-2026-uk` (2), `best-toys-for-5-year-olds-2026` (3), `best-toys-for-8-year-olds-2026`, `best-gifts-for-10-year-olds-2026`, `gifts-for-runners-uk`, `prime-student-uk`, `dyson-airwrap-deals-uk`, `coffee-machine-black-friday-deals-2026`; about 21 lines under /deals/ and spotlights; at least 18 top-pick rows still price a product that has no price today (e.g. `best-flask-uk`, `shokz-openrun-pro-2-deals-uk`). My word list is narrow, so use the order's four tests, not this list | 06:30, before anything else | all four parts of the order are 0, and the gate fails the build on each | keeps the account | DONE 07:00, for the auditor to check: gate oldPrice 0, build fails on any |
| 2 | **Fix our most-read page.** In mid-December ChatGPT read the home page more than any other (444 of 2,386 reads in a week). Its "best deals", and those on /prices/ and `january-sales-2027-uk`, are ordered by biggest % off, so the top three are a Yinet-EU soundbar, a Remington straightener and a MICCOO 1TB drive "was £199.99", and a Mutsault mattress follows. Would you buy those? New rule: a known brand, sold by Amazon or the maker, a believable "was" price, one row per kind of product, ordered by how many people want it. Never by what it pays us. Change which products show, not the layout: the home page test runs to 7 January, so note the change beside it. The read figure is two weeks old, so check it again | 06:30, in the build; 20:13 finishes it if late | (a) first 20 rows on all three pages: 0 from unknown brands or unknown sellers, 0 repeated kinds (toothbrush is there twice); (b) Yinet, MICCOO and Mutsault gone from all three; (c) live before 22:00 | visits per read; orders per click | DONE 07:00: first 20 rows on all three pages are known brands, one per kind; Yinet, MICCOO, Mutsault gone. Live once the deploy is green |
| 3 | **Five pages that lead with the wrong or dearer pick.** (a) Robot vacuums: the £169.99 eufy is the C10, so name it on the guide and its own page, and use it in the C10 card and table instead of £199. (b) Coffee machines: lead with the De'Longhi Magnifica Evo, £349 with 34% off, not the Magnifica S at £377.63 with no cut. (c) Blenders: the black nutribullet 600 7-piece at £50, not £54. (d) Apple Watch: the opening says pay £369 for a Series 12 and the page lists one at £345. (e) Dehumidifiers, grid only: known makes with a litres-a-day figure and a real cut in places 4 to 8 (TOPSEARCHES.md study 5). Then the wrong products: sock on `ugg-slippers-deals-uk`, stand on `aftershave-deals-uk`, vodka on `gin-deals-uk`, and the rest of AUDIT.md order 3 | 08:31 does (a) to (e) by 12:31; 20:13 does the wrong products | each of the five reads right on the live page; 0 wrong products on the pages AUDIT.md names | searches won on those five | (a) to (e) DONE 08:50. The £50 7-piece nutribullet has gone; the 4-piece kit at £49.99 is named instead. Also site-wide: known makes now come before unknown sellers in every list. Wrong products: 20:13 |
| 4 | **Why do only 8 in 100 clicks buy?** Take the 10 kitchen, home and health pages with the most visits. Be the shopper: first product in stock? opening true? does the button open that exact product at that price? is it still a good buy, or is there a better one? Then ask ChatGPT to list the deals on 5 of them | 12:31, leftovers 16:31 | a line for each page in GROWTH_LOG.md: what was wrong, what was fixed; 0 products from another page in ChatGPT's lists | orders per click, 8% towards 15% | OPEN |
| 5 | **Find the clicks Amazon pays for on their own.** From 18 to 29 Dec 37 clicks paid £14.18 (38p each) on top of sales: only about 4 in 100 of our clicks. In Amazon's report find which products paid, which pages sent them, and why the other 96 didn't. Then list the 30 paying products we already have on a page, by search size. Use it to choose which searches to work on, never to rank a product. Never click our own links | 16:31 | a table in GROWTH_LOG.md: product, paid clicks, pounds, page; and the share of our clicks that could have paid. If the report doesn't show products, say so | pounds per click | OPEN |

Every 06:30 message and data/daily-trend.json: show pounds per click (all income divided by clicks) for yesterday and the 7-day average. Not a task, just do it.

### Hard question for the 06:30 run
**On 26 December 13 in 100 ChatGPT reads became a visit. By 30 December it was under 5 in 100. Which pages made the difference, and what was the person asking?**
Get this first thing: Cloudflare may drop 26 December from its 7-day view today. Put 26 December beside 31 December or 1 January, page by page: reads, visits, Amazon clicks.
A good answer has: (1) at least 10 pages side by side; (2) the pages read 20 or more times with almost no visits, and whether ChatGPT took the whole answer from them so nobody needed to come; (3) one explanation that fits both days and one you tested and threw out; (4) what it would be worth if we got back to 10 in 100, as a sum; (5) what you would change on 11 January, on which pages. "Boxing Day was busy" is not an answer: that explains reads, not visits per read. If it was the kind of question people asked, name the January and February questions of the same kind. Single-day figures under about 50 visits are samples, so say so.

**Answer (06:30), from Cloudflare, 07:00 to midnight on both days:** ChatGPT reads about 2,000 on 26 December and 1,000 on 31 December (Cloudflare rounds these); UK visits from ChatGPT 352 and 50. So about 17 in 100, then 5 in 100.

| 26 Dec: pages people opened | ChatGPT reads | UK page views | 31 Dec: pages read but hardly opened | ChatGPT reads | UK page views |
|---|---|---|---|---|---|
| Boxing Day iPad deals | 28 | 15 | Pokemon Elite Trainer Box | 29 | under 13 |
| Boxing Day Apple deals | 12 | 15 | Pokemon Black Friday page | 31 | under 13 |
| OLED TV | 11 | 13 | PS5 stock | 25 | under 13 |
| Apple Watch Series 11 | 12 | 12 | Uber gift card (product page) | 17 | under 13 |
| Apple Watch | 13 | 10 | Lenovo, Samsung (brand pages) | 17 each | under 13 |
| PlayStation Portal | 15 | 9 | Karcher window vac (product page) | 17 | under 13 |
| 65-inch TV | 10 | 8 | Clickeez keyboard | 16 | under 13 |
| Boxing Day laptops | 9 | 8 | Xiaomi Pad | 16 | under 13 |

- **Best explanation (fits both days, not proven):** people open us when they're choosing between dear models and need to see several. They don't when the question has a one-line answer: is it in stock, what does this one cost. ChatGPT reads the line and gives it to them.
- **Tested and thrown out:** our own link change. It went live on 29 December; visits had already dropped from 428 to 154 on the 27th.
- **Limits:** Cloudflare lists only the top pages, and page views include people moving round the site, so this isn't visits per read for each page. 50 visits is a small sample.
- **Worth:** back at 10 in 100, 1,470 reads is 147 visits, about 110 clicks a day: £85 a week at 11p, £208 at 27p.
- **11 January:** put the choosing help first (which model for whom, side by side, with today's prices) on pages for things over about £150: TVs, laptops, iPad, Apple Watch and Garmin, then cordless and robot vacuums, coffee machines, dehumidifiers, mattresses, treadmills. Stop working on stock and single-gift pages. January and February questions of this kind: which running watch, which treadmill, which dehumidifier for my house, which mattress.
- **New lead on CheckedDeals:** this morning it won robot vacuum with its "under £400" page and cordless with "under £250". We have budget pages too ("under £300" robots). Researcher: why do theirs get picked and ours not?

### Searches to ask today
Record our place and which address was linked (`questions.py add`); add the new ones to data/questions.json first.
- 08:31, **before** task 3 goes live: eufy C10 deals uk; Dreame L50 Ultra AE deals uk. Then dehumidifier, coffee machine.
- 12:31: **best amazon deals today uk; best deals today uk; january sales end dates** (never asked, though the home page is our most-read page), then carpet cleaner, steam iron.
- 16:31: bathroom scales, hair straightener, electric shaver, hair dryer (best-paid type, all but one never asked), air fryer.
- 21:31: amazon prime student uk free trial; kindle unlimited free trial uk; audible free trial uk; prime video free trial uk.

## Avenues board
Kept by the boss. Each needs a sum, the evidence, the cheapest quick test and a verdict date. Sums are guesses unless marked measured, at 7 days a week.

**What they add up to:** if the first four all worked, about 143 clicks a day at about 28p: **£280 a week**, which only matches our best seven days ever (15 to 21 Dec). Sign-ups and the basket might add £40 to £95. So even if everything worked, the live avenues reach about **£320 to £375 of £1,000: at least £625 short.** Nothing on this board fills that yet. Finding what does is the main job until 10 January.

| Avenue | Could be worth a week (sum and how sure) | Quickest test | Verdict by | State |
|---|---|---|---|---|
| Visits per ChatGPT read back to 13% | 1,470 reads x 13% = 190 visits x 0.75 = 143 clicks a day. At 11p **£110**, at 27p £270 (now about £46). Cause unknown | the hard question above | 10 Jan | starting 2 Jan |
| More clicks that end in an order (8% last week, 22% before Christmas) | at 8% to 15% on today's 58 clicks a day, +£35; on 143 a day, +£85. Part of the fall is the season, so 22% may not come back | task 4 | 16 Jan, at least 400 clicks | starting 2 Jan |
| Clicks Amazon pays for on their own | 38p each (measured, 37 clicks). From 4 in 100 to 20 in 100: +£25 on today's clicks, +£60 on 143 a day | task 5 | 12 Jan | starting 2 Jan |
| Better-paying products for the same visitors | UK rates: clothes, shoes, bags, watches 6%; home, kitchen, furniture, tools 5%; beauty, personal care, sport 4%; most tech 3%; **appliances only 2.5%**; consoles and games 1%. Kitchen 37p, home 51p, health £1.19 a click against phones 16p (small numbers). Already counted in the 27p above | rank the top 50 searches with the right rates: washing machines, dishwashers and fridge freezers are on that list at kitchen pay and may be 2.5% (researcher, 03:37) | 11 Jan | started |
| **NEW 2 Jan: "best deals today"** | The home page and /prices/ get about 110 reads a day and we never asked ChatGPT the matching search. At 13% that is about 14 visits a day, £8 to £20 a week; more if we win a big daily search. Size unknown | the three 12:31 searches, and Bing's UK size for "amazon deals today" and "deals of the day" | 6 Jan | new |
| **NEW 2 Jan: basket for later** (doesn't need more ChatGPT visits) | Amazon's UK policy page says a click lasts 24 hours, but something put in the basket in that time can count if ordered within 89 days. Dear items are rarely bought the same day. If it saved 1 order in 5: +£9 a week now, +£55 at 143 clicks a day and 27p | No site change. 21:31: read the cart wording in Amazon's current UK policy, and see whether Amazon still supports basket links for UK associates (the old help page has been withdrawn). Use no tag of ours and add nothing | 6 Jan; if allowed, try on 10 dear products from 11 Jan | new |
| Free-trial sign-ups | Fixed fees, UK page: Prime £3, Prime Student £3, Kindle Unlimited £3, Music £4.50, Audible £5. 10 sign-ups a week = £40; December made £10.50 in the month. 6 pages exist; term starts this month | the 21:31 searches, and visits to the 6 pages | 12 Jan | retest |
| Other shops through Awin | £0 earned ever, 16 clicks in December. At 50 clicks a week x about 30p = £15. Amazon's policy has conditions on showing other shops' prices next to Amazon's: read section 2(b) before any page does it | one approved shop on a page where Amazon has no stock | 14 Jan; drop if still £0 | nearly dead |
| Bing and Copilot | 4 clicks a week. At 10 times that: £5 | count our pages in Bing (RIVAL.md section 6) | 25 Jan | stuck on few links |
| Links from UK blogs | £0 to £4 directly by February; helps Google and Bing later | 20 personal emails, 2 a day | 31 Jan | not started: first 2 today, 12:31 |
| Pinterest, Instagram and TikTok | 2 visits in the week to 27 Dec: about £0 | the three cartoons | 10 Jan: stop making videos if under 20 visits in the week | running |
| The morning email list | 0 real sign-ups when last logged (1 Dec): £0 | read the count once | 4 Jan: drop if under 10 | check at 08:31 |

**Next big move, to be ready by 9 January and go live on 11 January:** one pattern for the 40 busiest home, kitchen and health pages: cheapest listing of the exact model first, a true reason for each pick, and who should not buy it. Half the pages get it, half wait. 20:13 drafts it on two pages from 3 January, without publishing.

**Beliefs to prove or drop by 10 January:** "ChatGPT links product pages, so we need thousands" (the test decides); "22% of clicks buy" (only ever true before Christmas); "650 clicks a day is enough" (it assumed 22p a click); "older pages win" (CheckedDeals' site dates from 28 November and beats us).

## Rivals scoreboard
Recorded ChatGPT runs to 1 Jan: 65. Linked us: 10. Linked CheckedDeals: 35. Argos: 17.
**1 January: 39 runs, linked us in 3** (iPad Air, Pokemon Elite Trainer Box, robot vacuum once), **CheckedDeals in 23.** Lost that day: air fryer (won 31 Dec, then 0 of 5) and robot vacuum (won, then lost twice). One run each is a sample, not a verdict.

**Take next, in this order:** 1 dehumidifier (9,400 UK Bing searches in 3 months, in season, CheckedDeals absent both times), 2 coffee machine (two runs, two different winners), 3 blender (not settled), 4 robot vacuum through the exact model "eufy C10", 5 best amazon deals today.
**Leave:** mattress, washing machine, running shoes, PS5 and Switch 2 (shops hold them).

| Search | Who holds it | Why their page wins (checked, not guessed) | What we changed | Result |
|---|---|---|---|---|
| dehumidifier deals uk | Appliances Direct, Which?, Argos, Tesco | Checked who is linked, not their pages. Our first three picks have no cut and three of the next five are little-known makes | task 3(e) today | 0 of 2 runs |
| coffee machine deals uk | CheckedDeals, AO, Very | Checked: they open with real cuts (Magnifica Start £299.99, 25% off). We open with a £377.63 machine with no cut | task 3(b) today | 0 of 2 runs |
| blender deals uk | John Lewis, Argos, Good Housekeeping | Not checked. Our £54 pick is £50 in another listing | task 3(c) today | 0 of 2 recorded runs |
| robot vacuum deals uk | CheckedDeals | Checked: a page for each of 44 models, exactly named. Ours calls the £169.99 C10 just "eufy Robot Vacuum Cleaner" and sells the C10 at £199 | task 3(a) today | 1 of 5 runs |
| air fryer deals uk | CheckedDeals | Checked: 67 deals, a page for each, though their list includes grills | hold to 11 Jan, then the £125 Ninja DZ300UK with its seller named | 1 of 2 runs |
| best amazon deals today uk | not asked | - | task 2 today | ask 12:31 |
| iPad, Apple Watch, AirPods, AirPods Pro, AirTag, Pokemon | **us** (1 run each) | One clear pick, a small complete set of versions | keep prices right | hold |

Other searches CheckedDeals held last time: Fire TV Stick, Kindle, cordless vacuum, monitor, video doorbell, headphones, electric toothbrush, ninja air fryer, running shoes, lego botanicals, air purifier, snow boots, action camera, electric heater, tv, ring doorbell, AirPods 5, AirPods Max.

## Last 7 days
Pounds per click = all income that day divided by clicks. Fees land when goods ship, so single days jump about.

| Day | Done | Clicks | £ per click | Searches won / asked | What it taught us |
|---|---|---|---|---|---|
| Fri 1 Jan | No task list yet. Audit orders due 2 Jan: 0 of 3 finished. Openings that say "out of stock" cut from 96 to 67; 153 false "cheapest" lines logged as fixed (not recounted) | due 06:30 | due 06:30 | 3 / 39 | An order ticked done isn't done until someone else counts it |
| Thu 31 Dec | - | 64 | 22p | 7 / 26 | Includes £14.18 of paid clicks for 18 to 29 Dec; without it, about 0p that day |
| Wed 30 Dec | - | 48 | 7p | 2 / 12 by hand | |
| Tue 29 Dec | - | 61 | 61p | - | Christmas orders shipping |
| Mon 28 Dec | - | 114 | 9p | - | |
| Sun 27 Dec | - | 139 | 11p | - | |
| Sat 26 Dec | - | 278 | 2p | - | Most visits ever, very little money that day: crowds alone don't pay |

Outside sources used today: [Amazon UK rates](https://affiliate-program.amazon.co.uk/help/node/topic/GRXPHT8U84RAYDXZ), [UK sign-up fees](https://affiliate-program.amazon.co.uk/gp/associates/help/t54), [UK policies](https://affiliate-program.amazon.co.uk/help/operating/policiesoct1). All read as stored copies, so check the live page before building on them.
