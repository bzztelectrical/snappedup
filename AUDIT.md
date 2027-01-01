# Audit

Open orders come first for the daily Claude: clear what is due before starting anything else. Only the 22:17 audit marks an order DONE.

## Open orders (5 at most, worth most first)
Set 1 Jan 2027, 22:17. Orders 1 to 3 are build-time fixes from data we hold. Finish them on 2 Jan, before the test starts on 3 Jan. If one slips, start the test the day after it lands and say so. Don't loosen a lock to fit.

| # | Order | Due | Pass or fail test | State |
|---|---|---|---|---|
| 1 | **Old Amazon prices off live pages** (policy 6(y)). Product card notes, "Our top picks right now" boxes, old daily posts and spotlights | 2 Jan | (a) 0 product cards quote an earlier Amazon price or a "lowest" claim (67 today on 17 guides). (b) 0 top-pick rows show a price for a product with no live price (62 today: 24 as if current, 38 "when last checked"). (c) 0 "lowest price on record / so far / it has ever" in deals/ and spotlight/. (d) gate.mjs fails the build on all three | OPEN |
| 2 | **Openings that are true.** Write "the cheapest X is" from the same rows as the page's table, as done for the Apple models | 2 Jan | (a) 0 openings name a cheapest product when a cheaper row of the same kind is in that page's table (102 of 268 today). (b) 5 or fewer openings contain "out of stock" (96 today). (c) 0 openings with a missing price, such as "and Toniebox Lite ." | OPEN |
| 3 | **Wrong products out of tables, cards and openings** | 2 Jan | 0 on the pages listed under "Wrong products" below, then a check of every auto-made table against Amazon's own category for the product. Vacuum strip gone from the 9 pages that aren't about cleaning | OPEN |
| 4 | One clean test, no other site-wide change, 3 to 10 Jan | 10 Jan | linked in 6 of 30 runs on the fixed searches, read next to the 12 comparison searches, with our linked address recorded each time | OPEN, not started |
| 5 | Pace to 1 February, naming the next thing to scale (owner keeps the date) | 11 Jan | the week averages 207 clicks a day | OPEN, behind |

## 1 January 2027, 22:17
**Mark: 5 out of 10.** A lot of work, much of it across the whole site. But two orders were ticked DONE that weren't, and the line ChatGPT reads first is wrong on more than 100 pages.

Method: built the site (gate and check.mjs pass), ran checks over all 12,546 pages, and read about 40 by eye. The first audit, at 15:10, was written and ticked off by the same Claude it was judging, so every tick was rechecked.

### Orders from 15:10
| Order | Verdict |
|---|---|
| Old-price claims out of notes, daily posts and spotlights | **Reopened, now order 1.** The checker finds 0 because its word list is too narrow. Live today: `amazon-black-friday-2026-uk` AirPods Pro 3 £189, "Still £155.98 this morning (T3, 26 November)"; the same page's Kindle £173.67, "Record-low price"; `prime-video-free-trial-uk` Fire TV Stick 4K £79.99, "Its lowest price so far, £31.99"; `gifts-for-runners-uk` "below the £255.48 it was at last week"; `dyson-airwrap-deals-uk` "£266.11 for a day in early December" |
| No "no price today" openings, no old prices on out-of-stock cards | **Reopened, now orders 1 and 2.** The phrase was swapped for "may be out of stock" (build.mjs 969 and 971), which the gate doesn't count. 96 openings say it. The cards are clean, but the top-picks box above them still shows the old price: `shokz-openrun-pro-2-deals-uk` says "may be out of stock", then "£119 at Amazon" |
| Product pages with our own names and notes | DONE. 1,920 with a note, 0 shared headings, 0 tickers |
| Tables that leave out the page's first pick | DONE for practical purposes. 3 of 432 left, all sale pages: `boxing-day-sales-2026-uk`, `january-sales-2027-uk`, `amazon-boxing-day-sale-2026` |
| Longer product titles | DONE. 10,277 stored in full; 1,619 older ones still cut at 80 and refill as they are rechecked |
| "Daily deals" out of the menu | DONE |
| No new guides | LOCKED and held: 1,114 guide files |

### Mistakes found
- **"Cheapest" openings that aren't: 102 of 268.** Tables went onto about 330 more guides at 16:25 and the openings weren't updated to match. `instax-mini-camera-deals-uk` says £129.99, its table has £74. `tumble-dryer-deals-uk` £279 against £127.49. `lenovo-laptop-deals-uk` £429.99 against £199.99. `gopro-deals-uk` £310.99 against £191.49. `video-doorbell-deals-uk` was reworked tonight and still says £44.99 over a £39.98 row. Some of the 102 cheaper rows are a different kind of item, so expect the true figure to be a little lower. `bean-to-cup-coffee-machine-deals-uk` has the same fault in hand-written text: "cheapest proper bean to cup" £377.63, with £309.99 in the table.
- **Wrong products.** Named as the cheapest in the opening: a chest freezer on `hisense-tv-deals-uk`; remote control cars on `dreamland-electric-blanket-deals-uk`; a replacement filter on `levoit-air-purifier-deals-uk`; a fan on `meaco-dehumidifier-deals-uk`; a milk frother on `philips-baristina-deals-uk`; a cover with no bottle on `hot-water-bottle-deals-uk`; vodka on `gin-deals-uk`; a chest strap on `polar-watch-deals-uk`; a gift card on `xbox-game-pass-deals-uk`. In tables: thermometers and walking boots on `thermos-deals-uk` (14 rows); men's slippers, football boots and Jo Malone on `tonies-deals-uk`; a Crock-Pot on `crocs-deals-uk`; a tumble dryer on `vacuum-cleaner-deals-uk`.
- **The site contradicts itself.** `best-hoover-uk`: Dyson V8 Cyclone "may be out of stock", £193.58 in the table below. `samsung-galaxy-a17-deals-uk`: A17 5G "may be out of stock", "£195" in the top picks, £165 on `samsung-galaxy-a-deals-uk`. `apple-watch-deals-uk`, one of our proven pages: "Pay £369 for the Series 12"; our Series 12 page has one at £345. `apple-watch-series-11-deals-uk`, rebuilt tonight, leads with last year's watch at £369; that the newer one is £345 appears only in a related-guide link at the foot.
- **iPad Pro page, rebuilt tonight:** the "Also compare" card "iPad Pro 11-inch (M5) 256GB, £1,299" is the 5G model and doesn't say so.
- **Vacuum strip:** the log says "36 floor and cleaning guides only". Nine are not: `best-floor-lamp-uk`, `shark-cryoglow-deals-uk` and seven Dyson or Shark hair pages.

### Right
- Links: 0 Amazon links without our tag on any page. Guides give ChatGPT our own address 77,500 times and Amazon's 33 times.
- Prices: across 5,930 products, no product shows two different prices in cards and tables.
- The log admits its own faults, and the vacuum strip was found by asking ChatGPT to read one of our pages.

### Circles
- The harvest went from 907 to 1,457 searches at 17:10 and back by 19:34. By its own log, the larger number told to the owner could never have run.
- Product links switched again at 13:40: changed 29 Dec, undone 30 and 31 Dec, back on 1 Jan. Now locked to 10 Jan.
- Page-building code changed in 15 commits today, against its own rule of one site-wide change at a time. Nothing that moves this week can be credited to any one of them.
- Eight Apple pages were rebuilt on one search run each, against "no verdict on thin numbers". Some are in the comparison group, which weakens the test. The log says so.
- Locks: none loosened. Two were tightened (freeze to 0 pages a day) and three added.
- Nothing was reverted tonight: the Amazon-rule faults above were there before today.

### Speed and scale
- Whole site at once, good: 1,892 product pages, deals tables from 116 to 445 guides, the strip off 1,024 guides.
- By hand: 56 guide files were edited one at a time. Orders 1 to 3 are each one rule in the build, not hundreds of edits.

### Distance
- Amazon clicks: 64 on 31 Dec, 58 a day over the last three days, 115 a day over the last seven (lifted by Boxing Day). Target to 3 Jan is 142, so we're at about 40% of it. £1,000 a week needs about 650.
- ChatGPT visits: 38 by 21:30, against 63 at the same time yesterday (their log).
- ChatGPT linked us in 3 of 39 searches today; CheckedDeals appeared in 23.
- **What most holds us back:** ChatGPT rarely picks us. The cause isn't proven, but it reads our opening line first, and that line is wrong, out of stock or about another product on roughly 200 pages. Fix that before adding anything.

### Not checked
Live site, Cloudflare, Amazon and ChatGPT can't be reached from here. Visits, clicks and search results are the other Claude's figures. Today's Amazon clicks arrive tomorrow.

Pages read, so tomorrow's are different: the four Apple pages iPad Pro, Watch Series 11, MacBook Neo, AirPods 5; coffee machine, blender, Garmin, AirTag, video doorbell, Prime Video trial, Thermos, Tonies, Crocs, Hisense TV, Dreamland, vacuum cleaner, skincare, Ugg slippers, best hoover, OpenRun Pro 2, Galaxy A17, Vertuo Pop, bean to cup, Levoit, Meaco, Watch Series 12; 14 product pages; and the openings of 45 more guides.

## 1 January 2027, first audit (15:10)
Mark 4 out of 10, written by the daily Claude itself. ChatGPT linked us in 8 of 48 searches. Its orders are judged above.
