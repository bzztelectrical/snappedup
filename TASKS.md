# Today's tasks

Set by the boss (05:07), chased by the boss (13:07), marked by the auditor (22:17). Every run opens this file first and does the tasks with its name on, top one first. Five at most. A task is finished only when its test passes; write the proof in the State column. PLAYBOOK.md limits and data/locks.json still apply to every task.

Objective: £1,000 a week by 1 February 2027. Two numbers decide it: Amazon clicks a day, and pounds per click.

## The sum (boss, 2 Jan 13:25; clicks, money and visits run to 1 Jan, ChatGPT searches to 08:31 on 2 Jan)
| | Now | Needed for £1,000 a week |
|---|---|---|
| ChatGPT visits a day | 58 (1 Jan; 64 on 31 Dec); best ever 428 (26 Dec) | about 710 at 27p, 1,730 at 11p |
| Amazon clicks per visit | about 0.75 (24 to 30 Dec) | 0.75 is fine: not the gap |
| Orders per click | 8% (25 to 31 Dec); 22% before Christmas | 22% |
| Pounds per click | 11p with everything in (26 Dec to 1 Jan: 772 clicks, £87.14) | 27p = 530 clicks a day |

- At the last three days' pace (60 clicks a day) and 11p we make about **£47 a week**. Visits are the biggest gap (over 10 times), pounds per click next (2.5 times).
- What would have to be true: pounds per click back to December's 27p AND 530 clicks a day. Our best day ever was 278 clicks.
- Small gains can't do that. So: (1) get picked by ChatGPT more often (see the afternoon question: visits per read may be the wrong measure); (2) lift pounds per click on the visitors we have; (3) test ways in that don't need ChatGPT.

## The push to 1 February (boss, 2 Jan 18:25, after the owner said to push harder)
Targets, not forecasts. Clicks are the PLAYBOOK.md targets, except the last row, which is 530 at 27p.

| Week to | Visits a day | Clicks a day | £ per click | £ a week |
|---|---|---|---|---|
| Now | about 60 | 60 | 11p | £47 |
| 10 Jan | 276 | 207 | 15p | £217 |
| 17 Jan | 404 | 303 | 18p | £382 |
| 24 Jan | 591 | 443 | 22p | £682 |
| 31 Jan | 710 | 530 | 27p | £1,002 |

**If a week ends under half its clicks target,** the boss drops the weakest half of the work that day and puts that time on the kind of page that gained most visitors. No carrying on as before.

**Where we put our weight from tonight: named products over about £150 that people already want.** Why:
- On our best day, 156 of the 178 visitors to our top 15 pages landed on things over about £150. The top page was one product's price page (Meta Quest 3S).
- Kitchen and home searches are where we lose: 2 places in today's 18 searches, with CheckedDeals in 16.
- **The fault we can fix:** 142 of our guides are mainly over £150. On 79 of them, all free of any test, the first line is machine-made ("we compared 32 deals and the first we'd look at is..."). That isn't advice and nobody would choose us for it.

**What stops:** new kitchen and home work, apart from the ten fixed searches in the test. Emails to blogs: two tries, no suitable address, £0. Chasing "price on Amazon" searches beyond the 13 agreed: 0 of 3 so far.

**What it costs to wait:** 3 to 10 January is 8 of the 30 days left, with site-wide changes frozen. The case for freezing only the 22 test searches' pages and the opening test's pages is with the owner. **Until he says yes, the freeze stands for every page.**

## Saturday 2 January 2027 (set 05:12, chased 13:25)
**Last day for page changes before the 3 to 10 January test.** Anything in tasks 2 to 4 not live by 22:00 waits until 11 January. Amazon-rule breaches (task 1) are fixed whenever they are found.
Checked at 13:20 by building the site from the 12:43 version, not from the ticks. I can't see the live site. The 12:31 run had shipped but not logged when I looked.

| # | Task | Who, by when | Test | Number it should move | State at 13:25 |
|---|---|---|---|---|---|
| 1 | **Amazon rule: earlier Amazon prices.** 11 of the 12 pages are clean and the gate now fails on all three planted lines. Well done, and three hours early. One line is left: `gifts-for-teenage-boys-2026` still says "It was a little cheaper on Prime Day, so this is a good price rather than a record" | 20:13, first five minutes | that line gone; the gate fails on "cheaper on Prime Day" | keeps the account | 11 OF 12 DONE, checked in a build at 18:20 |
| 2 | **Unknown sellers at the top of our most-read lists** | - | first 20 rows: only Amazon or the maker | orders per click | **DONE 13:39.** The Ninja, Tapo and nutribullet swaps are right in the 18:20 build |
| 3 | **Openings that name the wrong product.** Five lead pages: DONE, checked. Still wrong, in the line ChatGPT reads first: `hisense-tv` (chest freezer), `dreamland-electric-blanket` (toy cars), `thermos` (radiator valve), `gin` (vodka), `chanel` (a book), `quality-street` (Elmo toy), `ugg-slippers` (sock), `tonies` (shelf), `treadmill` (£76 walking pad), `baby-monitor` (pet camera), `levoit-air-purifier` (filter), `meaco-dehumidifier` (fan), `philips-baristina` (frother), `hot-water-bottle` (cover), `polar-watch` (chest strap), `xbox-game-pass` (gift card), `instax-film` and `photo-printer` (same printer), `lego-ninjago` and `hogwarts-legacy` (books), `airpods-4` (opens with AirPods Pro 3). One build rule: the named product must be the kind of thing the page is about, or the opening names nothing | 20:13, first job | 0 of these 21 wrong, then read all 312 automatic openings in one list and fix the rest | searches won; clicks per visit | (a) to (e) **DONE**. Wrong products: due 20:13 |
| 4 | **Thirty dear pages get a real first line tonight.** Galaxy S26 (`galaxy-s26-deals-uk`), Google Pixel, Sony Bravia, LG, TCL and Hisense TVs; Lenovo, HP, Asus and Acer laptops, Chromebook; Galaxy Tab, Lenovo tablet, Xiaomi Pad; Galaxy Watch, Garmin Forerunner, Garmin Venu, Coros; AirPods 5, Kindle Scribe, Kindle Colorsoft; Sonos, Bose headphones, soundbar; DJI, GoPro; Roborock, Dreame, Dyson, Tineco. Same pattern as the five done at 16:31: one pick, today's price, who it's for, who should spend more or less. Sold by Amazon or the maker, in stock. Written by reading the page's own table, never by template | 20:13 after task 3, live by 22:00; 21:31 checks five on the live site | (a) 30 of 30 name one pick with price and who it suits inside the first 200 characters after the heading; (b) no "we compared" or "the first we'd look at"; (c) every claim is in the product's own data. If time runs out, 20 right beats 30 rushed | UK arrivals on these 30 pages, this week against next | NEW 18:25. Replaces the last five kitchen pages of the old task 4; its first five are done and logged |
| 5 | **Find the clicks Amazon pays for on their own.** 37 clicks paid £14.18 (38p each), about 4 in 100. Which products paid, which pages sent them, why the other 96 didn't; then the 30 paying products we already have on a page, by search size. Use it to choose searches, never to rank a product. Never click our own links | **moved to 21:31** (16:31 has the rule breach) | a table in GROWTH_LOG.md: product, paid clicks, pounds, page. If the report doesn't show products, say so | pounds per click | OPEN |

Done at 16:31: log the 12:31 check if it's still missing; and add air fryer, robot vacuum, electric toothbrush and electric blanket to the excluded list in data/lead-test.json. Their openings changed today, in the middle of that test. The air fryer page was down to wait until 11 January and was changed anyway: keep the better pick, but don't change a page on hold again.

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

**Boss's verdict, 13:25: half an answer, sent back.** Good: two days side by side, limits stated, one idea tested and thrown out, and an honest sum. Missing: (1) "people open us for dear products" rests on a picked list; nobody compared all pages over and under £150; (2) "under 13" is where Cloudflare's list stops, not a low score; (3) nobody asked whether reads and visits come from the same people. That is the afternoon question.

### Hard question for the 16:31 run
**Are we measuring the wrong thing? Do most of our visitors come from ChatGPT answers that never opened our page?**
Why I ask: a July 2026 study of 1,249 ChatGPT answers found that the free, instant version almost never opens a page. It works from a stored title and about the first 200 characters from the main heading on. One study, by a firm that sells this kind of advice, and ChatGPT has changed since, so test it on our own figures. If it holds, "13 in 100 reads became a visit" compares two different groups of people, and our top avenue (£110 to £270) has no sum behind it.
Get 26 December first, in case Cloudflare drops it tonight. A good answer has: (1) for 26 December and 1 January, the 20 pages ChatGPT visitors landed on, with ChatGPT's reads of each; (2) the share of visits that landed on pages it read 0 or 1 times; (3) a verdict: keep or drop "visits per read", and what we watch instead; (4) visits for all pages mainly over £150 against all pages under, both days; (5) five of our openings rewritten so the heading plus the next 150 characters name the pick, its price and who it's for. Say what Cloudflare can't show.

**Answered 16:31 run, 17:20 (GROWTH_LOG.md):** yes. Meta Quest 3S price page: 21 UK arrivals on 8 reads on 26 December; January sales: 32 on 21 on 1 January. Drop visits per read; watch UK arrivals per page and links won per search. 156 of the 178 arrivals on 26 December's top 15 pages were on things over about £150. Parts not done: reads for all 20 pages, and pages under the top 15 can't be seen. Also there: ChatGPT's old copies refresh within hours of being read.

**Boss's verdict, 18:25: accepted, the best answer so far.** It changed the plan: "visits per read" is dropped as a measure. Also good: finding that ChatGPT's old copy of a page refreshes within hours of being read, and correcting the 12:31 note. Still open: pages below the top 15.

### Hard question for 06:30 on 3 January
**Where do the next 200 visitors a day come from? Name the products, not the methods.**
A good answer has: (1) the 30 products over £150 that UK shoppers most want in January, each with a source (our arrivals, Amazon's best-seller rank in our data, Bing size or Google Trends); (2) our page for each, and whether you'd buy from it; (3) "<product> deals uk" asked for the first 8, with who holds it; (4) the 8 we can take by 17 January and why; (5) the sum: visitors, clicks, pounds. "Improve our pages" is not an answer. Shopping events count too: Valentine's Day is 43 days off and we have four pages for it.

### Searches to ask today
Record our place and which address was linked (`questions.py add`); add the new ones to data/questions.json first.
- 08:31: done, 6 runs: linked in 1, CheckedDeals in all 6.
- 12:31: done, recorded 13:30, 0 of 5 (see GROWTH_LOG.md). Before that: none recorded by 13:20. If they're still missing, 16:31 asks **best amazon deals today uk; best deals today uk; january sales end dates** first.
- 16:31: done, 0 of 6 (GROWTH_LOG.md). New avenue: **ninja af300uk price amazon uk; dyson v8 cyclone amazon price uk; best air fryer on amazon uk.** Then hair straightener, electric shaver, bathroom scales.
- Moved to 3 January: carpet cleaner, steam iron, hair dryer, air fryer.
- **3 January on, apart from the test's own searches:** named products over £150, in place of kitchen and home ones. Start with galaxy s26, meta quest 3s, oled tv, 55 inch tv, macbook air, garmin forerunner, playstation portal, samsung galaxy tab, each + "deals uk". Add them to data/questions.json first.
- 21:31: amazon prime student uk free trial; kindle unlimited free trial uk; audible free trial uk; prime video free trial uk.

## Avenues board
Kept by the boss. Each needs a sum, the evidence, the cheapest quick test and a verdict date. Sums are guesses unless marked measured, at 7 days a week.

**What they add up to (18:25):** today's £47, plus more clicks that buy (£35), paid clicks (£25), sign-ups (£40), the basket (£9) and named products (£46) comes to about **£200 a week**, or about £270 if those product clicks paid 27p. All guesses apart from the £47. The two losing ideas are left out. **Still at least £730 short of £1,000.** The gap is visitors, so finding the next 200 a day is the first question every morning until it closes.

| Avenue | Could be worth a week (sum and how sure) | Quickest test | Verdict by | State |
|---|---|---|---|---|
| Visits per ChatGPT read back to 13% | Measured at 16:31: many visitors arrive without a live read, so the sum had nothing behind it | - | - | **DROPPED 2 Jan** |
| More clicks that end in an order (8% last week, 22% before Christmas) | at 8% to 15% on today's 58 clicks a day, +£35; on 143 a day, +£85. Part of the fall is the season, so 22% may not come back | task 4 | 16 Jan, at least 400 clicks | starting 2 Jan |
| Clicks Amazon pays for on their own | 38p each (measured, 37 clicks). From 4 in 100 to 20 in 100: +£25 on today's clicks, +£60 on 143 a day | task 5 | 12 Jan | starting 2 Jan |
| Better-paying products for the same visitors | UK rates: clothes, shoes, bags, watches 6%; home, kitchen, furniture, tools 5%; beauty, personal care, sport 4%; most tech 3%; **appliances only 2.5%**; consoles and games 1%. Kitchen 37p, home 51p, health £1.19 a click against phones 16p (small numbers). Already counted in the 27p above | rank the top 50 searches with the right rates: washing machines, dishwashers and fridge freezers are on that list at kitchen pay and may be 2.5% (researcher, 03:37) | 11 Jan | started |
| **NEW 2 Jan: "best deals today"** | The home page and /prices/ get about 110 reads a day and we never asked ChatGPT the matching search. At 13% that is about 14 visits a day, £8 to £20 a week; more if we win a big daily search. Size unknown | 0 of 2 at 12:31; CheckedDeals took 9 of 10 links with a page called "deals-today" | 6 Jan | losing |
| **NEW 2 Jan, midday: "on Amazon" searches** | The same study found ChatGPT's own shopping cards carry no Amazon offers, so someone asking for Amazon's price needs a web page, and we hold about 10,000 of them with today's price. 15 extra visits a day x 0.75 x 7 = 79 clicks: £9 to £21 a week. The 15 is a guess | 0 of 3 at 16:31, CheckedDeals took two. 10 more on 3 to 5 Jan | 6 Jan: drop if linked in under 3 of 13 | losing |
| **NEW 2 Jan: basket for later** (doesn't need more ChatGPT visits) | Amazon's UK policy page says a click lasts 24 hours, but something put in the basket in that time can count if ordered within 89 days. Dear items are rarely bought the same day. If it saved 1 order in 5: +£9 a week now, +£55 at 143 clicks a day and 27p | No site change. 21:31: read the cart wording in Amazon's current UK policy, and see whether Amazon still supports basket links for UK associates (the old help page has been withdrawn). Use no tag of ours and add nothing | 6 Jan; if allowed, try on 10 dear products from 11 Jan | new |
| Free-trial sign-ups | Fixed fees, UK page: Prime £3, Prime Student £3, Kindle Unlimited £3, Music £4.50, Audible £5. 10 sign-ups a week = £40; December made £10.50 in the month. 6 pages exist; term starts this month | the 21:31 searches, and visits to the 6 pages | 12 Jan | retest |
| Other shops through Awin | £0 earned ever, 16 clicks in December. At 50 clicks a week x about 30p = £15. Amazon's policy has conditions on showing other shops' prices next to Amazon's: read section 2(b) before any page does it | one approved shop on a page where Amazon has no stock | 14 Jan; drop if still £0 | nearly dead |
| Bing and Copilot | 4 clicks a week. At 10 times that: £5 | count our pages in Bing (RIVAL.md section 6) | 25 Jan | stuck on few links |
| Links from UK blogs | £0 to £4 by February; two tries, no suitable address, 0 sent | - | - | **DROPPED 2 Jan**, time goes to task 4 |
| **NEW 2 Jan, 18:25: named products over £150** | 156 of 178 top-page visitors on our best day landed on these. If 79 fixed pages each brought one more visitor a day: 79 x 0.75 x 7 = 415 clicks a week, **£46 at 11p, £112 at 27p**. One a day is a guess | task 4 tonight, then arrivals on those 30 pages | 12 Jan | started |
| Pinterest, Instagram and TikTok | 2 visits in the week to 27 Dec: about £0 | the three cartoons | 10 Jan: stop making videos if under 20 visits in the week | running |
| The morning email list | 0 real sign-ups when last logged (1 Dec): £0 | read the count once | 4 Jan: drop if under 10 | check at 08:31 |

**Next big move, ready by 9 January, live 11 January: the first 200 characters.** If that is all a free ChatGPT answer sees, ours waste it. On 946 of 1,089 guides the heading is followed by "Short answer (checked Saturday, 2 January 2027):", 48 characters that say nothing, and 409 guides show no price in those 200 characters. New pattern: heading, then pick, price, who it's for; the date goes after. Half the guides get it, a matched half wait, judged on links and visits after a week. Worth, if it doubled how often we're linked (11 of 71 runs so far): 58 more visits a day, £34 a week at 11p, £82 at 27p. A guess. 20:13 writes it for 10 guides from 3 January and publishes nothing.
**After that, 15 January:** the kitchen, home and health pattern on 40 pages: cheapest listing of the exact model from a named seller, a true reason for each pick, and who should not buy it. Kept apart so we can tell which one worked.

**Beliefs to prove or drop by 10 January:** "ChatGPT links product pages, so we need thousands" (the test decides); "22% of clicks buy" (only ever true before Christmas); "650 clicks a day is enough" (it assumed 22p a click); "older pages win" (CheckedDeals' site dates from 28 November and beats us); "visits per read is the number to fix" (16:31 question); "a better page wins the search" (this morning: same product, same price, two searches asked once each, CheckedDeals both times).

**Reading the 10 January verdict fairly:** six of our ten fixed-search pages were made on 29 or 30 December. In one study ChatGPT had cited 10% of new pages after a day, 17% after 7 and 42% after 30 (81 pages on a well-known site). The dates and pass mark stand, but show the six new pages and the four older ones separately, and ask the six again on 29 January.

## Rivals scoreboard
Recorded ChatGPT runs to 2 Jan 16:31: 83. Linked us: 12. Linked CheckedDeals: 51.
**2 January so far: 18 runs. Won a place in 2:** electric blanket, 7th of 7; coffee machine, 4th of 9 links, through our older Black Friday page (October), not the new coffee page (29 December). **Lost 16**, 14 of them with CheckedDeals in the answer, among them robot vacuum, cordless vacuum, dehumidifier, eufy C10 and Dreame L50. On the last two we had the same product at the same price, so the page alone isn't why we lose.
**1 January: 39 runs, linked us in 3** (iPad Air, Pokemon Elite Trainer Box, robot vacuum once), **CheckedDeals in 23.** Lost that day: air fryer (won 31 Dec, then 0 of 5) and robot vacuum (won, then lost twice). One run each is a sample, not a verdict.

**Take next, in this order:** 1 coffee machine (we're on the board: clean that older page tonight and keep its address), 2 best amazon deals today (not asked yet), 3 blender (not settled), 4 dehumidifier (9,400 UK Bing searches in 3 months, but CheckedDeals took 3 of 4 links this morning, so it isn't the open door we thought), 5 robot vacuum.
**Leave:** mattress, washing machine, running shoes, PS5 and Switch 2 (shops hold them).

| Search | Who holds it | Why their page wins (checked, not guessed) | What we changed | Result |
|---|---|---|---|---|
| dehumidifier deals uk | **CheckedDeals** (3 of 4 links, 2 Jan), Which?; before that Appliances Direct, Argos, Tesco | Checked who is linked, not their pages. Our first three picks have no cut and three of the next five are little-known makes | known makes first, live 08:42, after the ask | 0 of 3 runs |
| coffee machine deals uk | CheckedDeals (6 of 9 links, 2 Jan), John Lewis, Appliances Direct | Checked: they open with real cuts (Magnifica Start £299.99, 25% off). We open with a £377.63 machine with no cut | now opens with the Magnifica Evo, £349, 34% off | **1 of 3 runs**, 4th, our older page |
| blender deals uk | John Lewis, Argos, Good Housekeeping | Not checked. Our £54 pick is £50 in another listing | names the £49.99 kit | 0 of 2 recorded runs |
| robot vacuum deals uk | CheckedDeals | Checked: a page for each of 44 models, exactly named. Ours calls the £169.99 C10 just "eufy Robot Vacuum Cleaner" and sells the C10 at £199 | C10 named and leads at £169.99 | 1 of 6 runs; "eufy C10" 0 of 1, asked before the change |
| air fryer deals uk | CheckedDeals | Checked: 67 deals, a page for each, though their list includes grills | £125 Ninja leads since 12:43, seller not named yet (task 2) | 1 of 2 runs |
| best amazon deals today uk | not asked | - | task 2 today | ask 12:31 |
| iPad, Apple Watch, AirPods, AirPods Pro, AirTag, Pokemon | **us** (1 run each) | One clear pick, a small complete set of versions | keep prices right | hold |

Other searches CheckedDeals held last time: Fire TV Stick, Kindle, cordless vacuum, monitor, video doorbell, headphones, electric toothbrush, ninja air fryer, running shoes, lego botanicals, air purifier, snow boots, action camera, electric heater, tv, ring doorbell, AirPods 5, AirPods Max.

## Last 7 days
Pounds per click = all income that day divided by clicks. Fees land when goods ship, so single days jump about.

| Day | Done | Clicks | £ per click | Searches won / asked | What it taught us |
|---|---|---|---|---|---|
| Fri 1 Jan | No task list yet. Audit orders due 2 Jan: 0 of 3 finished. Openings that say "out of stock" cut from 96 to 67; 153 false "cheapest" lines logged as fixed (not recounted) | 68 | 1p (£0.56; 6 items ordered, not shipped yet) | 3 / 39 | An order ticked done isn't done until someone else counts it |
| Thu 31 Dec | - | 64 | 22p | 7 / 26 | Includes £14.18 of paid clicks for 18 to 29 Dec; without it, about 0p that day |
| Wed 30 Dec | - | 48 | 7p | 2 / 12 by hand | |
| Tue 29 Dec | - | 61 | 61p | - | Christmas orders shipping |
| Mon 28 Dec | - | 114 | 9p | - | |
| Sun 27 Dec | - | 139 | 11p | - | |
| Sat 26 Dec | - | 278 | 2p | - | Most visits ever, very little money that day: crowds alone don't pay |

Midday sources: [what ChatGPT stores and opens](https://think.resoneo.com/chatgpt-retrieval/), [the same study, explained](https://searchengineland.com/chatgpt-retrieval-stack-index-cache-pages-485036), [how fast new pages get cited](https://www.semrush.com/blog/how-fast-do-ai-search-platforms-cite-new-content/). Read as stored copies.

Outside sources used this morning: [Amazon UK rates](https://affiliate-program.amazon.co.uk/help/node/topic/GRXPHT8U84RAYDXZ), [UK sign-up fees](https://affiliate-program.amazon.co.uk/gp/associates/help/t54), [UK policies](https://affiliate-program.amazon.co.uk/help/operating/policiesoct1). All read as stored copies, so check the live page before building on them.
