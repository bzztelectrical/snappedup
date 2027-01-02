# Growth log (critical weekly review; user 22 Nov: "be super critical every week")

## 2 Jan 2027, 08:31: five pages lead with the right pick (boss task 3); known makes first everywhere
- eufy C10 named at £169.99; coffee leads with the Magnifica Evo; nutribullet 600 kit at £49.99; Series 12 from £345; dehumidifier grid is Meaco, Pro Breeze, EcoAir, Swan, Duux.
- Every list on about 430 guides puts makes people know before unknown sellers (KNOWN_BRANDS, today-lists.mjs). Live before the 3 Jan test starts.
- ChatGPT before the change: eufy C10 0 of 2 and Dreame L50 0 of 1 (CheckedDeals, same products and prices as ours), dehumidifier 0 of 4 (CheckedDeals 3: it does hold this one), coffee 1 of 9 (our Black Friday page, 4th). Same product, same price, still them: points to being found, not to what the page says.
- apple-watch-deals-uk left out of the 7 January opening test (its opening was wrong).

## 2 Jan 2027, 07:20: old Amazon prices out; the most-read lists rebuilt (boss tasks 1 and 2)
- **Task 1:** 49 ended daily posts and spotlights hold no prices now, only links to live guides. Press-sourced and dated prices, "last week", "this morning" and lows of any kind are cut from notes and text at build time (OLD_PX). "Top picks" boxes leave out anything without a price today, and disappear if fewer than two are left. The gate has a new lock, oldPrice 0. Left in on purpose: Apple's own June price rise on the iPad page, other shops' October mattress prices.
- **Task 2:** "best deals" on the home page, /prices/ and the January sales page: a known brand, sold by Amazon or the maker where we know the seller, 15 to 60% off, one per kind, in order of demand. Yinet, MICCOO, Mutsault and the £1,699 laptop are gone. Home page test (verdict 7 Jan): the products changed on 2 Jan, the layout didn't.
- **Lead test (verdict 7 Jan):** 13 of its 46 pages had false openings corrected on 1 Jan, so they're excluded (data/lead-test.json).
- Price run took 55 minutes this morning (05:45 to 06:41): 12,000 products and 900 deal searches. Start it earlier or split it.

## 2 Jan 2027, 00:10: why the money fell, and false openings out
- **Amazon fees report, 2 to 31 Dec:** before Christmas (2 to 24 Dec) 1,978 clicks, 428 items, 21.6% bought, £526.06, 27p a click. 25 to 31 Dec: 804 clicks, 67 items, 8.3% bought, £69.90, 9p a click. Fees count on dispatch, so a little of the last week may still land; the buying rate doesn't depend on that.
- **Pay per click by type, 30 days (small numbers, and a category's sales can come from clicks on something else):** Health and Personal Care £1.19 (65 clicks), Home 51p (52), Kitchen 37p (153), Video Games 28p, Computers 20p, Phones and trackers 16p (221), Electronics 15p (268), Toys 10p (192).
- So at 27p a click £1,000 a week needs about 530 clicks a day; at 9p, about 1,600. The 650 target assumed 22p. Best seven days so far: about £280 (15 to 21 Dec).
- **Next thing to scale:** kitchen, home and health pages (5%, 5%, 4%) ahead of Apple (3%), judged on pay per click as well as visits.
- **Done:** 153 openings named a "cheapest" their own table beat. Now written from the table or reworded (build.mjs, non-Apple tables); out-of-stock openings with a table rewritten too (67 without a table remain). Wrong products ruled out of 15 tables (today-lists.mjs AUTO_EXC).
- Still open from the audit: old prices in cards, top-picks boxes, daily posts and spotlights (order 1).

## 1 Jan 2027, 23:50: top-pick research done (TOPPICK.md), first fixes live
- Every guide opened with about 284 words before its heading, mostly unrelated products listed twice. The strip now holds the page's own products; 64 guides with under 3 priced products have no list.
- The strip stays printed twice because removing the copy took own links to 54,295, under the lock's 60,000. Lock not touched.
- Also: BraveSearchBot group in robots.txt, "lowest price yet" claims blocked and added to the gate, old daily cards off guides.

## 1 Jan 2027, 22:05: vacuums taken off pages that aren't about cleaning
- The 28 Dec home strip sat on 1,060 guides and ChatGPT read its products as part of the page's own deals. Cut to 36. Cost: a few home clicks. Lesson: anything on a page is read as being about that page.
- Table rule: LEGO sets need the full range name; art books, ink tank printers and voice amplifiers no longer match.
- Left for 2 Jan: S26 overlap, knives, Awin offer and voucher codes, one low-click page, mini projector search.

## 1 Jan 2027, 20:30 to 21:40: owner says make it happen; Apple model pages rebuilt
- **Ten model searches, one run each:** linked on iPad Air (1 of 4) and Pokemon Elite Trainer Box (2 of 8); nothing on AirPods 4, AirPods 5, AirPods Max, iPad Pro, iPad mini, Watch Series 11, Watch SE 3, MacBook Neo. So it is not 'all Apple'. iPad Air's page dates from 17 Dec: new pages can win (SEARCHES.md said 0 of 27).
- **Found:** we held one colour of each model, so most of these pages had three products and no table, and the 'cheapest' price could be wrong (iPad Pro £1,299 shown, silver one £1,163.02).
- **Done:** 152 searches added to data/track.json for every colour and size; MODELS in today-lists.mjs: 8 pages with every new version, cheapest first, where the opening, title, first card and Which to buy are all written from the same rows. Renewed and non-Amazon sellers left out.
- **Known gap:** iPad mini has no page (freeze to 10 Jan). First page to make on 11 Jan; prices already held.
- Re-ask these ten on 3 to 10 Jan (six are in the comparison group). Keep the format if 3 of the 8 losers get a link; changed before the test starts, so the comparison group now includes changed pages: read it with that in mind.

## 1 Jan 2027, 19:45: search research done (SEARCHES.md)
- Owner asked for one agent on how we get all the searches. Report in SEARCHES.md. Done from it tonight: harvest put back to 907 calls (the robot's own limit was 900 anyway, so the 1,457 told to the owner would never have run), 12 comparison searches added, our linked address now recorded.

## 1 Jan 2027, 18:00: Amazon promo codes (owner's idea, for social posts)
- Not in our UK Associates menus (Promotions & Bounties, Tools); /home/promohub/promocodes is page not found. The Creator University tile on the home page (bottom) goes to amazon.co.uk/b?node=59323385031, a shopping-site page, so not opened in the browser; owner asked to send a screenshot of it.
- Amazon's US guides put the list at Promotions > Amazon Promo Codes; creatorcodes.com (third party, unconfirmed) says Amazon is retiring that page.
- NEXT CHECK (21:31): look in Awin for voucher codes our joined shops give to affiliates, with end dates; try on a few social posts first. Never codes copied from voucher sites; remove the day they end.

## 1 Jan 2027, 16:10 to 17:25: owner says scale up, don't accept defeat
- **Found:** each Amazon search returned 5 products and we kept 1, and never asked for sale items. Built the deal harvester (functions/api/amz.js ?deals=, tools/refresh_prices.mjs step 3, data/harvest.json). First full run: 719 calls, 4,329 sale items seen, 2,896 held.
- Live tables on 438 guides (116 before), made from each guide's own address (autoCats).
- First full run was lost because the gate read the brand HealthKeep as Keepa; fixed, and the robot now saves before it is judged.
- Four posts with price history taken down (Instagram deleted, TikTok set to Only you).

## 1 Jan 2027, 15:00: owner wants something that keeps Claude on track
- Independent audit every night at 22:17 (AUDIT.md), and a gate that stops the site publishing when a lock in data/locks.json breaks. First audit run the same afternoon; its first three orders done in one build.
- Whole site at once: 1,892 product pages got our own name and "who it suits" note, 918 shared headings became 0, 121 openings that said "no price today" became 0, old-price wording 0 across guides, daily posts and product pages. Same Roborock was £549.99 on three pages and £319.99 on others: fixed.
- Reel sent by owner (13 Claude skills, Igor Henrique): not installed; SEO Audit and AI SEO rules already used since 29 and 31 Dec.

## 1 Jan 2027, 14:00: why the rival gets picked (owner: "stop going in circles")
- **Test, one run each:** asked ChatGPT to open each robot vacuum page and list the product links. CheckedDeals: its own /d/ page for each of 6 products. Ours: a plain amazon.co.uk address for each of 6, our tag removed.
- **When it began:** rebuilt old versions. iPad guide product links to Amazon: 10 until 16 Dec 11:00, 24 after the 11:51 "fix broken Amazon clicks" change that day, 60 on 1 Jan. Most were Amazon search links before, which can't be used as a product link. ChatGPT visits: 369 on 16 Dec, 122 on 18 Dec, 64 on 31 Dec. Fits the owner's date (growth stopped 16-17 Dec). Not proof: guides also went 326 to 483 in the same two days, and Christmas deliveries closed.
- **Our mistake:** found on 29 Dec, changed, partly undone on 30 Dec and fully on 31 Dec because clicks per visit were 0.68 on two days of about 80 visits.
- **Now:** LINKS_VIA_PRICE_PAGES on for every link including buttons (277,600 links); nofollow/sponsored set in the browser with the Amazon address; product pages got clean names and lost the top ticker. Page freeze until 8 Jan.
- Same-day runs: robot vacuum us 3 of 5, then 0 of 5 and 0 of 5 (CheckedDeals all, product pages); cordless 0 of 2; air purifier 0 of 5.

## 1 Jan 2027, 12:31
Kindle book deals guide built (kindle monthly and daily deal both Breakout on Trends). Air purifier deals rewritten after ChatGPT gave CheckedDeals 4 of 5 links: 9 products, our own air-changes table. Remaining old-price wording (about 45 lines on 33 pages) filtered in build.mjs. 5 pages sent to Brave. No press replies and no pitch: no real story.

## 1 Jan 2027, reels rebuilt as cartoons
Owner: the reels are "so lame". Slides dropped; 1, 2 and 3 Jan reels are now 15-second cartoons with our own character, Tag, plus matched sound (tiktok/toon/README.md). Baseline 190-230 views. Verdict 10 Jan.

## 22 Nov 2026: baseline review (from Cloudflare Web Analytics + Google Search Console, checked in Chrome)

### What's not working
- **Google is sending almost nothing.** Search Console: 9 clicks in 3 months (3 clicks / 579 impressions in the last 7 days), average position ~35–43. Discover: 0. 83 pages indexed, 19 not (14 "discovered, not indexed"). The domain is ~5 weeks old with no backlinks, so head terms ("black friday 2026", "black friday deals") are owned by big publishers and we sit on page 4+. Writing more head-term pages will not move revenue before Christmas.
- **We can't see which channel works.** 1,229 of 1,240 visits have no referrer (in-app browsers / typed URL). The likely driver is TikTok/Instagram viewers typing snappedupdeals.co.uk (iOS Safari = 45% of visits), but it's unproven. Pinterest/TikTok/Instagram's own stats are the only attribution we have, so read them every Monday.
- 456 visits have Unknown browser/OS, likely bots that slip past the filter, so real humans ≈ 800/week.
- www and apex were both serving the site (557/687 split). FIXED 22 Nov with a 301 (functions/_middleware.js).
- Audible £20 bounty: our Audible page linked to audible.co.uk (untagged). FIXED 22 Nov.

### What is working
- Amazon clicks went from ~2–10/day to ~55–60/day after the ticker, Compare-on-Amazon links and top-picks boxes (19–20 Nov). Conversion is 21.6%. On-page changes convert the traffic we do get.
- Real visits more than doubled week on week (~500 → 1,240), while Google stayed flat, so the growth came from social/direct.

### Decisions
1. **Social is the engine until Google matures.** Raise output (2 TikTok/Instagram carousels a day, 35 pins a week), still one Monday approval.
2. **SEO: go long-tail only.** Specific product pages ("is the Ninja Crispi worth it", "Kindle Paperwhite vs Colorsoft", "best air fryer under £100") and gift-by-person pages, not head terms dominated by big publishers. GUIDES_PLAN updated.
3. Keep converting harder on-site (it works): top picks, ticker, compare links, bounties.

### Ideas for next week
- A "Snapped Up" link-in-bio style landing page (/start/) listing this week's top 5 deals, used as the one URL we say on TikTok/Instagram, so typed visits land on a high-converting page and show up as a path in Web Analytics (attribution).
- Make every carousel's end slide say "snappedupdeals.co.uk/start", so it's measurable.
- Internal links from the AirPods page (our #1 page) to the gift guides and the Audible page.

## 23 Nov 2026: critical review after user push ("clicks are going down... we should be seeing a massive climb")
- Facts: ~180 real visits/day, flat all week (Cloudflare WA, bots excluded). ~26% of visitors click to Amazon (good). Amazon clicks/day fell ~60 → ~47 while earnings rose to £15–17/day purely on Black Friday basket size. Run-rate ≈ £110/week.
- Diagnosis: the site converts; it has no volume channel. Google ~0 (new domain), TikTok/Instagram have no clickable links (~150 views/post), Pinterest only 5 pins/day.
- Shipped today: IndexNow (static/<key>.txt + .github/workflows/indexnow.yml). All 138 URLs submitted to Bing/Yandex (HTTP 202); every push and a nightly run re-submit new/updated pages. Bing/DDG/Yahoo index in days, not months.
- Ramp plan, in order of expected clicks: (1) Pinterest 5 → 20 pins/day, a fresh pin for every guide (needs free business account for scheduling/bulk CSV); (2) TikTok business account → website link in bio; (3) email capture on /start + guides with a daily top-5 email (needs MailerLite account); (4) Facebook Page (biggest UK deals audience; also unlocks Instagram scheduling via Meta Business Suite).
- Judge on Sun 29 Nov: target 400+ visits/day and 100+ Amazon clicks/day. Anything that hasn't moved the numbers gets cut.

## 25 Nov: why clicks fell (diagnosis)
- Cloudflare 14 days, bots excluded: 98% of visits have NO referrer (1,770 of 1,800). Google 10, Bing 10.
- Sun 22 "spike" (~480) was ~360 German visits with an Unknown browser: bots, not people. Ignore it.
- Real UK visits: Thu 19 ~190, Fri 20 ~150, Sat 21 ~180, then ~100/day Sun 22 to Tue 24. That's the drop.
- The drop is one page: the AirPods BF guide went from 60 visits/day (19 and 20 Nov) to ~0 by 23 Nov. Source unknown (no referrer, UK iPhones).
- Google is NOT the source: GSC 8 clicks in 28 days, 0 on 19 to 22 Nov; Discover 0. SEO isn't producing visits yet.
- Fixes: per-channel addresses /tt /ig /pin /fb so the Path view finally attributes traffic; six BF brand-guide titles said "Prices to Wait For" during live BF week, now say live deals.
- The real lever is clickable links: Pinterest (links work today), TikTok Business bio link, Instagram bio link. Asked the user about more pins and the TikTok Business switch again.

## 25 Nov 2026 (Wednesday growth run)

### What's not working (blunt)
- **We are at ~10% of target and the trend is the wrong way.** November to date: £66.97 from 372 Amazon clicks and 79 items. Best days were ~£15–17 (BF baskets); run-rate ≈ £80–110/week against £1,000. Amazon clicks/day went 60 → 47 → 33 in a week; real UK visits fell from ~170/day to ~100/day. To hit £1,000/week by end of Feb we need ~10x the traffic, and earnings per click will fall after Cyber Monday.
- **No volume channel.** 98% of visits have no referrer; Google sent ~0 clicks (GSC 8 in 28 days); TikTok/Instagram views don't turn into visits without a clickable link. Our #1 page (AirPods, 60 visits/day) lost its unknown source and nothing replaced it. Writing 4 guides a day has not produced search traffic yet; it's a bet on December/January, not this week.
- **Can't measure:** the per-channel addresses (/tt /ig /pin /fb) only went live 25 Nov; Audible bounty sign-ups since the 22 Nov fix aren't in the scorecard yet (no bounty line in Amazon's figures on 23–25 Nov); PartnerBoost (Edifier) is logged out, so 117 Edifier clicks with 0 known orders is still unexplained.
- **Cliff on 1 Dec:** ~37 Black Friday/Cyber Monday pages (most of our traffic) go stale overnight and would have kept saying "live deals".

### Leak audit (content/posts + dist)
- No audible.co.uk links (the one mention is plain cancel instructions). Good.
- **Top-picks boxes on 47 guides pointed their 3 most prominent buttons at shops that don't pay us** (Very, Currys, Argos, John Lewis…), because ranking only preferred "Amazon" by name. FIXED in the builder: earning links (Amazon, eBay, Awin partners, PartnerBoost) rank first within a verdict level, and any non-earning top pick now carries a tagged "compare on Amazon" link.
- **Expired promo:** Very guide still said code EXTRA "takes another 10% off" (ended 18 Nov) and called 14 Nov prices "today". FIXED: past tense, prices clearly dated 14 Nov.
- **Stale page with zero earning links:** Pokémon ETB guide still called Delta Reign (6 Nov) "the next release" and had no Amazon link. FIXED: past tense, next set (Flowing Fists, 5 Feb 2027), tagged Amazon ETB search with a "sold by Amazon" warning.
- Still leaking (needs dated prices, so left for the daily runs, listed in GUIDES_PLAN/REFRESH): 22 guides have no earning cards at all (only the compare links): Argos/Boots/Currys/Very retailer pages, broadband/SIM (Awin not approved), heaters, dehumidifier, hampers, Christmas gifts for her/kids under £X, secret Santa, stocking fillers under £5, STEM, Ninja Creami/Slushi, Shark vs Dyson, mattress, Smeg. Boxing Day guide (0 earning cards, updated 30 Oct) added to the plan with a 5 Dec deadline. Treadmill (GSC page 1–2) still not refreshed since 3 Nov: 4th run in a row it was skipped.
- Kindle Unlimited (GSC #2) and Audible pages have only 1 and 3 cards, so no top-picks box; acceptable as their first card sits right under the intro.

### Experiments shipped
1. **Audible £20 bounty box** (site.json `bountyBox`, until 17 Dec). One labelled "Ad" box under the deal cards on every daily post and on 22 gift/AirPods/headphone/Kindle/Christmas/BF-live guides that didn't link Audible (kids/toy pages excluded). Why: one Audible sign-up = £20 = roughly 60 product clicks at our current EPC; it was linked from only 26 pages and not from our biggest page (AirPods). Judge: Audible bounties in Associates' Bounty report by Wed 2 Dec. ≥10 sign-ups (£200) = keep and extend to more pages; 0–2 = the offer isn't converting our audience, drop the box on 17 Dec anyway.
2. **Post-Black-Friday auto-transition** (site.json `eventNotices` + hub `endedIntro`). From 1 Dec, all 37 BF/Cyber Monday pages show an "ended" notice with the date prices were checked and three next steps (tagged Amazon deals today, Christmas gift guides, today's deals); the BF hub intro switches to "ended, here's what's next" and points to the Boxing Day guide. Tested by simulating 2 Dec. Why: keeps the visitors we do have on pages that can still earn in December instead of bouncing off stale "live" prices, and keeps the pages honest so they can rank for Boxing Day/January. Judge: Amazon clicks/day in 1–7 Dec vs 24–30 Nov, and bounce/second-page views on the AirPods and PS5 pages in Web Analytics.
3. (Leak fix with measurable effect) Top-picks earning-first ranking + Amazon compare links on 47 guides. Judge: Amazon clicks per 100 visits on Very/Currys/Argos/gift-under-£X pages next week.

### Ideas for next week
- Write the Boxing Day refresh (Amazon-first) and a "when is the Amazon Boxing Day sale 2026" section before 5 Dec; add a "Gifts by person" homepage module that replaces the Black Friday guides on 1 Dec.
- `audible-vs-kindle-unlimited-uk` and `audible-gift-membership-uk`: two bounty pages while Audible pays £20 (until 17 Dec).
- Add simple outbound-click counting (Cloudflare Web Analytics can't see clicks; a tiny first-party beacon to a Pages Function logging to KV/Analytics Engine) so we can see which modules (ticker, top picks, bounty box, compare links) earn and cut the rest.

## 26 Nov: user decisions
- Pinterest: keep 5 pins a day (user declined 15/day). Don't propose again this week.
- Facebook: user didn't share and doesn't want Facebook. The 6 facebook.com visits on 25 Nov came from someone else's share; nothing to do.
- TikTok: user will switch to a Business account today. Once done: bio link = https://snappedupdeals.co.uk/tt, and every new TikTok caption says "link in bio" instead of "type the address".
- 25 Nov numbers: ~36 clicks, 13 ordered, +£19.38 (best day, BF basket size + dispatch of earlier orders). Visits 114/24h, ~32% click through. /ig sent 6 visits from 2 posts.
- 26 Nov 12:21: TikTok won't accept a link (account already Business). No clickable link on TikTok or Instagram (IG unlocks 19 Dec). Only clickable channels: Pinterest (5/day, user's choice) and Google. TikTok/IG must work through the typed short addresses /tt and /ig.

## 27 Nov: email list live (Kit)
- User created a Kit account (on a 14-day trial, then the free plan, up to 10,000 subscribers). Never upgrade without the user.
- Form "Snapped Up daily deals (site)", ID 10250018, plain HTML POST from our sign-up box (guides + /start). Double opt-in ON. Sign-up → /thanks/ (check inbox), confirm → /confirmed/ (today's deals). Both noindex.
- Before the first email: the user must choose the postal address for the email footer (Kit/anti-spam rule) and the sender should be hello@snappedupdeals.co.uk. Every send needs the user's OK. Emails link only to our site, never to Amazon.

## 27 Nov: Amazon product photos (Creators API)
- User created Creators API app "Snapped_Up_website" + credential (v3.2, EU) and saved AMAZON_CREDENTIAL_ID / AMAZON_CREDENTIAL_SECRET as encrypted Cloudflare Pages secrets (not in GitHub, never in files/chat logs by me).
- functions/api/amz.js: token from api.amazon.co.uk (LwA client_credentials, scope creatorsapi::default), searchItems/getItems on creatorsapi.amazon, marketplace www.amazon.co.uk, tag snappedup-21. Title-match ≥60% or no image. Edge cache 24h (errors 1h). Client script adds the photo to Amazon deal cards and points See deal at the product page.
- 27 Nov 07:56 first test: token OK, searchItems 403 "account does not currently meet the eligibility requirements" = Amazon's up-to-48h review. Re-check scheduled.
- Credential secret was pasted into chat by the user: once photos work, ask the user to create a second credential, swap it into Cloudflare and delete the first.
- 29 Nov: user decided NOT to rotate the Creators API credential ("dont care about it being in this chat unless you spot something odd"). Watch for odd signs: unexplained 429s or usage while the site is quiet; if seen, tell the user and recommend rotating then.

## 29 Nov: "Saturday was a disaster" — the honest maths and the daily routine from now on
Where we are: Nov MTD £150.71 from 619 clicks = £0.24 per click. £1,000/week = £143/day = ~590 clicks/day. At our 30–45% visit→click rate that's ~1,500 real visits/day. Saturday: 137 visits, 40 clicks, £16.70. We are ~12x short and the trend is NOT fast enough.
Diagnosis (evidence): conversion is fine (orders/click 20–45%). Traffic is the problem: Google sends ~0 (GSC 8 clicks/28 days), 98% of visits have no referrer, TikTok/Instagram have no clickable link (TikTok blocked until 1,000 followers, IG until 19 Dec), Pinterest is the only tap-through channel and runs at 5 pins/day.
Levers ranked (impact × speed), owner of each:
1. Clicks per visit (mine): official photos live 29 Nov; next: live Amazon prices on cards, a photo "top pick" box above the fold on every guide. Target visit→click 45%+.
2. Pinterest volume (mine, raised to 15/day 29 Nov after "up the game massively"): Christmas gift searches peak in December and every pin links straight to a guide. Schedule evenings, read outbound clicks per pin daily, make more of what works.
3. Google (mine): move page-2 pages to page 1 (treadmill, Airwrap price, Ring, KU, Prime) and publish Christmas long-tail guides daily; request indexing for every refreshed page.
4. Email (needs the user's footer address): first send Cyber Monday.
5. TikTok to 1,000 followers for the link (mine): more posts that invite follows; track follower count daily.
6. Paid test (user's money): Pinterest ads £5/day only if clicks earn more than they cost (we earn ~£0.24/click; CPC must be under that).
Daily targets (bots excluded / Amazon clicks / £): by 6 Dec 300 / 100 / £25; by 13 Dec 450 / 160 / £40; by 20 Dec 600 / 220 / £55.
- 29 Nov 13:02 SHIPPED: live Amazon price line on every Amazon card ("Amazon price now: £X (checked HH:MM date)") from the Creators API buy-box listing, cached 24h. Judge it by clicks per visit in the next 3 daily reviews (was ~29% on 28 Nov: 40 clicks / 137 visits). Also 15 pins/day started (10 extra published 12:08).
- 29 Nov 18:20 check: Web Analytics 145 visits last 24h, down 31.6% vs the previous 24h (Sat ~212). All 145 no-referrer. Top: TV BF 15, PS5 14, heated throw 11, Switch 2 10, AirPods 10. Pinterest pins (12:08) not visible yet (pins link straight to guides, so no path attribution). GSC overview: 14 web search clicks (up from 8). SHIPPED: Request indexing for the BF live/Cyber Monday page and when-is-Cyber-Monday (both "added to a priority crawl queue"). GSC flow: overview → 'Inspect any URL' combobox → URL + Enter → wait ~15s → find "Request indexing" button → click → wait ~20s.

## 30 Nov weekly review: social carousels send ~0 visitors — cut to 1/day, effort moves to Pinterest + Google
Evidence (Cloudflare Web Analytics, bots excluded, 7 days to 30 Nov, path filter): /tt/ = 0 visits, /ig/ = 6, /start/ = 2. That's 14 TikTok carousels (~2,950 views, 174 followers) and 14 Instagram carousels for 6 site visits. Typed addresses don't convert: people don't leave TikTok/IG to type a URL. GSC 7 days: 5 clicks, 609 impressions, avg position 41. Total visits 1.18k/7d, 1,157 with no referrer (source unknown: likely Pinterest/Google apps that strip referrers).
Decision (mine, under "you come up with the best strategy"): TikTok + Instagram drop from 2 carousels/day to 1/day each (same design, 19:30 TikTok scheduled, 19:00 IG live), text-led slides with no prices on them so they never go stale, and every end slide asks for a FOLLOW (the only realistic TikTok win is reaching 1,000 followers for a bio link). The time saved goes to Pinterest (15 pins/day, every pin links straight to a guide) and to refreshing top pages for Google.
Shipped 30 Nov: 7 carousels (Cyber Monday 12:30 today, then Secret Santa £20, gamers £50, Audible 2 weeks left, him £50, her, stocking fillers) scheduled in TikTok Studio 30 Nov–6 Dec with sound + Branded content; 7 Instagram slots set; 15 pins published 08:15–08:25 (Cyber Monday live, heated throw, electric blanket, Pokémon ETB, LEGO advent, Fire TV, gifts under £30, coffee lovers, 10-year-olds, Switch 2, PS5, Creami, Airwrap, Secret Santa £20, AirPods).
Fixed: /api/amz matched "Tapo P110 2 pack" to the 4-pack (£26.99 shown on a £14.24 2-pack card). Pack sizes now have to match; pack queries use a fresh cache key.
Stale prices on top pages (fix in today's daily review): heated throw guide 19 Nov, Switch 2 guide 21 Nov, stocking fillers for adults 22 Nov (JLab Pop+ now £24.99 on Amazon, guide says £14.99), Fire TV 4K now £34.99 (guide £31.99).
Judge on 7 Dec: /tt + /ig visits (keep or kill), TikTok followers (174 today), Pinterest outbound clicks once analytics shows data.
## 30 Nov 08:31 daily critical review
- Numbers: 132 visits/24h (down from 137 and 145; target 300 by 6 Dec = 44% of target). Amazon Sun 29 Nov: +54 clicks (target 100), +8 ordered, +£46.73 (record, but it's Black Friday orders dispatching, not new demand). Clicks per visit ~40% (54/137): conversion still fine, traffic still the gap.
- What went backwards and why: visits have fallen 3 days running since Black Friday (267 → 212 → 145 → 132): BF searches fading, and nothing we own replaced them yet. Social sent ~0 (see weekly review). Email list: 0 real sign-ups in 3 days, and we can't email anyone until the user gives a footer postal address.
- TREND shipped: "nintendo switch 2 cyber monday deals" (+400%) → Switch 2 guide refreshed to 7 dated cards (Amazon MK World bundle £439 / console £389 live via Creators API; Currys Sports Resort £399; Argos £389.99; Very bundles), seoTitle leads with the search; "when does amazon black friday end" (1K+) → amazon-black-friday-2026-uk answers "today, 30 Nov" first. Both: Request indexing in GSC ("added to a priority crawl queue"). Pins for both already went out in this morning's 15.
- Weakest-number fix: traffic → 15 pins/day now runs every morning (DAILY_TASK), social effort moved to Pinterest; first Pinterest referral showed up in Cloudflare today.
- Tomorrow (1 Dec): Black Friday is over — switch BF-titled top pages (TV, AirPods, PS5, Switch 2, BF live) to Christmas framing ("… deals for Christmas 2026") so they don't look stale in search; refresh heated throw (19 Nov prices, top-5 page last week) and robot vacuum (new top-5 page).
- 30 Nov 09:07 user on the email footer address: "we havnt got any yet so that doesnt matter". Agreed: don't ask again until the list has real (non-test) confirmed subscribers worth emailing; then ask once, before the first send. The real problem is 0 sign-ups, not the address.
## 1 Dec 06:25 — user: "Remember we can't be dipping that's not an option"
Cyber Monday (30 Nov): +69 clicks, +24 ordered, +£33.55 incl. first bounty £4.50. November: £230.99, 742 clicks, 174 ordered. Visits 158/24h (+20% on the day before; Switch 2 refresh = 12 visits, #2 page).
Risk: BF demand ends today across the market, so the BF pages (our top traffic) will fade. Actions taken 06:25:
- Black Friday live runs extended as "Christmas live updates" 1–24 Dec, 3x a day (09:53/13:53/17:53): same live page URL (keeps its ranking) retitled "Christmas Deals 2026 UK: Best Live Deals Today", plus each run retitles/refreshes 3 top BF pages to Christmas framing with today's prices (TV, AirPods, PS5, Switch 2, LEGO first).
- Live page: honest "BF ended at midnight, re-checking at ~10am" note at the top; Amazon BF page switched to past tense ("When did Amazon Black Friday end?").
- The built-in "Black Friday has ended" notice now shows on every other BF page with links to Christmas live deals, Amazon deals today and gift guides; the live page is excluded.
Measure: weekly totals (visits, clicks, ordered, £) must beat the week before; daily review flags any day below the same weekday last week.
## 1 Dec 08:31 daily critical review
- Numbers: 163 visits/24h, +23% on yesterday's 132, still 54% of the 300 target. Cyber Monday: +69 clicks (vs 54 Sun; target 100), +24 ordered, +£33.55 incl. first-ever bounty £4.50. November closed at £230.99 / 742 clicks / 174 ordered.
- What went backwards: nothing day-on-day; vs target, clicks (69 vs 100) and visits (163 vs 300). Email sign-ups still 0 (Kit = the user's test only).
- Why up: the trend refresh worked — the Switch 2 page refreshed yesterday for "nintendo switch 2 cyber monday deals" was the #2 page (12 visits).
- TREND shipped: Google Trends Shopping UK had no buying searches we serve (news: price fixing, LEGO octopus; travel tuesday). Amazon Movers & Shakers was all AirPods (Pro 3 cases from 4 brands, AirPods 5 #1) → NEW guide airpods-pro-3-case-uk (7 Amazon picks, Creators API prices 1 Dec) + AirPods guide moved to Christmas framing (Pro 3 still £155.98 = BF low; Max 2 back up to £489.99). Both indexing-requested in GSC. 15 pins published 09:00–09:20 (2 for cases, 1 AirPods, live deals, robot vacuum, OLED, her/him/mum/dad, teen girls/boys, Secret Santa £10, gamers, beauty stocking fillers).
- Weakest-number fix (visits vs target): pages refreshed after the BF end no longer show the "Black Friday has ended" banner (it made fresh pages look stale); Christmas live runs now retitle 3 BF pages per run; PartnerBoost: Wavytalk (15%) added to Airwrap + gifts-for-her.
- Watch: 3 visits came from app.partnerboost.com (my own link generation; ignore).

## 2 Dec 07:58 — owner correction
User: "keep most things in amazon as any sales result in revenue… no going backwards so the strategy and review should be in support of continual progression". My 07:31 plan to compare PartnerBoost rates for Roborock/eufy/INIU was wrong: dropped. All pboost.me links removed (Wavytalk → Amazon /dp/B0DW7RJ8SZ; Edifier → Amazon search). Rules written into STRATEGY.md and DAILY_TASK.md (Amazon first; reviews on rolling 7-day progress; earnings lag orders).
1 Dec actuals (Amazon "Yesterday"): 79 clicks (best since Black Friday), 19 ordered, 12 dispatched, £9.10 (low-value items dispatched that day). Rolling view to track from tomorrow: 7-day clicks / ordered vs previous 7 days.

## 2 Dec 2026 08:40: daily critical review
- Numbers: 236 visits/24h (+45% on 163; 79% of the 300 target). Amazon Tue 1 Dec: 79 clicks (+14% on Mon, 2.4x last Tue; target 100), 19 ordered, £9.10. Clicks per visit ~48%.
- Backwards: earnings (£9.10 vs £33.55) because low-value items dispatched; ordered items are up, so it follows. Pinterest is the weakest channel: 49 impressions and 2 outbound clicks in 30 days despite 15 pins/day since 30 Nov. Google referrals still ~1/day.
- Leak found and fixed (aimed at clicks → orders): AirPods Pro 3 are "currently unavailable" at Amazon UK. They were the #1 card on the page that got 101 visits (43% of the site). AirPods 5 (£109, in stock) are now top pick, Pro 3 card says sold out, and quick picks/ticker skip sold-out cards (new `soldOut` flag in build/check). Judge tomorrow: AirPods page clicks → orders; Amazon ordered items on 2 Dec ≥ 19.
- Also shipped: Amazon-style rotating subscription ad on every page (Audible £20 bounty first, then Music Unlimited, Prime Student, Baby List, Prime). Judge: bounty line in Associates over the next 7 days (first bounty £4.50 on 30 Nov).
- Pinterest: keep 15/day until the 7-day rolling check on 6 Dec (owner rule: no switching on one weak day); if outbound clicks are still under 5/week, move that time to Google (refreshing the top 10 pages' titles to the exact searches).

## 3 Dec 2026 22:00: catch-up review (session was down from ~09:00 to 22:00)
- Missed while down: the 08:31 review, IG gamers post (2 Dec 19:00) and IG Audible post (3 Dec 19:00). Audible posted at 22:05; gamers moved to 4 Dec 12:30; tomorrow's 08:31 review rescheduled.
- Numbers: 154 visits/24h (−35% on 236). Amazon Wed 2 Dec: 66 clicks (−16%), 7 ordered (−63%), £10.80. Rolling 7 days still up on the week before.
- Why it went backwards: (1) the AirPods spike faded (101 → 18). (2) Amazon's device deals ended on 1–2 Dec: Kindle back to £149.99 (we said £119.99), Paperwhite £199.99 (we said £134.99), Echo Dot £94.99 (we said £49.99), Fire TV Stick 4K £79.99 (we said £31.99), Ring doorbell bundle £119.99 (we said £39.99). Our top pages today were Kindle (21) and Echo (13), so visitors saw a price on our card and a much higher one at Amazon. That kills orders.
- Shipped (aimed at orders, the weakest number): (a) Kindle and Echo guides rewritten for 3 Dec with today's Amazon prices and an honest "Black Friday prices have ended; wait unless you need it for Christmas". (b) AirPods Pro 3 back in stock at £189: restored with the price. (c) SITE-WIDE: every Amazon card now compares Amazon's live price with the price we wrote. If it has moved more than 3%, the card shows the live price, "up from £X" or "down from £X", and the label "Price has gone up" / "Cheaper now". This fixes ~650 Amazon cards across all guides at once, including every gift guide. (d) Started a sweep of all 453 Amazon products through the Creators API to find which pages are most out of date; refresh the worst ones first.
- Judge on 5 Dec: Amazon ordered items per 100 clicks on 3–4 Dec vs 2 Dec (7 per 66).
- Sweep status 22:20: running in the snappedupdeals.co.uk tab (~5s per product, ~35 min). Results are saved to localStorage key '__amzsweep' on snappedupdeals.co.uk ({res: {key: [price, title, asin]}}); key→cards map in tools/amz_items.json ([file, deal index, key]). 4 Dec run: read it from a site tab, list cards whose live price differs >10% from the written price, group by page, and refresh the pages with the most stale cards first (gift guides we pin daily before anything else).

## 3–4 Dec: owner "the site is looking a bit crap… add music to Instagram… we're going backwards"
- ROOT CAUSE FOUND: every automated content run has FAILED since 2 Dec ~07:00 with "usage limit reached": daily deals (3 Dec), afternoon + evening guides (2 and 3 Dec), Christmas live updates (6 runs), weekly growth (2 Dec). The content engine (daily post + 4 guides/day + 3 live refreshes) has been off for ~2 days, so no new pages for Google and prices went stale. This needs the owner (plan usage), not more work from us.
- Site redesign shipped: festive hero (days-to-Christmas countdown, last-post chip), 12 colour category tiles (for her/him/kids/gamers/…), "Hot right now" swipeable deal row with Amazon photos, product photos on every guide card, bold sans type, card shadows, Amazon-yellow "View on Amazon" buttons, % badges; mobile nav as one row of chips; only the ticker is pinned on phones.
- Instagram: web has no music option for posts, so posts become REELS: tools/reel.py turns a 9:16 carousel into a 12s video with push-in motion and slide transitions; tools/music.py synthesises an original soundtrack (public-domain carols: Jingle Bells, Deck the Halls, We Wish You a Merry Christmas; our own arrangement, no samples). The 4 remaining slots this week (4 Dec 12:30 gamers, 4 Dec 19:00 him, 5 Dec her, 6 Dec stocking) now post reels. Judge: reel plays/reach vs carousels by 7 Dec.

## 4 Dec 07:40: price sweep applied
- Checked all 453 Amazon products on the site against Amazon's live prices (Creators API). Only 126 of 442 matched. 360 cards were BELOW Amazon's real price (Black Friday prices left on the page), 55 were above. Fixed all 415 cards across 81 pages: new price, "Price went up" / "Cheaper now" label and a dated note. 7 matches excluded as different products.
- Next (morning runs): on pages where most cards now say "Price went up" (gift guides especially), swap in products that are genuinely cheap today so every guide still has 3+ buyable picks.

## 4 Dec 08:00: why Google sends nothing (GSC Page indexing)
- Only 97 pages indexed; 62 not indexed by Google's choice: 38 "Discovered – currently not indexed" (never even crawled) and 24 "Crawled – currently not indexed". The discovered-not-indexed list is mostly our CHRISTMAS GIFT GUIDES (for dad, mum, grandparents, under £20/£30, gamers, book lovers, boyfriend, gardeners, men who have everything…). Our money pages aren't in Google at all.
- Causes: new domain with little authority/crawl budget; ~50 near-identical daily deal posts competing for crawl; thin internal linking until today's homepage tiles.
- Shipped: daily posts older than 7 days are now noindex and out of the sitemap (crawl budget goes to guides); homepage category tiles link the gift guides from the home page; manual "Request indexing" for the top gift guides (GSC allows ~10/day: do 10 more every morning until they're indexed); new page Christmas Jumper Day 2026 (trend, Thu 10 Dec) + 1 pin + indexing requested.
- Judge: indexed count in GSC Pages (97 → 130+ by 11 Dec), impressions on gift guides.
- Still missing and needed for authority: real backlinks. Ideas that need no accounts: none reliable; flag to owner (e.g. listing on deal aggregators/HotUKDeals posts by the owner).

## 4 Dec 2026 Google run (evening)
- New: /guides/christmas-gifts-for-women-2026/ → "christmas gifts for women 2026" (+ "uk", "under £50", "who has everything"); 10 Amazon cards from data/amz-prices.json (Creators API 4 Dec 07:47), linked from for-her-under-50 and the men's page.
- New: /guides/christmas-gifts-for-men-2026/ → "christmas gifts for men 2026" (+ "what to get my husband for christmas" FAQ); 10 Amazon cards; and /guides/stocking-fillers-for-kids/ → "stocking fillers for kids" (+ toddlers FAQ); 10 Amazon cards under £21, linked from kids-under-20 + stocking-fillers-under-5.
- Near-page-1 push: dyson-airwrap-deals-uk seoTitle "How Much Does the Dyson Airwrap Cost? UK Price Today" (pos 8) + "will the dyson airwrap go on sale" (11.3) FAQ; 4 Dec Amazon prices (i.d. £379, Origin £399, Co-anda 2x £499.99), stale Argos card dropped. Judge in GSC: impressions/position on these queries by 11 Dec.

## 4 Dec 21:35: FIRST SOURCE DATA (tracker live since 07:35)
- Last 24h: 94 visits (down from 147). Source pages since 07:35: /src/chatgpt/ = 54 page views, every other source under 7. **ChatGPT is our biggest traffic source by far (~2 in 3 tracked visits).** That's where the "no referrer iPhone" traffic came from all along.
- Landing pages: Switch 2 (16), AirPods (10), home (8), robot vacuum (7), TV (7): product "deals/price" pages ChatGPT cites.
- What this changes: ChatGPT search draws on Bing's index, so Bing matters as much as Google. Priorities: (1) every page in Bing (IndexNow on every deploy is already set up; check Bing Webmaster coverage), (2) pages written to be quoted: bold one-paragraph answer + today's price + date at the top, clear product names, FAQs; (3) keep the product/price pages ChatGPT already sends traffic to fresh daily (the price bot does this), (4) more "<product> deals / price today UK" pages for popular products.

## 4 Dec 22:00: Bing Webmaster Tools (owner logged in)
- Site already verified. Bing search (30d): 7 clicks, 1.4K impressions. **AI Performance (Copilot + partners): 165 citations** since mid-Nov, peaking 34/day around Black Friday, e.g. "airpods black friday deals uk" (11% citation share), "when is black friday in uk" (5.4%), "when does black friday start 2026".
- IndexNow works: 253 URLs submitted in the last 21h (3.1K total), sources Self + Cloudflare.
- Problem found: the sitemap Bing knew was last crawled 19 Oct with 12 URLs. Resubmitted https://snappedupdeals.co.uk/sitemap.xml (now ~150 URLs): processing.
- Bing recommendations: "important new pages missing from your sitemaps" (fixed by the resubmit) and "not enough inbound links from high-quality domains" (backlinks: needs a plan).
- Daily from now: Bing → AI Performance citations (7 days) + grounding queries; refresh pages that get cited; write pages for cited queries we don't fully answer.
- Bing recommendations (2): HIGH "important pages missing in sitemaps": 1 page, https://www.snappedupdeals.co.uk/guides/amazon-prime-free-trial-black-friday-2026/ (the www copy; www 301s to the apex URL that IS in the sitemap; the resubmitted sitemap should clear it). MODERATE "lacks inbound links from high-quality domains": Bing sees exactly ONE backlink, from britainnewspoint.xyz (spam). This is the single biggest authority problem for Google, Bing and ChatGPT alike. Plan options sent to owner 4 Dec 22:05: link-worthy price-data study + outreach emails (owner approves sends), HotUKDeals/deal-community posts by owner, journalist-request sites (needs owner account).

## 5 Dec 2026: mirror — Google won't index us; ChatGPT is the engine; outreach becomes priority #1
- Numbers: 145 visits/24h, 31 clicks + 5 orders + £5.52 on Fri 4 Dec (4th day down). GSC 7d: 4 clicks, avg position 46.5. 91 not indexed (24 crawled-not-indexed incl. Switch 2, PS5, AirPods; 38 discovered; 27 redirects = www/http variants, fine).
- Honest cause: Google is crawling our best pages and declining them. Technical setup is fine (canonical, www→apex redirect). It's authority: 1 backlink. More pages alone won't move Google; links will.
- Shipped: (1) rankDeal sort — buyable cards first everywhere. Judge: Amazon clicks/visit back to ≥1 in 2 by 8 Dec. (2) Switch 2/PS5/TV rebuilt Amazon-only, today's prices. Judge: ChatGPT-landing visits → clicks on those 3 pages (Associates clicks ≥45/day by 8 Dec). (3) stocking-fillers-for-men (queue item) + 1 pin + linked from 4 guides. Judge: indexed within 7 days; impressions for "stocking fillers for men". (4) 10 indexing requests + sitemap resubmitted. Judge: indexed count >97 by 12 Dec. (5) Prices bot second cron (06:47). Judge: run succeeds 6 Dec without dispatch.
- Next: outreach batch 1 (12 Reach plc money/consumer journalists, public author-page emails) waiting on owner yes.

## 5 Dec 2026: Google run (evening)
- New: /guides/stocking-fillers-for-women/ ("stocking fillers for women"), /guides/what-to-get-my-husband-for-christmas/ ("what to get my husband for christmas"), /guides/best-christmas-gifts-for-wife-2026/ ("best christmas gifts for wife 2026"); 30 Amazon cards, all 5 Dec prices from data/amz-prices.json; linked from stocking-fillers-for-adults-uk, christmas-gifts-for-men-2026, christmas-gifts-for-women-2026.
- Pushed: kindle-unlimited-free-trial-uk (GSC pos ~20, bounty page): seoTitle "Kindle Unlimited Free Trial UK: 30 Days Free (Dec 2026)", stale Black Friday offer copy removed, Kindle prices 5 Dec + Colorsoft card. Judge: position <15 and first clicks by 19 Dec.
- Still the gap: ~£40/week (£5.52 on 4 Dec) vs £1,000 target (~145 visits/day vs ~2,000). New pages only pay off once indexed; links (outreach) remain the blocker.

## 6 Dec 2026: evening growth run (ChatGPT queue)
- Gap: ~£40/week vs £1,000 target; ~150–240 visits/day vs ~2,000 needed. ChatGPT is ~90% of visits, so the run went on the pages it cites.
- Rebuilt in the ChatGPT-ready format (Amazon-only cards, bold "Short answer (checked Sunday 6 December 2026)" first line, which-to-buy list, FAQs "best X deal right now / cheaper on Boxing Day / is X worth it", seoTitle "X Deals UK Today: …", updated 6 Dec). Every price was asserted against data/amz-prices.json entries dated 6 Dec before saving:
  - fire-tv-stick-deals-uk: 5 cards (4K Select £64.99 lead, 4K Plus £79.99, 4K Max £99.99, HD £59.99 flagged skip); stale John Lewis BF cards removed.
  - dyson-black-friday-deals-2026: 9 cards (Supersonic £199 lead, Airwrap Origin £272.09 added; HushJet up to £399.99 marked wait). dyson-v15-deals-uk: Very/Currys/Argos 18 Nov cards removed; no V15 price in the API, so the page says so and leads with V10 Konical + Dok £394 / V8 Cyclone £288. TODO: find a real V15 Detect ASIN.
  - lego-black-friday-deals-2026: 10 cards (Game Boy £40.99, Technic Ferrari FXX K £34.99, BTTF Time Machine £14.99; Enterprise back to £349.99 marked wait; Death Star and Argos Game Boy dropped).
  - air-fryer-deals-uk (all brands: Crispi £95.04, Tower Vortx 9L £124.99, Tefal XXL £159.99) and air-fryer-black-friday-deals-2026 retitled Ninja-only ("Ninja Air Fryer Deals UK Today") so the two don't compete; AF300UK £200 marked wait (was £119.99).
- New (search demand queue): /guides/secret-santa-gifts-for-women/ ("secret santa gifts for women"), 10 Amazon cards £8–£19.95, linked from secret-santa-gifts-under-10 and stocking-fillers-for-women.
- SKIPPED: Bing URL Submission and GSC indexing requests. This run had no Chrome/browser tools (cloud-only session), so the rebuilt pages rely on IndexNow on deploy. The next run with Chrome should put these 7 URLs first in the Bing submission and request GSC indexing.
- Judge by: /src/chatgpt/ visits per day (5 Dec: 209). Target 500/day by 12 Dec, 1,000/day by 24 Dec. Also Amazon clicks on Fire TV/Dyson/LEGO/air fryer pages in Associates by 9 Dec.

## 7 Dec 2026: weekly social verdict
- 7 days: /src/chatgpt/ 489 visits; social (/tt, /ig, /pin) under 10 visits/week combined again. ChatGPT (and the AirPods/Switch 2/PS5/OLED pages it lands on) is the business; social is brand presence only.
- Decision (owner 4 Dec): 1 post a day each on Pinterest, Instagram, TikTok, nothing more. Pinterest's 1/day is done by the 08:31 review; the old "15 pins/day" instruction is retired.
- Week 7–13 Dec: 7 reels (tiktok/carousel/w1207, same video per channel with /tt or /ig), no prices on slides; budgets in hooks verified against Amazon API prices of 6 Dec; all picks Amazon. Posted each evening by one 19:00 job (Instagram then TikTok).
- Judge: /src/tiktok/ + /src/instagram/ + /tt + /ig visits next Monday; if still <10, cut social build time to 30 minutes a week (reuse one template).

## 7 Dec 2026: mirror — conversion fixed, traffic is now the bottleneck
- Sun 6 Dec: 74 Amazon clicks → 25 items, £18.79 (Sat: 72 → 4, £1.18). The on-page Amazon routes (sticky bar, card buttons, search box, buyable-first) shipped 6 Dec are the likely cause; judge over 7 days (target: ≥15 items/day average, clicks/visit ≥35%).
- Visits 188/24h. At ~£18/day we'd be ~£130/week (13% of target): the gap is traffic ×7. ChatGPT pages + Bing coverage remain the lever; Google waits on links (no journalist replies yet).
- Shipped: Ninja and Ring pages rebuilt (ChatGPT format, 7 Dec prices), Bing submission of 9 changed URLs, 1 pin.

## 7 Dec 2026: evening growth run
- **Limits this run:** cloud-only session with no browser, and the shell can't reach snappedupdeals.co.uk (proxy 403) or Google Trends/autocomplete (fetch needs approval). So: no live /api/amz calls, no Bing URL Submission, no GSC indexing requests, no Bing grounding queries. Every price came from data/amz-prices.json (Creators API, all dated 7 Dec) and is asserted against it in tools/new_pages_1207c.py. IndexNow on deploy covers Bing/ChatGPT discovery tonight; **next run with a browser: submit the 15 URLs below to Bing first, then GSC-request the top 5.**
- **Hot topics (web search + Amazon's own top-toys list + STRATEGY "Next ideas" + what the API already prices):** 1 LEGO Botanicals (Happy/"Rocking" Plants on Amazon's 2026 top toys), 2 Pokémon Mega Gengar tin (top toys), 3 Amazon Kids Tablet 8 (top toys) → best tablet for kids, 4 Christmas chocolate tins (Quality Street/Celebrations), 5 Christmas drinks (Baileys 1L £9.97), 6 whisky gifts, 7 aftershave/perfume (Sauvage, Libre), 8 family board games, 9 Xbox gifts, 10 Kindle Scribe / Kindle vs Kobo, (+ Echo Show, dash cams).
- **13 new pages:** whisky-gifts-uk, christmas-drinks-deals-uk, christmas-chocolate-deals-uk, aftershave-deals-uk, perfume-deals-uk, board-games-for-families-uk, lego-botanicals-deals-uk, echo-show-deals-uk, kindle-scribe-deals-uk, kindle-vs-kobo-uk, best-tablet-for-kids-uk, dash-cam-deals-uk, xbox-gifts-uk. 64 Amazon cards. Linked from 16 existing guides (men-who-have-everything, dad, hampers, stocking fillers adults, men, perfume gift sets, women, kids under £20, LEGO adults, LEGO deals, Echo Dot, Kindle, Kindle vs Paperwhite, Galaxy Tab, 10-year-olds, gamers).
- **Rejected matches:** "Xbox Series X" → £519 Series S 1TB (wrong model/absurd), Game Pass Ultimate 3-month £32.99 (suspicious), Google Nest Hub £199.99 (wrong listing), Chanel Coco Mademoiselle → £174.99 body mist, Kindle Colorsoft → refurbished, Creami Deluxe query → replacement blade, "Fire HD 10 Kids Pro" → unbranded Android tablet, Blink bundles (prices inconsistent).
- **ChatGPT queue rebuilt (2):** ninja-creami-deals-uk (Deluxe £179.99 lead, cheaper than NC300UK £189) and ninja-slushi-deals-uk (FS301UK £170.98; Twist £409 marked wait). Stale Very/AO/John Lewis/Argos cards removed.
- **Tracking:** +158 queries in data/track.json (606 total): Amazon top toys, Botanicals range, 25 spirits, 10 chocolate boxes, 20 fragrances, console add-ons, dash cams, e-readers, board games, winter wear. Price pages live now: 891 → need ~1,100 more by 24 Dec (≈65/day; tomorrow's bot should add most of the 158).
- **Judge by:** /src/chatgpt/ visits/day (target 500 by 12 Dec, 1,000 by 24 Dec); Amazon clicks/visit ≥35%; Associates clicks on the drinks/chocolate pages (low-ticket but huge December basket-fillers).
- **3 new ideas (IDEAS PIPELINE):** (1) "Amazon's top toys 2026" page mirroring Amazon's own list item-by-item with live prices (journalists cite it; ChatGPT gets asked "what are the top toys this Christmas"). (2) Alcohol/chocolate "price watch" block on hamper and gift pages: Baileys/Quality Street/Celebrations price today vs last week (these are the most-searched December price questions). (3) A "price page of the day" strip on the homepage linking the 10 biggest /price/ drops, so the 891 price pages get internal links and crawl.

## 8 Dec 2026: mirror
- Numbers: 178 visits/24h (ChatGPT 163). Mon 7 Dec: 71 clicks, 9 items, £16.94. MTD £80.57. ~£72/week (7% of target).
- Hot topics: Christmas Jumper Day 2026 (Google Trends +200%, 2K+, Thursday), Secret Santa for work/men (autocomplete), best gifts for 1 and 2 year olds and 6 year old girls (autocomplete), ChatGPT landing on iPad/PS5/Apple Watch/Airwrap.
- Shipped: 6 new pages (Secret Santa men + work, gifts for 1yo, 2yo, 6yo girls, Apple Watch SE 3 vs Series 11); live price tokens so intros/titles follow the daily price; +65 tracked products (671 queries; price pages grow tomorrow); Bing 23 URLs; 1 pin.
- Honest cause of flat traffic: the volume shipped 7–8 Dec isn't indexed by Bing yet, so ChatGPT can't cite it. Judge on 10–12 Dec: /src/chatgpt/ ≥250/day and ≥10 different landing pages.
- New ideas: age-by-age gift pages 1–16; last-minute/next-day gift set from 14 Dec; retrofit price tokens into older intros.

## 8 Dec 2026: evening growth run
- **Limits this run:** cloud-only session, no browser; the shell can't reach snappedupdeals.co.uk or Google suggest. So: no live /api/amz calls, no Bing URL Submission, no GSC indexing requests, no Bing grounding queries, no Google Trends/autocomplete. Every price came from data/amz-prices.json (all dated 8 Dec, 19:07 refresh); tools/new_pages_1208b.py reads prices from that file and aborts if any ASIN lacks an 8 Dec price. IndexNow on deploy covers Bing discovery. **Next run with a browser: submit the 19 URLs below to Bing first, then GSC-request trending-toys, pokemon-gifts, garmin-deals, ring-vs-blink, fitbit-vs-garmin.**
- **Hottest 10 (Which? trending toys 8 Dec, Argos top 20, John Lewis/Entertainer/Hamleys lists, Amazon top toys, STRATEGY next ideas):** 1 Pokémon (cards, plush, Legends Z-A), 2 Toniebox 2/Lite, 3 Jellycat (Bartholomew Bear), 4 K-Pop Demon Hunters dolls, 5 LEGO Smart Play / Pokémon LEGO, 6 Toy Story 5, 7 Hot Wheels (Mario Kart, T-Rex Garage), 8 Paw Patrol, 9 Garmin/Fitbit (gifts for runners), 10 slippers/dressing gowns (cold snap gifting).
- **17 new pages:** trending-toys-christmas-2026-uk, pokemon-gifts-uk, toniebox-2-deals-uk, hot-wheels-deals-uk, barbie-dreamhouse-deals-uk, nerf-deals-uk, lego-technic-deals-uk, lego-minecraft-deals-uk, paw-patrol-toys-deals-uk, fitbit-deals-uk, fitbit-vs-garmin-uk, ugg-slippers-deals-uk, dressing-gown-deals-uk, gin-gifts-uk, luxury-chocolate-gifts-uk, ring-vs-blink-uk, fire-tv-stick-vs-roku-uk. 79 Amazon cards. Linked from 20 existing guides (Hamleys top toys, kids under £20, Pokémon ETB/TCG, age pages 2/3/5/6/8, LEGO adults/deals, fitness trackers, runners, women, mum, whisky, drinks, chocolate, Ring, Fire TV).
- **ChatGPT queue rebuilt (2):** garmin-deals-uk (9 cards, Forerunner 165 £137.99 lead, live tokens in title) and home-security-deals-uk (8 Amazon cards, Ring Indoor Cam 2-pack £69.99 lead; stale Argos cards and Black Friday copy removed).
- **Rejected matches:** Garmin "Land Rover Defender" LEGO Technic listing (French marketplace title), Blink Outdoor 4 bundles at £69.99/£49.98 (inconsistent with the same bundle at £134.99), Pokémon Chaos Rising ETB £132.99 (marketplace mark-up, mentioned as "avoid"), Magna-Tiles (up 29% overnight), Lego Marvel advent calendar (2024 stock), Google Nest Mini £79.99 (marketplace).
- **Tracking:** +123 queries in data/track.json (794 total): every named trending toy (Which?/Argos/John Lewis/Entertainer/Hamleys), K-Pop Demon Hunters, Toy Story 5, Jellycat, LEGO Smart Play, Hot Wheels/Barbie/Nerf, Fitbit/Garmin, Ugg and loungewear, chocolate tubs, beauty gift sets, gin and liqueurs, Ring/Blink/streaming sticks, Switch 2 games. Price pages live: 1,088 → need ~910 more by 24 Dec (≈57/day).
- **Judge by:** /src/chatgpt/ visits/day (500 by 12 Dec, 1,000 by 24 Dec); Amazon clicks/visit ≥35%; first ChatGPT/Bing landings on trending-toys and pokemon-gifts within 5 days.
- **3 new ideas (IDEAS PIPELINE):** (1) homepage "toy of the week" price card from the biggest overnight drop among trending toys; (2) "price history" link under every guide card to its /price/ page (internal links for 1,088 price pages); (3) brand hub pages (/brands/lego/, /brands/garmin/…) auto-built from tags + price pages.

## 9 Dec 2026: morning mirror
- **Numbers:** Cloudflare 24h 201 visits / 391 page views; /src/chatgpt/ 157 views; chatgpt.com referrer 15, Perplexity 1. Top paths: PS5 29, gifts-for-her-under-50 16, AirPods 15, Apple Watch 14. Amazon Tue 8 Dec: 68 clicks, 8 ordered, £20.91 (best December day). MTD £101.48 / 87 ordered / 510 clicks.
- **Honest read:** traffic is flat for a fourth day. Earnings per click are up (baskets), but the volume shipped 7–8 Dec still isn't being cited. Bing indexing remains the bottleneck; the fix is more submissions and internal links, not more rewrites.
- **Hot topics picked (Christmas Eve is 15 days out, cold week, age-led gift searches):** Christmas pyjamas, Christmas Eve boxes, presents for dogs, gifts for Nan, gifts for 4 and 7 year olds, plus a gifts-by-age hub linking every age page.
- **Shipped:** 7 pages (tools/new_pages_1209.py; live {{p:ASIN}} tokens, prices from /api/amz today), 11 existing guides linked to them, +81 tracked products (875), "Price history: lowest £X" link under every Amazon card that has a /price/ page, 48 URLs to Bing (13 guides + 35 price pages), 1 pin (Christmas pyjamas).
- **Spotted:** price-page slugs with uppercase letters (pulse-eliteTM) and over-short names (/price/paw-patrol-b08w5dgl1v/); tidy in the evening run.
- **3 new ideas:** (1) SHIPPED: price-history link on every card; (2) "last order date for Christmas delivery" banner in the sticky bar from 14 Dec, with a last-minute gifts page; (3) per-age price pages roll-up: /prices/kids/ and /prices/lego/ index pages so ChatGPT can cite a whole category list.

## 9 Dec 2026: WEEKLY GROWTH RUN (Wednesday)

### What's not working (critical review)
- **Off track, badly.** Latest numbers (9 Dec mirror): ~201 visits/24h, 68 Amazon clicks/day, ~£75/week on 30-day fees = **7.5% of £1,000/week**. Daily targets from 29 Nov/4 Dec: 300 visits by 6 Dec (missed, 67%), 100 clicks/day (missed, 68%), /src/chatgpt/ 500/day by 12 Dec (at ~157, 31%, will be missed). The weekly trend (~£63 → £75/week over 7 days, +19%) compounds to ~£300/week by end Feb, not £1,000. Traffic is flat for 5 days despite ~60 new pages and 1,100+ price pages since 7 Dec.
- **Can't measure the volume bet yet.** Nothing this week shows the 7–9 Dec page batches being cited by ChatGPT/Bing; this run had no browser, so no Cloudflare, GSC, Bing or Associates reads. The 12 Dec checkpoint (≥250 ChatGPT visits/day, ≥10 landing pages) is the real verdict on the volume strategy. If it fails, stop adding pages at 20/day and put that time into Bing submissions + refreshing the 20 pages that already get cited.
- **Kill list:** couldn't apply the 0-impressions-after-21-days rule this run (no GSC access in the cloud). Daily posts: already noindexed 4 Dec; no evidence they earn. Social: still <10 visits/week (owner keeps 1/day).
- **Biggest leak found: our page text contradicted our own cards.** 129 guides hard-coded prices in titles/descriptions/intros dated 19 Nov–6 Dec; the daily bot had already moved **384 cards**, so pages said e.g. "ghd Original £89.40" above a card showing £125, and the January sales page said "Kindle £119.99" over a £156.97 card. ChatGPT quotes the first paragraph, so it was quoting wrong prices from us.
- **Expired promos still in Google snippets:** 44 evergreen guides (gifts for Mum/Dad/teens/gamers, under £20/£30, LEGO for adults…) still said "at Black Friday prices" in title/description 9 days after the sale, and intros told people to "wait for Black Friday on 27 November" (treadmills, AirPods Pro, Kindle vs Paperwhite).
- **Seasonal pages not ready:** Boxing Day (x2) and January sales pages still said "this weekend's Black Friday prices (end 30 November)". These are the next peak (searches climb from ~20 Dec).
- **Non-earning cards first:** 30 guides opened with a card that earns nothing (Argos/Very/Smyths etc.; we have no joined Awin programme for them). 237 non-earning product links site-wide.
- **Data bug:** /price/ pages merge search-match (q=) history into ASIN history, so some show a false "highest" (SteelSeries Arctis Nova 1 "£99.99" from a different headset). Guarded in the new homepage strip; the price pages themselves still need the fix (next run).

### Leaks fixed this run
1. **Live prices in page text (129 guides, 879 tokens):** new `{{d:N}}` token (deal N's price after the morning refresh, works for search-link cards too) + `tools/retrofit_tokens.py`: swapped 772 hard-coded prices for tokens where they matched exactly one live-tracked card (by price, or by product name for stale intros), and 96 "checked <date>" phrases for `{{checked}}` only when every price in the field is live. Dated claims ("record-low £X", "down to £X") left alone. Re-runnable.
2. **Expired Black Friday copy (44 guides):** `tools/fix_bf_copy_1209.py` — "at Black Friday prices" → "with prices checked daily" in titles/descriptions; "wait for Black Friday" advice replaced; every "prices published during Black Friday Week" line now says cards are re-checked every morning.
3. **Earning cards first:** within the same buy/wait tier, Amazon/joined-Awin cards now sort above non-earning shops on every guide (retailer-specific pages keep their order).
4. **Audible £20 bounty page:** seoTitle now "Audible Deal UK: 99p a Month for 3 Months + £10 Bonus (Ends 17 Dec)" (offer still live on audible.co.uk today) — urgency for the last 8 days of the bounty.

### Search work
- **Boxing Day sales 2026, Amazon Boxing Day sale 2026, January sales 2027** rewritten for the exact searches ("when do the Boxing Day sales start", "amazon boxing day sale 2026", "january sales 2027 uk"): answer-first intros, live "today's price" tokens with the 28 Nov Black Friday price as the benchmark, 2 new FAQs worded like searches, stale BF instructions removed, sibling links (Boxing Day ↔ Amazon Boxing Day ↔ January ↔ last-minute gifts ↔ price drops).
- **New page:** /guides/last-minute-christmas-gifts-uk/ (13 Amazon cards, all 9 Dec API prices asserted in tools/new_pages_1209b.py; by budget; digital gifts that arrive by email; honest delivery wording since Amazon hasn't published 2026 cut-offs). Linked from 7 pages (last posting dates, stocking fillers adults, tech under £50, gifts by age, men, women, Secret Santa under £10).
- Not done (no browser): GSC near-page-1 query pull, request indexing, Bing URL submission. IndexNow on deploy resubmits the ~135 changed pages.

### Experiments shipped
1. **Text matches cards (live tokens site-wide).** Why: ChatGPT/Google quote our first paragraph; stale prices lose trust and clicks. Judge: by 16 Dec, /src/chatgpt/ landings on the 20 most-visited guides vs 2–9 Dec, and Amazon clicks/visit (≥35%). Also zero "intro price ≠ card price" in a re-run of the audit.
2. **Homepage "At their lowest price today" strip** (8 products from our guides at their lowest tracked Amazon price, linking /price/ page + Amazon; max 60% drop guard). Why: homepage is a top-5 landing page and the 1,100+ price pages lack internal links. Judge: by 16 Dec, Cloudflare visits to /price/* (was ~0 from home) and Amazon clicks/day ≥ 75.
3. **Last-minute gifts page published 5 days before its peak.** Judge: impressions in GSC by 20 Dec; ChatGPT landings on it by 18 Dec.

### Ideas for next week
1. Fix /price/ history merge (only merge q= points within ±40% of the ASIN's own price) so "highest/lowest we've tracked" is always true; then add "Lowest we've tracked: £X (date)" on every guide card whose price went up — turns 384 "Price went up" dead ends into a reason to click.
2. Replace the 30 non-earning lead cards (Argos/Very/Smyths) with Amazon equivalents at today's API prices where Amazon sells the same item (stem gifts, kids under £20, heated airer, dehumidifier, heaters, robot vacuum, treadmills).
3. From 14 Dec: "order by" line on the sticky bar driven by site.json dates (Royal Mail dates we already have), and a Christmas Day "digital gifts" page (Audible/Kindle/Switch Online codes) for 23–25 Dec searches.

## 9 Dec 2026: evening growth run
- **No browser this run** (cloud session, no Chrome/built-in browser tools; WebFetch to /api/amz needed an approval nobody was there to give). So: no Google Trends/autocomplete pull, no Bing AI grounding queries, no Movers & Shakers page, no Bing URL Submission, no GSC indexing requests. Every price below comes from data/amz-prices.json (API prices dated 8–9 Dec) and is asserted in the generator. IndexNow on deploy still pings Bing for every changed URL.
- **Hot topics (web search on UK Christmas coverage + STRATEGY "Next ideas" from earlier autocomplete pulls):** (1) Amazon's top toys 2026 / Royal Mail letters to Santa; (2) K-Pop Demon Hunters toys; (3) Toy Story 5 toys; (4) LEGO SMART Play; (5) Yoto vs Toniebox; (6) beauty gift sets (Clinique/Elemis/Molton Brown/Rituals); (7) Sol de Janeiro and Charlotte Tilbury; (8) liqueur gifts (Baileys/Disaronno/Aperol); (9) chocolate tub prices (Quality Street vs Celebrations vs Heroes); (10) Christmas gifts under £10. Also Minecraft gifts, Lindt Lindor, Hotel Chocolat Velvetiser.
- **Shipped 13 new pages** (tools/new_pages_1209c.py, live {{p:ASIN}} tokens): kpop-demon-hunters-toys-uk, yoto-vs-toniebox-uk, toy-story-5-toys-uk, lego-smart-play-deals-uk, liqueur-gifts-uk, beauty-gift-sets-uk, sol-de-janeiro-deals-uk, charlotte-tilbury-deals-uk, chocolate-tubs-prices-uk, lindt-lindor-deals-uk, hotel-chocolat-velvetiser-deals-uk, minecraft-gifts-uk, christmas-gifts-under-10-uk. Each linked from 2 related guides (26 links, tools/link_new_1209c.py).
- **ChatGPT queue rebuilt (2):** robot-vacuum-deals-uk (iRobot/Argos/Ecovacs/Eufy-store cards and search-link cards replaced by 10 Amazon ASIN cards, Dreame L40 Ultra AE lead) and noise-cancelling-headphones-deals-uk (10 Amazon ASIN cards, Sony XM5 lead), both with "Short answer" + 3 ChatGPT-style FAQs.
- **Rejected matches:** Jellycat bunnies at £34/£48.79 (above RRP, marketplace), Jellycat "Spring 2026" Carrot Cake £49.99, Google Nest Hub £199.99 ("Bluetooth Hub", marketplace), "Apple TV 4K" query returned a Siri Remote, Roku Express 4K+ £93.35, Dreame X60 Pro Ultra £1,299 (was £849), Bose QC Earbuds "5.3 Lifestyle" £99.95 (lookalike), Elemis Pro-Collagen 50ml £60 (unclear variant). Skipped: Echo Show vs Nest Hub and Apple TV vs Fire TV until real ASINs are found.
- **Bug fixed:** last-minute-christmas-gifts-uk had its tags set to the intro note split into single characters (new_pages_1209b.py passed the note positionally as tags); tags fixed and the generator guarded.
- **Tracking:** +122 queries in data/track.json (997 total). Price pages in dist: 1,257 → need ~743 more by 24 Dec (~50/day).
- **Judge by:** /src/chatgpt/ visits/day (500 by 12 Dec, 1,000 by 24 Dec); Amazon clicks/visit ≥35%.
- **3 new ideas (IDEAS PIPELINE):** (1) "X vs Y" auto-pages from price data where both products are tracked (Yoto vs Toniebox pattern; first: Sony XM5 vs XM6, Dreame L40 vs Roborock Qrevo, AirPods Pro 3 vs Sony WF-1000XM5); (2) price-per-100g / per-litre line on food and drink cards (chocolate tubs, liqueurs, gin) so "cheapest X" questions get a quotable answer; (3) a no-browser fallback for the evening run: a GitHub Action that hits /api/amz for a queue file (data/new_queries.json) at 18:00 so cloud runs get same-day prices without a browser.

## 10 Dec 2026: morning mirror
- **Numbers:** Cloudflare 24h 228 visits / 454 page views; /src/chatgpt/ 202 (vs 157). Top paths: PS5 18, iPad 16, /src/direct-desktop/ 11, secret-santa-gifts-for-men 10. Amazon Wed 9 Dec: 105 clicks and 30 items ordered (both best of December), but MTD earnings fell £101.48 → £96.39 as returns/cancellations were netted. 1,329 price pages, 1,055 tracked queries.
- **What went backwards:** only the earnings line (Amazon adjustments, not lost sales). **What worked:** an 8 Dec page (Secret Santa for men) became a top-5 ChatGPT landing in 2 days, so new pages do get cited; the lag is ~2 days after Bing submission.
- **Hot (Google autocomplete UK today):** age + gender gift searches dominate ("best christmas present for 10 year old boy / 5 year old boy / 4 year old girl / 6 year old boy", "gifts for a 10 year old girl"), plus "gifts for aunts", "gifts for anime lovers", "christmas gifts for teen girls/mum/dad". "Last minute christmas" is still holidays/cake, not gifts (gift intent likely from ~14 Dec).
- **Shipped:** 7 pages (tools/new_pages_1210.py): gifts for 10 year old boys, 10 year old girls, 5 year old boys, 5 year old girls, 6 year old boys, aunt, anime lovers; linked from 10 guides incl. the gifts-by-age hub. Site-wide "Popular" footer row (gifts by age, last-minute, for her/him, Secret Santa, stocking fillers, price drops, price tracker) so 1,600+ pages link to the money hubs. +58 tracked products. 83 URLs to Bing (13 guides + 70 price pages). 1 pin (10 year old boys).
- **Rejected:** Bluey Family Home (no price returned), Studio Ghibli jigsaw / Totoro plush (no match).
- **3 new ideas:** (1) SHIPPED: site-wide Popular footer links; (2) finish the age × gender grid (3, 4, 7, 8, 9, 11, 12 for boys and girls) via a generator that picks cards from tracked prices by age tag, so each page costs minutes; (3) a "gifts for X year old" quick-picker at the top of every age page (chips for each age) so ChatGPT and readers can hop ages.

## 11 Dec 2026: morning mirror (+ catch-up for the failed 10 Dec evening run)
- **Numbers:** Cloudflare 24h 304 visits / 612 page views; /src/chatgpt/ 297 (vs 202). Top paths: PS5 25, /price/samsung-galaxy-tab-s10-fe 17, iPad 15, AirPods 10. Amazon Thu 10 Dec: 111 clicks, 21 ordered, +£39.37 (best December day); MTD £135.76 / 138 ordered / 726 clicks.
- **What went backwards:** the 10 Dec 20:13 evening growth run failed after 6 seconds (USAGE_LIMIT_REACHED), so that day's 10 pages / 100 products didn't ship. Fixed by doubling this morning's run. Risk stays: if the evening run hits the limit again, the morning run must absorb it.
- **What worked:** price pages now land ChatGPT traffic directly (Galaxy Tab S10 FE price page 17 views); ages/relations pages match the autocomplete demand seen 10 Dec.
- **Hot (autocomplete 10 Dec, still current):** "best christmas present for <age> year old boy/girl", "gifts for a 10 year old girl", "gifts for aunts", "christmas gifts for teen girls", "christmas gifts for mum/dad/boyfriend".
- **Shipped:** 10 pages (tools/new_pages_1211.py): gifts for 7 year old girls, 8/9/12 year old boys and girls, uncle, brother, sister. "Shop by age" row (every age page 1–12, boys/girls, teens) on all 21 age pages + the hub. +112 tracked products (1,167). 79 URLs to Bing. 1 pin (12 year old girls).
- **Rejected:** "switch 2 mario kart world" query returned Super Mario 3D World (wrong product); "echo pop" returned Echo Spot (used as Echo Spot only in tracking); Leatherman (no result).
- **3 new ideas:** (1) SHIPPED: Shop-by-age row; (2) price-page landing boost: since price pages now land ChatGPT traffic, add a "Best price this week" FAQ block (cheapest date, % below 30-day high) to every /price/ page so ChatGPT can quote it; (3) usage-limit insurance: make the morning run always check last night's evening-run status first and double up automatically when it failed.

## 11 Dec 2026 afternoon: harder review, actions
- **Google Search Console (first check since ~7 Dec):** last 7 days 3 clicks, 196 impressions, avg position 60.8; top queries are stale Black Friday broadband/advent ones. Google is effectively zero; ChatGPT (via Bing) is ~all traffic.
- **Requested Google indexing** for 7 money pages: gifts-by-age hub, Secret Santa for men, 10yo boys, 10yo girls, Christmas pyjamas, sister, 8yo boys (12yo girls errored once).
- **Shipped:** quick-answer FAQs on every /price/ page (lowest tracked price and date, vs last week, buy now or wait for Boxing Day) with FAQPage schema, so ChatGPT/Bing can quote a direct answer. Judge: /price/ landing paths in Cloudflare by 14 Dec.
- **Outreach:** follow-up sent to Graham Hiscott only; the other 8 are blocked pending an explicit owner yes (see OUTREACH.md).
- **Review process:** STRATEGY.md now makes GSC, indexing requests, all trend sources and the 3-day page rule part of every morning run.

## 11 Dec 2026: evening growth run
- **No browser again** (cloud session: no Chrome/built-in browser tools; the shell's network allowlist blocks snappedupdeals.co.uk/api/amz; WebFetch to Google autocomplete timed out waiting for an approval nobody was there to give). So: no live Google Trends/autocomplete pull, no Bing AI grounding queries, no Movers & Shakers page, **no Bing URL Submission and no GSC indexing requests** — the morning run must submit tonight's 16 URLs first. IndexNow on deploy still pings Bing for every changed URL. Every card price comes from data/amz-prices.json (prices dated 10–11 Dec, asserted in the generator).
- **Hot topics (Which? trending toys 17 Nov 2026, Royal Mail letters-to-Santa top 10, retailer lists, autocomplete age grid from 10–11 Dec, STRATEGY next ideas):** (1) Super Mario gifts (Mario Galaxy, Little People Mario on Which?'s list); (2) Stitch / Pikachu / Fuggler soft toys; (3) Bluey toys (Muffin's Home on The Entertainer's list); (4) Peppa Pig (Ready, Pedal, Go Peppa) and Gabby's Dollhouse; (5) bikes/scooters/skateboards (Royal Mail #3); (6) teacher gifts (most schools break up Fri 18 Dec); (7) "gifts for 3/4/11 year old boy/girl" (age grid gaps); (8) Ninja Creami vs Slushi; (9) VTech KidiZoom; (10) the "unsexy" winter sellers (heated airer, electric blanket, air fryer: already covered).
- **Shipped 14 new pages** (tools/new_pages_1211b.py, live {{p:ASIN}} tokens, share images): gifts-for-3-year-old-boys-uk, gifts-for-3-year-old-girls-uk, gifts-for-4-year-old-boys-uk, gifts-for-4-year-old-girls-uk, gifts-for-11-year-old-boys-uk, gifts-for-11-year-old-girls-uk, ninja-creami-vs-slushi-uk, super-mario-gifts-uk, best-soft-toys-christmas-2026-uk, kids-scooter-deals-uk, christmas-gifts-for-teachers-uk, bluey-toys-uk, peppa-pig-toys-uk, vtech-kidizoom-deals-uk. Linked from 2 related guides each (tools/link_new_1211b.py), and the Shop-by-age row on all 22 age pages + the hub now includes 3/4/11 boys and girls (age grid now complete 3–12 except 7 boys).
- **ChatGPT queue rebuilt (2):** samsung-galaxy-tab-deals-uk (Argos/Currys/Very/Lenovo/search cards → 8 Amazon ASIN cards, Tab S10 FE lead; its price page was a top ChatGPT landing on 10 Dec) and wireless-earbuds-deals-uk (search-link cards → 10 ASIN cards, AirPods 4 ANC / Sony WF-1000XM5 lead), both with "Short answer" + 3 ChatGPT-style FAQs (tools/rebuild_chatgpt_1211.py).
- **Rejected:** Jellycat bunnies £34–£95 (above RRP, marketplace), Galaxy Tab A9+ "(Re…)" French/renewed listing, Galaxy Tab S11 Ultra £1,209 and iPad A16 £409.97 (above RRP), Bose "QuietComfort Earbuds 5.3 Lifestyle" (lookalike), Gabby's Purrfect Dollhouse £150.83 (marketplace price), Labubu (blind-box pendant only), LEGO Marvel Spider-Man advent calendar 2024 (old stock).
- **Tracking:** +118 queries in data/track.json (1,285 total): Which?/John Lewis/Entertainer/Hamleys 2026 trending toys, Royal Mail most-wanted (Stitch, Labubu, bikes/scooters, make-up), Gabby/Bluey/Peppa/VTech, teacher gifts, chocolate tubs, Ninja, fragrance, beauty, tech add-ons. Price pages in dist: 1,388 → ~612 more needed by 24 Dec (~47/day).
- **Judge by:** /src/chatgpt/ visits/day (target 500 by 12 Dec — 297 on 11 Dec, so the 12 Dec checkpoint will likely miss; 1,000 by 24 Dec) and Amazon clicks/visit ≥35%. Tonight's pages judged on the 3-day rule after their Bing submission.
- **3 new ideas (IDEAS PIPELINE):** (1) character toy hubs generated from data/amz-prices.json titles (Bluey, Peppa, Gabby, Paw Patrol, Stitch, Spider-Man, Mario, Pokémon, Barbie, Sonic…) — one template, 20+ "<character> toys UK" pages that refresh themselves; (2) teacher-adjacent gift cluster for the 14–18 Dec peak (teaching assistant, nursery staff, childminder, bus driver) reusing tonight's teacher cards; (3) make the evening run browser-proof: GitHub Action at 18:00 prices data/new_queries.json and the run reads it (promote the 9 Dec idea — 3 of the last 4 evening runs had no browser).

## 12 Dec 2026: morning mirror
- **Evening run 11 Dec:** succeeded (14 pages: ages 3/4/11 boys and girls, teachers, Mario, soft toys, scooters, Bluey, Peppa, KidiZoom, Creami vs Slushi; +118 products). No catch-up needed.
- **Numbers:** Cloudflare 24h 260 visits / 528 page views (vs 304/612); /src/chatgpt/ 244 (vs 297). Amazon Fri 11 Dec: 141 clicks (record), 26 ordered, +£36.76. MTD £172.52. 30-day £393.58 ≈ £92/week (9% of target).
- **Google (GSC):** 7 days 2 clicks, 180 impressions, avg position 62.5. Unchanged; Google is not a traffic source yet. Indexing requests: apple-deals-uk, ipad-vs-ipad-mini-uk, gifts-for-new-mums-uk, then "Quota exceeded" (GSC request quota is ~10 per rolling day; 7 used 11 Dec).
- **What went backwards:** visits −15% day on day. Real cause: Friday evening/Saturday dip plus the same top pages; none of the 9–11 Dec pages is in the top 5 yet (age pages were submitted to Bing 10–11 Dec, so the 3-day check is 13–14 Dec).
- **What worked:** ChatGPT is citing our Apple pages (Apple Watch, iPad, AirTag, Apple Pencil price page) and Amazon clicks keep climbing (68 → 105 → 111 → 141 over 4 days).
- **Hot (autocomplete today):** "christmas gifts for my wife/girlfriend/boyfriend/husband/team at work", "last minute christmas gifts for wife/him/mum/dad", "gifts for new mums/dads/parents/homeowners", "ipad vs ipad air/mini/samsung tablet", "apple deals uk".
- **Shipped:** 7 pages (tools/new_pages_1212.py): Apple deals UK today (hub), iPad vs iPad mini (mini is cheaper than the base iPad on Amazon today), Apple Pencil deals (which pencil for which iPad), gifts for new dads, gifts for new mums, Christmas gifts for your team at work, gifts for new homeowners. Linked from 8 guides. Shop-by-age row re-run (27 age pages). +57 tracked products (Apple range, tablets, baby, home). 95 URLs to Bing. 1 pin (new mums).
- **Rejected matches:** iPad Air M3 (only a Renewed listing), HomePod mini (German import listing at £189.99), Apple TV 4K (returned a wall mount), Ember Mug 2 (returned Mug 3 at £177).
- **3 new ideas:** (1) SHIPPED: Apple deals hub, because ChatGPT lands on Apple pages; (2) "last minute Christmas gifts for <wife/him/mum/dad>" pages from 14 Dec, with Prime next-day wording and the last Amazon delivery dates; (3) "X vs Y" pages for every Apple/tablet pair people search (iPad vs iPad Air, iPad vs Samsung Galaxy Tab, AirPods 4 vs AirPods Pro 3 already live) built from tracked prices.

## 12 Dec 2026 10:30: owner challenge — "where is the strategy to £1,000 and to improve Google?"
- Wrote PATH TO £1,000/WEEK (maths: £143/day = ~1,200 visits × 0.47 clicks/visit × £0.25/click; milestones 24 Dec / 31 Jan / 28 Feb; 4 critical risks incl. the 25 Dec seasonal cliff) and GOOGLE PLAN v2 at the top of STRATEGY.md. Daily reviews must now report a PATH row (SCORECARD.md) and change approach if a lever stalls 3 days.
- **Google finding:** Google had only read our 5 Dec sitemap (151 URLs) and indexed 51 pages; 115 pages "crawled – not indexed". Fixed the discovery part today: split sitemaps submitted in GSC; Google immediately read 1,562 price URLs + 329 guide/hub URLs (vs 151).
- **Shipped (traffic lever):** 57 brand hub pages (/brand/apple/, /brand/lego/, /brand/ninja/… + /brands/), built automatically from tracked prices every build: product table with today's price, lowest tracked, verdict, Amazon links, biggest real drops, FAQ + ItemList schema. Price pages link to their brand hub; footer and /prices/ link /brands/; IndexNow now pings /brand/ URLs daily; 5 top brand hubs sent to Bing (quota).
- Judge: brand hubs appear as Cloudflare landing paths by 16 Dec; GSC "Discovered" and "Indexed" counts rise in next week's report.

## 12 Dec 2026: evening growth run
- **No browser again** (cloud session: no Chrome/built-in browser tools; the shell's allowlist blocks snappedupdeals.co.uk/api/amz and Google autocomplete). So: **no Bing URL Submission, no GSC indexing requests, no Bing AI grounding queries, no live Movers & Shakers / Trends pull.** IndexNow on deploy still pings Bing for every changed URL. **Morning run 13 Dec: submit tonight's 16 URLs to Bing first** (14 new + 2 rebuilt, list below). Every card price is today's 12 Dec API price from data/amz-prices.json (2,015 products priced today), asserted in the generator (also rejects Renewed/refurbished titles).
- **Hot topics (web search: UK Google search rises reported 4 Nov, Google Holiday 100 2026, autocomplete grid/search-demand queue, STRATEGY next ideas):** (1) wooden toys (+194% UK searches); (2) Spider-Man toys (+117%); (3) slime/craft sets (+91%); (4) Little Live Pets (+166%, only 1 product priced, tracking added); (5) capybara toys and blind-box collectibles (+65%/+72%, no sane prices yet, tracking added); (6) classic wooden train set / roller skates / podcast mic (Google Holiday 100); (7) "gifts for 7 year old boy" (last age-grid gap); (8) stocking fillers for teenage boys/girls (search-demand queue); (9) "last minute christmas gifts for wife/him" (autocomplete 12 Dec); (10) gift cards (last-minute, Xbox £70 card at £63).
- **Shipped 14 new pages** (tools/new_pages_1212b.py, live {{p:ASIN}} tokens): wooden-toys-christmas-2026-uk, gifts-for-7-year-old-boys-uk, stocking-fillers-for-teenage-boys-uk, stocking-fillers-for-teenage-girls-uk, spider-man-toys-uk, kids-craft-kits-uk, sony-wh-1000xm5-vs-xm6-uk, airpods-pro-3-vs-sony-wf-1000xm5-uk, roborock-vs-dreame-uk, last-minute-christmas-gifts-for-wife-uk, last-minute-christmas-gifts-for-him-uk, kids-headphones-deals-uk, gaming-gifts-under-25-uk, gift-cards-christmas-uk. 5 of 14 are evergreen (3 X-vs-Y, kids' headphones, gaming under £25) per the 25 Dec cliff rule. 26 links from related guides (tools/link_new_1212b.py); Shop-by-age row now includes 7 boys on all 30 age pages (age grid 1–12 complete).
- **ChatGPT queue rebuilt (2):** bluetooth-speaker-deals-uk (9 search-link cards → 10 Amazon ASIN cards, Bose SoundLink Flex 2 / JBL Flip 7 lead) and soundbar-deals-uk (Currys/Very/search cards → 7 Amazon ASIN cards, Sonos Beam Gen 2 / Sony HT-S2000 lead), short answer + 3 ChatGPT-style FAQs (tools/rebuild_chatgpt_1212.py).
- **Fixed (this morning's pages):** (a) the iPad mini A17 Pro card (B0FH2X4BHH) is a **Renewed** listing: ipad-vs-ipad-mini-uk now says so (card marked "Renewed only", short answer no longer claims the mini is cheaper new) and apple-deals-uk's iPad card is now the new iPad A16; (b) new_pages_1212.py reused `T` for tags, so 7 pages' card notes read "('tech',)"/"('christmas',)": replaced with the normal refresh note.
- **Rejected:** LEGO Marvel Spider-Man advent calendar 2024 £50.99 (old stock), Samsung Galaxy Tab S10 FE (EU "Gris" listing: skipped iPad vs Galaxy Tab page), Ikarao karaoke £299.99 (no kids' karaoke page: too few sane products).
- **Tracking:** +133 queries in data/track.json (1,475 total) plus every ASIN card in tonight's 16 pages. Price pages in dist: 1,562 → ~440 more needed by 24 Dec (~37/day).
- **Bing list for the morning run:** /guides/{wooden-toys-christmas-2026-uk, gifts-for-7-year-old-boys-uk, stocking-fillers-for-teenage-boys-uk, stocking-fillers-for-teenage-girls-uk, spider-man-toys-uk, kids-craft-kits-uk, sony-wh-1000xm5-vs-xm6-uk, airpods-pro-3-vs-sony-wf-1000xm5-uk, roborock-vs-dreame-uk, last-minute-christmas-gifts-for-wife-uk, last-minute-christmas-gifts-for-him-uk, kids-headphones-deals-uk, gaming-gifts-under-25-uk, gift-cards-christmas-uk, bluetooth-speaker-deals-uk, soundbar-deals-uk}/ + ipad-vs-ipad-mini-uk, apple-deals-uk (fixed). GSC indexing: the two last-minute pages, gift cards, wooden toys, 7 year old boys.
- **Judge by:** /src/chatgpt/ visits/day (target 500 by 12 Dec was missed: 244 this morning; 1,000 by 24 Dec) and Amazon clicks/visit ≥35% (0.47 on 12 Dec). Tonight's pages: 3-day rule after their Bing submission (16 Dec).
- **3 new ideas (IDEAS PIPELINE):** (1) "digital gifts you can still send on Christmas Day" set for 22–25 Dec (Roblox, Fortnite, Xbox, PlayStation, Steam, Audible gift, Kindle Unlimited) — the only pages that can still earn when delivery has stopped, with the Audible bounty; (2) a listing-quality guard in build/check (warn when a card's API title says Renewed, "(Re", EU/foreign-language or a different model than the card name) — tonight found a Renewed iPad on two live pages by eye; (3) auto X-vs-Y: generate a vs page for every same-brand, same-type pair in the brand hubs whose prices are within 40% of each other (Sony XM5/XM6, Dreame/Roborock pattern) — dozens of evergreen comparison pages for January.

## 13 Dec 2026: morning mirror
- **Evening run 12 Dec:** succeeded (14 pages incl. last-minute wife/him, 3 X-vs-Y, teen stocking fillers; +133 products). Note: another session also moved a Whatnot poster to the top of every page (12 Dec 20:32). That pushes Amazon further down the page on every visit; flagged to the owner rather than changed.
- **Numbers:** Cloudflare shows 546 visits, but ~300 are one bot (Germany, browser "Unknown 151", desktop, /src/direct-desktop/). Real ≈ 245 visits, ChatGPT 234 page views: **flat for 5 days**. Amazon Sat 12 Dec: 116 clicks, 21 ordered, +£15.00 (only 15 items dispatched on a Saturday). MTD £187.52; 30d ≈ £95/week. GSC 7d: 3 clicks, 154 impressions, position 64.7.
- **Critical:** the PATH needs visits ×2.4 by 24 Dec and they haven't moved in 5 days despite ~80 new pages since 9 Dec. Real cause: Bing/ChatGPT pick-up is slow (none of the 9–11 Dec gift pages is in the top 5 landing paths; Apple Watch, iPad, PS5 still dominate). The new pages are being indexed but ChatGPT keeps citing the same ~10 pages. So the lever is not more pages of the same kind; it's making more pages *citable* like the winners (product/brand-specific, live price, clear verdict). Today's mix followed that: 5 product comparisons, 2 Christmas.
- **Google:** /brand/apple/ was already "Discovered" via the new sitemap within 24h (before: Google hadn't read the sitemap for a week). Requested indexing for /brand/apple/, iPad vs iPad Air, last-minute gifts for mum.
- **Shipped:** 7 pages (tools/new_pages_1213.py: iPad vs iPad Air M4, iPad vs Samsung Galaxy Tab, Kindle Paperwhite vs Signature, Fire TV Stick HD vs 4K Plus vs 4K Max, Echo Dot vs Echo Show, last-minute gifts for mum, for dad); "Today's Amazon prices by brand" links on 170 guides into the 64 brand hubs; +54 tracked products; 83 URLs to Bing (31 guides + 52 brand hubs); 1 pin.
- **Rejected:** AirPods 4 query returned AirPods 5 with no price; Galaxy Tab S10 FE only as a Spanish import listing at £400; Clarins set no result.
- **3 new ideas:** (1) SHIPPED: brand links from every guide to its brand hubs; (2) exclude the bot from the daily visit count (filter Country ≠ Germany / browser Unknown) so the PATH row isn't fooled; (3) "winner cloning": for each top-10 ChatGPT landing page, build its 3 nearest product neighbours the same day (e.g. Apple Watch → SE 3 vs Series 11 exists, Apple Watch bands, Apple Watch for kids; iPad → iPad cases, iPad for kids).

- **13 Dec 08:50 redesign (owner: "redesign it, move the Whatnot thing if you need to"):** on phones the first screen showed ticker, header, search, a duplicate Amazon browse bar and the big Whatnot poster, with the H1 and first Amazon pick below the fold. Now: Whatnot poster sits after the page content, the duplicate browse bar is hidden on phones, breadcrumb/kicker hidden on phones and the H1 tightened, so the H1 + "Our top picks" + pick #1 with its "See deal" button are on the first screen (iPhone 13 check). Affiliate disclosure in the top bar kept. Judge: Amazon clicks per visit (0.47 on 12 Dec) by 16 Dec.

## 13 Dec 2026: evening growth run
- **No browser again** (cloud session: no Chrome/built-in browser tools; the shell's allowlist blocks snappedupdeals.co.uk/api/amz and Google autocomplete). So: **no Bing URL Submission, no GSC indexing requests, no Bing AI grounding queries, no live Trends / Movers & Shakers pull.** IndexNow on deploy still pings Bing for every changed URL. **Morning run 14 Dec: submit tonight's 15 URLs to Bing first** (list below). Every card price is a 12–13 Dec API price from data/amz-prices.json (1,469 products priced 12–13 Dec), asserted in the generator (also rejects Renewed/refurbished/"(Re" titles).
- **Hot topics (web search: Amazon UK top toys 2026 — LEGO plants, Pokémon, Disney; wooden toys +194%; Google Holiday 100; Apple Watch Series 12 launched at £369; plus winner cloning around the top ChatGPT landers PS5 / Apple Watch / Apple / Echo / Switch 2):** (1) PS5 accessories; (2) Apple Watch Series 11 vs 12 (Series 11 now £255 vs £369); (3) iPhone 17 accessories (no plug in the box); (4) Switch 2 accessories (microSD Express); (5) Garmin vs Apple Watch; (6) which Echo Show (5/8/11/15); (7) kids' smartwatches (KidiZoom, 4G GPS, Garmin Bounce 2); (8) gaming headsets; (9) digital gift codes for the post-delivery days; (10) teaching assistant / nursery gifts (schools break up Fri 18 Dec). Also from STRATEGY next ideas: Crocs, North Face, Jo Malone.
- **Shipped 13 new pages** (tools/new_pages_1213b.py, live {{p:ASIN}} tokens): ps5-accessories-uk, nintendo-switch-2-accessories-uk, iphone-17-accessories-uk, which-echo-show-to-buy-uk, apple-watch-series-11-vs-series-12-uk, garmin-vs-apple-watch-uk, kids-smartwatch-uk, gaming-headset-deals-uk, crocs-deals-uk, north-face-deals-uk, jo-malone-deals-uk, digital-christmas-gifts-uk, gifts-for-teaching-assistants-uk. **10 of 13 evergreen** (risk 1: 25 Dec cliff). 26 links from related guides (tools/link_new_1213b.py), incl. the PS5, Apple Watch, Apple hub, Echo Show, Switch 2 and Garmin pages that ChatGPT already lands on.
- **ChatGPT queue rebuilt (2):** laptop-deals-uk (search-link cards with mislabelled MacBook prices → 12 Amazon ASIN cards, MacBook Air M4 £949.99 / ASUS Chromebook Plus £259.99 lead) and smartwatch-deals-uk (search/Argos cards → 11 Amazon ASIN cards, Series 11 / Pixel Watch 4 / Forerunner 165 lead), short answer + 3 ChatGPT-style FAQs (tools/rebuild_chatgpt_1213.py).
- **Rejected:** Cadbury Roses carton (price dated 11 Dec: swapped for the Roses tub priced today); Apple Watch Series 11 42mm (Renewed listing); Garmin fēnix 8 [Renewed]; Jellycat (above RRP again); MacBook Neo / MacBook Air M5 (no Amazon price since 6 Dec); Samsung Galaxy Watch 8 (not priced).
- **Tracking:** +118 queries in data/track.json (1,647 total) plus every ASIN card in tonight's 15 pages (auto-tracked). Price pages in dist: 1,759 → ~240 more needed by 24 Dec (~22/day): on course.
- **Bing list for the morning run:** /guides/{ps5-accessories-uk, nintendo-switch-2-accessories-uk, iphone-17-accessories-uk, which-echo-show-to-buy-uk, apple-watch-series-11-vs-series-12-uk, garmin-vs-apple-watch-uk, kids-smartwatch-uk, gaming-headset-deals-uk, crocs-deals-uk, north-face-deals-uk, jo-malone-deals-uk, digital-christmas-gifts-uk, gifts-for-teaching-assistants-uk, laptop-deals-uk, smartwatch-deals-uk}/. GSC indexing: Apple Watch Series 11 vs 12, PS5 accessories, gifts for teaching assistants, digital Christmas gifts, laptop deals.
- **Judge by:** /src/chatgpt/ visits/day (500 by 12 Dec missed at ~234; 1,000 by 24 Dec) and Amazon clicks/visit ≥35% (0.47 on 12 Dec). Tonight's pages: 3-day rule after their Bing submission (17 Dec). Tonight's bet is winner cloning: neighbours of pages ChatGPT already cites should be picked up faster than new gift lists were.
- **3 new ideas (IDEAS PIPELINE):** (1) "<product> accessories UK" for every top ChatGPT lander (iPad, AirPods, Kindle, Apple Watch straps, Quest 3S): cheap impulse buys, high clicks/visit, parent page already trusted; (2) stale-card sweep in check.mjs: warn on any /s?k= search card or a price older than 3 days (the laptop page showed a £719.97 "MacBook Pro M6"); (3) "cheaper than last week?" line under every card on X-vs-Y pages from h[], a direct answer ChatGPT can quote.

## 14 Dec 2026: weekly social batch (w1214)
- **Verdict on last week:** Cloudflare last 7 days (10% sample): /src/tiktok/, /src/instagram/, /tt, /ig are not in the top 15 paths and there are no Instagram/TikTok referrers, so social is still under 10 visits/week (ChatGPT 1.9k sampled page views). Kept the build to one template: 7 reels, 1 a day, no prices and NO budgets in hooks (after the 10 Dec dad reel had to be skipped when an item went over its budget). Asked the owner on 13 Dec whether to drop daily IG/TikTok; no answer yet, so 1/day continues.
- **Reels (tiktok/carousel/w1214):** 14 last-minute for her, 15 last-minute for him, 16 Audible ends tomorrow (17 Dec), 17 stocking fillers, 18 gifts that arrive instantly (e-gift card, Kindle book, Audible gift), 19 last-minute kids, 20 Boxing Day what to buy and what to skip. Copied to Desktop\snapped-up\w1214; 19:00 posting jobs set for each day; next batch 21 Dec 07:30.

## 14 Dec 2026: morning mirror
- **Evening run 13 Dec:** succeeded (13 pages + 2 rebuilt). Prices Action dispatched.
- **Numbers:** Cloudflare 24h 412 visits incl. bots (China 194 with 'Chrome 99', Unknown browser 139); real ≈ 260, ChatGPT 237. Amazon Sun 13 Dec: 101 clicks, 25 ordered, +£37.09 (£0.37/click). MTD £224.61 / 210 ordered / 1,084 clicks. Google 7d: 4 clicks, 122 impressions, pos 62.6.
- **Critical:** visits up ~6% in a day but still ×2.3 short of the 24 Dec milestone (600). The one real signal: ChatGPT picked up two 7 Dec pages (Airwrap 17, Quest 3S 16) about 7 days after publishing. So pages shipped today won't pay until ~21 Dec; anything Christmas-only shipped after ~17 Dec is mostly wasted. Shift to evergreen from 17 Dec.
- **Shipped:** 6 pages (tools/new_pages_1214.py): dyson-airwrap-vs-shark-flexstyle-uk, dyson-airwrap-alternatives-uk, meta-quest-3s-accessories-uk, apple-watch-straps-uk, last-minute-christmas-gifts-for-teens-uk, last-minute-christmas-gifts-for-her-uk; 14 links (tools/link_new_1214.py); +42 tracked queries (1,689); Bing 19 URLs; Google indexing ×10 (6 new + PS5 accessories, Series 11 vs 12, Garmin vs Apple Watch, iPhone 17 accessories); pin: Airwrap vs Shark.
- **Rejected:** Quest 3 (Renewed only), Quest grips and Pulse Elite (no price), all PS5 queries except DualSense (accessories/wrong items).
- **3 new ideas:** (1) PARTLY SHIPPED: accessory pages for top landers (Quest 3S, Apple Watch done; iPad, AirPods, Kindle next); (2) evergreen-only from 17 Dec (ChatGPT lag ~7 days means Christmas pages after then mostly miss); (3) "Compare" box near the top of each top-10 lander linking its X-vs-Y page (keeps ChatGPT visitors clicking through instead of bouncing).

## 14 Dec 2026: evening growth run
- **No browser again** (cloud session: no Chrome/built-in browser tools; the shell's allowlist blocks snappedupdeals.co.uk/api/amz and Google autocomplete). So: **no Bing URL Submission, no GSC indexing requests, no Bing AI grounding queries, no live Trends / Movers & Shakers pull.** IndexNow on deploy still pings Bing for every changed URL. **Morning run 15 Dec: submit tonight's 15 URLs to Bing first** (list below). Every card price is a 13–14 Dec API price from data/amz-prices.json (2,573 entries priced 13–14 Dec), asserted in the generator (also rejects Renewed/refurbished/"(Re" titles).
- **Hot topics (web search: Google Holiday 100 2026, Which? trending toys, wooden toys +194%, Boxing Day previews; plus winner cloning around top ChatGPT landers iPad / Kindle / Ninja / Switch 2 / Stanley, and January intent):** (1) iPad accessories; (2) Kindle vs Kindle Colorsoft (new-gen Colorsoft £259.99); (3) Kindle cases; (4) Ninja vs Cosori air fryers (Cosori Double Stack undercuts Ninja's by ~£73); (5) Ninja CRISPi glass air fryers (new DualZone); (6) Stanley vs Owala; (7) Oral-B vs Sonicare; (8) New Year home gym kit; (9) massage guns; (10) espresso machines (Sage Bambino vs Dedica, Vertuo Pop vs Next); plus Switch 2 vs Switch OLED and last-minute kids' gifts.
- **Shipped 13 new pages, 12 evergreen** (tools/new_pages_1214b.py, live {{p:ASIN}} tokens, share images): ipad-accessories-uk, kindle-accessories-uk, kindle-vs-kindle-colorsoft-uk, oral-b-vs-philips-sonicare-uk, ninja-vs-cosori-air-fryer-uk, ninja-crispi-deals-uk, stanley-vs-owala-uk, home-gym-equipment-deals-uk, massage-gun-deals-uk, sage-bambino-vs-delonghi-dedica-uk, nespresso-vertuo-pop-vs-next-uk, nintendo-switch-2-vs-switch-oled-uk, last-minute-christmas-gifts-for-kids-uk. 25 links from related guides (tools/link_new_1214b.py).
- **ChatGPT queue rebuilt (2):** gaming-monitor-deals-uk (6 search-link cards → 7 Amazon ASIN cards, Dell SE2726HG £89.25 / LG UltraGear 32GS60QC £179 lead) and bean-to-cup-coffee-machine-deals-uk (11 search-link cards with Black Friday copy → 11 Amazon ASIN cards, De'Longhi Magnifica S £239.99 / Evo Next £379 lead), short answer + 3 ChatGPT-style FAQs (tools/rebuild_chatgpt_1214.py). Queue next: gifts-for-gamers, tech-gifts-under-50, smart-home-gifts.
- **Fixed:** this morning's generator (new_pages_1214.py) reused `T` for tags again, so 13 pages (14 Dec + 13 Dec morning) had card notes ending "('tech',)"/"('beauty',)"/"('christmas',)": replaced with the normal refresh note. Tonight's generator names tag tuples TECH/HOME/etc. **Morning runs: copy new_pages_1214b.py, not 1214.py.**
- **Rejected:** iPad A16 £409.97 (above RRP; not used as a card), Kindle Paperwhite 2024 £199.99 and Paperwhite Signature (two keys disagree: £139.99 vs £229.99), AOC Agon Pro (last priced 10 Dec), Blink Outdoor 4 bundles at £24.99 (implausible vs £64.98 for the same bundle), LEGO Minas Tirith £492.99 (above RRP), Oral-B Pro 3 3500 £98.99 (well above usual price).
- **Tracking:** +127 queries in data/track.json (1,816 total) plus every ASIN card in tonight's 15 pages (auto-tracked). Price pages in dist: 1,840 → ~160 more needed by 24 Dec: on course.
- **Price bot note:** only 335 of 2,726 price entries were refreshed today (the 08:32 run); the scheduled crons are firing ~15h late (13 Dec runs at 19:54 and 22:20 UTC). So most cards and "checked" lines show 13 Dec until tonight's run lands. Dispatched a prices run after tonight's push.
- **Bing list for the morning run:** /guides/{ipad-accessories-uk, kindle-accessories-uk, kindle-vs-kindle-colorsoft-uk, oral-b-vs-philips-sonicare-uk, ninja-vs-cosori-air-fryer-uk, ninja-crispi-deals-uk, stanley-vs-owala-uk, home-gym-equipment-deals-uk, massage-gun-deals-uk, sage-bambino-vs-delonghi-dedica-uk, nespresso-vertuo-pop-vs-next-uk, nintendo-switch-2-vs-switch-oled-uk, last-minute-christmas-gifts-for-kids-uk, gaming-monitor-deals-uk, bean-to-cup-coffee-machine-deals-uk}/. GSC indexing: Switch 2 vs OLED, Ninja vs Cosori, Kindle vs Colorsoft, home gym, last-minute kids.
- **Judge by:** /src/chatgpt/ visits/day (~237 on 14 Dec; 500 by 12 Dec missed; 1,000 by 24 Dec) and Amazon clicks/visit ≥35% (0.47). Tonight's pages: 3-day rule after their Bing submission (18 Dec). With ChatGPT's ~7-day pick-up lag, tonight's evergreen pages are aimed at 21 Dec onwards and the January dip, not Christmas.
- **3 new ideas (IDEAS PIPELINE):** (1) running-cost lines ("Vertuo pods ~Xp each", "iO heads £X each") from tracked refill packs on coffee/toothbrush/air-fryer pages — the "is it expensive to run" answer ChatGPT quotes; (2) "January price-drop watch" auto page from 27 Dec (tracked products below their Christmas-week price); (3) trend feed for browserless runs: an 18:00 Action writing Google UK autocomplete for our seeds to data/trends.json (6 of the last 7 evening runs had no browser).

## 15 Dec 2026: morning mirror
- **Evening run 14 Dec:** succeeded (13 pages, 12 evergreen; fixed my 14 Dec generator's tag bug). Other commits since yesterday: price bot ×3, 14 Dec reel log, Christmas live update. Nothing moved Amazon down the page.
- **Numbers:** Cloudflare 24h 698 visits incl. a China bot (333 visits); real ≈ 365 (UK 351), /src/chatgpt/ 344 page views. Amazon Mon 14 Dec: 145 clicks (+44%), 34 ordered, +£22.61 (£0.16/click: Monday orders not yet dispatched). MTD £247.22 / 244 ordered / 1,229 clicks; 30d £459.18 ≈ £107/week. GSC still shows data to 12 Dec only (4 clicks / 122 impressions / pos 62.6).
- **Critical:** first real step up in a week: visits +40%, ChatGPT +45%, clicks +44%. Cause: ipad-deals-uk alone brought 56 visits (ChatGPT now cites it) and the 7 Dec pages matured. Gap to the 24 Dec milestone (600) is now ×1.6, still not on course: needs ~+25/day every day. £/click is the weak lever today (£0.16): one day of dispatch lag, judge on the 3-day average (£0.22).
- **Hot (autocomplete + landers):** (1) iPad vs MacBook / laptop for students; (2) Dyson V15 vs V12 / V8 / Gen5; (3) best electric toothbrush for kids (Oral-B lander 16/day); (4) AirPods accessories; (5) PS5 Pro vs PS5 / Xbox Series X (no console prices from the API: skipped again).
- **Shipped:** 5 evergreen pages (tools/new_pages_1215.py): dyson-v15-vs-v12-vs-v8-uk, best-electric-toothbrush-for-kids-uk, airpods-accessories-uk, ipad-vs-macbook-air-uk, apple-pencil-vs-logitech-crayon-uk; 15 links; +52 tracked (1,868); **Compare box** under the short answer on 27 product pages (build.mjs compareBox: links each lander to its X-vs-Y / accessories / alternatives pages); Bing 20 URLs (5 new + 15 from last night); Google indexing ×10; pin: Dyson V15 vs V12 vs V8.
- **Rejected:** PS5 Pro / PS5 Slim / Xbox Series X/S queries all returned accessories; Xbox Series S at £499.99 (implausible); Dyson Gen5 query returned a filter.
- **3 new ideas:** (1) SHIPPED: Compare box on product landers; (2) console prices by ASIN (?asin=) for PS5 Pro/Slim and Xbox Series X so the PS5 Pro vs PS5 page can ship (top autocomplete); (3) "for students" angle on Apple pages (iPad vs MacBook for students, Prime Student 6 months free) — January term start + Prime Student bounty.

## 15 Dec 2026: evening growth run (20:13)
- **No browser this run** (no Chrome, built-in browser or scripting; snappedupdeals.co.uk/api is also blocked from this session). Prices came from data/amz-prices.json, 14-15 Dec only, asserted in the generator. **Not done:** Google Trends, live autocomplete, Bing AI Performance, Amazon Movers & Shakers, Bing URL submission and GSC indexing. Trend evidence came from web search and the price feed instead.
- **Hottest 10 found:** (1) PS5 shortage (TechRadar UK tracker: no regular stock at any UK shop on 14-15 Dec); (2) Amazon devices sale, widened 14 Dec (Echo Dot Max £119.99 to £59.99, Show 8 £199.99 to £114.99, all Kindle Scribes); (3) MacBook Neo vs Air; (4) Oura / WHOOP / Fitbit Air; (5) Garmin Forerunner 70 vs 165 (the older 165 is the cheaper one); (6) 55 and 65-inch TVs (Ember Mini-LED down £290-£330); (7) LED face masks (21x since 2019, Blue Array); (8) walking pads, +123% (US figure, Rising Trends); (9) heated blankets and throws, +49% (US figure); (10) Dyson/Shark/Tineco floor washers.
- **Shipped 16 new pages, 15 evergreen** (tools/new_pages_1215b.py): ps5-stock-uk, echo-dot-vs-echo-dot-max-uk, macbook-neo-vs-macbook-air-uk, oura-ring-vs-whoop-uk, garmin-forerunner-70-vs-165-vs-265-uk, 55-inch-tv-deals-uk, 65-inch-tv-deals-uk, hair-dryer-deals-uk, power-bank-deals-uk, wet-dry-vacuum-deals-uk, instant-camera-deals-uk, electric-shaver-deals-uk, sunrise-alarm-clock-deals-uk, google-pixel-9a-vs-pixel-10-uk, jbl-flip-7-vs-charge-6-uk, kindle-scribe-vs-scribe-colorsoft-uk. Each has a comparison section of its own above the FAQs (GOOGLE PLAN v2 point 4). 36 links from related guides.
- **Rebuilt 5** (tools/rebuild_chatgpt_1215.py): gifts-for-gamers-uk and tech-gifts-under-50-uk from the queue, plus three pages that were wrong: ps5-black-friday-deals-2026 (still led with a £559.99 bundle that is out of stock and was last £609.99), echo-show-deals-uk (said the Show 11 was cheaper than the Show 8), fire-tv-stick-deals-uk (soundbar was "full price"; search-link cards replaced).
- **Rejected:** PS5 console queries (wall brackets, faceplates, a renewed Slim Digital at £699.99); LED masks (last priced 13 Dec); Braun Series 7 "was £204.99" and Clean+Wash Hygiene "lowest £259" (git history shows no such price on those ASINs).
- **Tracking:** +170 queries (2,038 total) plus tonight's cards. Price pages in dist: about 1,970, so the 2,000 target should be passed on the next price run.
- **Bing list for the next browser run (21):** /guides/ + the 16 slugs above + gifts-for-gamers-uk, tech-gifts-under-50-uk, ps5-black-friday-deals-2026, echo-show-deals-uk, fire-tv-stick-deals-uk. GSC indexing first: ps5-stock-uk, echo-dot-vs-echo-dot-max-uk, macbook-neo-vs-macbook-air-uk, 55-inch-tv-deals-uk, garmin-forerunner-70-vs-165-vs-265-uk.
- **Judge by:** /src/chatgpt/ visits/day (344 page views in the morning mirror; not re-measured tonight; 500 by 12 Dec missed, 1,000 by 24 Dec) and Amazon clicks/visit >=35%. 3-day rule runs from the Bing submission date.
- **3 new ideas (IDEAS PIPELINE):** (1) TV size pages for 43/50/75 inch; (2) store the ASIN with each day's price so "was" and "lowest" claims can't mix two products; (3) LED face mask comparison page.

## 16 Dec 2026: morning mirror
- **Evening run 15 Dec:** succeeded (16 pages, 15 evergreen, +170 tracked) but had no browser, so its Bing/GSC list was done this morning. Other commits since yesterday: price bot ×2, evening reel log, Christmas live update. Nothing moved Amazon down the page.
- **Numbers:** Cloudflare 24h (bots excluded) 596 visits incl. China 94; real ≈ 502 (UK 477). Amazon Tue 15 Dec: 197 clicks, 34 ordered, +£43.71 (£0.22/click). MTD £290.93 / 278 ordered / 1,426 clicks; 30d £499.89 ≈ £117/week. GSC 7d (to 14 Dec): 4 clicks / 100 impressions / pos 59.1.
- **Critical:** second big day running (+38% visits, +36% clicks); the 24 Dec gap is now ×1.2 (needs ~+15/day). But £/week is still only ~£117 run-rate on 30 days and ~£180 on today's pace: far from £1,000. Clicks/visit has sat at 0.39-0.40 for 3 days, so per the 3-day rule that lever needs a different approach: the Compare box sends people to more of our pages, not to Amazon. Checked: every guide, -vs- pages included, already has the 'Our top picks' box, so another button isn't the fix. Next approach: a linked 'See it on Amazon' inside the Short answer sentence on the top 10 landers (the first thing a ChatGPT visitor reads). Google is still ~0 and not moving; ChatGPT is carrying everything.
- **Hot (landers + autocomplete):** (1) iPad for students/kids/drawing; (2) best Pokémon packs/sets to buy right now; (3) Fire TV Stick vs Roku / Google TV Streamer / Apple TV; (4) AirPods 4 vs 5 / vs 4 ANC; (5) PS5 stock (evening page live). 3-day rule: fire-tv-stick-hd-vs-4k-vs-4k-max-uk (13 Dec) is now a top-5 lander; ipad-vs-ipad-air etc. feed via Compare box.
- **Shipped:** 5 evergreen pages (tools/new_pages_1216.py): best-pokemon-packs-to-buy-uk, pokemon-etb-vs-booster-bundle-uk, fire-tv-stick-vs-google-tv-streamer-uk, airpods-4-vs-airpods-5-uk, best-ipad-for-students-uk; 14 links; Compare box now also lists best- pages and aliases Pokémon/AirPods Pro landers (32 pages); +56 tracked (2,089); Bing 29; Google indexing ×10; pin: best Pokémon packs.
- **Rejected:** Apple TV 4K (only a remote priced); iPad mini A17 Pro listing (Renewed); Pokémon Center ETB at £130.99 (reseller price).
- **3 new ideas:** (1) linked Amazon pick inside the Short answer on the top 10 landers (lever: clicks/visit, stuck 3 days); (2) Fire TV Stick vs Apple TV page once an Apple TV 4K price appears; (3) 'amazon student prime deals' is a live GSC query: add a Prime Student section to the student pages and a dedicated 'Prime Student UK' explainer.

## 16 Dec 2026: WEEKLY GROWTH RUN (Wednesday)

### What's not working (critical review)
- **Off track, though the trend is finally real.** 9-15 Dec: £189.45, 916 Amazon clicks, 191 ordered (2-8 Dec: about £92 and 430 clicks). That's **19% of £1,000/week**, up from about 9%. Real visits 201 → 502 a day. It's Christmas demand through one source (ChatGPT, ~90%), so it proves the pages get cited, not that January holds.
- **Against the targets:** 29 Nov/4 Dec targets of 300 visits by 6 Dec and 100 clicks/day were hit late (11 Dec and 9 Dec). 500 ChatGPT visits/day by 12 Dec: missed, about reached on 16 Dec. 24 Dec milestone (600 visits, 0.55 clicks/visit, £0.30/click = £99/day): visits at 84%, clicks/visit at 71%, £/click at about 70%. So today is about £44/day, 44% of that milestone.
- **The old plan's maths was flattering.** 1,200 visits/day only makes £1,000/week if clicks/visit goes from 0.39 to 0.60. At today's rates it takes ~1,770.
- **Google is still nothing:** 4 clicks, 100 impressions, position 59 in 7 days. Near-page-1 work has no fresh query list (no Search Console access in this run), so pages were picked from the 1-14 Dec notes.
- **Bounties: £7.50 in 30 days** while Audible pays £20 a sign-up. Found a likely cause (leak 1).
- **I corrected two things our own log got wrong:** the 16 Dec mirror said every guide already had a top-picks box (39 didn't, including a top-5 lander), and the 9 Dec fix left "lowest we've tracked" false on hundreds of price pages.
- **Last week's experiments:** live prices in text: clicks/visit 0.39 vs the 0.35 bar, so it passes, but several changes landed together and it can't be credited alone. Homepage lowest-price strip: clicks/day passed 75 (197), but nothing shows the strip did it. **Can't be measured; stop counting it as a win.** Last-minute gifts page: not seen among the landing pages noted by 16 Dec; final check 18 Dec.
- **Kill list:** 0-impressions-after-21-days still can't be applied without Search Console in this run. Applied it to what we can judge: 11 expired pages with no earning link archived.

### Leaks fixed this run
1. **Sign-up buttons could be swapped for random products.** The live-price script searched Amazon for the *name* of every Amazon card, including Audible, Prime and Kindle Unlimited sign-ups. "Audible Standard" matched a carbon monoxide detector and the script then replaced the button's link. Those cards are now left alone, in the page script and in the price bot. The Audible offer ends tomorrow, so most of its value is gone; Prime and KU benefit from here on.
2. **431 search-link cards now open the product page,** where the listing clearly matches the card. Before, "See deal", the top-picks box and the sticky bar dropped people on an Amazon results page.
3. **37 guides got a top-picks box** (it needed 4+ products; now 2+): Fire TV HD vs 4K, AirTag, Apple Pencil, Quest 3S, Ninja Creami and Slushi…
4. **Wrong product, wrong price:** 34 cards were tracking a different item (Pixel Watch 5 → a £15 case, Kindle Scribe → Scribe Colorsoft, Sonos Ace → Ace Ultra). They keep their own link and a dated price. The 0.4x guard also hid real cuts: Fire TV Stick HD showed £59.99 with a "checked" tick while Amazon was £19.99.
5. **#1 page (iPad, 81 visits/day) said £399 "checked" while Amazon was £409.97,** and sent iPad mini buyers to a Renewed listing without saying so. Cards now show the exact price; Renewed listings say Renewed and rank last.
6. **False "lowest we've tracked":** search keys change product over time, so price history mixed items. History rows now carry the product ID (20,080 rows backfilled from git). 384 products' lowest and 346 products' highest were wrong.
7. **November copy on 54 guides** ("runs until 30 November", "this weekend", "£247 at Amazon" under a £268 card) removed or rewritten; prices we couldn't re-check are dated on the card.
8. **Winter pages led with shops that pay us nothing** (Argos, Dunelm, Very): heaters, heated airers, dehumidifiers, electric blankets, hampers, Shark vs Dyson now lead with Amazon at today's prices. The Pokémon ETB page had no products at all, though Pokémon is our #2 landing topic: 5 added.
9. **186 browser titles over 70 characters** cut to 65 or fewer at a natural break.
10. **Offers that expire now take themselves down:** Audible pages switch to the free trial on 18 Dec.

### Search work
- **Rebuilt for exact searches:** ipad-deals-uk, airpods-pro-deals-uk, pokemon-elite-trainer-box-deals-uk, shark-vs-dyson-cordless, cheapest-heater-to-run-uk, heated-clothes-airer-deals-uk, dehumidifier-deals-uk, electric-blanket-deals-uk, christmas-hampers-2026 (our best Google page in November, now with last order dates and a make-your-own section), when-is-black-friday / when-is-cyber-monday (now answer with the 2027 dates), audible-free-trial-deals-uk.
- **7 new pages:** cheapest-way-to-keep-warm-uk (Ofgem cap +26% on 1 January), what-to-buy-with-amazon-gift-card-uk, new-kindle-what-to-do-first-uk, boxing-day-tv-deals-uk, boxing-day-apple-deals-uk, boxing-day-vacuum-deals-uk, boxing-day-lego-deals-uk. The Boxing Day pages list each product's real price range since 7 December, which no other site can copy. 41 links from related guides; +45 tracked products.
- **For the next browser run, Bing and GSC first:** the 7 new slugs, then ipad-deals-uk, pokemon-elite-trainer-box-deals-uk, airpods-pro-deals-uk, cheapest-heater-to-run-uk, heated-clothes-airer-deals-uk, dehumidifier-deals-uk, electric-blanket-deals-uk, shark-vs-dyson-cordless, christmas-hampers-2026, audible-free-trial-deals-uk.
- **Not done:** Search Console, Bing and Cloudflare reads; indexing requests; PS5 stock refresh (TechRadar's tracker had nothing newer than our 15 Dec list).

### Experiments shipped
1. **Every step ends on the product (clicks/visit, stuck at 0.39).** In every guide's short answer, the price itself is now the Amazon link, on top of fixes 2 and 3. Why: ChatGPT visitors read the first paragraph. Judge: clicks/visit on 19-22 Dec against 0.39-0.40 on 14-16 Dec. **0.47+ = keep; under 0.42 = it didn't work**, and the next test is the top of the phone screen (300px of bars before the headline).
2. **Automatic 25 December switch.** Homepage, footer, Prime ad and gift pages change to Boxing Day, January sales, gift cards and keeping warm by date, with no run needed. Judge: visits on 27-31 Dec against 20-24 Dec. **A drop under 40% = it worked;** and at least 2 of the 7 new pages among the top 20 landing paths by 30 Dec.

### Ideas for next week
1. **One running-cost page a day from 27 Dec** (air fryer vs oven, tumble dryer vs heated airer, electric shower, slow cooker), all at the January rate, all linking to the keep-warm page.
2. **"Boxing Day price check" auto page on 26 Dec:** today's price vs each product's December range, sorted by real saving. It's also the data study for journalists in OUTREACH.md.
3. **Shrink the phone header** (ticker, search and Prime strip take the first 300px) if experiment 1 misses its bar.


## 16 Dec 2026: evening growth run (20:13)
- **No browser this run** (no Chrome, built-in browser or page scripting; snappedupdeals.co.uk is blocked from this session). Prices came from data/amz-prices.json dated 16 Dec only, asserted in the generator. **Not done:** Google Trends, live autocomplete, Bing AI Performance, Amazon Movers & Shakers, Bing URL submission, GSC indexing, Cloudflare/Associates numbers. Trend evidence came from web search and our own price feed.
- **Hottest 10 found:** (1) PS5 stock: Currys and EE restocked 15 Dec, EE Pro bundle £1,279.99 on 16 Dec (GamesRadar); (2) NeeDoh, +1,710% on last October (Clicky, from Google Trends); (3) GTA 6, about 560k UK searches a month forecast, boxed copy is a code with no disc; (4) Pokémon cards, +50%; (5) Switch 2, +37%; (6) Jellycat, the most searched gift on the same list; (7) LEGO, +11%; (8) LED face masks; (9) Garmin Venu 4 41mm fell £321.20 to £270 today; (10) Mac mini, after the M6 raised the entry price to £899. The Clicky figures are a 2 Nov forecast, not live data.
- **Shipped 15 new pages** (tools/new_pages_1216b.py), none Christmas-only: gta-6-ps5-price-uk, led-face-mask-deals-uk, braun-vs-philips-lumea-ipl-uk, sad-lamp-deals-uk, air-purifier-deals-uk, mini-projector-deals-uk, 43-inch-tv-deals-uk, garmin-venu-3-vs-venu-4-uk, coros-pace-3-vs-pace-4-uk, mac-mini-m4-vs-m6-uk, dji-mini-4k-vs-mini-4-pro-uk, nutribullet-vs-ninja-blender-uk, boxing-day-air-fryer-deals-uk, boxing-day-coffee-machine-deals-uk, boxing-day-headphones-deals-uk. Each uses our own price history; 54 links from related guides.
- **Rebuilt 2 from the queue:** oled-tv-deals-uk (two of five cards sent people to LG.com and Currys, which pay nothing) and fitness-tracker-deals-uk (every card was a search link).
- **Tracking:** +137 queries (2,271 total). Price pages built: about 2,235, so the 2,000 target for 24 Dec is passed. The limit is now the price run's 60-minute budget (about 3,500 keys at 1.2s each), so add fewer, better products from here.
- **Rejected:** Jellycat (API prices look like resellers, for example £34 for a small bunny); NeeDoh (nothing tracked yet); Apple TV 4K (returns a remote); Pixel Watch 5 (returns a case); Ray-Ban Meta vs HTC Vive Eagle (not enough checked facts); PS5 consoles (no Amazon price).
- **Bing list for the next browser run (18):** /guides/ + the 15 slugs above + oled-tv-deals-uk, fitness-tracker-deals-uk, plus the 7 slugs from this morning's weekly run if not yet sent. GSC first: gta-6-ps5-price-uk, garmin-venu-3-vs-venu-4-uk, mac-mini-m4-vs-m6-uk, led-face-mask-deals-uk, 43-inch-tv-deals-uk. IndexNow pings Bing for changed pages on push.
- **Judge by:** /src/chatgpt/ visits/day (1,000 by 24 Dec) and Amazon clicks/visit >=35%. Neither was measured tonight. 3-day rule runs from the Bing submission date.
- **3 new ideas (IDEAS PIPELINE):** (1) NeeDoh price and stock page; (2) a self-refreshing "wait, it was cheaper" page; (3) card verdicts that follow the price, needed before 24 Dec because tonight's "Wait" cards would go stale in the sales.

## 17 Dec 2026: morning mirror
- **Evening run 16 Dec:** succeeded (15 evergreen pages, 2 rebuilds) but again had no browser; its Bing/GSC list was done this morning. The weekly growth run (16 Dec 11:51) fixed big click leaks: 431 search-link cards now open product pages, top-picks on 37 more guides, linked prices in the short answer, false 'lowest tracked' labels. It also corrected my 16 Dec claim that every guide had top-picks (39 didn't). Nothing moved Amazon down the page.
- **Numbers:** Cloudflare 24h (bots excluded) 380 visits, China 14; real ≈ 366 (UK 341); /src/chatgpt/ 348 page views. Amazon Wed 16 Dec: 166 clicks, 41 ordered, **+£66.63** (£0.40/click), best day of December. MTD £357.56 / 319 ordered / 1,592 clicks; 30d £566.52 ≈ £132/week. GSC 7d (to 15 Dec): 4 / 95 / pos 58.4.
- **Critical:** visits did NOT grow: ChatGPT page views have been flat at ~345-350 for 3 days, and yesterday's '502' was inflated by ~76 'Unknown browser' visits I didn't exclude. The real 24 Dec gap is ×1.6, not ×1.2. What did move is money per visitor: £66.63 from ~366 visits (£0.18/visit, up from ~£0.06-0.09). That came from the weekly run's click-leak fixes, not from new pages. Lesson: fixing what's already live beats adding pages right now; keep the leak audit daily. Visits lever has stalled 3 days → change approach: stop adding thin product-neighbour pages; instead upgrade the 10 landers ChatGPT already cites (fresh prices, comparison tables, FAQ matching ChatGPT prompts) and widen the price-page/brand-hub internal links into them.
- **Hot (landers + autocomplete):** (1) AirTag holders/keyrings/wallet/battery; (2) Pokémon packs + sleeves/binders/toploaders (best-pokemon-packs-to-buy-uk, a 16 Dec page, is already the #3 lander); (3) iPad for kids/learning; (4) tech gifts under £30/£100; (5) Amazon Prime Student UK (6 months free; prime-student-uk exists).
- **Shipped:** 5 evergreen pages (tools/new_pages_1217.py): airtag-accessories-uk, pokemon-card-accessories-uk, ipad-for-kids-uk, tech-gifts-under-30-uk, tech-gifts-under-100-uk; 13 links; **stale-card sweep** in check.mjs (non-Amazon cards on guides not updated for 7+ days → data/stale-cards.json: 115 cards on 19 guides, mostly out-of-season advent calendars and November pages); +41 tracked (2,312); Bing 31 (5 new + 15 evening + 7 weekly + 2 landers + 2 rebuilds); Google indexing ×10; pin: AirTag accessories.
- **Rejected:** Echo Pop at £72.90 (RRP £44.99; likely a reseller); Echo Show 5 (Certified Refurbished); Duracell CR2032 (bitter-coated cells can fail in AirTags); Pokémon 151 (only Korean packs from a reseller).
- **3 new ideas:** (1) SHIPPED: stale-card sweep; (2) 'Lander upgrade' pass: rebuild the top 10 ChatGPT landers each week with a comparison table and FAQs worded like ChatGPT prompts ('which iPad should I buy for…'); (3) refresh or archive the 19 stale-card guides, starting with treadmill and mattress (evergreen) and archiving advent calendars after 24 Dec.

## 17 Dec 2026: afternoon (owner: "dont slow down… increase ChatGPT volume… moving exponentially")
- **Evidence:** Cloudflare 7 days: all top-10 ChatGPT landers are single-product '<product> deals UK' pages (ipad 208, apple-watch 134, airpods 79, pokemon 75, ps5 56…); none of the -vs-/accessories pages I've been shipping are in the top 15. Bing AI Performance: Copilot citations 170 in Nov, zero since 2 Dec.
- **Change:** daily review now runs THREE TRACKS (STRATEGY.md top). Track 1 action today: scale the winning format model by model.
- **Shipped:** 10 model-level deals pages (tools/new_pages_1217b.py): ipad-air-deals-uk, ipad-pro-deals-uk, macbook-air-deals-uk, macbook-neo-deals-uk, macbook-pro-deals-uk, mac-mini-deals-uk, airpods-4-deals-uk, airpods-max-deals-uk, kindle-paperwhite-deals-uk, apple-watch-se-3-deals-uk; 29 links from parent deals pages and comparisons.
- **Rejected:** Apple Watch Ultra 3 at £430 (implausible), iPad mini A17 Pro (Renewed), iPad Air M3 at £1,048 (reseller), Sony WH-1000XM6 (no dated price).

## 17 Dec 2026: late afternoon (owner: "its all about volume… 1,2,7 sound good and yes do all the pinterest in bulk")
- **1. Format at scale:** tools/model_pages.py — 51 product-family deals pages (Ninja air fryers, Samsung/LG/Hisense/TCL/Sony TVs, Sony WH-1000XM, Ring, Blink, eufy, De'Longhi, Nespresso, Sonicare, Hue, Garmin Forerunner/Venu, DJI, ghd, Remington, BaByliss, Braun, Sonos, LEGO Icons/Disney/DUPLO/Friends/Marvel…), only where ≥3 new, freshly priced Amazon products exist (accessories, Renewed, outliers removed), + product-deals-uk A–Z index + footer link + 75 links from parent guides. Re-runnable daily as tracking grows.
- **2. Other AI assistants / Copilot:** cause found. Copilot citations (170 in Nov) were all Black Friday grounding queries; they ended with BF. Bigger issue: Bing has only **61 URLs indexed** (Site Explorer), 2 backlinks, and our #1 ChatGPT lander ipad-deals-uk is 'Discovered but not crawled'. So ChatGPT's traffic comes from OpenAI's own crawler, not Bing; Bing/Google won't crawl deeply until we have backlinks. Requested Bing indexing for ipad-deals-uk; submitted 52 new pages.
- **7. Seasonal early:** Valentine's 2027 pages (for her, for him, under £30); January sales + Boxing Day pages already live.
- **Pinterest at volume:** 86 pins rendered (static/pins/), CSV bulk upload accepted, scheduled ~15/day 18–23 Dec across 'Best Tech Deals UK' and 'Christmas Gift Ideas UK 2026'. tools/pin_bulk.py builds the next batch.
- **Pinterest:** website claimed (meta tag p:domain_verify, verified 17 Dec). RSS feed built at /pins.xml (60 newest guides not already pinned) but no RSS option appears on the account even after claiming → weekly CSV batches instead (batch 2 scheduled 22 Dec via send_later).
- **Links (Track 2):** owner signed in to Qwoted (free: 7 pitch credits). Profile topics set (Business & Industry Trends, Technology, Lifestyle; company Snapped Up). Two pitches drafted for owner approval: Tom's Guide 'using ChatGPT to save money' (DA 89, deadline 18 Dec 21:09) and Reach PLC 'returning Christmas presents without a receipt' (DA 58, deadline 24 Dec). Featured.com blocked by the Chrome extension's site permissions.

## 17 Dec 2026: evening growth run (no browser, no live price API)
- **Not done:** no browser in this session, so no Bing submission, no Google indexing, no Cloudflare or Bing AI Performance figures, no Google autocomplete. The shell can't reach the site's /api/amz either, so every price comes from data/amz-prices.json dated 16-17 Dec. Nothing tonight has been measured.
- **Families added (47):** acer-laptop-deals-uk, amazon-echo-deals-uk, asus-laptop-deals-uk, barbie-deals-uk, bose-headphones-deals-uk, brio-deals-uk, chromebook-deals-uk, coros-deals-uk, cosori-air-fryer-deals-uk, dreame-deals-uk, fisher-price-deals-uk, instant-pot-deals-uk, instax-mini-camera-deals-uk, jbl-headphones-deals-uk, kobo-deals-uk, le-creuset-casserole-deals-uk, lenovo-laptop-deals-uk, lenovo-tablet-deals-uk, lg-ultragear-monitor-deals-uk, marshall-deals-uk, melissa-and-doug-deals-uk, microsoft-surface-deals-uk, molton-brown-deals-uk, nextbase-dash-cam-deals-uk, nothing-ear-and-headphone-deals-uk, nutribullet-deals-uk, play-doh-deals-uk, playmobil-deals-uk, polaroid-camera-deals-uk, razer-deals-uk, roborock-deals-uk, russell-hobbs-deals-uk, sage-coffee-machine-deals-uk, samsung-ssd-deals-uk, shokz-deals-uk, silentnight-heated-throw-and-blanket-deals-uk, steelseries-deals-uk, super-mario-switch-games-deals-uk, sylvanian-families-deals-uk, tapo-deals-uk, theragun-deals-uk, tineco-deals-uk, tower-air-fryer-deals-uk, ugreen-deals-uk, whoop-deals-uk, yankee-candle-deals-uk, yeti-deals-uk. The generator now owns 98 pages. Product lists were read one by one: funko-pop dropped (titles can't tell characters apart), bluey and peppa dropped (hand-written guides exist), oura-ring waiting on a third product.
- **Hand-built (13, tools/new_pages_1217e.py):** nintendo-switch-2-console-deals-uk, ray-ban-meta-deals-uk, apple-watch-series-11-deals-uk, airpods-5-deals-uk, shark-cryoglow-deals-uk, remarkable-tablet-deals-uk, owala-freesip-deals-uk, yoto-player-deals-uk, echo-dot-max-deals-uk, suri-toothbrush-deals-uk, fitbit-charge-6-deals-uk, bose-quietcomfort-ultra-deals-uk, dji-neo-deals-uk. 31 links from parent pages, 62 more from parents to families.
- **Landers refreshed (4, slugs unchanged):** apple-watch-deals-uk (the #2 ChatGPT lander: its copy still said Series 11 £319 and "checked 16 November", while Amazon is £269), oral-b-black-friday-deals-2026 (copy contradicted its own cards), airtag-deals-uk (date frozen at 7 Dec), nintendo-switch-2-black-friday-deals-2026. Apple Watch and Oral-B now have comparison tables; build.mjs can now print them.
- **Price fix, whole site:** a product could be priced twice a day, by ID and by search, and cards showed the ID price even when it was older (Ninja Crispi £109.99 shown, £100.75 read later). The newest reading now wins, and new pages show a checked price on day one.
- **Generator:** names no longer stop at the brand ("Barbie", "Polaroid") or split "10,000mAh"; each line shows our own price range; original publish dates are kept.
- **Hot models (TechRadar and Tom's Guide UK Amazon round-ups, 11 Dec, plus our own price moves; not search demand):** (1) Shark CryoGlow £299.99 to £239.99 on 17 Dec; (2) Echo Dot Max, about half price since 14 Dec; (3) Apple Watch Series 11 £319 to £269; (4) Switch 2, where the Mario Kart bundle rose from £439 to £449.95 and now saves almost nothing; (5) Fitbit Charge 6 £74; (6) SURI; (7) reMarkable 2 £399; (8) Bose QC Ultra; (9) Shokz OpenRun Pro 2; (10) Galaxy Buds 4 Pro, not priced yet.
- **Tracking:** +57 queries. The run had grown to 3,787 keys, over the 3,500 limit. New tools/prune_track.py dropped 495 repeat queries and 72 that never returned a price; now about 3,465. Run it after every batch of pages.
- **Rejected:** Apple Watch Ultra 3 £430 (implausible), Echo Pop £72.90 (reseller), Lenovo Legion 5 £2,034.86 (reseller), Acer Aspire 5 11th gen £230.58 (too old or not new), Jellycat (reseller prices), Meta Quest 3 £940 (reseller).
- **Judge by:** /src/chatgpt/ page views/day (17 Dec ~350) and Amazon clicks/visit. Check on 24 Dec which of the 60 new pages have become landers, then clone those.
- **3 new ideas (IDEAS PIPELINE):** stale-copy check on landers; "new at this price" block; under-£X pages from families.
- **BING LIST for the morning run (new pages first, then refreshed; 65 URLs):**
  - https://snappedupdeals.co.uk/guides/nintendo-switch-2-console-deals-uk/
  - https://snappedupdeals.co.uk/guides/ray-ban-meta-deals-uk/
  - https://snappedupdeals.co.uk/guides/apple-watch-series-11-deals-uk/
  - https://snappedupdeals.co.uk/guides/airpods-5-deals-uk/
  - https://snappedupdeals.co.uk/guides/shark-cryoglow-deals-uk/
  - https://snappedupdeals.co.uk/guides/remarkable-tablet-deals-uk/
  - https://snappedupdeals.co.uk/guides/owala-freesip-deals-uk/
  - https://snappedupdeals.co.uk/guides/yoto-player-deals-uk/
  - https://snappedupdeals.co.uk/guides/echo-dot-max-deals-uk/
  - https://snappedupdeals.co.uk/guides/suri-toothbrush-deals-uk/
  - https://snappedupdeals.co.uk/guides/fitbit-charge-6-deals-uk/
  - https://snappedupdeals.co.uk/guides/bose-quietcomfort-ultra-deals-uk/
  - https://snappedupdeals.co.uk/guides/dji-neo-deals-uk/
  - https://snappedupdeals.co.uk/guides/apple-watch-deals-uk/
  - https://snappedupdeals.co.uk/guides/oral-b-black-friday-deals-2026/
  - https://snappedupdeals.co.uk/guides/airtag-deals-uk/
  - https://snappedupdeals.co.uk/guides/nintendo-switch-2-black-friday-deals-2026/
  - https://snappedupdeals.co.uk/guides/acer-laptop-deals-uk/
  - https://snappedupdeals.co.uk/guides/amazon-echo-deals-uk/
  - https://snappedupdeals.co.uk/guides/asus-laptop-deals-uk/
  - https://snappedupdeals.co.uk/guides/barbie-deals-uk/
  - https://snappedupdeals.co.uk/guides/bose-headphones-deals-uk/
  - https://snappedupdeals.co.uk/guides/brio-deals-uk/
  - https://snappedupdeals.co.uk/guides/chromebook-deals-uk/
  - https://snappedupdeals.co.uk/guides/coros-deals-uk/
  - https://snappedupdeals.co.uk/guides/cosori-air-fryer-deals-uk/
  - https://snappedupdeals.co.uk/guides/dreame-deals-uk/
  - https://snappedupdeals.co.uk/guides/fisher-price-deals-uk/
  - https://snappedupdeals.co.uk/guides/instant-pot-deals-uk/
  - https://snappedupdeals.co.uk/guides/instax-mini-camera-deals-uk/
  - https://snappedupdeals.co.uk/guides/jbl-headphones-deals-uk/
  - https://snappedupdeals.co.uk/guides/kobo-deals-uk/
  - https://snappedupdeals.co.uk/guides/le-creuset-casserole-deals-uk/
  - https://snappedupdeals.co.uk/guides/lenovo-laptop-deals-uk/
  - https://snappedupdeals.co.uk/guides/lenovo-tablet-deals-uk/
  - https://snappedupdeals.co.uk/guides/lg-ultragear-monitor-deals-uk/
  - https://snappedupdeals.co.uk/guides/marshall-deals-uk/
  - https://snappedupdeals.co.uk/guides/melissa-and-doug-deals-uk/
  - https://snappedupdeals.co.uk/guides/microsoft-surface-deals-uk/
  - https://snappedupdeals.co.uk/guides/molton-brown-deals-uk/
  - https://snappedupdeals.co.uk/guides/nextbase-dash-cam-deals-uk/
  - https://snappedupdeals.co.uk/guides/nothing-ear-and-headphone-deals-uk/
  - https://snappedupdeals.co.uk/guides/nutribullet-deals-uk/
  - https://snappedupdeals.co.uk/guides/play-doh-deals-uk/
  - https://snappedupdeals.co.uk/guides/playmobil-deals-uk/
  - https://snappedupdeals.co.uk/guides/polaroid-camera-deals-uk/
  - https://snappedupdeals.co.uk/guides/razer-deals-uk/
  - https://snappedupdeals.co.uk/guides/roborock-deals-uk/
  - https://snappedupdeals.co.uk/guides/russell-hobbs-deals-uk/
  - https://snappedupdeals.co.uk/guides/sage-coffee-machine-deals-uk/
  - https://snappedupdeals.co.uk/guides/samsung-ssd-deals-uk/
  - https://snappedupdeals.co.uk/guides/shokz-deals-uk/
  - https://snappedupdeals.co.uk/guides/silentnight-heated-throw-and-blanket-deals-uk/
  - https://snappedupdeals.co.uk/guides/steelseries-deals-uk/
  - https://snappedupdeals.co.uk/guides/super-mario-switch-games-deals-uk/
  - https://snappedupdeals.co.uk/guides/sylvanian-families-deals-uk/
  - https://snappedupdeals.co.uk/guides/tapo-deals-uk/
  - https://snappedupdeals.co.uk/guides/theragun-deals-uk/
  - https://snappedupdeals.co.uk/guides/tineco-deals-uk/
  - https://snappedupdeals.co.uk/guides/tower-air-fryer-deals-uk/
  - https://snappedupdeals.co.uk/guides/ugreen-deals-uk/
  - https://snappedupdeals.co.uk/guides/whoop-deals-uk/
  - https://snappedupdeals.co.uk/guides/yankee-candle-deals-uk/
  - https://snappedupdeals.co.uk/guides/yeti-deals-uk/
  - https://snappedupdeals.co.uk/guides/product-deals-uk/
- **GOOGLE INDEXING for the morning run (5):** shark-cryoglow-deals-uk, apple-watch-series-11-deals-uk, airpods-5-deals-uk, nintendo-switch-2-console-deals-uk, echo-dot-max-deals-uk.

## 18 Dec 2026: morning mirror (three tracks)
- **Numbers:** Thu 17 Dec +£27.94, 124 clicks, 64 ordered (record orders, lowest £/click this week). MTD £385.50. 30d ≈ £140/week. Real visits ≈ 270; /src/chatgpt/ 233 (-31% vs 348).
- **ChatGPT (Track 1):** the drop looks seasonal (delivery cut-offs) plus stale Black Friday titles, not a fault. Response = more of what works: 18 new model-level pages (Galaxy S26/S26 Ultra, Buds4 Pro, Sony WH-1000XM6/XM5, WF-1000XM5, Kindle Scribe Colorsoft, Echo Spot, Echo Show 5, Forerunner 165/265/970, Ring Battery Doorbell, Fire TV Stick 4K Max, Fire TV Cube, Shokz OpenRun Pro 2, Beats Studio Pro, Powerbeats Pro 2) + 46 links. Live price + checked date in the title of iPad, AirPods Pro and Quest 3S landers (ChatGPT favours visibly fresh pages).
- **Rejected API matches:** Tab S11 (Renewed), Tab S10 FE (import), iPhone 17/17 Pro (Renewed / "SIM Global"), Pixel 10/10 Pro (implausibly low vs RRP), Quest 3 512GB £940 (reseller), old Fire TV 4K Max listing £99.99, Xbox query → a stand.
- **Google + AI (Track 2):** GSC 7d 4 clicks / 79 impressions / pos 52.2; only 48 pages indexed, 1,939 not indexed. 10 indexing requests (new model pages). Bing 83 URLs (65 from last night + 18 today). Backlinks remain the only real fix (Qwoted Reach PLC pitch scheduled 09:20).
- **Everywhere else (Track 3):** Pinterest bulk batch 1 (86 pins, 18-23 Dec) is publishing; judge on 7 Jan. +20 tracked products for next model pages (Galaxy Watch8, Z Flip7/Fold7, Sony ULT Wear, Fenix 8, Blink, Ring Indoor Cam...).
- **Ideas:** (1) Retitle every Black Friday-named lander that still ranks to a Christmas/Boxing Day title with live price (pokemon-tcg-black-friday-deals-2026, airpods-black-friday, oral-b-black-friday). (2) Boxing Day pages per top model (ipad, airpods, ps5) live from 22 Dec so ChatGPT has them before 26 Dec. (3) A 'last order date for Christmas delivery' block on the top 20 landers, auto-switching to 'arrives after Christmas: here's the Boxing Day price' from 22 Dec.

## 18 Dec 2026: afternoon (owner: "do what you need to do also check emails")
- Emails (bzztelectrical inbox, which receives hello@): Tom's Guide read our Qwoted pitch; Qwoted "confirm your email" never clicked (likely why the account is disabled) → asked owner to click it; Leapsly/Tinggly asked our rate for a placement on when-is-black-friday-2026-uk → drafted a £75 labelled-sponsored (rel=sponsored) reply, awaiting owner's yes; Awin IT-Supplies invite ignored.
- Shipped idea (2) from this morning: 7 Boxing Day model pages (boxing-day-ipad/airpods/kindle/fire-tv-stick/meta-quest/pokemon/dyson-deals-uk), honest "today's price, re-checked through the sale" framing, prices dated 18 Dec; 27 links from parents. Bing: 7 submitted (90/100 today).

## 18 Dec 2026: evening growth run (20:13, no browser)
- **Not done:** no browser in this session (no Chrome, built-in browser or page scripting), and Google autocomplete couldn't be fetched. So no Bing submission (only 10 of today's 100 were left anyway), no GSC indexing, no Cloudflare or Bing AI Performance numbers, no live /api/amz checks. Every price comes from data/amz-prices.json dated 17-18 Dec, and the generator checks the dates. Nothing tonight has been measured.
- **Families added (17, tools/model_pages.py, now 117 pages):** amazon-ember-tv, amazon-alexa-tablet (Amazon's new tablet line), hotel-chocolat, little-live-pets, kitchenaid, smeg, lilo-and-stitch-toys, gabbys-dollhouse-toys, tonies, logitech-g-gaming, dyson-hair-care, meaco-dehumidifier, philips-air-purifier, bissell, elemis, ninja-kettle-and-toaster, xbox-game-pass (all -deals-uk). Each product list read: a Renewed Dyson Corrale (title cut to "(Ren") and a £87 Little Live Pets "value pack" (reseller) excluded by regex. 22 links from parents.
- **Hand-built model pages (8, tools/new_pages_1218e.py):** samsung-galaxy-watch-8, google-pixel-watch-4 (41mm £349 to £290 on 16 Dec), oura-ring-4, ring-indoor-camera, apple-watch-series-12, echo-show-11, kitchenaid-artisan-stand-mixer, nespresso-vertuo-pop (all -deals-uk). 23 links from parent pages.
- **Landers refreshed (2, slugs unchanged):** pokemon-tcg-black-friday-deals-2026 (#4 ChatGPT lander: 3 of 7 cards were search links, copy dated 9 Dec, title still Christmas; now 9 Amazon product cards, ETB/tin prices in the title, "prices to avoid" block for £132 ETB and £64.99 Chaos Rising bundle listings, FAQs worded as ChatGPT questions) and ps5-black-friday-deals-2026 (#6: Hogwarts Legacy and FC 26 cards had no price since 16 Dec; now GTA 6 £62.95 code-in-box, Black Ops 7, Silksong, PS Store card, Portal White; GTA 6 and controller FAQs).
- **Hot (web: Which? trending toys 17 Nov, Retail Times "top 10 gifts Brits are buying" 15 Dec, our own price moves; not live search demand):** (1) tablets and e-readers, the #6 category Brits are buying, so the new Amazon Alexa Tablet 8/11/12 Pro; (2) LEGO Smart Play Star Wars; (3) Pokémon Phantasmal Flames and Pikachu plush; (4) Toy Story 5 Woody; (5) KPop Demon Hunters Rumi doll; (6) Pixel Watch 4 price cut; (7) Blink Mini 2K+ £29.99 to £16.99 today; (8) games consoles (GTA 6 on PS5); (9) hair tech (Dyson hair care); (10) chocolate gifts (Hotel Chocolat).
- **Tracking:** +34 queries (hot products above + variants of the new families: Smeg, KitchenAid, Tonies, Logitech G, Dyson hair, Meaco, Philips purifier, Bissell, ELEMIS, Ninja kettle/toaster, Game Pass). prune_track.py then dropped 166 duplicate queries and 1 dead one: 1,689 queries + 466 IDs, well inside the ~3,500 budget.
- **Rejected:** Galaxy Z Flip 8 £720 / Z Fold 8 £1,219.99 (look like imports), Z Fold7 (Renewed), fenix 8 (Renewed only), Galaxy Watch Ultra 2024 (EU model code), iPhone 17/17 Pro (Renewed "SIM Global"), Dyson V11 £666.59 (implausible), Apple Watch Ultra 3 £430 (implausible), PS5 consoles (no Amazon listing).
- **Judge by:** /src/chatgpt/ page views/day (17 Dec ~350, 18 Dec 233) and Amazon clicks/visit. 3-day rule from the Bing submission date.
- **3 new ideas (IDEAS PIPELINE):**
  1. *ChatGPT:* "<family> under £X" pages generated from the same family data (Dyson hair under £300, Logitech G under £50, Ember TV under £300). They're the next question after "<product> deals UK", and the data is already there.
  2. *Google + AI:* a "price dropped today" page fed by the daily price diff (today's Blink Mini, Pixel Watch 4): new every day, quotable, and something to submit to Bing and GSC each morning.
  3. *Everywhere else:* make Pinterest batch 2 (due 22 Dec) from the 25 new model and family pages: one pin per product line with its live price image.
- **BING LIST for the morning run (new first, then refreshed; 28 URLs):**
  - https://snappedupdeals.co.uk/guides/samsung-galaxy-watch-8-deals-uk/
  - https://snappedupdeals.co.uk/guides/google-pixel-watch-4-deals-uk/
  - https://snappedupdeals.co.uk/guides/oura-ring-4-deals-uk/
  - https://snappedupdeals.co.uk/guides/ring-indoor-camera-deals-uk/
  - https://snappedupdeals.co.uk/guides/apple-watch-series-12-deals-uk/
  - https://snappedupdeals.co.uk/guides/echo-show-11-deals-uk/
  - https://snappedupdeals.co.uk/guides/kitchenaid-artisan-stand-mixer-deals-uk/
  - https://snappedupdeals.co.uk/guides/nespresso-vertuo-pop-deals-uk/
  - https://snappedupdeals.co.uk/guides/amazon-ember-tv-deals-uk/
  - https://snappedupdeals.co.uk/guides/amazon-alexa-tablet-deals-uk/
  - https://snappedupdeals.co.uk/guides/hotel-chocolat-deals-uk/
  - https://snappedupdeals.co.uk/guides/little-live-pets-deals-uk/
  - https://snappedupdeals.co.uk/guides/kitchenaid-deals-uk/
  - https://snappedupdeals.co.uk/guides/smeg-deals-uk/
  - https://snappedupdeals.co.uk/guides/lilo-and-stitch-toys-deals-uk/
  - https://snappedupdeals.co.uk/guides/gabbys-dollhouse-toys-deals-uk/
  - https://snappedupdeals.co.uk/guides/tonies-deals-uk/
  - https://snappedupdeals.co.uk/guides/logitech-g-gaming-deals-uk/
  - https://snappedupdeals.co.uk/guides/dyson-hair-care-deals-uk/
  - https://snappedupdeals.co.uk/guides/meaco-dehumidifier-deals-uk/
  - https://snappedupdeals.co.uk/guides/philips-air-purifier-deals-uk/
  - https://snappedupdeals.co.uk/guides/bissell-deals-uk/
  - https://snappedupdeals.co.uk/guides/elemis-deals-uk/
  - https://snappedupdeals.co.uk/guides/ninja-kettle-and-toaster-deals-uk/
  - https://snappedupdeals.co.uk/guides/xbox-game-pass-deals-uk/
  - https://snappedupdeals.co.uk/guides/pokemon-tcg-black-friday-deals-2026/
  - https://snappedupdeals.co.uk/guides/ps5-black-friday-deals-2026/
  - https://snappedupdeals.co.uk/guides/product-deals-uk/
- **GOOGLE INDEXING for the morning run (5):** pokemon-tcg-black-friday-deals-2026, ps5-black-friday-deals-2026, amazon-alexa-tablet-deals-uk, apple-watch-series-12-deals-uk, echo-show-11-deals-uk.

## 19 Dec 2026 07:55: owner "huge drop in Amazon clicks yesterday, fix it NOW"
- Fri 18 Dec: 63 Amazon clicks (Thu 124, Wed 166) but +£46.08 earned (MTD £431.58, 394 ordered, 1,779 clicks).
- Checked first: Amazon links on all top landers are intact (60–77 tagged links each, tag=snappedup-21) and robots/canonical/noindex are fine. Cloudflare AI Crawl Control shows nothing blocked: OAI-SearchBot crawling +77% week on week, ChatGPT-User 1.76k fetches/7d.
- Cause = fewer ChatGPT visitors: /src/chatgpt/ 348 → 233 → 126 per 24h. Old top landers (ipad, apple-watch, meta-quest, fire-tv-stick) are out of the top 15; new model pages (apple-watch-series-11-deals-uk 16, airpods-4 6) now lead. Seasonal (last week before Christmas) is likely a big part; apple-watch-deals-uk lost traffic with an unchanged title, so title changes aren't the obvious cause.
- FOUND + FIXED: ~1,050 crawler 404s in 7 days, nearly all /price/ pages that vanished when a product's price went stale (>3 days), was pruned from tracking (17 Dec), or its Amazon title changed the slug. Added tools/price_registry.py (data/price-registry.json from git history: 3,244 products, 3,276 slugs), build.mjs now writes 783 "last checked" pages with an Amazon button + 33 301s (_redirects); 0 published price URLs missing. Prices workflow runs the registry after each refresh.
- 08:30 (owner: "be adaptive… research… never go backwards"): Google UK autocomplete research → 7 last-minute intent pages (friends, coworkers, family, mother-in-law, boyfriend, dad who wants nothing, gifts that arrive before Christmas) + 21 links; 14 Pinterest pins (these + Boxing Day pages) scheduled 10:07–23:07 today (upload successful); STRATEGY.md: DAILY DEMAND RESEARCH + drop-alarm diagnosis added to the morning review.

## 19 Dec 2026: morning mirror (three tracks)
- **Numbers:** Fri 18 Dec +£46.08 from 63 clicks, 11 ordered; MTD £431.58; 30d ≈ £149/week. /src/chatgpt/ 126 (-46%).
- **Evening run 18 Dec:** succeeded without a browser (17 families, 8 model pages); its 28 Bing URLs submitted this morning (+7 last-minute = 35, +15 model pages = 50 today).
- **Track 1 ChatGPT:** 15 model pages (kindle, echo-show-8, sony-ult-wear, sony-wh-1000xm4, ultimate-ears-boom-4, sony-ult-field-3, jbl-go-4, ninja-combi, ninja-speedi, ninja-foodi-smartlid, dyson-supersonic, ghd-helios, logitech-mx-master-3s, instax-mini-12, garmin-forerunner-55; all -deals-uk) + 36 links. kindle-deals-uk didn't exist before (huge query).
- **Track 2 Google:** 48 indexed; 1,758 "Discovered - currently not indexed" = Google won't spend crawl on us (low authority + thousands of thin URLs; Googlebot only ~200 hits/7d). Action: last-checked price pages noindex; backlinks remain the real fix. GSC indexing quota hit after 2 requests today.
- **Track 3:** 14 pins today (last-minute + Boxing Day). Qwoted still disabled; support contacted 18 Dec, no reply yet.
- **Ideas:** (1) Google crawl budget: split sitemap so guides are submitted first and price pages only for the top 500 products by clicks; (2) "Order by" helper: one evergreen page "Amazon Christmas delivery: how to check if it arrives in time" linked from every gift guide; (3) post-Christmas "new <device>? best accessories" pages for the top gifts (Kindle, iPad, Switch 2, AirPods) live by 24 Dec.

## 19 Dec 2026: evening growth run (20:13, no browser)
- **Not done:** no browser in this session, so no Bing URL submission, no GSC indexing, no Cloudflare or Bing AI Performance numbers and no live /api/amz checks. Google autocomplete couldn't be fetched either (the fetch needs a permission nobody was there to give). Every price comes from data/amz-prices.json dated 18-19 Dec, and the scripts check the dates.
- **Families added (13, tools/model_pages.py, 129 generated pages now):** funko-pop, paco-rabanne, rainbow-high, lego-ideas, lego-super-mario, le-toy-van, board-game (Asmodee/Mattel: UNO, Dobble, Ticket to Ride), zelda-games, michael-paul-dressing-gown, baileys, sanctuary-spa, apple-magic-keyboard-and-mouse (all -deals-uk); oura-ring-deals-uk also went live (enough products today). ember-mug didn't make it: its 3 listings collapse to 2 names. Fixes: samsung-tv-deals-uk was missing every "Samsung Smart TV ..." listing (now 13 TVs) and a US "65-Inch Class" import is excluded; Switch 2 editions are now labelled "(Switch 2)" so Zelda TotK Switch 1 and Switch 2 cards no longer look identical. Product lists read: Baileys £26 1L reseller listing excluded. 18 parent links.
- **Hand-built model pages (5, tools/new_pages_1219e.py):** nintendo-switch-online (individual £17.99, Family £31.49, codes work on Christmas Day), nintendo-switch-2-controller (Pro and Joy-Con 2 both £54.99 since 14 Dec), jbl-flip-7 (£89.99), pokemon-mega-moonlit-tin (Gengar/Clefable £19.99; warns about the £40.44 marketplace listing), amazon-kids-tablet-8 (£124.99; on Amazon's 2026 top toys list) (all -deals-uk). 17 parent links.
- **Landers refreshed (2, slugs unchanged):** airpods-black-friday-deals-2026 (#3: copy dated 14 Dec with Pro 3 "£189", Royal Mail 18 Dec cut-off passed, Max 2 card on a listing stale since 15 Dec; now AirPods 5 £109, Pro 3 £179, wireless case warning at £129, Powerbeats Pro 2 added, price-history block, FAQs worded as ChatGPT questions; "Christmas" dropped from the title) and fire-tv-stick-deals-uk (#10: **4K Max cut to £59.99 today from £99.99**; now leads the short answer and title; Fire TV Cube added; history block; Christmas-only title replaced).
- **Hot (web: Amazon's top toys list for Christmas 2026 via ChannelX, Retail Times; not live search demand):** Flip 7 With A Vengeance, UNO Liar's, Disney Yuyus, Grogu Action Buddy, Mega Moonlit Tin Gengar, Schleich Horse Club, Amazon Kids Tablet 8, Hot Wheels Brick Shop Miura, LEGO Botanicals Rocking Plants, Playmobil ESA rocket; plus Fire TV Stick 4K Max price cut.
- **Tracking:** +37 queries (the hot 10 + variants of tonight's families + Switch Online Expansion Pack, Joy-Con 2, Charge 6, Kids Tablet 11). prune_track.py dropped 277 duplicate queries: 1,473 queries + 704 IDs (~2,180 keys, inside ~3,500).
- **Rejected:** Phantasmal Flames single booster £14.76 (reseller), Mega Moonlit Gengar "English Edition" £40.44, Pokémon Center ETBs £132.99/£279.99, PlayStation Pulse Elite £141.92/£199.64 and Pulse 3D £185 (above RRP), Schleich Little Horseshoe (jumping £39.99/£99.99), Labubu £169, NeeDoh £33-£125, Quality Street 10×2kg £33.89, EA FC 27 "|English" listings (import style), North Face Nuptse NF0A listings.
- **Judge by:** /src/chatgpt/ page views/day (17 Dec ~350, 18 Dec 126/24h) and Amazon clicks/visit; 3-day rule from the Bing submission date.
- **3 new ideas (IDEAS PIPELINE):**
  1. *ChatGPT:* "Christmas Day setup" pages for the top gifts (new Switch 2: Switch Online + controllers + case; new Kindle; new iPad; new Kids Tablet) live by 24 Dec, linked from the matching deals pages. Tonight's Switch Online and controller pages are the first two.
  2. *Google + AI:* auto-flag big overnight price cuts (like 4K Max £99.99 → £59.99) in the price run and write them into the matching lander's short answer automatically: fresher pages for OAI-SearchBot and a daily reason to resubmit to Bing.
  3. *Everywhere else:* Pinterest batch 2 (due 22 Dec): pins for the 18 family/model pages from 18-19 Dec with the live price on the image, led by Fire TV Stick 4K Max and AirPods.
- **BING LIST for the morning run (new first, then refreshed; 22 URLs):**
  - https://snappedupdeals.co.uk/guides/nintendo-switch-online-deals-uk/
  - https://snappedupdeals.co.uk/guides/nintendo-switch-2-controller-deals-uk/
  - https://snappedupdeals.co.uk/guides/jbl-flip-7-deals-uk/
  - https://snappedupdeals.co.uk/guides/pokemon-mega-moonlit-tin-deals-uk/
  - https://snappedupdeals.co.uk/guides/amazon-kids-tablet-8-deals-uk/
  - https://snappedupdeals.co.uk/guides/funko-pop-deals-uk/
  - https://snappedupdeals.co.uk/guides/paco-rabanne-deals-uk/
  - https://snappedupdeals.co.uk/guides/rainbow-high-deals-uk/
  - https://snappedupdeals.co.uk/guides/lego-ideas-deals-uk/
  - https://snappedupdeals.co.uk/guides/lego-super-mario-deals-uk/
  - https://snappedupdeals.co.uk/guides/le-toy-van-deals-uk/
  - https://snappedupdeals.co.uk/guides/board-game-deals-uk/
  - https://snappedupdeals.co.uk/guides/zelda-games-deals-uk/
  - https://snappedupdeals.co.uk/guides/michael-paul-dressing-gown-deals-uk/
  - https://snappedupdeals.co.uk/guides/baileys-deals-uk/
  - https://snappedupdeals.co.uk/guides/sanctuary-spa-deals-uk/
  - https://snappedupdeals.co.uk/guides/apple-magic-keyboard-and-mouse-deals-uk/
  - https://snappedupdeals.co.uk/guides/oura-ring-deals-uk/
  - https://snappedupdeals.co.uk/guides/airpods-black-friday-deals-2026/
  - https://snappedupdeals.co.uk/guides/fire-tv-stick-deals-uk/
  - https://snappedupdeals.co.uk/guides/samsung-tv-deals-uk/
  - https://snappedupdeals.co.uk/guides/product-deals-uk/
- **GOOGLE INDEXING for the morning run (5):** fire-tv-stick-deals-uk, airpods-black-friday-deals-2026, nintendo-switch-online-deals-uk, nintendo-switch-2-controller-deals-uk, pokemon-mega-moonlit-tin-deals-uk.

## 20 Dec 2026: morning mirror
- Sat 19 Dec £27.84, 66 clicks, 19 ordered; MTD £459.42. /src/chatgpt/ 158 (recovering). Owner: "really aggressive… other AI searches, Google, Bing… £1000 a week by February no excuses".
- Diagnosis: authority is the gate for Google/Bing/Copilot/Gemini/Perplexity (48 + 61 indexed, 2 backlinks). Shipped data-PR study + 7 pitches (OUTREACH.md). IndexNow spam fixed.
- Demand (autocomplete): "christmas eve gifts for kids/adults/teens/men/her", "boxing day deals nintendo switch 2", "boxing day deals vs black friday", "what to buy with amazon gift card". Shipped 5 Christmas Eve pages + Boxing Day Switch 2; 10 model pages; 39 links; 16 pins; +17 tracked.
- Ideas: (1) 27 Dec study "Boxing Day vs early December: real or fake discounts" from our daily data + pitch; (2) "what to buy with a £25/£50/£100 Amazon gift card UK" pages for 25-27 Dec (gift-card balance spend); (3) auto "price dropped today" page fed by the price diff, submitted via IndexNow daily.

## 20 Dec 2026: evening growth run (20:13, no browser)
- **Not done:** no browser in this session, so no Bing URL submission, no GSC indexing, no Cloudflare or Bing AI Performance numbers, no Google autocomplete and no live /api/amz checks. Every price comes from data/amz-prices.json dated 19-20 Dec; the scripts assert the dates.
- **Families added (20, tools/model_pages.py):** tefal-air-fryer, thermos, ferrero-rocher, kodak-instant-camera, micro-scooter, monopoly, crayola, rituals-gift-set, clinique, neom, dimplex, dreamland-electric-blanket, hp-laptop, celebrations-chocolate, iniu-power-bank, toblerone, haribo, instax-film, polar-watch, jlab (all -deals-uk). Disaronno didn't make it (70cl and 1L collapse to one name). Product lists read; excluded: Ferrero Rocher Moments 16 at £21.62 (reseller), multipacks ("pack of"), Wahl Senior Clipper outlier. Jellycat, Schleich and EA FC 26/27 left out on purpose: reseller-inflated or import-style listings. 31 parent links (link_model_pages.py).
- **Hand-built model pages (7, tools/new_pages_1220e.py):** mario-kart-world (game card and download code £59.99; bundle £449.95), astro-bot (£44.95), sennheiser-momentum-4 (£179), bose-soundlink-max (£279), beats-pill (£89), hogwarts-legacy (PS5 £14.50), pokemon-legends-z-a (Switch 2 Edition £39.99) (all -deals-uk). 18 parent links. Rejected: Astro Bot "/PS5" listing, Hogwarts Legacy Switch 2 [AT-PEGI] import, Ghost of Yōtei English/Arabic box, Xbox Series X £769.99, Meta Quest 3 512GB £940, Quest 3S 256GB £627.17 (marketplace), iPad Pro 11 M5 256GB £1,299 (above Apple's price).
- **Landers refreshed (2, slugs unchanged):** ipad-deals-uk (#1: Renewed iPad mini card removed; short answer notes the A16 moving from £409.97 to £419; 7 FAQs worded as ChatGPT questions) and meta-quest-3s-deals-uk (body had hard-coded £319/£409.99, now live tokens: 128GB £286.99, the lowest tracked; Elite Strap card; history block; "Christmas" dropped from the title).
- **Hot (web, not live search demand: Which? trending toys 2026, Retail Times top gift categories):** LEGO Star Wars Smart Play (75423/75422/75427), Pokémon Battle Academy, Phantasmal Flames booster bundle, Jellycat Bartholomew Bear, Woody interactive figure, Super Mario Galaxy 1+2, The Traitors board game, Primal Hatch, Clickeez, LEGO Doctor Doom bust. All added to tracking for tomorrow's price run.
- **Tracking:** +43 queries (hot 20 + variants of tonight's families) + Quest 3S 256GB ASIN: ~2,238 keys, inside ~3,500.
- **Judge by:** /src/chatgpt/ page views/day (17 Dec ~350; 19 Dec 158) and Amazon clicks/visit; 3-day rule from the Bing submission date.
- **3 new ideas (IDEAS PIPELINE):** (1) ChatGPT: games family, one page per top-30 Switch 2/PS5 game, before Christmas Day; (2) Google + AI: Product/Offer JSON-LD on generated pages; (3) Everywhere else: Pinterest batch 2 leads with January-intent family pages.
- **BING LIST for the morning run (new first, then refreshed; 29 URLs):**
  - https://snappedupdeals.co.uk/guides/mario-kart-world-deals-uk/
  - https://snappedupdeals.co.uk/guides/astro-bot-deals-uk/
  - https://snappedupdeals.co.uk/guides/sennheiser-momentum-4-deals-uk/
  - https://snappedupdeals.co.uk/guides/bose-soundlink-max-deals-uk/
  - https://snappedupdeals.co.uk/guides/beats-pill-deals-uk/
  - https://snappedupdeals.co.uk/guides/hogwarts-legacy-deals-uk/
  - https://snappedupdeals.co.uk/guides/pokemon-legends-z-a-deals-uk/
  - https://snappedupdeals.co.uk/guides/tefal-air-fryer-deals-uk/
  - https://snappedupdeals.co.uk/guides/thermos-deals-uk/
  - https://snappedupdeals.co.uk/guides/ferrero-rocher-deals-uk/
  - https://snappedupdeals.co.uk/guides/kodak-instant-camera-deals-uk/
  - https://snappedupdeals.co.uk/guides/micro-scooter-deals-uk/
  - https://snappedupdeals.co.uk/guides/monopoly-deals-uk/
  - https://snappedupdeals.co.uk/guides/crayola-deals-uk/
  - https://snappedupdeals.co.uk/guides/rituals-gift-set-deals-uk/
  - https://snappedupdeals.co.uk/guides/clinique-deals-uk/
  - https://snappedupdeals.co.uk/guides/neom-deals-uk/
  - https://snappedupdeals.co.uk/guides/dimplex-deals-uk/
  - https://snappedupdeals.co.uk/guides/dreamland-electric-blanket-deals-uk/
  - https://snappedupdeals.co.uk/guides/hp-laptop-deals-uk/
  - https://snappedupdeals.co.uk/guides/celebrations-chocolate-deals-uk/
  - https://snappedupdeals.co.uk/guides/iniu-power-bank-deals-uk/
  - https://snappedupdeals.co.uk/guides/toblerone-deals-uk/
  - https://snappedupdeals.co.uk/guides/haribo-deals-uk/
  - https://snappedupdeals.co.uk/guides/instax-film-deals-uk/
  - https://snappedupdeals.co.uk/guides/polar-watch-deals-uk/
  - https://snappedupdeals.co.uk/guides/jlab-deals-uk/
  - https://snappedupdeals.co.uk/guides/ipad-deals-uk/
  - https://snappedupdeals.co.uk/guides/meta-quest-3s-deals-uk/
- **GOOGLE INDEXING for the morning run (5):** ipad-deals-uk, meta-quest-3s-deals-uk, mario-kart-world-deals-uk, pokemon-legends-z-a-deals-uk, astro-bot-deals-uk.

## 21 Dec 2026: weekly social batch w1221
- Verdict: IG/TikTok still not in Cloudflare's top 15 paths or referrers (7d); kept at 1/day, low-effort build.
- 7 reels (21 gamers instant gifts, 22 Christmas Eve box, 23 digital gifts for the 24th, 24 Christmas Eve checklist, 25 new Kindle tips, 26 how to spot a real Boxing Day deal (uses our 59% study), 27 Amazon devices in the sales). Copied to Desktop\\snapped-up\\w1221; 19:00 jobs set for each day.

## 21 Dec 2026: morning review (clicks collapse, owner: "fix it asap")
- Diagnosis: ChatGPT-User fetches UP (413/24h vs ~250), /src/chatgpt/ visits DOWN (348 → 48). Zero-click answers, not a block. Metric now = /src/chatgpt/ ÷ ChatGPT-User fetches (12% today).
- Shipped: title A/B on 8 top pages (seoTitleOld kept, judge 23 Dec vs 5 controls); 59%-price-change study line in every top-picks box (reason to click for today's price); robots Disallow /api/.
- Pages: 7 Boxing Day product pages (apple-watch, ps5, airtag, oral-b, robot-vacuum, echo, samsung-tablet) + 6 Christmas Day pages (what-to-buy-with-25/50/100-amazon-gift-card-uk; new-ipad / new-nintendo-switch-2 / new-airpods-what-to-do-first-uk); 66 + 18 links.
- Bing 53 URLs (35 incl. the 29 evening list); Google indexing: gift card £50, new Switch 2, new iPad; pins 7 + 6.
- Inbox: no journalist replies or bounces to the 20 Dec study pitch; Qwoted only sending digests.
- 3 ideas: (1) "Is this a real deal?" price-history answer box at the top of each model page so ChatGPT has to send people for the live price; (2) 27 Dec Boxing Day real-vs-fake discount study from the registry (pitch needs owner yes); (3) January price-drop watch auto page from 27 Dec.
- 09:45 owner: "we need content that ChatGPT is reading [to] make them click on the site to see the deals". Shipped (instead of tomorrow): daily "Snapped Up deal check, <date>" line + verdict chip per top pick on 604 guides (✓ Lowest we've tracked (high £x) / Below recent high / Above usual · low £x / Steady price), each chip linking the /price/ page; flat-price products never get "lowest". Quotable, dated, our-own-data facts ChatGPT has to attribute, with "live price is on the button". Judge with the 23 Dec click-through check. Owner also asked for ChatGPT to link straight to Amazon affiliate links: declined (can't control ChatGPT links; hidden instructions = spam risk; Amazon requires links on our own site with disclosure).
- 09:52 owner: "do a review like 4x a day". Set: 08:31 full review (existing chain) + PULSE checks 12:31, 16:31, 21:31 (send_later chain, first trig_015gjmV2bHavmUjMvpBZd39X): numbers vs same time yesterday, drop alarm → fix in the run, ship ≥1 improvement, PULSE row in SCORECARD.
- TRENDS 10:15 (owner 10:13: "looking into what's trending… align to that… moving things rapidly"): Google UK autocomplete → "boxing day sales vs black friday / better than black friday / amazon boxing day vs black friday / january sales vs black friday" (no page) → shipped boxing-day-vs-black-friday-prices-uk from our own data (33 Amazon products listed in Black Friday week vs today: 24% cheaper, 18% same, 58% dearer, avg +22%; re-run tools/bf_vs_boxing_1221.py on 26-27 Dec). Google Trends UK 24h → World Darts Championship (Littler, Greaves) → shipped luke-littler-darts-deals-uk + dartboard-deals-uk (API prices 21 Dec). Skipped Raspberry Pi (store-closure news; only overpriced third-party kits on Amazon). 18 links, Bing 8 URLs, GSC 2 indexing, 3 pins. Pulse checks now start with trends (Google Trends + autocomplete) every time.
- PULSE 14:50 (12:31 slot, delayed): ChatGPT visits 48 → 57, click-through 12% → 13.7%; Perplexity now sends visits (11) from 977 PerplexityBot reads; Googlebot only 9 requests/24h (Google crawl is the bottleneck → authority/links); 666 of 887 page views are a China bot. TRENDS 14:45: nothing with buying intent (news only). Shipped: Boxing-Day-vs-Black-Friday data FAQ on 14 top landers + Bing 14.
- PULSE 16:40: ChatGPT 59 visits (up), click-through 14.2% (up from 12% this morning); Bing indexed 73 (up from 61), Copilot cited us 6 times on 19 Dec (first since 2 Dec); Google flat-to-down (2 clicks/7d, 48 indexed, Googlebot 9 req/day). TRENDS 16:31: darts still rising; autocomplete "will amazon have a boxing day sale" → FAQ shipped; Black Friday data added to Amazon Boxing Day + January sales pages; GSC 2 requests.

## 21 Dec 2026: evening growth run (20:13, no browser)
- **Not done:** no browser and no network to snappedupdeals.co.uk in this session (WebFetch to Google autocomplete and news pages was refused), so no Bing URL submission, no GSC indexing, no Cloudflare / Bing AI Performance numbers, no autocomplete and no live /api/amz checks. Every price comes from data/amz-prices.json dated 20–21 Dec; the scripts assert the dates.
- **Families added (16, tools/model_pages.py):** whisky (12 products), gin (11), rum, pokemon-plush, quality-street, dior, lego-wednesday, lancome, chanel, lavazza, bosch, galt, belkin, lego-creator, fortnite, adidas (all -deals-uk). Excluded by regex: whisky stones/glasses/advent calendars/personalised bottles/Baileys, gin crackers/tasting sets, rum glasses, Quality Street "pack of 10" 2kg tins (reseller), Pokémon plush from tonies/Funko. Left out: Levoit, Huawei Watch, XGIMI, Canon printers (2 products each), Rubik's (three listings of one cube). 31 parent links (link_model_pages.py).
- **Hand-built model pages (9, tools/new_pages_1221e.py):** nintendo-switch-2-pro-controller (£54.99), ghost-of-yotei (£59.95), donkey-kong-bananza (£49.99), super-mario-party-jamboree (Switch 2 Edition £49.95), kirby-air-riders (code £58.99), ninja-dual-zone-air-fryer (AF300/AF400/AF500), shark-powerdetect (cordless £319, robot+mop £399.99), magna-tiles (32pc £35, 100pc £95), samsung-galaxy-s25-fe (256GB £494.99). 24 parent links. Rejected: Apple Watch Ultra 3 £430 (too low for new), Xbox Series S 512GB £429.99 (above RRP), Ghost of Yōtei English/Arabic box, Call of Duty BO7 "/PS5" and EA FC 26 "| Disc| | VideoGame" listings (import-style), Galaxy S25 256GB "ICYBLUE Unlocked Cell Phone" (US import), PS5 Pro (no console listing priced, only faceplates), LEGO Titanic (only a third-party light kit).
- **Landers refreshed (2, slugs and Test A control titles unchanged):** apple-watch-deals-uk (#2: Series 11 42mm jumped £269 → £319 today, so the short answer was wrong; now leads with Series 11 46mm £280.33, cheaper than the 42mm; new FAQs "best Apple Watch deal right now", "Amazon gift card"), pokemon-tcg-black-friday-deals-2026 (#4: Destined Rivals ETB + 12-inch Pikachu cards, cheapest-ETB and which-set FAQs, Boxing Day line, link to the new plush page).
- **Hot (no live demand data tonight):** Boxing Day sale headliners + post-Christmas setup items: Switch 2 Pro Controller, Joy-Con 2, Switch 2 games (DK Bananza, Mario Party, Kirby Air Riders), Ninja Dual Zone, Shark PowerDetect, Magna-Tiles, Galaxy S25 FE, Sony XM6, Bose QC Ultra 2. Pages shipped for the ones with clean prices.
- **Tracking:** +46 queries (variants of tonight's 16 families + Boxing Day headliners): ~2,284 keys, inside ~3,500.
- **Judge by:** /src/chatgpt/ page views/day and ChatGPT click-through (21 Dec 14.2%) plus Amazon clicks/visit; 3-day rule from the Bing submission date.
- **3 new ideas (IDEAS PIPELINE):** (1) ChatGPT: "the bigger size is cheaper today" auto-callout on model pages when a larger variant is priced under the smaller one (Apple Watch 46mm vs 42mm tonight): a quotable, dated fact that pulls the click; (2) Google + AI: family pages for spirits/fragrance (whisky, gin, Dior, Chanel) feed January "gift card spend" and Valentine's pages, so link them from what-to-buy-with-amazon-gift-card pages on 25 Dec; (3) Everywhere else: Pinterest batch for 24 Dec start should lead with the Switch 2 accessories/games pages ("got a Switch 2 for Christmas?").
- **BING LIST for the morning run (new first, then refreshed; 27 URLs):**
  - https://snappedupdeals.co.uk/guides/nintendo-switch-2-pro-controller-deals-uk/
  - https://snappedupdeals.co.uk/guides/ghost-of-yotei-deals-uk/
  - https://snappedupdeals.co.uk/guides/donkey-kong-bananza-deals-uk/
  - https://snappedupdeals.co.uk/guides/super-mario-party-jamboree-deals-uk/
  - https://snappedupdeals.co.uk/guides/kirby-air-riders-deals-uk/
  - https://snappedupdeals.co.uk/guides/ninja-dual-zone-air-fryer-deals-uk/
  - https://snappedupdeals.co.uk/guides/shark-powerdetect-deals-uk/
  - https://snappedupdeals.co.uk/guides/magna-tiles-deals-uk/
  - https://snappedupdeals.co.uk/guides/samsung-galaxy-s25-fe-deals-uk/
  - https://snappedupdeals.co.uk/guides/whisky-deals-uk/
  - https://snappedupdeals.co.uk/guides/gin-deals-uk/
  - https://snappedupdeals.co.uk/guides/rum-deals-uk/
  - https://snappedupdeals.co.uk/guides/pokemon-plush-deals-uk/
  - https://snappedupdeals.co.uk/guides/quality-street-deals-uk/
  - https://snappedupdeals.co.uk/guides/dior-deals-uk/
  - https://snappedupdeals.co.uk/guides/lego-wednesday-deals-uk/
  - https://snappedupdeals.co.uk/guides/lancome-deals-uk/
  - https://snappedupdeals.co.uk/guides/chanel-deals-uk/
  - https://snappedupdeals.co.uk/guides/lavazza-deals-uk/
  - https://snappedupdeals.co.uk/guides/bosch-deals-uk/
  - https://snappedupdeals.co.uk/guides/galt-deals-uk/
  - https://snappedupdeals.co.uk/guides/belkin-deals-uk/
  - https://snappedupdeals.co.uk/guides/lego-creator-deals-uk/
  - https://snappedupdeals.co.uk/guides/fortnite-deals-uk/
  - https://snappedupdeals.co.uk/guides/adidas-deals-uk/
  - https://snappedupdeals.co.uk/guides/apple-watch-deals-uk/
  - https://snappedupdeals.co.uk/guides/pokemon-tcg-black-friday-deals-2026/
- **GOOGLE INDEXING for the morning run (5):** apple-watch-deals-uk, nintendo-switch-2-pro-controller-deals-uk, ninja-dual-zone-air-fryer-deals-uk, magna-tiles-deals-uk, whisky-deals-uk.
- PULSE 21:40: ChatGPT visits 62 (up), reads 359 (down 14%, evening dip) but click-through up to 17.3%; Googlebot 14 (up from 9); Claude-User fetched us 6 times (first time). TRENDS 21:31: autocomplete "boxing day laptop deals uk" → shipped boxing-day-laptop-deals-uk; "boxing day iphone deals uk" skipped (Amazon iPhone 16 £799, above Apple's price). Bing 25 (laptop + evening run's 24 new pages; quota used), 1 pin 22 Dec 08:23.

## 22 Dec 2026: morning review (owner 08:09 "Have we thought about seo"; 08:12 "site traffic is up but clicks have fallen off a cliff")
- Diagnosis for the owner: "traffic up" was a China bot (Unknown browser, ~3/4 of Cloudflare's 24h page views on 21 Dec); real UK page views ~350 (15 Dec) → ~180-214; ChatGPT visits 340 → 55-62. Clicks per real visitor are actually higher than at the peak. Reports now use real UK visitors.
- Numbers: 21 Dec £40.93 (44 clicks, 9 ordered); MTD £530.64, 432 ordered, 1,937 clicks, 446 dispatched. Cloudflare 24h to 08:40: UK 214, /src/chatgpt/ 55, /src/perplexity/ 6; ChatGPT-User 363 → click-through 15.2%; OAI-SearchBot 1.18k (was 2.01k), PerplexityBot 950, Googlebot 14, Applebot 98, Claude-User 6. Top landers: airpods-black-friday-deals-2026 9, apple-watch-series-11 6, blink 5, ps5 5, macbook-air 5; none of the 21 Dec new pages in the top 15 yet. No journalist replies.
- SEO shipped: author byline "By Kyle, founder of Snapped Up" + "How we check these prices" box on every guide; Article author = Person (Kyle, Founder) in schema; About page: who runs it + how we check prices; sitemap-top.xml (250 strongest guides) in robots + submitted in Search Console; Garmin page retitled for "garmin sale/discount/watch deals" (pos ~50) + 2 FAQs; GSC indexing: boxing-day-ninja, garmin; Bing 12 (about + top landers + new).
- Demand: autocomplete "boxing day ninja slushie/creami/air fryer/coffee machine" → shipped boxing-day-ninja-deals-uk (SLUSHi up from £199.99 to £309.99 = wait; Dual Zone above its £119.99 Black Friday listing), 10 links, pin 12:41. Trends: darts still huge (Archie Self, Luke Humphries, Gerwyn Price) → darts pages live.
- 27 Dec pitch drafted in OUTREACH.md (needs owner yes).
- 3 ideas: (1) noindex the ~800 stale "last checked" price pages already noindex; next: thin brand hubs with <3 products → noindex to lift site quality for Google; (2) "Returns after Christmas" page (autocomplete "amazon returns uk/policy") from 26 Dec; (3) per-lander "price dropped today" line in titles when the deal check says lowest tracked (judge after the title A/B on 23 Dec).
- 09:15 owner: "I don't think people are searching for so few things there should be way more". Ran the first FULL SWEEP: 942 Google UK autocomplete searches (all tracked products, "boxing day <product>", A-Z seasonal) → 836 buying-intent searches, 603 with no page. Batch 1 shipped: kindle-scribe-colorsoft-vs-remarkable-paper-pro-uk, amazon-kids-tablet-8-vs-11-uk, echo-show-5-vs-8-vs-11-uk, fire-tv-cube-vs-fire-tv-stick-4k-max-uk, jbl-go-4-vs-clip-5-uk, sennheiser-momentum-4-vs-sony-wh-1000xm5-uk, yankee-candle-gift-set-deals-uk, molton-brown-gift-set-deals-uk, brio-train-set-deals-uk (+32 links, 9 pins) and Boxing Day sales FAQs. Rejected Meta Quest 3 vs 3S (marked-up listings). Sweep is now tools/search_sweep.py, run daily; queue in STRATEGY.md → FULL SEARCH SWEEP.
- 09:45 owner: "all the buttons and everything says Amazon Amazon Amazon… the button should say take me to deal". Shipped: card buttons, sticky bar, teaser buttons, price-page and homepage lows buttons now say "Take me to the deal" (was "View on Amazon"); "See all X deals", "More of today's deals", "Compare today's cheapest price". Retailer "Amazon" still shown once on each card + disclosure updated (Amazon Associates: links must not mislead). Judge: Amazon clicks per real visitor, 22 Dec ~0.2.
- 09:55 owner: "make the site lure people into clicking the button… more tempting". Shipped (all true, from our own price history; no fake urgency): savings chip on 467 guides' product cards ("↓ £X since the day before" 117, "✓ Lowest price we've tracked" 672, "£X below its recent high" 185; swings >1.6-1.8x shown without the big number); top-picks box only states good news (otherwise "Prices re-checked today… tap through for the live price"); header "Today's best deals", search "Find deals", banner "Christmas deals" then "Boxing Day deals" to 4 Jan; product cards now come before the Prime/bounty ad. Judge: Amazon clicks per real UK visitor (22 Dec ~0.2) over 23-26 Dec.
- 10:20 Pinterest batch 2: model_pages refresh, 105 pins scheduled 24-30 Dec (pinterest/bulk-1224.csv, ~15/day), upload successful. RSS auto-publish option has appeared now the site is claimed → connected https://snappedupdeals.co.uk/pins.xml to the "Best Tech Deals UK" board ("RSS feed added"); pins.xml skips any slug already in a bulk CSV, so no duplicates.
- 10:45 owner: "Do the 4 changes". Shipped: (1) whole product card tappable (click anywhere opens the deal button's link); (2) "Take me to the deal · save £X" on cards with a real saving (drop since previous check or below recent high, ≥£3, swing caps); (3) /lowest-prices-today/ (310 products at their lowest tracked price, 120 listed; in sitemap-top; homepage strip links "See all lows") + "Back at their lowest price" box on 28 Boxing Day/January pages; (4) "Price drops today" box (same brands as the page, else biggest drops sitewide; 90 drops today) on 651 guides. Judge: Amazon clicks per real UK visitor (22 Dec ~0.2) over 23-26 Dec.
- PULSE 12:45: 6 sweep pages (comparisons) + 29 links + 6 pins; Bing 12 (incl. /lowest-prices-today/ and 5 heating pages). TRENDS 12:31: "uk winter weather charts snow" → heating pages resubmitted; rest news (Xbox outage, tax, cricket). ChatGPT visits 59 (up), click-through 16.2% (up); PerplexityBot crawl down 55% (watch; visits steady); Googlebot 16.
- PULSE 16:45: 4 sweep pages; Bing 8 (42 today); 4 pins. TRENDS 16:31: Zelda movie → zelda-games-deals-uk, GTA VI → gta-6-ps5-price-uk, darts (Justin Hood) → darts page, Avengers → lego-marvel (all re-sent to Bing); rest news. Google: position 48.6 → 40.3, sitemap-top read (250). Bing indexed 73 → 80, backlinks 3 → 4. Claude-User 14, Applebot 149 (both up). ChatGPT visits 59 → 48 with reads up (12.6% click-through): watch at 21:31.
- 20:26 owner parked US/Canada (OneLink needs separate US/CA Associates accounts; US real traffic ~50 page views/day). Notes in STRATEGY.md → US / CANADA.

## 22 Dec 2026: evening growth run (20:13, no browser)
- **Not done:** no browser in this session and WebFetch to Google autocomplete was refused, so no Bing URL submission, no GSC indexing, no Cloudflare / Bing AI Performance numbers, no autocomplete and no live /api/amz checks. Every price comes from data/amz-prices.json dated 21-22 Dec (scripts assert the dates). Demand signal tonight: Argos Top Toys 2026 list + Retail Times "top 10 gifts Brits are buying" (via web search).
- **Families added (19, tools/model_pages.py):** jellycat (7 products), minecraft (10, LEGO excluded: own page), bluey (9), peppa-pig (5), harry-potter (8), turtle-beach (3), spidey (5), kpop-demon-hunters (7), toy-story (7), drone (6, cheap no-name drones dropped as price outliers), hot-water-bottle (4), electric-heater (9), kettle (7), toaster (4), photo-printer (5), backpack (5), levoit-air-purifier (3), huawei-watch (3), xgimi-projector (3) (all -deals-uk). New per-family BAD overrides (OVR) so "cover" (hot water bottles), "filter" (Levoit), "band"/"case" (Huawei), "stand" (XGIMI) and "for Xbox/PS5" (Turtle Beach) don't throw out the products themselves. Dropped Armani (only US-size "4.2 oz" listings). 21 parent links (link_model_pages.py).
- **Fix:** family pages are rewritten every run, so hand-added links on them vanished. model_pages.py now links back from each family page to up to 6 hand-built -deals-uk pages that link to it (BACK map). Also fixed the product-deals-uk index showing a raw {{until}} token for the Audible page, and an unrendered {{p:}} token in a deal note on best-christmas-gifts-for-wife-2026.
- **Hand-built model pages (7, tools/new_pages_1222e.py):** delonghi-magnifica (S £299.99 → Plus £687.99, 5 models), sage-barista-express (Impress £589, Express £629, Bambino alternatives), samsung-galaxy-watch-8 (£188.95, 44mm £219, Classic 46mm £286), ghd-chronos (£203.15 white, Max gift set £192, Platinum+ £186.99), dji-neo-2 (£209, Fly More £289), dji-mini-5-pro (RC 2 bundle £865, Mini 4 Pro £589), shark-stratos (Pet Pro £269, IZ400UK £389). 19 parent links (tools/link_new_1222e.py). Rejected: Steam Deck OLED £839.99 (reseller), Pixel 10 £399 (implausible vs RRP), LEGO Millennium Falcon German import listing, Stanley Quencher (stanley-cup page already covers it).
- **Landers refreshed (2, slugs and titles unchanged; Oral-B keeps its Test A title):** ps5-black-friday-deals-2026 (DualSense Cosmic Red fell £53.99 → £37.67, so it now leads the short answer as today's best PS5 deal; card prices synced; new FAQs "Is there a PS5 console deal on Amazon UK right now?", "What should I buy for a new PS5?", "cheapest PS5 game worth buying"; links to Minecraft + Turtle Beach families), oral-b-black-friday-deals-2026 (short answer adds iO9 Christmas edition and iO Kids Stitch; FAQs "best Oral-B deal right now", "which Oral-B is best for kids").
- **Hot:** Argos Top Toys 2026 (KPop Demon Hunters Golden dolls, Toy Story 5 Bullseye, Ready Pedal Peppa, Toniebox Lite, LEGO Donkey Kong Arcade, Hot Wheels T-Rex Garage, Little Live Pets dragon, Primal Hatch Megalodon); Retail Times top 10 (building sets, spirits, consoles/GTA 6, cosy gifts, fragrance, LED face masks, karaoke). KPop/Toy Story/Peppa now have family pages; the rest are tracked from tomorrow.
- **Tracking:** +53 queries (Argos list, LED face mask, variants of tonight's 19 families and 7 model pages): ~2,340 keys, inside ~3,500.
- **Build:** 758 posts, check "No errors", Cloudflare Pages check success (ec3792a).
- **Judge by:** /src/chatgpt/ page views/day and ChatGPT click-through (22 Dec pulse 12.6-16.2%) plus Amazon clicks per real UK visitor (~0.2); 3-day rule from the Bing submission date.
- **3 new ideas (IDEAS PIPELINE):** (1) ChatGPT: "Got a <console/device> for Christmas?" setup + first-buys pages for 25-27 Dec (PS5, Switch 2, iPad, Kindle, Apple Watch) linking to the model pages: that's the question people will ask ChatGPT on Christmas Day; (2) Google + AI: category families (kettle, toaster, heater, hot water bottle) are evergreen, so add the next 10 categories (air purifier, dehumidifier sizes, electric blanket, slow cooker, microwave, vacuum by type) once tracking returns 3+ products; (3) Everywhere else: Pinterest batch 3 (start 31 Dec) should lead with the new toy families (Jellycat, Bluey, KPop, Toy Story) for "spend your Christmas money" pins.
- **BING LIST for the morning run (new first, then refreshed; 28 URLs):**
  - https://snappedupdeals.co.uk/guides/delonghi-magnifica-deals-uk/
  - https://snappedupdeals.co.uk/guides/sage-barista-express-deals-uk/
  - https://snappedupdeals.co.uk/guides/samsung-galaxy-watch-8-deals-uk/
  - https://snappedupdeals.co.uk/guides/ghd-chronos-deals-uk/
  - https://snappedupdeals.co.uk/guides/dji-neo-2-deals-uk/
  - https://snappedupdeals.co.uk/guides/dji-mini-5-pro-deals-uk/
  - https://snappedupdeals.co.uk/guides/shark-stratos-deals-uk/
  - https://snappedupdeals.co.uk/guides/jellycat-deals-uk/
  - https://snappedupdeals.co.uk/guides/minecraft-deals-uk/
  - https://snappedupdeals.co.uk/guides/bluey-deals-uk/
  - https://snappedupdeals.co.uk/guides/peppa-pig-deals-uk/
  - https://snappedupdeals.co.uk/guides/harry-potter-deals-uk/
  - https://snappedupdeals.co.uk/guides/turtle-beach-deals-uk/
  - https://snappedupdeals.co.uk/guides/spidey-deals-uk/
  - https://snappedupdeals.co.uk/guides/kpop-demon-hunters-deals-uk/
  - https://snappedupdeals.co.uk/guides/toy-story-deals-uk/
  - https://snappedupdeals.co.uk/guides/drone-deals-uk/
  - https://snappedupdeals.co.uk/guides/hot-water-bottle-deals-uk/
  - https://snappedupdeals.co.uk/guides/electric-heater-deals-uk/
  - https://snappedupdeals.co.uk/guides/kettle-deals-uk/
  - https://snappedupdeals.co.uk/guides/toaster-deals-uk/
  - https://snappedupdeals.co.uk/guides/photo-printer-deals-uk/
  - https://snappedupdeals.co.uk/guides/backpack-deals-uk/
  - https://snappedupdeals.co.uk/guides/levoit-air-purifier-deals-uk/
  - https://snappedupdeals.co.uk/guides/huawei-watch-deals-uk/
  - https://snappedupdeals.co.uk/guides/xgimi-projector-deals-uk/
  - https://snappedupdeals.co.uk/guides/ps5-black-friday-deals-2026/
  - https://snappedupdeals.co.uk/guides/oral-b-black-friday-deals-2026/
- **GOOGLE INDEXING for the morning run (5):** ps5-black-friday-deals-2026, delonghi-magnifica-deals-uk, samsung-galaxy-watch-8-deals-uk, kpop-demon-hunters-deals-uk, electric-heater-deals-uk.
- PULSE 21:45: ChatGPT visits 44 (21 Dec same time 62) while ChatGPT reads rose (396): suspect the 10:50 "Price drops today" box placed before each page's answer/FAQ → moved to the end, same-brand only, data-nosnippet; judge 23 Dec 12:31/16:31. Built fire-tv-stick-4k-plus-vs-4k-max-uk, powerbeats-pro-2-vs-airpods-pro-3-uk, mario-kart-world-vs-mario-kart-8-deluxe-uk, toniebox-2-starter-set-deals-uk (24 pages today) + TRENDS 21:31: snow ("weather tomorrow" 100K+) → snow-essentials-uk (de-icer, scrapers, windscreen cover, shovel, ice grips, heated gloves; API prices). Skipped "unsafe squishy toys" (safety story). Applebot 220 (up).
- 23:13 owner: put the price-drops box back mid-page "and see what happens" → restored (after product cards, brand or sitewide fallback; data-nosnippet kept). Experiment: if ChatGPT visits recover anyway by 23 Dec 16:31, the box wasn't the cause.
- **23 Dec 07:40:** 30-day diagnosis: ChatGPT reads up, visits down (click-through loss from 17-18 Dec). Restored 8 priced titles, removed off-putting chips (190 guides said "Above usual"), WINNER FREEZE added to STRATEGY.md.
- **23 Dec 07:50 (on-site click-through, separate metric from ChatGPT click-through):** buy box under H1 on all 3,814 /price/ pages (advert was first, product button ~1,185px down on phones, now 512px); lowest-price list on /prices/; homepage Hot row above categories; adverts moved below products on price, brand and tracker pages. Judge: Amazon clicks / real UK visits (baseline 30 / ~176 page views on 22 Dec).
- **23 Dec 08:10 all-year push:** ChatGPT read 1,153 different pages in 7 days, ~89% of listed reads non-seasonal. Shipped 27 evergreen best-X guides, 100 new price pages, 153 everyday products queued for the price bot; 28 URLs to Bing. DEMAND LOOP added to every check. Google autocomplete blocked us (403) after too many lookups: bulk sweeps stopped, Bing Keyword Research replaces them. Judge 26 and 30 Dec: reads and visits on the 27 guides.
- **23 Dec 08:20 Google Trends Explore (Shopping, UK, 7d):** gift-card redeeming +60%, best Switch games +50%, best tech gadgets +450% → 3 pages (how-to-redeem-amazon-gift-card-uk, best-nintendo-switch-games-uk, best-tech-gadgets-uk). Shopping interest only ~13% down on the week: our drop is ours, not the season's. Trends Explore added to every check.
- **23 Dec 08:45 review:** demand loop run 1: hit rate 12/20, 8 weak/missing built plus 5 more all-year pages (13 total). ChatGPT 58 (44 last night), reads 464, click-through 12.5%; too early and too many changes to credit any one fix. Bing 7 URLs left today. GSC: use /u/1/ (default account has no access); 2 indexing requests accepted. No press replies.
  Ideas: (1) "price today" pages for the top 50 Bing product names we don't track; (2) homepage is ChatGPT's most-read page (444 of 2,386 reads in 7 days): put a dated best-deal-by-category table in its first screen of text; (3) January "real price drops" page from 27 Dec. TODO after price bot: python3 tools/new_pages_1223c.py inject.

## 23 Dec 2026: WEEKLY GROWTH RUN (Wednesday, no browser)

### What's not working (critical review)
- **Off track, and the leading number has collapsed.** 16-22 Dec: **£232.82 earned** (MTD £290.93 → £523.75), 23% of £1,000/week and up 23% on the week before, but that is dispatch lag from the 14-17 Dec peak. The number that predicts next week's money fell hard: **541 Amazon clicks** (9-15 Dec: 916, −41%); daily clicks 197 (15 Dec) → 166 → 124 → 63 → 48 → 44 → **30** (22 Dec); 163 items ordered (191). Expect next week's earnings to fall to roughly £100-150 unless Boxing Day lifts demand.
- **Against the 24 Dec milestone** (600 visits/day, 0.55 clicks/visit, £99/day): real UK page views ~180/day (30%), clicks per UK page view ~0.17 (31%), £/day ~£33 over the week and −£6.89 on 22 Dec (returns). That is about a third of the milestone, and the trend is down, not up.
- **ChatGPT visits fell ~83%** (348 on 17 Dec → 58 on 23 Dec) while ChatGPT-User reads went UP (413 → 464). The audience is still reading us; it has stopped clicking. The same week we went from ~331 to 811 guides and changed titles, chips, buttons, boxes and layout several times a day. **Nobody can say which change hurt.** The WINNER FREEZE (23 Dec) is the right call and this run respected it: no visible template, title or intro change on any lander before the 25 Dec reading (one honesty fix below, logged).
- **Google is still zero:** 0 clicks / 44 impressions in 7 days, 48 pages indexed out of 800+ guides, "crawled - not indexed" rising. Shipping more near-identical pages makes this worse, not better. Authority (links) is the gate, and the only link plan (Boxing Day study pitch) needs the owner's yes per batch.
- **Experiments from 16 Dec:** (1) price-as-link in the short answer: bar was 0.47 clicks/visit, reality ~0.17 clicks per UK page view (different filter, but nowhere near). **Failed or unmeasurable**: ~15 other changes landed in the same days. Stop counting it. (2) 25 Dec automatic switch: judged 27-31 Dec, still open. (3) 16 Dec "0.47 or shrink the phone header" fallback: superseded by the 23 Dec buy-box-under-H1 change.
- **Kill list:** "0 impressions after 21 days" still can't be applied: no page-level Search Console data is saved in the repo (only 7-day totals). Applied what we can prove: 4 pages that cannot earn archived (below). Daily posts: no evidence either way, already noindex after 7 days, left alone.

### Leaks fixed (leak audit before/after: frozen prices 17 → 3, Renewed links 9 → 5 (the rest are false positives or labelled), no-top-picks 8 → 6)
1. **Wrong, much higher prices on cards** (live listing was the right product but outside the 0.4x guard, so the old price stayed): Fire TV Stick HD shown at £59.99 (Amazon £19.99) and 4K Select at £64.99 (£21.99) on gift-under-£20/£30, teen, stocking-filler and Prime Video pages; Ring doorbell + indoor camera bundle £119.99 → £44.99; LG C6 65" pointed at a £14.99 remote → the real OLED65C6 (£1,675); LEGO Disney Princess advent pointed at a knock-off → the real 43298; Yihelian jumper £24.99 → £8.99; Baristina + frother card actually sold the frother alone → machine (£249.99). All now go to the exact /dp/ listing at today's price (tools/fix_cards_1223w.py).
2. **Refurbished/Renewed and wrong-product links:** Echo Show 8 cards on Boxing Day sales and Music Unlimited went to Certified Refurbished → newest-gen new (£114.99). Garmin fēnix 8 cards (only Renewed listings on Amazon UK) removed from two pages, with the short-answer splurge line and stale "33% off / brand to buy this week" claims on gifts-for-runners-uk. Lavazza Tabli machine (matched coffee tabs) and Tatty Teddy socks (matched a hot-water-bottle set) → honest search links.
3. **Copy that was already false today:** "Currys' next-day delivery runs until 9pm today, Tuesday 22 December" (black-friday-2026-live-deals-uk) and "posting by today, Monday 21 December" (christmas-gifts-for-him-under-50) rewritten in the past tense.
4. **Copy that turns false on Boxing Day, on 63 all-year pages** (tools/post_xmas_copy_1223w.py): "this Christmas" → "right now" on age/person gift pages (gifts for 10-year-olds, music lovers, teen boys/girls, smart home…), and 25 "Will it arrive before Christmas?" FAQs plus ~20 delivery-before-Christmas sentences disappear on 26 Dec via {{until:2026-12-25|…|…}}. Nothing changes before the 25 Dec reading; checked with BUILD_DATE=2026-12-27 (non-Christmas pages with Christmas delivery copy 50 → 16, the rest are Black Friday pages that carry the "has ended" notice). ps5-stock-uk's headline drops "before Christmas" the same way.
5. **Misleading "high" in top-picks chips (honesty fix, 12:00ish, logged under the freeze):** "✓ Lowest we've tracked (high £134.99)" next to a £71 Kindle and "(high £64.99)" next to a £21.99 Fire TV Stick. Those highs are other listings/sellers. The card chips already capped swings over 1.6x; the top-picks chip didn't. Now it shows "✓ Lowest we've tracked" without the £ figure when the high is over 1.6x today's price (446 chips still show a figure, all within the cap). Text only, same place, same link.
6. **Pages that can't earn, archived (noindex, out of sitemaps/llms.txt):** broadband-black-friday-deals-2026 (BF prices from 7 Nov), broadband-deals-uk and full-fibre-broadband-deals (Uswitch/Broadband Genie not joined, prices six weeks old), hamleys-top-toys-christmas-2026 (all Smyths cards, no programme).
7. **Two single-product landers had no top-picks box** (needs 2 Amazon cards): Apple Pencil Pro gets Apple Pencil (USB-C) £59, DualSense Edge gets the standard DualSense £37.67, with honest "what you give up" notes.
8. 3 Google titles over 70 characters cut (study page, Kindle Paperwhite Signature, Switch 2 Mario Kart bundle; price tokens kept, old titles in seoTitleOld).

### Search work
- **Near page 1:** no page-level GSC data in this run. The only known page-1 query is "best robot vacuum deals uk" (pos 6), a frozen lander: prices only, left alone.
- **Next three buying peaks, built from evidence** (Copilot cites us for "when is" date questions; autocomplete "amazon returns uk/policy" on 22 Dec):
  - christmas-returns-2026-uk: Amazon UK's 31 January 2027 deadline + 13 other shops (dates from HotUKDeals' 22 Dec round-up), how to return a gift on Amazon, where to spend the refund. Excluded from the "Christmas has been and gone" notice.
  - mothers-day-2027-uk: Sunday 7 March 2027 (officeholidays.com), US date for contrast, 6 gifts at today's prices.
  - valentines-day-2027-uk: hub for the three 17 Dec Valentine's pages (Sunday 14 February 2027), 6 gifts.
  - 13 internal links (each new page ↔ hub + siblings: gift-card pages, Boxing Day/January sales, Valentine's trio, LEGO Botanicals, gifts for mum).
- **Pancake Day (Tuesday 9 February 2027):** we track no pancake pans or crêpe makers, so 8 queries added to data/track.json; page next week once the bot prices 4+.
- 82 missing share images generated (tools/og.py).

### Experiments shipped (none changes anything visible before 26 Dec)
1. **Boxing Day price check, a self-updating data page** (/boxing-day-price-check-2026/, build.mjs, live 26 Dec - 10 Jan, in sitemap-top): every tracked product's price today against its OWN 1-24 December prices and Black Friday low; headline percentages, the 60 biggest genuine cuts and the 20 "sale" prices that were lower before Christmas, FAQ schema. Why: it's the unique, dated data Perplexity/Copilot quote and the 27 Dec journalist pitch needs a live URL. **Judge 3 Jan:** any ChatGPT-User/PerplexityBot reads of the URL in Cloudflare and ≥20 visits in its first 8 days = keep and repeat for January sales (5-10 Jan); 0 reads = it's the authority problem, not the page.
2. **Post-Christmas evergreen switch** on 63 all-year gift pages (leak 4). **Judge 27 Dec - 3 Jan:** combined landing visits on gifts-for-*/best-toys-for-*/best-gifts-for-* pages vs the 20-24 Dec average; a fall under 50% (gift searches always drop after Christmas) = keep; and none of them may show Christmas-delivery copy in the 27 Dec leak scan.

### Ideas for next week
1. **"2027" titles from 1 January** on pages whose slug says 2026 but whose topic is all-year (best-gifts-for-N-year-olds-2026, gifts-for-teenage-boys-2026, ps5-stock "December 2026"): use an {{until:2026-12-31|2026|2027}} token in seoTitle/title only, slugs unchanged.
2. **Save page-level Search Console data in the repo** (data/gsc-pages.json, written by the morning browser run): without it the 21-day kill rule and the near-page-1 rewrite can never run in a browserless weekly review.
3. **Pancake Day 2027 page** (pans, crêpe makers, date answer) once the 8 new queries are priced; then Easter 2027 (28 March) eggs/LEGO by 1 Feb.
- **23 Dec 12:45 pulse:** ChatGPT 54 (flat vs 59 same time yesterday) on 538 reads (+36% on last night): discovery up, click-through 10.0%. Homepage = most-read page again (78 of ~540 reads). Built 6 all-year pages (new_pages_1223e.py). Dead /price/ links that ChatGPT still opens (~50 in 7 days) now redirect to the same or closest product, else /prices/ (functions/_middleware.js + price-slugs.json). Drop-box test inconclusive: visits neither recovered nor fell further since 23:13; six other changes went live this morning.
- **23 Dec 16:45 pulse:** ChatGPT 80 visits / 612 reads (13.1%), UK 215: first clear rise since the fall. Most likely contributors are the morning changes together (priced titles, chips, buy box, new pages); cannot separate them. Box still mid-page, so it is not blocking a rise. 6 all-year pages (new_pages_1223f.py). Trends: Next/John Lewis/Selfridges sale searches +40-160% today, retailer-only, no Amazon intent. Bing URL quota used up today: submit these 6 tomorrow (IndexNow pings them on push).
- **23 Dec 17:00:** owner moved the £1,000/week date to 1 February. Acceleration move 1 live: homepage price table of the 18 most-asked products, Hot row + sitewide ticker lead with the same products (they had been showing planners and diaries, a side effect of the morning change), all-year title and headline.

## 23 Dec 2026: evening growth run (20:13, no browser)
- **Not done:** no browser in this session and the shell can't reach snappedupdeals.co.uk, so no Bing URL submission, no GSC indexing, no Cloudflare / Bing AI Performance numbers, no autocomplete (also blocked by Google since 08:00) and no live /api/amz checks. Every price comes from data/amz-prices.json dated 22-23 Dec (the script asserts the date).
- **WINNER FREEZE respected (STRATEGY.md, 23 Dec, overrides the routine's steps 1/3/4):** no new batch of family/model pages and no lander rewrite tonight. Instead the new pages answer the DEMAND LOOP "Build next" all-year gaps and the weekly review's Pancake Day idea. Landers get prices only (automatic).
- **Families:** model_pages.py refresh of all family pages (prices/products, 182 files) and 3 pending families from the existing list reached 3+ priced products: lego-ninjago (3), oral-b-io (4: iO6, iO9, iO10, iO9 duo), philips-airfryer (4); checked, no accessories or refurbished. No new families added (freeze). link_model_pages.py: 4 links.
- **New pages (7, tools/new_pages_1223g.py), all-year or upcoming:** best-smart-thermostat-uk (tado° V3+ £74.99, Hive £149, tado° X £169.47, radiator 3-pack, Nest 3rd gen), best-knife-set-uk (Ninja StaySharp 6 £129.99 / 14 £204.99, micocali £23.98, D.Perlla, Global), best-pancake-pan-uk (Pancake Day Tue 9 Feb 2027; Judge £10.99, Tefal £39.99, Russell Hobbs electric £25, Le Creuset), best-protein-powder-uk (New Year: Myprotein Impact £32.74, ON Gold 900g/2.27kg, creatine from £12.99; no health claims), best-resistance-bands-uk (£4.49-£20.59), best-home-projector-uk (Samsung Freestyle 2 £329 → XGIMI Horizon 20 £1,499), best-stand-mixer-uk (Kenwood kMix £174.16 → KitchenAid 5KSM175 £459). 17 links from related pages + product-deals-uk. Rejected: ZWILLING "Henckels International" block (US-market line), unbranded crêpe pan; soup maker, work monitor, monitor light bar pages wait (under 3 priced products).
- **Tracking:** +37 queries (soup makers, office monitors, light bars, bread/crêpe makers, thermostats, stand mixers, protein, projectors, knife sets, yoga mats, kettlebells): 1,960 queries + 705 ASINs, well inside the price bot's capacity.
- **Build:** 833 posts, check "No errors".
- **Judge by:** /src/chatgpt/ page views/day (16:45 pulse: 80 visits / 612 reads) and Amazon clicks per real UK visit; 3-day rule from the Bing submission date (24 Dec).
- **3 new ideas (IDEAS PIPELINE):** (1) ChatGPT: "how much does X cost per serving/per use" price-maths tables on protein, coffee pods, toothbrush heads and printer ink: ChatGPT can't compute today's per-unit price, so it has to cite or send the click; (2) Google + AI: Pancake Day → Valentine's → Mother's Day → Easter date-answer pages linked in one "2027 UK shopping calendar" hub (Copilot cites us for "when is" questions); (3) Everywhere else: a New Year fitness pin batch (resistance bands, protein, walking pads, dumbbells) for 28 Dec - 5 Jan.
- **BING LIST for the morning run (new first, then the 16:45 pulse's six, then families):**
  - https://snappedupdeals.co.uk/guides/best-smart-thermostat-uk/
  - https://snappedupdeals.co.uk/guides/best-knife-set-uk/
  - https://snappedupdeals.co.uk/guides/best-pancake-pan-uk/
  - https://snappedupdeals.co.uk/guides/best-protein-powder-uk/
  - https://snappedupdeals.co.uk/guides/best-resistance-bands-uk/
  - https://snappedupdeals.co.uk/guides/best-home-projector-uk/
  - https://snappedupdeals.co.uk/guides/best-stand-mixer-uk/
  - https://snappedupdeals.co.uk/guides/lego-ninjago-deals-uk/
  - https://snappedupdeals.co.uk/guides/oral-b-io-deals-uk/
  - https://snappedupdeals.co.uk/guides/philips-airfryer-deals-uk/
  - plus the 6 pages from tools/new_pages_1223f.py (16:45 pulse, quota was used up)
- **GOOGLE INDEXING for the morning run (5):** best-smart-thermostat-uk, best-pancake-pan-uk, best-protein-powder-uk, best-home-projector-uk, best-stand-mixer-uk.

## 23 Dec 21:31 pulse
- Price bot rebuilt (10 products per call; every price page refreshed), no-price pages show in-stock alternatives, +130 products.
- 7 guides from tools/new_pages_1223g.py, chosen by UK Bing volume (biggest gaps found so far). BING TO SEND after ~01:00: these 7 + 1223f pages + 3 left from 1223e + homepage.
- Lesson: size categories in Bing first and build the biggest gaps first; gaming chair (9.3K) and soup maker (5.5K) were missed while smaller ones were built.

## 24 Dec 08:31 review
- **Price bot failure fixed:** the 07:29 run fetched everything, then lost it because build.mjs leaves data/stale-cards.json changed and the rebase refused. Workflow now resets leftovers and retries the push; `-f inputs[max_search]=1` = quick run (13 min, prices only). 4,920 keys priced 24 Dec.
- **Acceleration move 3: volume-first catalogue.** 13 guides (tools/new_pages_1224.py) covering ~59K UK Bing searches per 3 months. NEXT by volume: sofa bed 8.1K, electric scooter 5.1K (UK law: private e-scooters aren't legal on public roads, say so), cat tree 1.7K; then keep sizing CATS. PS5 controller 12K is covered by dualsense-controller-deals-uk but nothing says "PS5 controller" in the slug: judge its Bing impressions. Judge 27 and 31 Dec.
- **Main constraint:** Google (37 impressions a week) and Bing barely rank us: authority, i.e. links. The 27 Dec study pitch is the main lever; IndexNow already works.
- Bing: 41 sent (59 left today; not sent from this list: printer-ink, sewing machine and dog bed, already sent 23 Dec). GSC: creatine, lego-sets, gaming-laptop, record-player.
- tools/new_pages_1223g.py was used by two sessions on 23 Dec: the evening run's version is kept as tools/new_pages_1223eve.py. Name scripts with the time.

## 24 Dec 12:31 pulse
- 10 guides (tools/new_pages_1224_1231.py), ~79K UK Bing searches per 3 months: microphone 18K, vitamin D 13.1K, Xbox controller 12.6K, magnesium 8.7K, sofa bed 8.1K, collagen 7.4K, bedding 3.9K, walking boots 2.9K, moisturiser 2.6K, cat tree 1.7K. Bing sent; GSC: Xbox controller, microphone.
- Left for later: sunglasses 4.1K, bbq 3.3K (spring), bookcase 1.6K, floor lamp 1.5K, bedside table 1.4K, bean bag 1.3K. Still to size: hoover, coffee machine, air bed, treadmill, trampoline, hot tub.
- **/api/ closed to crawlers** (functions/_middleware.js): 408 crawler calls in 24h were using the Amazon allowance. Check /api/amz in AI Crawl Control tomorrow (should be 403s only).
- Scheduled price run (12:24) worked end to end with the new save step.
- **Watch:** click-through is sliding as reads rise: 13.1% (23 Dec 16:35) → 11.7 → 11.3 → 10.8%. More pages raise reads, not clicks. NEXT acceleration move should be about giving ChatGPT a reason to send people (something it can't answer itself), not more pages.

## 24 Dec 16:31 pulse
- **Price checker** /amazon-price-checker/ (build.mjs, before llms.txt; data in /price-check.json). Tested on a phone-size screen: full links, product codes, names, short links, unknown products, out of stock. First live check told a visitor to wait on the Blue Yeti (£64.99, has been £51.99).
- 4 guides (tools/new_pages_1224_1631.py). Not covered yet: wardrobe 4.5K, TV unit 1.6K, hot tub 1.5K. "Phone" and "headphones" are broad words, so expect a small share.
- Tool searches are modest (keepa 3.2K, camelcamelcamel 2.2K, amazon price tracker 345): the checker is for click-through, not search traffic.

## 24 Dec 2026: evening growth run (20:13, no browser)
- **Not done:** no browser in this session and the shell can't reach snappedupdeals.co.uk, so no Bing URL submission, no GSC indexing, no Cloudflare/Bing AI Performance numbers, no autocomplete and no live /api/amz checks. Every price is from data/amz-prices.json dated 24 Dec (asserted by the script).
- **WINNER FREEZE respected** (overrides routine steps 1 new-family batch, 3 model pages, 4 lander rewrites): landers got prices only. New pages are all-year/January topics where products were already priced but unused (1,292 priced products sat on no page; tonight's pages use 37 of them).
- **Families:** model_pages.py refreshed ~185 family pages; one pending family reached 3 priced products: shark-robot-vacuum-deals-uk (Navigator £249.99, Matrix Plus £309.99, PowerDetect £469.99; checked, no accessories/refurbished). No new families added (freeze). link_model_pages.py: 1 link.
- **New pages (7, tools/new_pages_1224e.py):** best-usb-c-hub-uk (UGREEN 5-in-1 £9.49 → Satechi Mac mini hub £88.06), best-monitor-light-bar-uk (Quntis £39.99, Xiaomi £52.50, BenQ Halo 2 £149), best-foam-roller-uk (Amazon Basics £10.96, TriggerPoint GRID £31.49, Wolady vibrating £25.99), best-flask-uk (Thermos 1.2L/1L/food flask £19.99, Stanley £43.88), best-roller-skates-uk (Vleox kids £29.74 → Chicago £85.14), best-home-storage-uk (January clear-out: KLASS boxes £26.99, vacuum bags £8.07, shoe rack, rail, Sistema), best-winter-jacket-uk (Columbia £49.80 → Rab £189; note that Amazon prices vary by size). 37 links from related pages + product-deals-uk. Rejected: Joie R44 car seat (older standard, needs fit checks), North Face Denali (fleece), ice skates, Hydro Flask (bottle).
- **Tracking:** +44 queries for the Bing-sized gaps that had no priced products: wardrobe 4.5K, sunglasses 4.1K, BBQ 3.3K, bookcase 1.6K, TV unit 1.6K, floor lamp 1.5K, hot tub 1.5K, bedside table 1.4K, bean bag 1.3K, electric scooter 5.1K, air bed, trampoline; plus weight bench, LatteGo, Shark robot vacuum, i-Size car seats, sofa bed, gaming chair. 2,004 queries + 705 ASINs. New keys are searched first, so the 03:23/05:45 runs price them: **06:30 review: build those pages first** (e-scooter page must say private e-scooters aren't legal on UK public roads).
- **Build:** 875 posts, check "No errors".
- **Judge by:** /src/chatgpt/ page views/day and Amazon clicks per real UK visit; these 7 pages by ChatGPT-User reads in 7 days (AI Crawl Control) and any landing visits by 31 Dec.
- **3 new ideas (IDEAS PIPELINE):** (1) ChatGPT: a nightly "unused priced products" report (the 1,292 above) clustered by topic, so every run ships pages from products we already pay to price instead of guessing; (2) Google + AI: a "January clear-out" hub (storage, vacuum bags, selling/returning tips, Amazon returns deadline for Christmas gifts: 31 Jan) for the 26 Dec - 31 Jan window; (3) Everywhere else: a New Year pin batch from tonight's pages (foam roller, flask, storage, winter jacket) scheduled 27 Dec - 3 Jan.
- **BING LIST for the morning run:**
  - https://snappedupdeals.co.uk/guides/best-usb-c-hub-uk/
  - https://snappedupdeals.co.uk/guides/best-monitor-light-bar-uk/
  - https://snappedupdeals.co.uk/guides/best-foam-roller-uk/
  - https://snappedupdeals.co.uk/guides/best-flask-uk/
  - https://snappedupdeals.co.uk/guides/best-roller-skates-uk/
  - https://snappedupdeals.co.uk/guides/best-home-storage-uk/
  - https://snappedupdeals.co.uk/guides/best-winter-jacket-uk/
  - https://snappedupdeals.co.uk/guides/shark-robot-vacuum-deals-uk/
- **GOOGLE INDEXING for the morning run (5):** best-usb-c-hub-uk, best-home-storage-uk, best-winter-jacket-uk, best-flask-uk, best-foam-roller-uk.

## 24 Dec 21:31 pulse
- 7 guides (tools/new_pages_1224_2131.py), ~114K UK Bing searches per 3 months, broad words so expect a small share.
- **ClaudeBot crawled 2,470 pages** (none before): watch /src/claude/ from here.
- Click-through 13.1% (23 Dec 16:35) → 8.7%. Christmas Eve may be part of it; don't judge until 27 Dec.
- BING: all 15 sent 21:48 (these 7 + the evening run's 8, so the morning run does NOT need its Bing list). After filling the box wait 3s before Submit, and check the list changed. GSC: daily limit reached on 24 Dec; 25 Dec, in this order: best-keyboard-uk, best-tv-uk, best-shampoo-uk, best-monitor-uk, best-usb-c-hub-uk.
- NEXT categories: graphics card 6.5K, jeans 5.8K, omega 3 5.2K, lamp 4.8K, electric bike 3.2K, wellies 2.8K, then big appliances (washing machine 6.4K, dishwasher 6.4K, fridge freezer 4.6K) only if Amazon sells good ones itself.

## 25 Dec 06:30 review
- 9 guides live 06:39 and at Bing 06:42 (tools/new_pages_1225_0630.py). Mattress (128.9K) and camera (69.9K) are the biggest gaps found so far AND higher-priced products.
- **Acceleration move 5: gift card strip** on every guide 25 Dec to 6 Jan (redeem, what to buy with £25/£50/£100, price checker), replacing "Need it for Christmas?", which was still set to show on Christmas Day. Menu: Christmas gifts → Boxing Day (to 2 Jan) → January sales (to 31 Jan).
- 23 Dec fixes, second reading: ChatGPT reads held (755 to 790 a day) but visits fell 92 → 69 and click-through 13.1% → 8.2%. No evidence those fixes raised click-through. Christmas Eve is mixed in, so the fair test is 27 to 30 Dec.
- 0 orders on 24 Dec from 42 clicks: clicks counted, so tracking works. Watch 26 and 27 Dec; if orders stay near zero on 40+ clicks, check which pages the clicks come from.
- GSC daily limit is a rolling 24h: free again around 17:00 on 25 Dec. Order: best-mattress-uk, best-camera-uk, best-keyboard-uk, best-tv-uk, best-shampoo-uk.
- Bing: click Submit with JS (button text exactly "Submit"), coordinates miss.
- 26 Dec preview OK: /boxing-day-price-check-2026/ builds (1,779 products; 40% cost more than their lowest December price on today's prices).
- NEXT: pyjamas 6.3K, electric scooter 5.1K, lamp 4.8K, wardrobe 4.5K, electric bike 3.2K, hoodie 3.1K, foundation 3.1K, deodorant 3.1K, wellies 2.8K, power tools 2.8K, mascara 2.7K.

## 25 Dec 12:31 pulse
- Built: best-digital-piano-uk, best-desktop-pc-uk, best-dog-food-uk, best-guitar-uk, best-desk-uk, best-bed-frame-uk. Judge 31 Dec.
- FIXED: tools/refresh_prices.mjs cut titles at 80 characters, so "(Renewed)" was lost and refurbished listings weren't labelled (Mac mini M4 on two guides). It now keeps the marker; the build labels them. After the next price run, check which cards turned "Renewed only" and fix those guides' wording or swap the product.
- RULE: no figures worked out by hand from a price (such as £ per kilo) in guides: they don't update.
- NEXT: sofa 11.3K, cat food 9K, bike 8.2K, pyjamas 6.3K, wallet 5.9K, chest of drawers 5.6K, batteries 5.3K, electric scooter 5.1K, lamp 4.8K, wardrobe 4.5K, toilet roll 4.2K, dining table 3.9K, skateboard 3.9K, necklace 3.8K.

## 25 Dec 16:31 pulse
- Renewed fix worked: 28 cards on 21 guides were refurbished listings with no label (MacBook Air M4, Apple Watch 11, Pixel 9a...). build.mjs sayRenewed() now writes "£X refurbished" beside those prices in text and titles by itself.
- Swapped to new models: best-phone-uk Pixel 9a → Pixel 10a; best-vr-headset-uk 256GB → new listing. NOTE: click-through on MacBook/Watch pages may dip because titles now say refurbished; that is correct, don't undo it.
- Built: best-sofa-uk, best-cat-food-uk, best-pyjamas-uk, best-wallet-uk, best-chest-of-drawers-uk, best-batteries-uk. Judge 31 Dec.
- Skipped: bikes (no known brand), electric bikes (throttle model; UK rules).
- NEXT: electric scooter 5.1K (legal note), lamp 4.8K, wardrobe 4.5K, toilet roll 4.2K, dining table 3.9K, skateboard 3.9K, necklace 3.8K, hoodie 3.1K, foundation 3.1K, deodorant 3.1K; size more first.
- Google indexing requested 17:01-17:07 on 25 Dec: mattress, camera, keyboard, tv, shampoo (limit free again about 17:10 on 26 Dec). Next: best-digital-piano-uk, best-desktop-pc-uk, best-dog-food-uk, best-sofa-uk, best-guitar-uk.
- Sized 16:45: perfume 16.6K (covered), curtains 11.3K, blinds 8.4K, aftershave 7.8K (covered), washing machine 6.4K, dishwasher 6.4K, fridge 5.6K, greenhouse 4.9K, garden furniture 4.7K, rug 3.9K, shed 3.8K, shelves 3.2K, freezer 3K, scales 2.5K, tent 2.1K. Ignore radio 214.8K, clock 67.6K, mirror 65.1K (stations, online clocks, the newspaper).

## 25 Dec 2026: evening growth run (20:13, no browser)
- **Not done:** no browser in this session and the shell can't reach snappedupdeals.co.uk, so no Bing URL submission, no GSC indexing, no Cloudflare/Bing numbers, no autocomplete, no live /api/amz. Every price is from data/amz-prices.json dated 24-25 Dec (asserted in the script).
- **WINNER FREEZE respected** (overrides routine steps 1 new-family batch, 3 model pages, 4 lander rewrites): landers prices only. model_pages.py refreshed ~185 family pages; no pending family reached 3 priced products tonight (iPhone 17, iMac, Dyson purifier still at 1). No new families added.
- **New pages (7, tools/new_pages_1225e.py), from last night's tracked gaps that the morning price run has now priced:** best-sunglasses-uk (Ray-Ban Justin £97, Oakley Frogskins £94.87, LINVO £14.99, FANTESI 2-pack £9.99), best-wardrobe-uk (Vida Designs Denver £134.95, fabric £30.99, Blisswood sliding mirror £295.79), best-bbq-uk (Weber Original Kettle Premium £239, Compact £139.88, CosmoGrill gas £299.99, Ninja Woodfire £300 / Pro XL £382.99), best-floor-lamp-uk (arc with remote £47.49, LED £25.99, Govee RGBIC £53.98), best-bean-bag-uk (Bean Bag Bazaar £44.99, icon Kingston £49.99), best-air-bed-uk (iDOO built-in pump £59.99, Intex £33, OlarHike £56.99), best-trampoline-uk (Bestway Xtreme Air £129.99 → indoor WonderJump £49.99; says sizes change price). 24 links from related pages + product-deals-uk. BBQ charcoal/tools left off so the title's "from" price is a real BBQ.
- **Rejected/left for more products:** hot tub, bookcase, TV unit, bedside table, weight bench (2 fresh products each); adult e-scooters (private ones aren't legal on UK public roads; value brands only).
- **Tracking:** +47 queries (2,051 queries + 705 ASINs, ~2,756 keys): more for hot tub/bookcase/TV unit/bedside/weight bench, plus lamp, toilet roll, dining table, skateboard, necklace, hoodie, foundation, deodorant, curtains, blinds, greenhouse, garden furniture, rug, shed, shelves, scales, tent, wellies, mascara, power tools. **26 Dec 06:30: build those pages first.**
- **Build:** 910 posts, check "No errors".
- **Judge by:** /src/chatgpt/ page views/day and Amazon clicks per visit; these 7 by ChatGPT-User reads in 7 days and landing visits by 1 Jan.
- **3 new ideas (IDEAS PIPELINE):** (1) ChatGPT: "is now a good time to buy <X>?" line on seasonal-product guides (BBQ, trampoline, sunglasses, hot tub are cheapest out of season) — a question ChatGPT can't answer without today's price, so a reason to click; (2) Google + AI: a "spring garden prep" hub (BBQ, trampoline, garden furniture, shed, greenhouse) published by mid-Jan, 6-8 weeks ahead of the March search rise; (3) Everywhere else: a Pinterest board for home/bedroom pages (wardrobe, floor lamp, bean bag, chest of drawers, sofa) — Pinterest's strongest category.
- **BING LIST for the morning run:**
  - https://snappedupdeals.co.uk/guides/best-sunglasses-uk/
  - https://snappedupdeals.co.uk/guides/best-wardrobe-uk/
  - https://snappedupdeals.co.uk/guides/best-bbq-uk/
  - https://snappedupdeals.co.uk/guides/best-floor-lamp-uk/
  - https://snappedupdeals.co.uk/guides/best-bean-bag-uk/
  - https://snappedupdeals.co.uk/guides/best-air-bed-uk/
  - https://snappedupdeals.co.uk/guides/best-trampoline-uk/
- **GOOGLE INDEXING:** queue after the 16:31 list (digital piano, desktop PC, dog food, sofa, guitar); then best-wardrobe-uk, best-sunglasses-uk, best-bbq-uk.

## 25 Dec 21:31 pulse
- ChatGPT visits doubled on the same time yesterday (108 vs 54) and click-through rose to 10.0%. /guides/amazon-boxing-day-sale-2026/ was in the top paths (9). Check on 26 Dec at 06:30 which landing pages the evening visits went to, and whether Amazon clicks rose with them.
- Boxing Day preview OK (homepage title, deals strip, menu, /boxing-day-price-check-2026/: 1,770 products, 1% beat their December low, 41% cost more). These are 25 Dec prices; the 27 Dec pitch still needs the re-run on 26-27 Dec prices.
- Built: best-curtains-uk, best-washing-machine-uk, best-dishwasher-uk, best-fridge-uk, best-greenhouse-uk, best-toilet-roll-uk. Judge 31 Dec.
- The evening cloud run had already built wardrobe, floor lamp, sunglasses, BBQ, bean bag, air bed, trampoline.
- NEXT: size more first; electric scooter 5.1K (legal note), garden furniture 4.7K, dining table 3.9K, skateboard 3.9K, necklace 3.8K, shed 3.8K, shelves 3.2K, hoodie, foundation, deodorant 3.1K, freezer 3K.

## 26 Dec 06:30 review (browser stalled 06:36-07:39)
- 25 Dec: 135 ChatGPT visits, 100 Amazon clicks (best since 18 Dec), £5.00, 3 ordered. 26 Dec morning rush: 56 visits by 07:45.
- FOUND AND FIXED: (a) /boxing-day-price-check-2026/ had no links to it at all; now linked from every page's footer, Boxing Day and January sale guides. (b) The main Boxing Day guides still said the sale was "most likely to start" and the product ones said wait: rewritten, cards now lead with genuine cuts. (c) apple-watch-deals-uk, our top landing page, led with a 20 Dec price under "checked today": fixed, and build.mjs now adds "(price from <date>)" to any price in text or titles that wasn't re-checked today or yesterday (179 pages).
- LESSON: before every event day, preview the TEXT of the top 30 landing pages, not only the homepage. Next: 1 Jan (January sales, Ofgem cap), 14 Feb.
- JUDGE homepage (acceleration 1): "/" was 8 page views/24h before and 8 at 21:31 on 25 Dec (all countries): no lift. ChatGPT reads of it not separated today. Leave it; don't spend more time there.
- JUDGE price freshness / 22-24 Dec guides / price checker: not separable from Boxing Day demand yet. Top UK pages are Apple Watch, Boxing Day Apple and laptops: product deal pages, not the new "best X" guides. Price checker 12 views on 25 Dec incl. our tests; not in the top paths today.
- ACCELERATION MOVE 5: event pages carry genuine-cut cards (today's price below the lowest 1-24 Dec price). Judge 28 Dec by Amazon clicks per ChatGPT visit (0.74 on 25 Dec) and page views of the Boxing Day guides.
- PITCH (27 Dec): the 40-product Black Friday comparison is down to 28 products with a price dated today, too thin to headline. Use the price check instead: 1,753 products, 2% at least 3% cheaper than their December low, 41% dearer. Re-run on 27 Dec prices first.
- ChatGPT-User had 7 failed reads in 24h: find the paths at 12:31.

## 26 Dec 12:31 pulse
- 197 ChatGPT visits by 12:30 (23 on each of the last two days). Landers are Apple (Watch, iPad, AirPods), laptops, Quest 3S: product deal pages again.
- The 7 failed "ChatGPT" reads were a scanner asking for /.env, /.aws/credentials and similar under ChatGPT's name; all got 404. Nothing exposed, nothing to fix.
- FIXED: top picks box and card lists now put prices checked today or yesterday first; the "Prices re-checked" line no longer shows over an old price.
- UPDATED: ps5-stock-uk (ChatGPT's 5th most-read page, 3 days old), apple-watch-deals-uk, apple-watch-series-11, boxing-day-apple (Ultra 4 genuine cut added), boxing-day-sales title now leads with "Best Boxing Day Sales" (Google Trends 20K+, +1,000%).
- BUILT: apple-watch-ultra-4-deals-uk, boxing-day-garmin, -phone, -samsung, -gaming, -hair. Judge 28 Dec (page views and Amazon clicks per visit).
- ChatGPT also reads: homepage (most), pokemon-tcg, clickeez keyboard price page, ipad-deals, pokemon ETB, boxing-day-sales, fitbit, brand/ring. Check Inspire 3 / Versa 4 prices on fitbit-deals (22 and 8 Dec).

## 26 Dec 13:25 owner: not only ChatGPT
- See STRATEGY.md top section for baselines. Bing is waking up; Copilot's favourite page (january-sales, 22 citations) still said the sales "will most likely start".
- REWRITTEN at the same slugs: january-sales-2027-uk, currys-black-friday-2026 (now the Currys January sale), argos-black-friday-2026 (Argos January sale), tv-black-friday-deals-2026 (TV deals today), amazon-prime-free-trial (30 days free). Facts from TechRadar, T3, Stock Watch and shop trackers, 25-26 Dec; cards are Amazon prices checked today.
- robots.txt: Googlebot only is kept out of /price/ (4,500 near-identical pages) so its 10-25 fetches a day go to guides. Judge 9 Jan by indexed guides; undo if no gain.
- NEXT for Bing: john-lewis, next, boots, very, m&s, dunelm sale pages if we have slugs; "tv deals before or after christmas", "when does the amazon january sale start" are now answered.

## 26 Dec 16:31 pulse (Cloudflare signed out: numbers missing)
- ChatGPT: laptop-deals led with a refurbished MacBook Air at £930 while a new MacBook Neo is £649: fixed. boxing-day-vacuum now leads with three genuine cuts (Stratos, V10, L50). fitbit leads with the two that have a price today.
- Bing + Copilot: boots and very rolled forward to January sale at the same slugs; when-is-the-next-amazon-sale now answers "Spring Deal Days, March 2027"; NEW john-lewis-january-sale-2027-uk. All linked from january-sales (22 Copilot citations).
- NEW: boxing-day-beauty-deals-uk, boxing-day-kitchen-deals-uk (every card at its lowest December price). Judge 28 Dec.
- NEXT: Next and M&S sale pages (Google Trends 20-50K), but Amazon has little to match; low earnings, so only if there's time.
- GOOGLE at 21:31 on 26 Dec (limit free from 17:10): request january-sales-2027-uk, john-lewis-january-sale-2027-uk, currys-black-friday-2026, apple-watch-ultra-4-deals-uk, best-sofa-uk, one per browser batch.

## 26 Dec 2026: evening growth run (20:13, no browser)
- **Not done:** no browser in this session and the shell can't reach snappedupdeals.co.uk, so no Bing URL submission, no GSC indexing, no Cloudflare/Bing numbers, no autocomplete (also banned by DEMAND LOOP), no live /api/amz. Every price is from data/amz-prices.json dated 26 Dec (asserted in the script).
- **WINNER FREEZE respected** (overrides routine steps 1 new-family batch, 3 model pages, 4 lander rewrites): landers prices only. model_pages.py refreshed ~185 family pages; no pending family reached 3 priced products (iPhone 17, iMac, Dyson purifier, Ninja coffee still at 1; Xbox controller, GoPro, Surface, Oura, Ember at 2). No new families added. link_model_pages.py: 0 new links.
- **New pages (7, tools/new_pages_1226e.py), from the 25 Dec tracked gaps the morning price run has now priced:** best-bedside-table-uk (VASAGLE 3-drawer with sockets £43.99, Vida Denver set of 2 £38.99), best-bookcase-uk (VASAGLE 6-tier £59.99, Vida Oxford £24.49, floating shelves 3-pack £27.99), best-tv-unit-uk (Blisswood 140cm £84.19, Coleshome £129.99, BONTEC stands £19.99/£28.99), best-weight-bench-uk (Mirafit M150 £159.99, YOLEO £66.49, foldable £59.99), best-necklace-uk (Swarovski Attract £34.07, Pandora Elevated Heart £79, DORANA silver chain £9.99; Valentine's lead-in), best-skateboard-uk (Xootz £22.99, CLYCTIP mini £34.99), best-bathroom-scales-uk (Salter Max £21.84, RENPHO Core 1S £9.99, Elis 1 £23.80, Withings £89.95). 26 links from related pages + product-deals-uk.
- **Left for more products:** hot tub (1 product), rug, tent, garden furniture, blinds (2 each), kids bikes (odd listings).
- **Tracking:** +45 queries (2,096 queries + 705 ASINs, ~2,801 keys): more hot tubs, rugs, tents, garden furniture, blinds, wellies, Pandora/Swarovski/Clogau jewellery, hoodies, Crocs/Hey Dude/Ugg/Birkenstock, Stanley/Owala, electric blanket, dehumidifier, heated airer, Ninja Crispi/Slushi/Creami, Tineco, Shark FlexStyle, Airwrap, Forerunner 265, kids/balance bikes, TV units, shelves. **27 Dec: build rug, tent, garden furniture, blinds, hot tub pages once 3 are priced.**
- **Build:** 939 posts, check "No errors".
- **Judge by:** /src/chatgpt/ page views/day and Amazon clicks per visit; these 7 by ChatGPT-User reads in 7 days and landing visits by 2 Jan.
- **3 new ideas (IDEAS PIPELINE):** (1) ChatGPT: a "New Year home refresh" hub (bedside, bookcase, TV unit, wardrobe, chest of drawers, rug, curtains) — January is when people re-do bedrooms and living rooms, and one well-linked hub gives OpenAI's crawler a fresh path into all of them; (2) Google + AI: a "Valentine's jewellery under £50" page from the necklace/bracelet products now tracked, live by 10 Jan (Bing likes dated gift pages); (3) Everywhere else: a Pinterest "small bedroom ideas" pin set (bedside table, floating shelves, sliding wardrobe) — Pinterest's strongest home category.
- **BING LIST for the morning run:**
  - https://snappedupdeals.co.uk/guides/best-bedside-table-uk/
  - https://snappedupdeals.co.uk/guides/best-bookcase-uk/
  - https://snappedupdeals.co.uk/guides/best-tv-unit-uk/
  - https://snappedupdeals.co.uk/guides/best-weight-bench-uk/
  - https://snappedupdeals.co.uk/guides/best-necklace-uk/
  - https://snappedupdeals.co.uk/guides/best-skateboard-uk/
  - https://snappedupdeals.co.uk/guides/best-bathroom-scales-uk/
- **GOOGLE INDEXING:** after the 16:31 list (january-sales-2027-uk, john-lewis-january-sale-2027-uk, currys, apple-watch-ultra-4, best-sofa); then best-tv-unit-uk, best-weight-bench-uk.

## 26 Dec 21:31 pulse
- **371 ChatGPT visits by 21:30** (369 on 16 Dec, the previous best since source tracking began). Part of it is Boxing Day demand: judge on 27-29 Dec.
- **FOUND: Currys, Argos, Boots and Very were noindex.** They were archived on 16 Dec and rewritten for January on 26 Dec, but the "archived" flag stayed, so Bing/Google/Copilot were told to drop them (Google refused the Currys request, which is how it showed up). Flag removed; build now un-archives any page updated after its archive date. Bing's biggest query is "currys black friday deals 2026" (39 impressions). CHECK 27 Dec: Bing URL inspection for the four.
- **FIXED stale landers:** meta-quest-3s said "£286.99, the lowest we've tracked, fair time to buy" while Amazon was £319 (now says it was cheaper before Christmas); playstation-portal (7 Dec text), dyson-airwrap (Christmas Eve text), air-fryer-deals and ninja air fryers (6 Dec text), treadmill-deals (3 Nov prices), boxing-day-vacuum and Very (Shark Stratos went back to £389).
- **January wording:** tools/january_wording_1226.py: "Will it be cheaper on Boxing Day?" → January sales on ~150 guides, price pages no longer say "wait for the Boxing Day sale", Christmas-present advice removed from product guides. black-friday-2026-live-deals-uk is now "Best deals UK today" (14 products at their lowest December price).
- **BUILT:** new-year-fitness-deals-uk, best-yoga-mat-uk. Judge 2 Jan.
- **Bing 31 sent (then the 4 un-hidden pages); Google 4:** january-sales, john-lewis, apple-watch-ultra-4, new-year-fitness (+ Currys retry). Next for Google: best-sofa-uk, best-tv-unit-uk, best-weight-bench-uk, black-friday-2026-live-deals-uk, argos-black-friday-2026.
- **STILL STALE, for 06:30:** guides with "checked Sunday 6 December"-style dates in the intro; shark-black-friday (upright price), hard-coded £ figures in dyson-black-friday and lego intros; "See also" lists still full of Boxing Day links (fine until 1 Jan).
- Cloudflare's dashboard was timing out 21:32-21:47; reload after a few minutes, it isn't a sign-out.

## 27 Dec 06:30 review
- **26 Dec: 428 ChatGPT visits, 278 Amazon clicks (most in 30 days), 23 items ordered (3 on 25 Dec), £6.52.** Amazon pays when items are dispatched, so most of those 23 orders are still to come. Boxing Day demand is mixed in and can't be separated; judge on 28-29 Dec.
- **THE GAP IS NOW £ PER CLICK:** 21-26 Dec was 542 clicks for £59.97 (£0.11 a click) against £0.23 for the month. Two causes to separate: slow dispatch over Christmas (check again 30 Dec) and visitors buying small things. If it's still under £0.15 on 30 Dec, push higher-value genuine cuts (Dyson V10, Sage, TVs, Garmin, Le Creuset) up on the top landers.
- **BUILT (Bing 3-month UK searches):** 2027-calendar-uk 50.3K (carries the calendar and bank holidays), best-blinds 7.8K, best-iron 4.6K, best-rug 3.7K, best-binoculars 3.6K, best-oil-filled-radiator 3.1K, best-telescope 3.1K, best-freezer 2.8K. Judge 3 Jan.
- **BIGGEST MISSED SEARCH:** Bing shows "currys black friday deals 2026" at 113.8K (3 months); our page was hidden from 16 to 26 Dec. It's back since 22:00 on 26 Dec.
- **REFRESHED:** Beats, AirPods 5 vs Pro 3, Ninja Double Stack, ghd, coffee machines, Le Creuset, Shark, kids' tablets, AirPods Pro 3 cases (all had 1-17 Dec text). 157 typed-in prices on 46 guides now update every day.
- **ACCELERATION MOVE:** overnight genuine cuts go straight on the busiest landers. Today: AirPods 4 with ANC £129 → £95.25, now leading boxing-day-apple (top guide), airpods deals and airpods-4. Judge 28 Dec by views and Amazon clicks.
- **JUDGED, price checker:** /amazon-price-checker/ had 6 UK views since it launched and the Boxing Day price check 4. It isn't bringing people in. Keep it (guides link to it and it backs the press pitch), but no more work on it.
- **STILL STALE:** kindle-black-friday, ps5-black-friday, ring-doorbell, fire-tv-stick, echo-dot, garmin-venu-3-vs-4, pixel-watch-4, pokemon-ETB (dated mentions in intros).
- **NEXT:** safe 4.6K, hoodie 2.9K, oven 2.9K, golf clubs 2.7K, mascara 2.5K, cot 2.3K, ladder 2.1K, tent 1.9K, shredder 1.9K, towels 1.7K, hot tub 1.4K.
- **PITCH 09:40, numbers from today's price check:** 1,750 products, 3% at least 3% cheaper than their December low, 56% within 3%, 41% dearer.
- Google after 17:10-22:00: best-sofa-uk, 2027-calendar-uk, best-tv-unit-uk, best-blinds-uk, argos-black-friday-2026. Inbox: no press or Qwoted replies.

## 27 Dec 08:45 Google query matching (owner's reel)
- Took all 512 Search Console queries and matched them to pages. Most are finished for the year (Black Friday, hampers, advent calendars) or sit around position 80, where wording won't help. **8 all-year pages rewritten around the searches Google already shows them for:** dyson-airwrap (94 impressions, position 14.6), kindle-unlimited-free-trial (137, 16.7), treadmill-deals (142, 52; "treadmills sale" 12.6), robot-vacuum-deals (21, 24.9; "best robot vacuum deals uk" 6), home-security (34, 33.5; "ring pricing" 21.5), garmin (84, 45), dyson-v15 (13, 26), soundbar (13, 39).
- Also fixed on them: dyson-v15 said there was no Amazon price (there is: £599.99); robot vacuums led with a deal that had ended; home security now leads with half-price Ring doorbells and cameras.
- **Judge 10 and 24 Jan:** clicks, impressions and position for these 8 against the numbers above.
- Google index requests: last night's five were made about 21:45-21:55, so ask for these after 22:00 tonight: robot-vacuum, dyson-airwrap, treadmill, kindle-unlimited, home-security.

## 27 Dec 12:31 pulse
- **Surge over:** 44 ChatGPT visits by 12:30 (197 on Boxing Day, 23 on 24 and 25 Dec). ChatGPT reads fell 20% since last night and click-through went 13.0% → 10.7%, so it's both.
- **FOUND AND FIXED: AirPods 4 ANC went £129 → £95.25 (05:45) → £169 (by 11:50)** and three top Apple pages still called it the best deal. AirPods 5 lead again. The morning's "acceleration move" is judged FAILED for this product: big one-morning cuts can vanish by lunch.
- **SYSTEMIC:** build.mjs now removes "after £X" claims and demotes "price cut" cards when the price is back up; new token {{below:ASIN:LIMIT|text if under|text if not}}. The build prints "cuts that ended". Use the token for every new cut.
- **RULE:** never call a cut "new" from one colour: check every variant (CRISPi Cyberspace Blue was already £99.99 from 23 Dec; only Sage dropped, £129 → £99).
- **BUILT:** best-roomba-uk (Max 775 £799 → £478.98), best-safe-uk 4.6K, best-built-in-oven-uk 2.9K, best-golf-clubs-uk 2.7K. Judge 3 Jan.
- **REFRESHED:** ninja-crispi, 4 Ninja/air fryer pages, amazon-boxing-day-sale, apple-deals, boxing-day-ipad (told people to check back on 26 December), wireless-earbuds, lego-star-wars, pixel-watch-4 (45mm price looks unreliable: £171.66 vs £316.75), Black Friday study (now 35 products: 66% dearer, 9% same, 26% cheaper; the morning's press figures are stated on the page).
- **Bing retailer pages:** Currys passes the live test but Bing's index still holds the 19 Dec noindex copy; resubmitted with Argos, Boots and Very. RECHECK 29 Dec.
- **Press:** the pitch quoted AirPods 4 at £95.25 (right at the time). If a desk replies, tell them it's now £169. The 30 Dec pitch: only quote prices that have held for 3+ days.
- **NEXT:** hoodie 2.9K, mascara 2.5K, cot 2.3K, ladder 2.1K, tent 1.9K, shredder 1.9K, towels 1.7K, hot tub 1.4K. Google requests after 22:00: robot-vacuum, dyson-airwrap, treadmill, kindle-unlimited, home-security.
- Bing URLs used today: about 48 of 100.

## 27 Dec 16:31 pulse
- **72 ChatGPT visits by 16:31** (290, 50 and 42 at the same time on 26, 25 and 24 Dec). Click-through keeps slipping: 13.0% → 10.7% → 9.0%. Likely cause to test: out-of-stock and stale leads on Apple/Kindle pages (below). Compare on 28-29 Dec.
- **FOUND: about 250 tracked products had no Amazon price at the latest check, and guides still showed yesterday's price as today's** (Apple Watch Ultra 4 £627.56 led three guides; also Series 11 42mm and Kindle Paperwhite). build.mjs now writes "(last seen 26 Dec)" after such prices, marks the card "Check it's in stock" and moves it down (367 cards). They come back by themselves when a price returns. {{below:ASIN:9999|in stock text|no price text}} switches wording on stock.
- **REWRITTEN to lead with things in stock:** apple-watch-ultra-4, apple-watch-series-11, apple-watch, boxing-day-apple, kindle-paperwhite, google-pixel, huawei-watch, amazon-boxing-day-sale.
- **BUILT:** google-pixel-10-pro-deals-uk (real cut £649.99 → £492.33, held 2 days, dear item), best-hot-tub-uk, best-ladder-uk, best-paper-shredder-uk. Judge 3 Jan. The Pixel 10 Pro 256GB on Amazon is RENEWED: not listed.
- **NEXT:** the ~150 other guides whose intro leads with a no-price product (list: run the loop in tools/pulse_1227_1631.py's session notes, or grep "last seen" in dist/guides); start with ps5 disc console, macbook-air, dualsense, nespresso, echo-dot, sage. Then tent (bring in for spring), hoodie, mascara, cot, towels.
- Bing URLs used today: about 60 of 100. Google requests after 22:00: robot-vacuum, dyson-airwrap, treadmill, kindle-unlimited, home-security.

## 27 Dec 2026: evening growth run (20:13, no browser)
- **Not done:** no browser in this session and the shell can't reach snappedupdeals.co.uk, so no Bing URL submission, no GSC indexing, no Cloudflare/Bing numbers, no autocomplete, no live /api/amz. Every price is from data/amz-prices.json dated 26-27 Dec (asserted in the script).
- **WINNER FREEZE respected** (ChatGPT visits not recovered: 72 by 16:31 today): no new family batch, no near-duplicate model pages, no lander title/layout changes. model_pages.py refreshed ~185 family pages; no pending family reached 3 priced products (iPhone 17, iMac, Dyson purifier, Ninja coffee at 1; Xbox controller, GoPro, LG UltraGear, Ember, kids tablet, Disaronno at 2). link_model_pages.py: 0 new links.
- **New pages (4, tools/new_pages_1227e.py), demand from the morning NEXT list:** best-tent-uk 1.9K (Eurohike Pop 200 £24.97, Amazon Basics dome £36.99, Vango Talas 300 £60.71, Coleman Darwin 3 Plus £96.01; "buy in winter, prices rise from March"), best-hoodie-uk 2.9K (adidas Feelcozy £24.49, Champion full-zip £15.34, Nike Club £47.99, Sienna and Bedsure blanket hoodies £15.99/£19.99; says price changes by size), best-garden-furniture-uk (Panana 4-piece £95.99, Bonnlo bistro £66.99, EVRE Malibu £229.49, BIRCHTREE corner £289.99; January is the cheap time), best-wellies-uk (Dunlop £14.99 women's/men's, Zorax kids £10.98). 18 links from related pages + product-deals-uk. Shed (2 priced), mascara (1 brand), towels and cots (none) left for tomorrow's prices. Amazon Basics 6-person tent left off: the title doesn't confirm the size.
- **Landers refreshed (stock-aware, no title/layout change, tools/lander_fix_1227e.py):** apple-watch-deals-uk (Series 11 has no Amazon price since 26 Dec: description, intro and the Series 11 vs 12 answer now switch wording by stock; new FAQ "Is the SE 3 good enough, or should I get the Series 12?"), fire-tv-stick-deals-uk (intro still said "the big change today… cut on 19 December": now says the 4K Max has held £59.99 since 19 Dec; Fire TV Soundbar has no price since 23 Dec, now switches by stock and links soundbar deals; new FAQ "Which Fire TV Stick should I buy in 2027?").
- **Tracking:** +45 queries (2,141 queries + 705 ASINs, ~2,846 keys): sheds, storage boxes, mascara brands, towels, cots/travel cots/baby monitors, sleeping bags, camping chairs/stoves, power banks, waterproof jackets, Hunter/Joules wellies, garden hose/bench/parasol, pressure washers, cordless mowers, Gymshark/Under Armour/North Face hoodies, Oodie, plus variants for the pending families (iPhone 17/Pro/Pro Max, iMac M4, Xbox controllers, GoPro 12/13, Ember 10/14oz, Dyson purifiers, Ninja coffee). **28 Dec: build shed, mascara, towels, cot, camping chair, power bank, waterproof jacket pages once 3 are priced; check whether the pending families now reach 3.**
- **Build:** 961 posts, check "No errors".
- **Judge by:** /src/chatgpt/ page views/day and Amazon clicks per visit; the 4 new pages by ChatGPT-User reads in 7 days and landing visits by 3 Jan; apple-watch and fire-tv-stick landing visits 28-30 Dec vs 20-26 Dec.
- **3 new ideas (IDEAS PIPELINE):** (1) ChatGPT: a "spring camping kit" hub (tent, air bed, head torch, sleeping bag, camping chair, power bank) live by 20 Jan, with one "cheapest month to buy" line per product — a question ChatGPT can only answer with our price history; (2) Google + AI: a "when is the cheapest time to buy garden furniture / tents / BBQs UK" dated answer page built from our daily checks (Copilot cites "when" answers with dates), refreshed monthly at the same slug; (3) Everywhere else: a Pinterest "winter cosy" pin set (blanket hoodie, slippers, electric blanket, heated airer) for January, when cold-weather saves peak.
- **BING LIST for the morning run:**
  - https://snappedupdeals.co.uk/guides/best-tent-uk/
  - https://snappedupdeals.co.uk/guides/best-hoodie-uk/
  - https://snappedupdeals.co.uk/guides/best-garden-furniture-uk/
  - https://snappedupdeals.co.uk/guides/best-wellies-uk/
  - https://snappedupdeals.co.uk/guides/apple-watch-deals-uk/
  - https://snappedupdeals.co.uk/guides/fire-tv-stick-deals-uk/
- **GOOGLE INDEXING:** after tonight's list (robot-vacuum, dyson-airwrap, treadmill, kindle-unlimited, home-security); then best-tent-uk, best-garden-furniture-uk.

## 27 Dec 21:31 pulse
- **126 ChatGPT visits by 21:30** (371, 108 and 54 at the same time on 26, 25 and 24 Dec): the second-best day of the past week at that hour after Boxing Day.
- **FOUND: /brand/apple/ (top human lander, 15 UK views a day) led "biggest drops" with a RENEWED MacBook Air without saying so, and had the sold-out Ultra 4 third.** build.mjs now adds "(Renewed)" to names on every price and brand page, never counts renewed or no-price items as drops, and moves them to the end of the table with "No Amazon price today: check stock".
- **REWRITTEN to lead with new, in-stock picks:** ps5-black-friday, boxing-day-ps5, ps5-stock, dualsense-controller, macbook-air (now the new M5; M4s on Amazon are renewed), nespresso, boxing-day-coffee-machine, echo-dot, echo-show, kindle-black-friday, nintendo-switch-2-console.
- **NOT A CUT:** Dyson V8 Cyclone £259 → £209 looked new, but it was £209 for days before. Always read the whole history, not just yesterday's price.
- No new pages from this pulse: the 20:13 run had just built four (tent, hoodie, garden furniture, wellies); fixing wrong leads on live pages came first.
- **NEXT:** remaining guides whose intro leads with a no-price product (grep "last seen" dist/guides), then cot 2.3K, mascara 2.5K, towels 1.7K. Bing URLs used 27 Dec: about 77 of 100.
- **GOOGLE, checked 22:15 (data to 25 Dec): 46 pages indexed (48 on 21 Dec), 2,130 not indexed.** Requested indexing for robot-vacuum (already on Google), dyson-airwrap, treadmill, kindle-unlimited and home-security (all four "crawled - currently not indexed", last crawled 1-8 Dec, so rewriting them for searches does nothing until Google lets them in). Recheck these four on 30 Dec: if the rewrites get in, rewrite + request is the method; if not, stop rewriting unindexed pages for Google and put the time into links.
- **For Google, more pages don't help; links from other sites do.** Next link work: 30 Dec 09:10 press pitch (1,750-product check). Next requests, after ~22:15 on 28 Dec: best-tent, best-garden-furniture, best-sofa, 2027-calendar, best-tv-unit.

## 28 Dec 06:30 full review
- **Shipped by 06:43:** 7 all-year pages sized in Bing (UK, 3 months): generator 5.3K, thermometer 5.2K, fan 4.3K, leaf blower 3.2K, shelves 3K, mascara 2.5K, cot 2.3K. Electric bikes 2.9K skipped (most listings aren't road-legal in the UK). 22 URLs sent to Bing.
- **Overnight genuine cuts placed:** Dyson V8 Cyclone £207 (£259 on Boxing Day), Tineco S7 Master £399 (£599), Bissell ProHeat £189.60 (£270), nutribullet Ultra £99 (£129), Eufy E21 £199 (£249), Soundcore Liberty 5 £58.99 (£95), Philips 3000 £49.89 (£119.99). CORRECTION: last night's note said the V8 Cyclone cut wasn't real; the history I read mixed in another product. Read history by the row's own ASIN (tools: H dict in the 28 Dec review).
- **Undone:** Apple Watch Ultra 4 back to £749; Ninja CRISPi Sage back to £129 (Blue £99.99).
- **JUDGED:** (a) £ per click gap is NOT dispatch lag: 491 dispatched vs 485 ordered, no backlog. Orders per click fell (27 Dec 12 from 139 = 8.6%; month 18.8%): post-Christmas clickers buy less. (b) AirPods 4 ANC move FAILED (cut gone by lunch). (c) Boxing Day Apple, Amazon and iPad guides WORK: 3 of the top 6 UK landers on 27 Dec. (d) Clicks per visit 0.65 → 0.90 the day the wrong leads were fixed: promising, one day only; recheck 30 Dec.
- **ACCELERATION MOVE:** rank by what Amazon pays (STRATEGY.md): dear home, kitchen, health and beauty first.
- **NEXT list (searches x price x rate):** carbon monoxide detector 1.9K, chainsaw 1.9K, leggings 2.1K, fish tank 1.7K, towels 1.7K, cat litter 1.4K, toilet seat 1.3K, air conditioner 1.1K (dear), handbag 1.1K. ~150 guides still have a no-price product in the short answer (list: run the loop in this review); busiest first.
- Google requests: next allowed after ~22:10 tonight (best-tent, best-garden-furniture, best-sofa, 2027-calendar, best-tv-unit).

## 28 Dec 07:30 weekly social batch
- **Verdict: social still sends almost nobody.** 21-27 Dec: Instagram 2 page views, TikTok 0, from 14 posts (TikTok 223-696 views each). Two weeks under 10 a week.
- **FOUND: the videos promised things the link didn't show.** The bio goes to the homepage and /ig, /tt to a general deals list; neither linked to return dates, storage, fitness and so on. build.mjs VIDEO_LINKS now adds a "Seen our video?" line to the homepage, /ig and /tt with that day's guides (newest first, 7 days). Add a row per reel each week.
- Built 7 reels in about 10 minutes from the w1221 template. JUDGE 4 Jan: if /src/instagram/ + /src/tiktok/ are still under 10 with the links in place, recommend dropping TikTok (no clickable link) and keeping Instagram at the lowest effort.

## 28 Dec 10:00 owner: "Stop focusing on seasonal stuff we need to be hitting everything"
- STRATEGY.md: at least 80% of building time on all-year products, best-paying first; dated events get one or two pages.
- **8 all-year pages (tools/new_pages_1228_1000.py):** leggings, carbon monoxide alarm, chainsaw, towels, cat litter, toilet seat, portable air conditioner, handbag: about 12.5K UK Bing searches between them; 28 links. Fish tank left out (one suitable tank priced). JUDGE 3 Jan: landings and Amazon clicks per page.
- NEXT list is used up: size 20+ new all-year categories in Bing at the next check.
- **PULSE 28 Dec 12:31:** homepage title, headline and category tiles moved to all-year (sale kept as one chip); ad banner says "Today's deals". New build rule: when a short answer leads with something Amazon has no price for, it names the best pick that has one (28 guides, incl. generated "cheapest X" pages). New "Real cuts for the home today" strip on 902 guides (Tineco, Dyson V8, Roomba, Remington; each disappears when its price rises): JUDGE 31 Dec and 4 Jan by £ per click. HOME_PICKS in build.mjs: refresh every morning.
- **6 all-year pages (tools/new_pages_1228_1231.py):** garden-shed 3.4K, lipstick 2.1K, car-battery-charger 1.5K, pushchair (pram 1K + stroller 603 + pushchair 447), extension-lead 1.1K, car-seat 812. JUDGE 3 Jan.
- **Sizes for later (UK Bing, 3 months):** nappies 958, lawn mower 899, bird feeder 734, strimmer 656, rabbit hutch 646, sunscreen 537, bath mat 516, high chair 504, dog crate 494, vitamin c serum 474, clothes steamer 469, hedge trimmer 468, garden hose 461. Bigger ones are running out: next size 25 new ideas (health, furniture, DIY, school, office).

## 28 Dec 14:00 owner: "everything is down but … what are you doing to fix it" → CLICK-THROUGH FIX, shipped early (this is the 16:31 pulse's item 2: done, don't add another change on top)
- **Evidence (24h, small numbers; UK page views include non-ChatGPT visitors):** pages that list or compare get visited after ChatGPT reads them: amazon-boxing-day 40 reads / 14 UK views, boxing-day-apple 27 / 11, airpods-4-vs-5 9 / 6, apple-watch-deals 7 / 7. Pages that give one price don't: echo-show-8 26, kobo 24, slushi 24, magsafe charger 24, clickeez 35, pokemon 39, blink 20, all under 4 UK views. ChatGPT repeats the price and the job is done.
- **Change:** 1,618 /price/ pages now compare the product with 2-5 similar ones (today, lowest tracked, verdict, Amazon links) and say so in the first paragraph and description; 538 guides have a "Buy now or wait?" line and table from our own price history (own ASIN only; ranges over 1.6x left out). Homepage description now names today's real cuts. Titles NOT changed.
- **JUDGE:** first look 29 Dec 21:31, verdict 31 Dec: ChatGPT click-through (7.2% at 12:31 on 28 Dec; 13.0% on 26 Dec) and UK views of kobo, blink, slushi, magsafe, echo-show-8. If it's under 9% on 31 Dec, try the reverse on 20 pages: keep the comparison, move exact prices out of the first sentence.
- **PULSE 28 Dec 16:31:** 5 all-year pages (tools/new_pages_1228_1631.py): coffee table, bunk bed, safety boots, waterproof jacket, bar stools. JUDGE 4 Jan. Galaxy S26 Ultra page said "S26+ if you don't need the S Pen" though the S26+ costs more: fixed with {{below}}. Apple Watch intro repeated itself: fixed.
- **Bing Keyword Research limit:** "too many requests" at 16:33 after about 29 lookups at 12:35 (plus the 06:30 run). Don't work around it: at most ~25 lookups a day, all in the 06:30 review.
- **SAFETY CHECK for new pages:** the freezer page nearly overwrote an existing one (caught before commit). Before running a new_pages script, check every slug with ls content/posts.

## 28 Dec 2026: evening growth run (20:13, no browser)
- **Not done:** no browser in this session and the shell can't reach snappedupdeals.co.uk or Google/Bing, so no Bing URL submission, no GSC indexing, no Cloudflare/Bing numbers, no autocomplete, no live /api/amz. Every price is from data/amz-prices.json dated 27-28 Dec (asserted in the scripts). Hot models were picked from our own price feed by pay rate (beauty 6%, home/kitchen 5%) and the 28 Dec NEXT list.
- **Families (model_pages.py): 16 new all-year pages**, home/kitchen/beauty/baby first: tefal-pans (8 products), silentnight (14), slumberdown (7), tower-kitchen (7), joseph-joseph (6), tassimo (7), makita-drill (6), wahl (5), irobot-roomba (6, £119-£999), vasagle (10), epson-ecotank (3), hp-printer (4), tp-link-wifi (7), tommee-tippee (5), samsung-galaxy-a (3), dyson-wet-floor-cleaner (3). Regexes tightened after reading each list: Galaxy A excludes "/DS", "Dual-SIM-Free" and "Samsung A566"-style import listings; Silentnight excludes the dog bed; Tefal pans exclude air fryers and the £8,358 ActiFry listing; HP excludes ink. short_name now strips ™/® and the mis-encoded "â„¢" (Dyson WashG1 showed it). Pending at 2: Optimum Nutrition (sizes collapse to one name), Philips Baristina (two frothers dedupe), Xbox controller, Dyson purifier, kids tablet, Surface, UltraGear, Ember, Disaronno; iPhone 17, iMac, Ninja coffee at 1. jbl-speaker already hand-built (entry dropped). link_model_pages.py: 30 links.
- **Hand-built model pages (tools/new_pages_1228e.py), each with a "How they compare" table against its nearest rivals (PAGE RULE):** dyson-airstrait (£349 vs ghd Duet Style £269, Shark FlexStyle £269.99), philips-lumea (7000 £258.34, 9900 £330, 9000 £438.81 vs Braun Pro 5 £267.29), shark-speedstyle (Pro £121.60, Pro FLEX £139.99, Glossi £109 vs Supersonic Origin £189), ghd-duet-style (£269 vs Chronos £239, Platinum+ £186.99, Airstrait), fire-tv-soundbar (Plus £136.99 vs Sony HT-S2000 £269, JBL Bar 300 MK2 £279; small Soundbar switches by stock). 9 parent links. Left out: Lumea 9900 Pro £719.99 (no history before 23 Dec), Galaxy Z Flip 8/Fold 8 (titles look like resellers; phones pay 3%).
- **FOUND: model_pages BAD regex "skin\b" drops Philips Lumea 9000/9900 Pro ("Smooth Skin").** Not changed tonight (would alter many families at once); fix with an OVR entry if a Lumea family is added.
- **Landers refreshed (slugs and titles unchanged, tools/lander_fix_1228e.py):** ipad-deals-uk (intro said the Air M4 was "£80 under Apple's £749": it went £669 → £699 on 27 Dec; quoted 16-17 Dec prices; duplicated FAQ "January sales or January sales"; "buy now or wait" pointed to Boxing Day. Now price-switched wording, cheaper other-colour A16 card £404.97, 3 new FAQs: "Is now a good time to buy an iPad?", "Which iPad is the best value in 2027?", colour pricing). airtag-deals-uk (**AirTag £20.50 → £29 and 4-pack £77 → £99 on 27-28 Dec**; page still said "wait until 26 December". Now says both rose and to wait if not urgent, switching back by itself under £24; SmartTag2 card for Android; 3 new FAQs: AirTag or SmartTag2, why the price went up, how many do I need).
- **Tracking:** +74 queries (2,215 queries + 705 ASINs = ~2,920 keys): variants for the new families (EcoTank, HP, Deco, Makita, Wahl, Tommee Tippee, Tassimo, Joseph Joseph, Tefal, Tower, VASAGLE), the pending ones (Baristina, Optimum Nutrition, Roomba Combo), the hand-built models (Airstrait Nickel Copper, Lumea 8000/Prestige, SpeedStyle, ghd Duet Blowdry, SmartTag2 2-pack, Galaxy A57/A37 128GB) and the NEXT list (nappies, mowers, bird feeder, strimmer, rabbit hutch, bath mat, high chair, dog crate, clothes steamer, hedge trimmer, upright vacuums, carpet cleaner, BBQ). **29 Dec: build nappies, lawn mower, strimmer, hedge trimmer, high chair, dog crate, clothes steamer pages once 3 are priced; Baristina and Optimum Nutrition families should reach 3.**
- **Build:** 1,009 posts, check "No errors".
- **Judge by:** /src/chatgpt/ page views/day and Amazon clicks per visit; the 21 new pages by ChatGPT-User reads in 7 days and landing visits by 4 Jan; ipad-deals and airtag-deals landing visits 29-31 Dec vs 22-28 Dec.
- **3 new ideas (IDEAS PIPELINE):** (1) ChatGPT: a "price went up after Christmas" line generated on every product family page from our own history (AirTag, iPad Air and AirPods 4 all rose 27-28 Dec): "was £X for most of December, now £Y: wait or buy?" is a question ChatGPT can't answer without our data, so it has to send the click; (2) Google + AI: a dated "Apple prices after Christmas 2026" data page (every Apple product we track, December low vs today) for Copilot's "is X cheaper now" questions and as a 30 Dec press angle; (3) Everywhere else: a Pinterest "home office set-up" pin set from the new VASAGLE, Epson EcoTank, HP printer and TP-Link Deco pages (January work-from-home saves).
- **BING LIST for the morning run:**
  - https://snappedupdeals.co.uk/guides/ipad-deals-uk/
  - https://snappedupdeals.co.uk/guides/airtag-deals-uk/
  - https://snappedupdeals.co.uk/guides/dyson-airstrait-deals-uk/
  - https://snappedupdeals.co.uk/guides/philips-lumea-deals-uk/
  - https://snappedupdeals.co.uk/guides/shark-speedstyle-deals-uk/
  - https://snappedupdeals.co.uk/guides/ghd-duet-style-deals-uk/
  - https://snappedupdeals.co.uk/guides/fire-tv-soundbar-deals-uk/
  - https://snappedupdeals.co.uk/guides/tefal-pans-deals-uk/
  - https://snappedupdeals.co.uk/guides/silentnight-deals-uk/
  - https://snappedupdeals.co.uk/guides/slumberdown-deals-uk/
  - https://snappedupdeals.co.uk/guides/tower-kitchen-deals-uk/
  - https://snappedupdeals.co.uk/guides/joseph-joseph-deals-uk/
  - https://snappedupdeals.co.uk/guides/tassimo-deals-uk/
  - https://snappedupdeals.co.uk/guides/makita-drill-deals-uk/
  - https://snappedupdeals.co.uk/guides/wahl-deals-uk/
  - https://snappedupdeals.co.uk/guides/irobot-roomba-deals-uk/
  - https://snappedupdeals.co.uk/guides/vasagle-deals-uk/
  - https://snappedupdeals.co.uk/guides/epson-ecotank-deals-uk/
  - https://snappedupdeals.co.uk/guides/hp-printer-deals-uk/
  - https://snappedupdeals.co.uk/guides/tp-link-wifi-deals-uk/
  - https://snappedupdeals.co.uk/guides/tommee-tippee-deals-uk/
  - https://snappedupdeals.co.uk/guides/samsung-galaxy-a-deals-uk/
  - https://snappedupdeals.co.uk/guides/dyson-wet-floor-cleaner-deals-uk/
  - https://snappedupdeals.co.uk/guides/product-deals-uk/
- **GOOGLE INDEXING:** after the 22:10 list (best-tent, best-garden-furniture, best-sofa, 2027-calendar, best-tv-unit); then dyson-airstrait, philips-lumea, irobot-roomba, ipad-deals, airtag-deals.
- **PULSE 28 Dec 21:31:** 4 all-year pages (tools/new_pages_1228_2131.py): stair gate, circular saw, tool box, dog harness (JUDGE 4 Jan). Echo Show 8 (36 AI reads a day) opened with an old price: rewritten with a stock switch.
- **FOUND: about 40 guide titles said "today" next to a price only an out-of-stock product had** (Oura, Bose, Echo Show 15, Ninja Slushi, Instax…). New build rule rewords them and puts the price back when Amazon has one again ("titles with an old price reworded").
- **Early sign:** today's new pages are already being read by AIs the same day (car seat 7, extension lead 7, mascara 7, cot 7 reads in 24h, all AI crawlers).
- GOOGLE REQUESTS 28 Dec (after 22:15): see the line below.
- **PRICE RUN FAILED 28 Dec 22:02 (my mistake):** new prices were injected while GitHub's scheduled run was going, the commit clashed and the run's prices were lost. FIXED: tools/merge_prices.py merges product by product, newest wins, and prices.yml uses it. Rerun started straight after. Still check the run's status right before "inject": a wait loop that ends is not proof that the run finished.
- **GOOGLE REQUESTS 28 Dec 22:12-22:18, 5 accepted:** best-portable-air-conditioner, best-car-seat, best-garden-shed, best-sofa, best-tent (all "unknown to Google" before). Next after ~22:20 on 29 Dec: best-garden-furniture, best-bunk-bed, best-circular-saw, irobot-roomba-deals, ipad-deals. Bing: about 94 of 100 used on 28 Dec, including the 20:13 run's 23 pages.

## 29 Dec 06:30 full review
- **Shipped by 06:40, sent to Bing:** 8 all-year pages from this morning's Bing sizes (tools/new_pages_1229_0645.py): gazebo 3.9K, wheelchair 3.5K, rollator 3.3K, electric bike 3K, knee support 2.6K, mobility scooter 1.6K, monitor arm 1.2K, epilator 770. Mobility aids were a whole area we'd missed. JUDGE 5 Jan. Legal and health lines checked on GOV.UK and NHS.
- **Overnight cuts placed (tools/morning_1229_0630.py):** YPOO exercise bike £119.99 (£159.99 every day 22-28 Dec), Citysports walking pad, Inofia double mattress.
- **Sizes not used yet:** walking stick 748, bike rack 613, roof box 419. 11 lookups done (loop stopped early), so about 14 are left today.
- **WORKED:** clicks per ChatGPT visit 0.65 → 0.90 → 1.10 in three days. **DIDN'T:** ChatGPT visits fell again (154 → 104) and buying after a click is very low (6 orders from 114 clicks).
- **ACCELERATION: is Amazon opening signed-out inside ChatGPT's browser?** Amazon's Associates help says its links should open in the Amazon app or the phone's own browser, and Amazon advertises "up to 50%" more conversion from app deep links. App-scheme links found so far are unofficial, do nothing without the app, and tracking is unproven: NOT shipped. Asked the owner for one optional phone test. Next: find Amazon's official method (Associates Central help, not amazon.co.uk pages).
- The four Black Friday retailer pages are no longer worth rechecking in Bing (Black Friday is over): dropped.

## 29 Dec 07:10 OWNER'S PHONE TEST: ChatGPT uses our page and sends the click elsewhere
- **What he saw:** asked the ChatGPT app for "robot vacuum deals UK snappedupdeals". The answer was headed "Best SnappedUpDeals robot vacuum offers", but "View deal" opened checkeddeals.co.uk/… (a rival with one page per product: photo, price, was price, "price checked" time, best-seller rank), and the "Snapped Up Deals" text link opened amazon.co.uk/dreame-Ultra-Robot-Vacuum-Self-Cleaning/dp/B0GT1X2B1P with no tag in the address he pasted (it's possible Amazon dropped it on loading).
- **CORRECTION 07:18 (owner):** the "Snapped Up Deals" text link DOES open our guide. The amazon.co.uk address was what he got after tapping a deal on OUR page (our link carries tag=snappedup-21; checked live: 59 of 59 plus buttons; Amazon rewrites the address after opening). So the only leak seen is "View deal" going to the rival.
- **Cause on our side:** that guide's HTML had 69 Amazon links and 14 to our own product pages; the structured data of every guide and /price/ page gave AMAZON as the product's address.
- **FIX (build.mjs, last step):** in the HTML, every product link with a /price/ page points there (data-amz keeps the ASIN), and a small script turns it into the direct tagged Amazon link in the visitor's browser. 234,663 links on 6,718 pages. A /price/ page keeps its own Amazon button in the HTML. Structured data: product address and offer address are our /price/ page, plus Amazon's product picture.
- **WATCH (rule: never go backwards):** Amazon clicks per day and per ChatGPT visit. If clicks per ChatGPT visit fall below 0.8 for 29-31 Dec combined, undo the link step (keep the structured data). JUDGE 1 Jan: UK views of /price/ pages and ChatGPT click-through. This is the second change after 28 Dec 14:00, so the 31 Dec verdict covers both together.

## 29 Dec 07:18 owner: "We need to be the pick from ChatGPT… you must make us the top pick"
- **Why the rival got "View deal" (checkeddeals.co.uk /deal/ page vs our /price/ page for the same Roborock):** theirs has product photo (static + og:image), list price and % off, key features, best-seller rank, seller, time checked, clean name; ours had a price, no photo in the HTML, no discount, and "(B0GHNCY7VZ)" in the name. ChatGPT's card copied exactly those fields.
- **Now on every /price/ page, from Amazon's own feed (functions/api/amz.js ?full=1, tools/refresh_prices.mjs):** Amazon's list or previous price and % off (labelled as Amazon's, only if from the same check, 1.02x-4x), photo, brand, three features, seller, best-seller rank (top 100), clean name, product schema with was price, og:type product. PLUS what they don't have: our price history, buy-or-wait verdict, comparison table. llms.txt now opens with 60 best deals linking to our product pages.
- **Rival facts:** 9,166 deals, prices checked round the clock, JSON feed, llms-full.txt, Pinterest, Telegram, Bluesky. Our price job already runs five times a day (03:23, 05:11, 06:47, 11:17, 16:23 UTC). NEXT: JSON feed.
- **JUDGE 1 Jan (with the link change):** UK views of /price/ pages, ChatGPT click-through, and the owner's same phone search.
- **First run with the new fields 07:31-07:41:** 5,461 /price/ pages; 4,798 have a photo, 3,672 have features, 1,848 show a genuine % off.
- **Live 07:46 and checked in the browser** (photo, 20% off, facts; 50 of 50 Amazon links tagged). 26 product pages sent to Bing (37 of 100 used today).

## 29 Dec 08:00 FIRST RIVAL REVIEW (7 real ChatGPT searches): us 4 links, checkeddeals.co.uk 21
- **WHY they win:** (1) every category has one page listing about 30 products, and near the top a dated summary: product, price, % off, each linked to its own page. ChatGPT's answers repeat those products and prices. (2) Our guides showed about 6 products, no % off in the text. (3) No general page at all for cordless vacuum, coffee machine, headphones, TV, tablet, Dyson, Shark, Ninja, security camera. (4) Their description names products and prices. Cause is inferred from what the answers match, not proven.
- **FIXED (today-lists.mjs + build.mjs):** 62 category guides now carry a "deals today" line (up to 8 products, price, % off, linked), a comparison table of up to 20 with our own lowest price, and a description naming the top 3. Rebuilt from each price run. 9 missing category pages built (tools/new_pages_1229_0800.py).
- **Where we already win:** AirPods (2 of our links), robot vacuum top pick, iPad. Apple Watch: ChatGPT goes to Currys and John Lewis.
- **JUDGE 1 Jan:** same 7 searches. If we're not above 8 links, compare page by page again (next suspects: short product links, search feed, how often ChatGPT re-reads us).
- Bing 29 Dec: 45 category guides sent after this change (82 of 100 used today).

## 29 Dec 08:20 owner's own search: "Best robot vacuum deal" → rival, not us
- **I was wrong to report us as top pick:** one run, different words. His exact words, 5 runs: us 0, checkeddeals 19.
- **Cause found 1, coverage:** 72 of the products ChatGPT names or that sit in those categories weren't tracked (all Tapo robots, Dreame D10 Plus Gen 2, Xiaomi X20+, Philips LatteGo, L'OR Barista...). Added to data/track.json; price run 08:28-08:46 landed them. Robot vacuum guide now compares 30 (was 6 cards).
- **Cause found 2, likely, fresh addresses:** the rival links to itself with addresses stamped month-day-hour (/t/best-robot-vacuums-h122903, /g/boxing-day-robot-vacuum-deals-h122711) that redirect to the normal page. ChatGPT answers used them; one was 2 days old, so its saved copies can lag by days. TEST: functions/t/[slug].js + stamped links per category in llms.txt (with 8 products each). Judge 1 Jan.
- **Expect a lag:** do not read "still 0" on 29-30 Dec as failure of the change.

## 29 Dec 09:14 owner: test the terms people search and that are trending, not his words
- **Found:** broad "best X uk" questions mostly give no links; "<product> deals uk" and sales questions do. We had no monitor, mattress, vacuum cleaner or camera "deals" page, though they're among the biggest searches we've sized.
- **Shipped:** monitor-deals-uk, mattress-deals-uk, vacuum-cleaner-deals-uk, camera-deals-uk (tools/new_pages_1229_0930.py); today's-deals lists added to perfume, aftershave, gaming monitor, camera, gaming chair, office chair; the Boxing Day and January sales pages now lead with one real cut from each category.
- JUDGE 1 Jan with the rest.
- Live and checked 09:45; 10 pages sent to Bing (92 of 100 used on 29 Dec).

## 29 Dec 12:31 pulse
- **Shipped:** keyboard-deals-uk (27.3K), microphone-deals-uk (18K), ssd-deals-uk (7.8K), duvet-deals-uk (tools/new_pages_1229_1231.py); today's-deals lists now on 89 guides (adds keyboards, SSDs, microphones, duvets, power banks, shavers, washing machines, fridges and freezers). Judge 5 Jan.
- **Evidence for "<product> deals" pages:** "keyboard deals uk" linked our Logitech deals page before we had a general one.
- **Google Trends, past day, "deals":** boots tuesday deals, best car deals, ps5 black friday deals. Nothing big to build.
- **OpenAI's search crawler reads are up (1.49k → 1.64k), Googlebot 7 → 17.** Click-through 6.1%, still falling; first look 21:31.

## 29 Dec 16:31 pulse
- **BROKEN AND FIXED:** the 15:28 price run failed at 16:03. This morning's "main features" change cut text at 130 characters, sometimes through the middle of a fancy letter, and the merge step couldn't save it. Fixed at the source (tools/refresh_prices.mjs) and in tools/merge_prices.py; tested with the same bad character. Prices on the site were from the 13:29 run, so nothing showed out of date.
- **Shipped:** printer-deals-uk, blender-deals-uk, wifi-router-deals-uk, cordless-drill-deals-uk (tools/new_pages_1229_1631.py) with today's-deals lists. NOT at Bing yet (100 used): send at 06:30 on 30 Dec.
- **Rival's fresh addresses again:** best-printers-h122903 and -h122908 in one answer, so ChatGPT picks up a new address within hours. Our /t/ test went live at 08:50; look for /t/ addresses in ChatGPT-User's reads at 21:31.
- First sign from today's pages: cordless-vacuum-deals-uk had 3 UK page views on day one (may include our own checks).

## 29 Dec 2026: evening growth run (20:13, no browser)
- **Not done:** no browser in this session and the shell can't reach snappedupdeals.co.uk, Google or Bing, so no Bing URL submission, no GSC indexing, no Cloudflare/Bing numbers, no autocomplete, no live /api/amz. Every price is from data/amz-prices.json dated 28-29 Dec (asserted in the scripts). Hot models picked from our own price feed (fresh priced products by brand, pay rate first) and the 28 Dec NEXT list.
- **Families (model_pages.py): 28 new pages.** Kitchen/home: morphy-richards (8), breville (5), dualit (5), salter (5), ninja-foodi (13), brita (4), karcher (7), vax (7), ryobi (6), stanley-flask (5), hydro-flask (4), lawn-mower (10), hedge-trimmer (5), grass-trimmer (3), upright-vacuum (4), nappies (3). Beauty: the-body-shop (5), baylis-and-harding (4), cath-kidston (5), braun-shaver (9). Tech/toys: garmin-instinct (3), xiaomi-pad (5), lenovo-ideapad (6), samsung-odyssey (5), schleich (5), needoh (6). Plus optimum-nutrition (4) and philips-baristina (3), which reached 3 products today. Tightened after reading each list: BRITA gets an OVR so jugs and cartridges aren't dropped as "filter/refill"; Vax excludes batteries; Braun excludes shaver heads; Body Shop and NeeDoh exclude advent calendars; lawn mower excludes the Manscaped trimmer; Xiaomi excludes the "Mi Tablet" Pad 7 Pro listing. **ROG Xbox Ally built then dropped:** listings looked like resellers/imports (UK plug, old ASINs, £1,199 vs £799 RRP). clothes-steamer pending at 2. link_model_pages.py: 20 links.
- **Hand-built model pages (tools/new_pages_1229e.py), each with a "How they compare" table:** garmin-venu-4 (41mm £319.95, 45mm £339 vs Venu 3 £268, Venu X1 £412.78), sonos-era-100 (£159, SL £139, Roam 2 £179, Move 2 £359), sonos-beam (£449, low £339, vs Arc Ultra £799, Sub Mini £339), bissell-little-green (Mini £74.99, Little Green £105, SpotClean ProHeat £119.80, Pro £186.76 vs Vax SpotWash Mini £69), dreame-wet-dry-vacuum (H12 Pro £299, H14 £368.69, H15 Pro £431.43 vs Tineco S7 Master £399), braun-series-9 (Pro+ £219.99 vs Series 7 £128.60, Philips 9000 £249.99), delonghi-dedica (Style £129, Duo £193 vs Stilosa £99, Sage Bambino £329). 6 parent links; generated parents (vax, braun-shaver) link back automatically. Left out: Kärcher WV 5 Plus (£46.60, below the WV 2 Plus: wrong-looking), Sonos Era 300 (£718 vs £449 RRP), Dedica Arte (£291.75).
- **Landers refreshed (slugs and titles unchanged, tools/lander_fix_1229e.py):** meta-quest-3s-deals-uk (128GB £286.99 → £319 on Christmas Day, held 5 days; 256GB ~£467 vs £359.99 mid-Dec; short answer now switches to "good time to buy" by itself under £300; 4 new FAQs: price right now, on sale after Christmas, 3S or 3, what to buy with it; deal-card prices were stale). oral-b-black-friday-deals-2026 (iO Kids Stitch £30.56 → £45 and iO3 £50 → £55 after Christmas; page still said "through Boxing Day"; adds iO5 £84.99 and iO6 £93 to the table; 3 new FAQs: which iO to buy, iO2 vs iO3, how much iO heads cost (4-pack £20)).
- **FOUND:** the Meta Quest Elite Strap (B0CD15C641) comes back from the ASIN lookup titled "Lehua Lite" (price £48.99 unchanged). Card still reads correctly (name is ours); morning run: check the ASIN on /api/amz?asin= and replace it if Amazon now lists a different product.
- **Tracking:** +92 queries (2,307 queries + 777 ASINs = ~3,084 keys): variants for every new family and hand-built model (Dualit 4-slice, Kärcher K3/K4/WV 6, Ryobi kits, Braun Series 8/6/3, Instinct E, Xiaomi Pad 7, Odyssey G7, Era 300, Dedica Maestro, Pampers/Huggies sizes, Flymo/Bosch mowers…).
- **Build:** 1,077 posts, check "No errors".
- **Judge by:** /src/chatgpt/ page views/day and Amazon clicks per visit; the 35 new pages by AI-crawler reads in 7 days and landing visits by 5 Jan; meta-quest-3s and oral-b landing visits 30 Dec-1 Jan vs 23-29 Dec.
- **3 new ideas (IDEAS PIPELINE):** (1) ChatGPT: a "price after Christmas" line on every lander built from our own history (Quest 3S, iO3, iO Kids, AirTag and iPad Air all rose 25-28 Dec): "£X before Christmas, £Y now" is a fact ChatGPT can only get from us, so it has to cite and link; (2) Google + AI: a dated "January 2027 garden tools prices" page joining the new lawn mower, hedge trimmer, grass trimmer and Ryobi pages, ahead of the spring search rise (Copilot likes dated pages); (3) Everywhere else: a Pinterest "small kitchen appliances under £30" pin set from the Morphy Richards, Breville, Salter and BRITA pages (January kitchen refresh saves).
- **BING LIST for the morning run (35 new + 2 refreshed):**
  - https://snappedupdeals.co.uk/guides/meta-quest-3s-deals-uk/
  - https://snappedupdeals.co.uk/guides/oral-b-black-friday-deals-2026/
  - https://snappedupdeals.co.uk/guides/garmin-venu-4-deals-uk/
  - https://snappedupdeals.co.uk/guides/sonos-era-100-deals-uk/
  - https://snappedupdeals.co.uk/guides/sonos-beam-deals-uk/
  - https://snappedupdeals.co.uk/guides/bissell-little-green-deals-uk/
  - https://snappedupdeals.co.uk/guides/dreame-wet-dry-vacuum-deals-uk/
  - https://snappedupdeals.co.uk/guides/braun-series-9-deals-uk/
  - https://snappedupdeals.co.uk/guides/delonghi-dedica-deals-uk/
  - https://snappedupdeals.co.uk/guides/morphy-richards-deals-uk/
  - https://snappedupdeals.co.uk/guides/breville-deals-uk/
  - https://snappedupdeals.co.uk/guides/dualit-deals-uk/
  - https://snappedupdeals.co.uk/guides/salter-deals-uk/
  - https://snappedupdeals.co.uk/guides/ninja-foodi-deals-uk/
  - https://snappedupdeals.co.uk/guides/brita-deals-uk/
  - https://snappedupdeals.co.uk/guides/karcher-deals-uk/
  - https://snappedupdeals.co.uk/guides/vax-deals-uk/
  - https://snappedupdeals.co.uk/guides/ryobi-deals-uk/
  - https://snappedupdeals.co.uk/guides/stanley-flask-deals-uk/
  - https://snappedupdeals.co.uk/guides/hydro-flask-deals-uk/
  - https://snappedupdeals.co.uk/guides/the-body-shop-deals-uk/
  - https://snappedupdeals.co.uk/guides/baylis-and-harding-deals-uk/
  - https://snappedupdeals.co.uk/guides/cath-kidston-deals-uk/
  - https://snappedupdeals.co.uk/guides/braun-shaver-deals-uk/
  - https://snappedupdeals.co.uk/guides/garmin-instinct-deals-uk/
  - https://snappedupdeals.co.uk/guides/schleich-deals-uk/
  - https://snappedupdeals.co.uk/guides/needoh-deals-uk/
  - https://snappedupdeals.co.uk/guides/xiaomi-pad-deals-uk/
  - https://snappedupdeals.co.uk/guides/lenovo-ideapad-deals-uk/
  - https://snappedupdeals.co.uk/guides/samsung-odyssey-deals-uk/
  - https://snappedupdeals.co.uk/guides/lawn-mower-deals-uk/
  - https://snappedupdeals.co.uk/guides/hedge-trimmer-deals-uk/
  - https://snappedupdeals.co.uk/guides/grass-trimmer-deals-uk/
  - https://snappedupdeals.co.uk/guides/upright-vacuum-deals-uk/
  - https://snappedupdeals.co.uk/guides/nappies-deals-uk/
  - https://snappedupdeals.co.uk/guides/optimum-nutrition-deals-uk/
  - https://snappedupdeals.co.uk/guides/philips-baristina-deals-uk/
- **GOOGLE INDEXING (after the 28 Dec queue: best-garden-furniture, best-bunk-bed, best-circular-saw, irobot-roomba-deals, ipad-deals):** garmin-venu-4, sonos-era-100, bissell-little-green, delonghi-dedica, lawn-mower-deals.
- 29 Dec 21:15: Instagram floor care reel shared, 2 h late (browser stalled on the upload). TikTok held back so another stall can't block the 21:31 pulse: POST 29-tue-1930-homecuts.tt.mp4 ON TIKTOK AS THE LAST STEP OF THE 21:31 PULSE, after the Google requests.

## 29 Dec 21:31 pulse
- **BIG FIND, wasted reads:** ChatGPT's most-read page is our homepage (79 of 1.64k), then /prices/ (44, about 230 KB each). Neither named a best deal or a % off, so there was little to quote. Both now show "Best Amazon UK deals today by category" (20 rows, was price, % off, link) near the top (MIX_HTML in build.mjs). JUDGE 2 Jan: click-through, and visits landing on category guides.
- **BUG FIXED, whole site:** a product that sold out later the same day was still recommended with its morning price. The Dyson V8 Cyclone (our most-used pick) had no price from 19:00 and 0 on a live check at 21:34, while we led at least 5 pages with £207. gone() in build.mjs now counts same-day sell-outs; V8 pages lead with the Shark PowerPro or the V10 Konical until it's back (tools/evening_1229_2131.py). Homepage strip: V10 Konical with dock instead.
- **Click-through first look: 4.8%, down from 7.2% when the change went live.** Verdict 31 Dec as planned; if under 9% (nearly certain), do the 20-page test: exact prices out of the first sentence.
- No new pages in this pulse: the evening run shipped 35.

- 29 Dec 22:52: TikTok posted the 2 Jan "summer things" reel instead of homecuts (V8 sold out, claim no longer true). So on 2 Jan TikTok gets homecuts only if a Dyson cordless vacuum is cheaper than on Boxing Day, otherwise skip. Video uploads stall the browser 25 min to 2 h: never start one within 2 hours before a review or pulse.
- **GOOGLE REQUESTS 29 Dec 22:54-22:59, all five accepted:** best-garden-furniture, best-bunk-bed, best-circular-saw, irobot-roomba-deals (all "unknown to Google") and ipad-deals ("Crawled, currently not indexed", last crawl 22 Nov). Next five after 23:00 on 30 Dec: garmin-venu-4, sonos-era-100, bissell-little-green, delonghi-dedica, lawn-mower-deals.

## 30 Dec 06:30 review
- **USED PRICES SHOWN AS NEW (fixed, whole site):** Amazon hands us "Amazon Resale" (used and returned) offers when no new one is on sale. 58 products were priced that way, among them Dyson V8 Cyclone, Pixel 10 Pro, Fitbit Charge 6, Kindle 2024, AirPods 4 and Ring Outdoor Camera. functions/api/amz.js and tools/refresh_prices.mjs now skip that seller; those products show "no price today" and their false history points were removed. Older lows on other products may include some we can't identify (seller only recorded since 29 Dec). NEVER quote a sudden low without checking `sl` in data/amz-prices.json. Also check it before any press figure.
- **CLICKS HALVED ON 29 DEC (114 → 61) while visits fell 13%.** Clicks per ChatGPT visit 0.68: inside the 22-26 Dec range (0.52-0.74), below 27-28 Dec. Possible cause: the 29 Dec 07:00 link change. Acted early: money buttons link straight to Amazon in the HTML again; only text links (names, prices, tables) lead AI readers to our product pages. Also fixed: that script sent cross-links between about 15 free-trial guides to a dead Amazon address all day. JUDGE 1 Jan: clicks per visit back to 0.9+? If not, undo the text links too.
- **EVIDENCE that "<product> deals uk" pages work fast:** blender-deals-uk went live 16:36 on 29 Dec; ChatGPT listed it first at 06:55. Keep building where we have none.
- **Shipped:** shampoo (22.3K), skincare (3.3K), men's jacket (90: don't size-guess clothing again), vitamin (2.3K) deals pages; lists on 103 guides; blender cuts led (nutribullet 900 £60, Ninja BN500 £74.99, BlendBoss £89.99).
- **SIZES 30 Dec (UK, 3 months):** mirror 64.2K, shampoo 22.3K, slippers 7K, jeans 5.7K, running shoes 4.5K, dressing gown 3.7K, electric guitar 3.6K, skincare 3.3K, smart tv 3.3K, heated airer 2.6K, moisturiser 2.5K, vitamins 2.3K, juicer 1.2K, womens boots 1.2K, smartwatch 1K, perfume deals 544, games console 124. 8 mirror searches queued in track.json: BUILD best-mirror-uk / mirror-deals-uk FIRST once priced.
- **GOOGLE (27 Dec requests):** robot-vacuum and dyson-airwrap were crawled the same evening and NOT indexed ("Crawled, currently not indexed"); treadmill still unknown to Google; kindle-unlimited last crawled 2 Dec, not indexed; home-security not checked. Asking works for crawling, not for indexing: the block is trust, so links and press matter more than requests.
- **Bing:** 59 of 100 used today.
- 08:31 check: nothing broken. /prices/ is 847 KB of HTML and is the second most-read page by ChatGPT-User: 12:31 pulse to look at splitting or trimming it so readers reach the prices sooner.

## 30 Dec 2026: WEEKLY GROWTH RUN (Wednesday, no browser)

### What's not working (critical review)
- **Badly off track, and further off than last week.** 23-29 Dec: **£88.52 earned** (16-22 Dec: £232.82, −62%) = **8.9% of £1,000/week**. Amazon clicks went UP, 782 (112 a day) against 541, but almost all of the rise is Boxing Day (278 on 26 Dec); 29 Dec was 61. **£ per click 11.3p** (16-22 Dec 43p, December 22p). Orders per click 5-9% since Christmas against 18% for the month. This is the gap: at 11p, £1,000/week needs ~1,300 clicks a day; we do ~60-110.
- **Against the rebased path (STRATEGY, 28 Dec):** week to 3 Jan needs 142 clicks/day: 28 Dec 114, 29 Dec 61. Off. Against the 29 Nov targets (1,200 visits/day, 0.60 clicks/visit, £0.25/click): ChatGPT visits 90/day (8%), clicks per ChatGPT visit 0.68 (good), £/click 11p (45%). Visits and £/click are both the problem; clicks per visitor is not.
- **ChatGPT reads us but sends fewer people:** ChatGPT-User reads ~1,600/24h (four times 21 Dec), visits per read 5.3% (12% on 21 Dec). Rival check: us 2-4 links per 6-7 searches, checkeddeals.co.uk 4-21. Only one-run samples so far; no trend can be read yet.
- **Google is still zero and asking doesn't fix it:** 48 indexed, 0 external links; the 27 Dec indexing requests were crawled and NOT indexed (robot-vacuum, dyson-airwrap). The block is trust. Press pitch (27 Dec) has no replies.
- **Too many changes at once, again.** Since the 23 Dec freeze: buy box, homepage table, price checker, 28 Dec 14:00 click-through fix, 29 Dec 07:00 link change (undone 30 Dec), Resale fix, sell-out fix, ~90 new pages. The 23 Dec rule "no new page batches" was broken on 28-29 Dec (28 family pages + 35). Evidence for them is thin but real (blender-deals-uk listed first by ChatGPT 14 hours after going live), so they're not cut; the judge is landings by 5 Jan.
- **Experiments that can't be measured yet:** Boxing Day price check page (judge 3 Jan; ChatGPT-User read it 25 times on 29 Dec, so it is being read), post-Christmas switch (3 Jan), price checker (31 Dec), 29 Dec link change (1 Jan). Last week's experiment 1 page-level GSC data was never saved, so the **21-day kill rule and "daily posts with no Google clicks" still can't be applied**: no page-level Search Console data exists in the repo. Fixed for the future (STRATEGY: Monday 4 Jan saves data/gsc-pages.json). Nothing cut on guesswork.
- **Last week's ideas:** (1) "2027" titles: not done by anyone → done tonight (below). (2) GSC page data: not done → made a Monday step. (3) Pancake Day page: done (best-pancake-pan-uk).

### Leak audit (tools/leak_audit.py --full, before → after)
1. **Old prices still making saving claims (template, all pages):** 222 cards whose price we couldn't re-check for 5+ days still said "Cheaper now"/"Big drop", showed a "−30%" badge and kept notes like "Amazon price on 4 Dec: £332, down from £429" or "wait for a drop unless you need it for Christmas". Now such a card says "Check today's price", has no badge and loses the dated claim (build.mjs, old5 loop). 134 cards relabelled in dist.
2. **Wrong products behind cards:** KitchenAid Artisan 5KSM175 (cooking gifts + KitchenAid guide) went to a search whose top result is a £9.98 replacement knob → exact 5KSM175BJP listing, £429 today. Paco Rabanne 1 Million (aftershave deals) ASIN now returns "Semi Zanahoria Cilindro" → 1 Million Parfum 100ml, £62.27. Fire TV Stick 4K search cards stuck at £79.99 on 3 gift pages → Fire TV Stick 4K Select at £21.99 (today). Frozen prices 8 → 3 (the rest: archived Edifier page, a £6.99 jumper dress on an out-of-season page, Audible's sign-up cards, which are left alone).
3. **No top-picks box:** logitech-mx-master-3s had one card → MX Master 4 added (£95.62, sold by Amazon). 6 → 5 (the rest are hubs or archived).
4. **Stale "BF Prices" in Google titles:** gifts-for-teenage-boys/girls. Fixed. One title over 70 characters (mother-in-law) cut.
5. **Snippet bug:** auto descriptions started "IPad deals UK today" (iPad lander, our #1 page) → "iPad".
6. **Left, with reason:** 33 cards point at Renewed listings (MacBook Air M4, Apple Watch Series 11, Vivoactive 6, Pixel 9a): the build already labels them "(Renewed)" and ranks them last, and the new listings Amazon still sells are sold out today (S11 46mm) or unpriced; the MacBook pages need M5 leads, which is a lander rewrite (frozen). Meta Quest Elite Strap ASIN now titles itself "Lehua Lite" but is sold by Amazon at the official £48.99: watch. 105 "empty price token" hits are false positives (the new "% off is against Amazon's own list price" note).

### Search work
- **The 1 January cliff, fixed ahead (build.mjs, automatic, nothing to do on the day):** from 1 Jan, **153 all-year guides** say 2027 in title, Google title and description ("Best Gifts for 10-Year-Olds 2027 UK"), slugs unchanged. Event pages (by slug), any field naming Christmas/Black Friday/Boxing Day/advent, month dates ("30 Nov 2026") and "2026's" keep 2026. Checked with BUILD_DATE=2027-01-01: browser titles saying 2027 go from 26 to 158 (101 all-year + 31 Boxing Day pages below), and no Christmas title changes. Opt out per page with "keepYear": true.
- **Boxing Day pages roll to the January sale on 1 Jan (STRATEGY: keep known slugs, move the event):** 31 boxing-day-* product pages get "January Sale … 2027" titles, H1 and description ("January Sale iPad Deals UK 2027: From £409"); the hub boxing-day-sales-2026-uk and the vs-Black-Friday study keep theirs. Opt out with "keepEvent": true.
- **Internal links:** 38 live guides had fewer than 2 links from other guides (mostly the 26-29 Dec pages: lawn mower, hedge/grass trimmer, Breville, Dualit, Salter, BRITA, Body Shop, Lenovo IdeaPad, telescope, binoculars, razor, yoga mat, record player, John Lewis January sale…). 52 sibling links added (tools/weekly_1230.py part 6), each from the hub or a sibling.
- **Near page 1:** no new Search Console data this run (no browser). The pages at 5-30 from the 27 Dec export were already rewritten that morning; next pass is Monday 4 Jan with the saved export.
- **Next seasonal peak:** Easter (Sunday 28 March 2027): 10 Easter egg/LEGO/hunt queries added to data/track.json so the page (due by 1 Feb) can use real prices. Pancake Day (9 Feb), Valentine's (14 Feb) and Mother's Day (7 Mar) pages exist.

### Experiments shipped
1. **ChatGPT-on-iPhone sign-in tip (aimed at £ per click, the biggest gap).** ChatGPT's iPhone app opens links in its own browser, which doesn't share Safari's Amazon sign-in, so buyers land signed out. Visitors who arrived from ChatGPT on iPhone/iPad now see one line under the top-picks box: open the deal, then tap the compass icon to carry on in Safari or the Amazon app. Nobody else sees it; links and tags are unchanged. Exposure is counted at /src/tip-ios/. **Judge 6 Jan:** Amazon orders ÷ clicks for 31 Dec-5 Jan against 23-29 Dec (5.3-8.6% a day), with /src/tip-ios/ views > 100. Up by 2 points or more → keep it and add it to /price/ pages; flat → remove it (it costs space above the fold).
2. **Automatic year and event roll on 1 Jan** (search work above). **Judge 13 Jan:** Bing Webmaster and GSC impressions for queries containing "2027" or "january sale" on these pages (baseline 0), and landing visits on the 31 rolled boxing-day pages for 1-12 Jan against 27-30 Dec. If the rolled pages lose more than half their visits while january-sales-2027-uk grows, the title roll is not what people search.

### Ideas for next week
1. If the iPhone tip lifts orders per click, put the same line on /price/ pages and for Perplexity/Claude iPhone visitors; if not, test the other cause named on 29 Dec (post-Christmas browsing) by moving January's first cards to the dearer 5% home/kitchen products.
2. Monday 4 Jan: save the 28-day page export (data/gsc-pages.json), then run the 21-day kill rule for real: pages with 0 impressions since before 9 Dec get merged into their hub or noindexed, starting with Christmas-only pages that will never earn again.
3. MacBook pages: lead with the M5 Air (new, sold by Amazon, £1,179 13-inch) now that only Renewed M4s are priced; they are dear (3% of £1,000+), so one sale pays more than 100 clicks do today. Needs an exception to the lander freeze, logged with the time.

## 30 Dec 12:31 pulse
- **/prices/ was 860 KB and the most-read page of all by AI crawlers (184 reads, 44 MB in 24h; ChatGPT-User 49).** Now 74 KB: category deals, lows and the 200 most-used products; the full list moved to noindex A-Z pages (/prices/a/ …), so every product page keeps a link. Judge 2 Jan with the homepage blocks.
- **WRONG DATE FIXED:** every page built with tools/_hdr1218b.py said "Updated 18 December 2026" at the top, whenever it was built (68 pages from 19-30 Dec). Dates now come from the day each was first committed. All guides whose prices were checked today now say "Prices checked · <today>" there instead of an older edit date (996 pages). Freshness is one of the things rivals show and we didn't.
- **Built:** mirror (64.2K searches), jeans (5.7K), suitcase, bedding deals pages, with today's lists. Juicer (2 products), electric guitar (2) and women's boots (1) lack prices: 15 searches queued, incl. the shoes and TV ChatGPT named.
- **WHY WE LOST running shoes and TVs:** for shoes ChatGPT went to shops' own sale pages with 36-40% off current models (Evo SL, Novablast 6, Pegasus 42); Amazon doesn't have those cuts today, so a hard one to win. For TVs it quoted Argos, Which? and checkeddeals; we lacked the £279 TCL 55V6D it led with (now queued).
- ChatGPT-User's most read: / 74, /prices/ 49, amazon-boxing-day-sale 31, ipad-deals 30, ps5-stock 29, eufy C10 price page 26, brand/apple 26, brand/samsung 24, Sony Pulse Elite price page 24 (last priced 13 Dec: queued), brand/lenovo 24. Next: brand pages deserve a one-line "best deal today" with % off.
- Bing: 8 sent, 67 of 100 used today. Press inbox: nothing.

## 30 Dec 16:31 pulse
- **Brand pages fixed (171 of 227):** they were among ChatGPT-User's most-read yet named no real deal. Now open with today's best cut (price, % off, Amazon's list/previous price) and a table of up to 6. Dear items from outside sellers with big "cuts" are left out (Galaxy S26 Ultra from a reseller). Judge 2 Jan.
- **Hidden hole fixed:** the "today's deals" lists only counted products tracked by ASIN, so anything found by search was missing (TCL 55V6D, Clifton, Novablast, protein, pans). Now included, on 118 guides (106).
- **Built:** steam iron, knife set, pan, protein deals pages. Electric guitar has 5 products, juicer 4, women's boots 2: still short.
- **CORRECTION, mirror 64.2K:** the word "mirror" is almost certainly mostly people looking for the newspaper, so that size is not demand for mirrors. RULE: before trusting a one-word size, ask what else the word means, and size "<product> deals" or a two-word form.
- **PATTERN in today's 10 rival searches (one run each):** we were linked for blender and robot vacuum; for running shoes, perfume, mirrors, smart TVs, laptops ChatGPT mostly sent people to shops' own sale pages. Working idea, not proven: we do best in home/kitchen electricals with many brands on Amazon, and worst in fashion, fragrance and decor. NEXT BUILDS: electricals and kitchen first; no more fashion/decor pages until one of today's wins a link.
- Bing 13 sent, 80 of 100 used. Press inbox: nothing.

## 30 Dec 2026: evening growth run (20:13, no browser)
- **Not done:** no browser in this session and the shell can't reach snappedupdeals.co.uk, Google or Bing, so no Bing URL submission, no GSC indexing, no Cloudflare/Bing numbers, no autocomplete, no live /api/amz. Every price is from data/amz-prices.json dated 29-30 Dec (asserted in the scripts). "Hot" = Amazon's own best-seller rank (`rk`) in today's feed, plus product lines with no page yet. Following the 16:31 finding: electricals and kitchen first, no fashion/decor.
- **Families (model_pages.py): 41 new pages.** Generic "<product> deals UK" categories we had no page for: food-processor (6), stand-mixer (14), microwave (6), dishwasher (5), washing-machine (5), fridge-freezer (5), tumble-dryer (4), multi-cooker (10), ice-cream-maker (3), coffee-grinder (5), oil-filled-radiator (10), smart-plug (8), video-doorbell (14), baby-monitor (6), bathroom-scales (9), beard-trimmer (11), ipl-hair-removal (3), external-hard-drive (9), graphics-card (6), gaming-mouse (8), gaming-chair (8), office-chair (6), record-player (5), exercise-bike (6), dumbbells (8), pressure-washer (7), sewing-machine (5), hot-tub (7). Brands/lines: kenwood (12), henry-hoover (7), flymo (8), pro-breeze (5), black-and-decker (5), einhell (5), dell-monitor (5), govee (3), ooni-pizza-oven (4), victorinox (3), comfee (4). Plus clothes-steamer and xbox-controller, which reached 3 products today. link_model_pages.py: 45 links; every new page has 2+ inbound links.
  - Tightened after reading each list: Kenwood/stand mixers were silently dropped because "stand" is in the accessory filter → OVR for both; a MAM bottle steriliser out of microwaves; gaming chairs out of office chairs; Blink camera bundles out of doorbells; a Braun shaver out of beard trimmers; lb-weight single dumbbells out; a generic "Kenwood Stand Mixer" reseller listing out. New DROP set in model_pages.py for 7 listings (reseller Samsung T7 copy, duplicate Braun IPL, Amazon Global imports: MARCY bike, TIMEMORE grinder, Denon turntable; BowFlex 552 single). DAB radio (1 product) and electric scooter (2) didn't reach 3: queries queued.
- **Hand-built model pages (tools/new_pages_1230e.py), all #1 in their Amazon category today, each with a comparison table:** roborock-qrevo (S5V £349.99, S Pro £549.99, Curv 2 Pro £569.98, Qrevo 2 Pro £649.99, Q7 M5 £199.99), jackery-explorer-240 (£199 vs Anker SOLIX C300X £209, EcoFlow DELTA 3 Classic £499), yamaha-p-145 (£332 vs Casio CDP-S110 £245, Roland FP-40 £625), samsung-galaxy-a17 (£195 sold by Amazon vs A37 £299, A57 £339), amazon-eero (6+ 3-pack £299.99, Pro 6E £449.99, up from £349.99 on 29 Dec; vs Deco X50 £189), ninja-blast (£39.99, Max £69.99 vs nutribullet Portable £29), fitbit-air (£84.99 vs Amazfit Helio Strap £99.90, WHOOP One £169, Xiaomi Band 10 £36.39). 12 parent links. Left out: a £319.99 Qrevo S Pro and a £159 Galaxy A17 with no named seller (official/Amazon listings are £549.99 and £195), Renewed S8 MaxV Ultra.
- **Landers refreshed (slugs and titles unchanged, tools/lander_fix_1230e.py):** airpods-black-friday-deals-2026 (**Pro 3 rose £179 → £189 today**; the AirPods 5 wireless-case fell £129 → £119 on 28 Dec, so the page's "worth it only at £99-£109" was wrong; AirPods 4 ANC £169. Short answer switches back by itself if the Pro 3 drops under £180; 4 new FAQs: price right now, on sale after Christmas, is the wireless case worth it, best value in 2027). pokemon-tcg-black-friday-deals-2026 (Ascended Heroes no longer the cheapest ETB, all Amazon ETBs £44.99; Mega Clefable tin card was now a £37.36 marketplace listing → moved to "prices to avoid"; Delta Reign ETB £44.99 card added; Christmas-morning and posting-date copy replaced; 3 new FAQs: January sales, next set (Flowing Fists, 5 Feb 2027), what to buy with Christmas money).
- **Tracking:** +242 queries and +3 ASINs (2,601 queries + 780 ASINs = 3,381 keys, under 3,500): variants for every new family (Bosch/Hotpoint/Hisense appliances, RTX 50-series, Ooni/Gozney, Henry Xtra/Micro, Roberts/Pure DAB, Segway/Pure scooters…) and the hot models' siblings.
- **Build:** 1,137 posts, check "No errors", Cloudflare Pages check passed (b0ea57d).
- **Judge by:** /src/chatgpt/ page views/day and Amazon clicks per visit; the 48 new pages by AI-crawler reads in 7 days and landing visits by 6 Jan (appliances are dearer at 3-5%, so also orders per click: this tests the 30 Dec review's "dearer home/kitchen" idea from the supply side); AirPods and Pokémon landing visits 31 Dec-2 Jan vs 27-29 Dec.
- **3 new ideas (IDEAS PIPELINE):** (1) ChatGPT: "#1 best seller on Amazon UK today" as a line on any card whose product has `rk` 1-3 in our feed: a dated fact ChatGPT can't get from shops' own pages, and it explains why a product leads (tonight's 7 model pages are all built on it); (2) Google + AI: one dated "January 2027 white goods prices" page joining the new washing machine, fridge freezer, tumble dryer and dishwasher pages, with our own price history; January is when people replace appliances and Copilot cites dated pages; (3) Everywhere else: Pinterest pin set for "home office set-up" from the new office chair, Dell monitor, gaming mouse and external drive pages (New Year desk refresh saves).
- **BING LIST for the morning run (48 new + 2 refreshed; 20 of today's 100 were left at 16:31):**
  - https://snappedupdeals.co.uk/guides/airpods-black-friday-deals-2026/
  - https://snappedupdeals.co.uk/guides/pokemon-tcg-black-friday-deals-2026/
  - https://snappedupdeals.co.uk/guides/roborock-qrevo-deals-uk/
  - https://snappedupdeals.co.uk/guides/jackery-explorer-240-deals-uk/
  - https://snappedupdeals.co.uk/guides/yamaha-p-145-deals-uk/
  - https://snappedupdeals.co.uk/guides/samsung-galaxy-a17-deals-uk/
  - https://snappedupdeals.co.uk/guides/amazon-eero-deals-uk/
  - https://snappedupdeals.co.uk/guides/ninja-blast-deals-uk/
  - https://snappedupdeals.co.uk/guides/fitbit-air-deals-uk/
  - https://snappedupdeals.co.uk/guides/baby-monitor-deals-uk/
  - https://snappedupdeals.co.uk/guides/bathroom-scales-deals-uk/
  - https://snappedupdeals.co.uk/guides/beard-trimmer-deals-uk/
  - https://snappedupdeals.co.uk/guides/black-and-decker-deals-uk/
  - https://snappedupdeals.co.uk/guides/clothes-steamer-deals-uk/
  - https://snappedupdeals.co.uk/guides/coffee-grinder-deals-uk/
  - https://snappedupdeals.co.uk/guides/comfee-deals-uk/
  - https://snappedupdeals.co.uk/guides/dell-monitor-deals-uk/
  - https://snappedupdeals.co.uk/guides/dishwasher-deals-uk/
  - https://snappedupdeals.co.uk/guides/dumbbells-deals-uk/
  - https://snappedupdeals.co.uk/guides/einhell-deals-uk/
  - https://snappedupdeals.co.uk/guides/exercise-bike-deals-uk/
  - https://snappedupdeals.co.uk/guides/external-hard-drive-deals-uk/
  - https://snappedupdeals.co.uk/guides/flymo-deals-uk/
  - https://snappedupdeals.co.uk/guides/food-processor-deals-uk/
  - https://snappedupdeals.co.uk/guides/fridge-freezer-deals-uk/
  - https://snappedupdeals.co.uk/guides/gaming-chair-deals-uk/
  - https://snappedupdeals.co.uk/guides/gaming-mouse-deals-uk/
  - https://snappedupdeals.co.uk/guides/govee-deals-uk/
  - https://snappedupdeals.co.uk/guides/graphics-card-deals-uk/
  - https://snappedupdeals.co.uk/guides/henry-hoover-deals-uk/
  - https://snappedupdeals.co.uk/guides/hot-tub-deals-uk/
  - https://snappedupdeals.co.uk/guides/ice-cream-maker-deals-uk/
  - https://snappedupdeals.co.uk/guides/ipl-hair-removal-deals-uk/
  - https://snappedupdeals.co.uk/guides/kenwood-deals-uk/
  - https://snappedupdeals.co.uk/guides/microwave-deals-uk/
  - https://snappedupdeals.co.uk/guides/multi-cooker-deals-uk/
  - https://snappedupdeals.co.uk/guides/office-chair-deals-uk/
  - https://snappedupdeals.co.uk/guides/oil-filled-radiator-deals-uk/
  - https://snappedupdeals.co.uk/guides/ooni-pizza-oven-deals-uk/
  - https://snappedupdeals.co.uk/guides/pressure-washer-deals-uk/
  - https://snappedupdeals.co.uk/guides/pro-breeze-deals-uk/
  - https://snappedupdeals.co.uk/guides/record-player-deals-uk/
  - https://snappedupdeals.co.uk/guides/sewing-machine-deals-uk/
  - https://snappedupdeals.co.uk/guides/smart-plug-deals-uk/
  - https://snappedupdeals.co.uk/guides/stand-mixer-deals-uk/
  - https://snappedupdeals.co.uk/guides/tumble-dryer-deals-uk/
  - https://snappedupdeals.co.uk/guides/victorinox-deals-uk/
  - https://snappedupdeals.co.uk/guides/video-doorbell-deals-uk/
  - https://snappedupdeals.co.uk/guides/washing-machine-deals-uk/
  - https://snappedupdeals.co.uk/guides/xbox-controller-deals-uk/
- **GOOGLE INDEXING (5):** washing-machine-deals-uk, henry-hoover-deals-uk, roborock-qrevo-deals-uk, fridge-freezer-deals-uk, stand-mixer-deals-uk.

## 30 Dec 21:31 pulse
- **BUSIEST UK GUIDE WAS WRONG:** ring-doorbell-black-friday-deals-2026 (6 UK views in 24h, top guide) still said "half price again … £79.99, down from £79.99". Rewritten: back at its usual price, was £39.99 mid-December, wait if you can; leads with the Ring Wired 2K £50, Tapo TD21 £44.99, eufy E340 £109.99.
- **NEW CHECK: python3 tools/stale_claims.py after a build** lists guides claiming a cut that has ended. RUN IT IN EVERY REVIEW. Tonight it found one more (teenage boys gifts), fixed.
- **Today's deals lists on 147 guides (120):** 27 of the evening run's new category pages now have the dated list with % off (washing machine, video doorbell, food processor, IPL, beard trimmer …). Minimum list length 4 (was 5).
- **Plain English:** "the cheapest Washing machine product" and ranges with "(last seen …)" removed from the generated pages and from tools/model_pages.py.
- **RIVALS:** checkeddeals was the ONLY link for "video doorbell deals uk"; ours is an hour old. Repeat on 1 Jan. Washing machines went to AO/Currys. ChatGPT quoted Amazon's £279 Hisense there: our page now leads its list with it.
- Bing: 20 sent, 100 of 100 used. Evening pages still to send on 31 Dec: the rest of the 48 list above. Press inbox: nothing.
- **GOOGLE REQUESTS 30 Dec 23:03-23:09, all five accepted:** garmin-venu-4, sonos-era-100, bissell-little-green, delonghi-dedica, lawn-mower-deals (all not on Google before). Next five after 23:10 on 31 Dec: washing-machine, henry-hoover, roborock-qrevo, fridge-freezer, stand-mixer-deals. (The first click on Request indexing can miss: check for "Indexing requested" each time.)

## 31 Dec 06:30 review
- **28 Dec 14:00 CLICK-THROUGH CHANGE: FAILED.** 7.2% before, 4.5% now. Replaced by a proper test: data/lead-test.json, 20 random busy deals pages open with a buy-now-or-wait verdict (no price in the first sentence or description, prices just below), 26 control pages unchanged. JUDGE 7 Jan: UK landings per ChatGPT-User read, test group against control. Don't change either group's openings before then.
- **29 Dec LINK CHANGE FULLY UNDONE** (LINKS_VIA_PRICE_PAGES=false in build.mjs). Clicks per ChatGPT visit 0.68 on both 29 and 30 Dec against 1.10 on 28 Dec; the rule was 0.8. All product links are plain tagged Amazon links in the HTML. Possible reason, not proven: ChatGPT used to copy our tagged Amazon links, so people clicked them without visiting us. JUDGE 3 Jan: back over 0.9?
- **Built:** walking pad (7.2K), slow cooker (6.9K), rice cooker (3.5K), carpet cleaner, epilator; today's lists on 157 guides (hair straighteners too).
- **BLENDER WIN DID NOT LAST:** listed first on 30 Dec 06:55, not linked at all on 31 Dec 06:50 (checkeddeals 6 links). One run is noise both ways: never call a win from one run.
- **checkeddeals has price-band pages** ("monitors-under-250") and its dated address from 27 Dec is still the one ChatGPT opens. IDEA to test at 12:31: 3-4 price-band pages in electricals (monitors under £150/£250, robot vacuums under £200, TVs under £300), only where we have 6+ priced products.
- **SIZES (UK, 3 months):** sofa bed 7.9K, walking pad 7.2K, slow cooker 6.9K, electric scooter 4.8K, trampoline 3.7K, induction hob 3.6K, rice cooker 3.5K, chest freezer 3.1K, DAB radio 3K, electric bike 3K, bread maker 2.9K, hair straighteners 2.6K, pillow 1.8K, garden shed 1.7K, hand blender 1.1K, air conditioner 1.1K, wine cooler 984, electric cooker 970, car seat 855, steam mop 841, epilator 770, hair curler 730, strimmer 669, tower fan 379.
- **Amazon app links ("Deeplinking"):** Amazon's how-to page is on amazon.co.uk, which the browser tools can't read (don't retry; it leaves a tab that can't be closed). Third-party link services do it but need an account: not used.
- iPhone sign-in tip (live 30 Dec 11:39): shown 39 times in 24h. Orders per click 23% on 30 Dec against 7% on 29 Dec: promising, one day only. Judge 6 Jan as planned.
- Bing: 56 sent, 44 left today. Press inbox: nothing. Google requests: next after 23:10.

## 31 Dec 07:30 owner: "we just seem to be going nowhere" → ONE PLAN (top of STRATEGY.md)
- **Side by side with checkeddeals (blenders):** theirs opens with 8 deals (photo, price, % off, button), 48 in all, prices with a time; 17,687 products re-checked in 24h, its own price studies, sister sites across Europe. Ours opened with an ad ticker, a banner, paragraphs and three plain lines.
- **Shipped:** deal grid on 157 list pages + 652 other guides; ticker, banner, menu row and gift strip removed above it on those pages. 07:00 lead test cancelled (too little traffic to ever answer).

## 31 Dec 2026 (owner: "run through the awin stuff")
- Read the Awin account: 6 joined, 7 invites, 24 pending, 30 rejected, £0 earned. Details in AWIN_PROGRAMMES.md.
- Two new guides (Away Resorts, STEM subscription boxes), linked from January sales and STEM gifts; Rocket Espresso linked from three coffee machine pages. Every retailer fact was checked against its source before going live.
- Outside the ONE PLAN test: no template used by Amazon pages changed. Judge on Awin clicks, 14 Jan.
- 09:24-10:00: owner said yes to the three invites and to more applications. 28 applications, 3 approved at once, 25 pending. New guides: airport-parking-deals-uk, lego-display-case-uk, personalised-cards-uk. Six new shops linked. Check Awin approvals Mon and Thu.
- 10:20-10:45 (owner 10:18: "not just one search… number one choice"): 12 price-range pages, 48-row lists on the 10 fixed searches, +133 tracked products. Removed junk from lists (an £8,358 air fryer, a piano, a microwave, a flosser). First score 1 Jan 10x3, then Mon 4 Jan.
- 10:24-11:30: independent review run at the owner's request. It found the site broke Amazon policy 6(y) (price tracking). Verified on Amazon's page. Removed the same hour: price history tables, lowest/drops claims, two list pages, two price studies, the Boxing Day price check, stored history, prices over a day old. About page corrected (it said Kyle writes and checks every guide). Expect some traffic loss from the removed pages.
- 11:08-12:00 (owner: "it was working before and you made it worse"): compared 14-17 Dec with now. Winners were Apple/gaming pages, then split by Boxing Day copies and dropped for robot vacuums/air fryers. Done: 24 copies merged by 301, answer-first opening on all guides, 11 winner openings rewritten, January sales page now has 9 end dates (it said "not announced" for Argos and Currys). Not proven: that the page flood of 17 Dec caused the fall; winners barely changed 16-18 Dec while visits fell 369 to 122, so season is a real part.
- 11:29-12:00: demand board started (data/demand.json): Google Trends 24h/7d and last January, Bing UK volumes for 27 terms, ChatGPT winners for 12 searches (Kindle gave no answer). Title test on 16 in-demand pages, judge 7 Jan. Three Boxing Day Apple pages restored after a wrong merge.

- **31 Dec 12:31 pulse.** Built action-camera, winter-gloves and snow-boots deals pages (demand-board gaps, promised to the owner), with list categories. MISTAKE FOUND: the morning's tracking filter (noTrack) cut the whole short answer from about 275 guides that said "we track", from roughly 10:45 to 12:45. Fixed with keepAnswer() in build.mjs, which also names today's real cheapest card ("cheapest" was wrong on ~20 pages, e.g. dehumidifiers, kettles, Roborock). New guard tools/answers.py. ChatGPT, one run each: "ninja air fryer deals uk" 7 links and "dehumidifier deals uk" 4 links, 0 of 11 to us (winners: checkeddeals, SharkNinja, Currys, Tesco, Independent; Appliances Direct, Argos, Which?). It answers with exact model numbers, size and who it suits: both pages rewritten that way. Bing: 8 URLs submitted, about 10 left today. Press inbox: only Qwoted digests, nothing that fits. No Google action (next indexing requests after 23:10).

- **31 Dec 13:31, owner said yes to the prompt audit.** PLAYBOOK.md + HOWTO.md replace STRATEGY.md and DAILY_TASK.md (18,764 words, contradictory); scheduled jobs rewritten to match. Report: audit/2026-12-31-report.md. Undo: git revert this commit.

- **31 Dec 14:00, owner: "we need the whole checking what's trending and adding things and ensuring we stay ahead of the game".** PLAYBOOK now has a trend section (06:30 full, 12:31 and 16:31 quick look and act the same day, 1-3 evidenced pages a day). First look, Google Trends Shopping UK. Today: only shop hours and a data breach, nothing to sell. 7 days: "best running trainers" +110%, "best running shoes for women" +100%, "best garmin watch" +60%, "best sales right now" +450%. Built best-running-shoes-for-women-uk (10 women's models, prices collected at 14:19), added those questions to the running, Garmin and January sales pages. Same fortnight last year for "deals": mostly broadband, cars and food, nothing for us. Judge 7 Jan: visits and links to the new page.

- **31 Dec 14:26, owner: find GitHub skills for what we do, and implement Hallmark (Together AI).** Read, not installed: Hallmark, Impeccable, taste-skill, ai-seo (marketingskills), geo-seo-claude, affiliate-skills. Used: restyle with layout kept (new heading font, one button style, no stripe, no arrows, no tracked capitals, 44px buttons, image preconnect), DESIGN.md, tools/look.py, AI-search section in HOWTO. FOUND: dark-mode phones could not read the menu, the price-checker input or the "Not quite what you're after" box (1.1-1.2:1); fixed. Brave (Claude's index) shows 2 of our pages. CAUTION for the 3 Jan verdict: this restyle went live mid-test, so 1-3 Jan measures layout and style together. Not used: anything recommending pop-ups, countdowns, bonus stacks or Reddit posting.

- **31 Dec 14:39, owner: no paid tools, "check more like 100 a day not 10".** 100-search scoreboard started (data/questions.json, tools/questions.py). First eight, one run each: AirPods 4 of 9 links and listed first, Apple Watch 1 of 4; PS5, Switch 2, Quest 3S, Kindle, Oral-B, Fire TV Stick 0 (shops, and checkeddeals for Kindle and Fire TV). Bing, 7 days: 48 searches, 451 impressions, 4 clicks; January sales questions at positions 1-7, so two were answered better on that page. Google, 28 days: 128 searches, 377 impressions, 11 clicks, and impressions fell to almost nothing from about 20 December. That follows the 130 pages added on 17 December; cause not proven. Look at it in the 1 January review.

- **31 Dec 15:33, owner: "make the home page look more like a website or just looks like a list of crap".** Homepage rebuilt as a shop front (DESIGN.md). It had "Today's picks" from 4 December and a Christmas spotlight on it. Phone length 14,444 to about 6,400 px. Removed from home: video links (still on /ig and /tt), black deals ticker, Amazon bar, sticky bar, first advert. Judge 7 Jan: Amazon clicks and guide visits from /, against 24-31 Dec.

## 31 Dec 16:00 Google clean-up (owner sent claude-seo; read, nothing installed)
Found: 44 pages indexed of ~2,180. The main sitemap listed 7,088 pages, 5,752 of them price pages robots.txt blocks Google from. 1,072 of 1,336 guide dates said "today" because of price refreshes. On the middle guide about half the wording is its own; 245 of 1,076 are under 40%.
Changed: sitemap.xml has no price pages; dates are real edit dates; sitemap-top cut 251 to 151; 119 weakest guides carry googlebot noindex (none is among the 34 pages Google showed in 28 days). Bing and ChatGPT unaffected by design.
Held: cutting stock answers (STOCK_CUT) until after the 3 Jan verdict. Cause of Google's drop is not proven. Verdict 14 Jan.


## 31 Dec 17:05 check (16:31)
Trends 24h: best trail running shoes for men +110%, steam iron +90%, PS5 deals +60%, laptop deals uk +50%, electric toothbrush +50%, OLED TV +40%, GoPro +140%. Built mens-trail-running-shoes-uk (7 shoes, sourced facts). Others already have pages.
Cordless vacuum guide body rewritten: comparison of 7, honest V8 vs V10 answer (opening untouched, under test to 4-7 Jan). Lost this search 0 of 13; CheckedDeals has 7. Retest 2 Jan.
Old "record low" quotes stripped from guides at build (LOW_RE); tools/history_claims.py checks. tools/seo_health.py: 6 guides left under 30% own wording.

## 31 Dec 17:45 robot vacuum guide (owner: improvements every day)
CheckedDeals had 6 of 6 links at 16:40. Body rewritten by budget, 9 models compared, 4 new sale picks (Tapo RV30 Max Plus Gen2, eufy C10, eufy C28, Qrevo S5V), old December price talk removed. Opening untouched (test to 4 Jan). Retest 2 Jan.

## 31 Dec 20:13 evening run (winners and fixed searches, no new pages)
FOUND: price-history wording still in the source of 20 of the 22 pages (old "{{range:}}" lists, "our December checks" on cards, "it was £X before Christmas"). The builder's noTrack filter caught most of it, but some still showed on the live pages: Quest 3S "rose from £286.99 to £319 on Christmas Day", AirPods "dropped to £119 on 28 December... up from £179 on 30 December", AirPods Pro "briefly hit £155.98", AirTag "Both rose on 27-28 December", PS5 card "£44.99 at its lowest this month", Oral-B "has cost far more this month", Apple Watch "It has been £199 in past sales". There was also a leftover "Toys rose most (LEGO Duplo...)" Black Friday FAQ on 12 pages, 9 of them ours. Fixed at source on all 22: history sentences, range lists and history-based card notes removed. Each "January sales" FAQ now answers without history (Amazon doesn't announce cuts; today's price, plus Amazon's own "was" price where it lists one). Empty card notes were rewritten from the makers' Amazon listings (video doorbell 14, Garmin 7, others).
WRONG PRODUCT: Quest 3S "Elite Strap" card (B0CD15C641) now shows a "Lehua Lite" listing. Replaced with the KIWI K4 strap, plus a hard case and a charging dock. The opening's add-on line was changed for that reason only; its bold short answer is untouched. The page now says the 256GB is sold by a marketplace seller.
Ranges filled in (openings untouched): Kindle 3 to 8 cards with a comparison table and 4 new FAQs (new vs 2024, Colorsoft, kids, Scribe). Electric toothbrush 5 to 9 cards: dropped a £95 marketplace iO3 and a £105 Pro 3, added iO2, Sonicare 5300/6100/7100 and Kids, table and 3 FAQs. Air fryer 5 Ninja-only to 13 (Tower, Salter, Philips, Tefal, Instant, Cosori) with a table; removed stale typed prices from 6 Dec (£95.04, £124.99, £159.99). Headphones 6 to 13 (Sony XM5/XM6/CH720N/ULT Wear, Bose QC and QC Ultra 2, Sennheiser Momentum 4), table, XM5 vs XM6 and Sony vs Bose FAQs.
Checks: build, check.mjs (exit 0) and look.py pass; Cloudflare Pages deploy succeeded. answers.py still flags 3 old Christmas pages (whisky-gifts-uk, christmas-gifts-under-10-uk), not touched tonight. stale_claims flags Switch 2 bundle −2% against Amazon's own "was" price, which is real. Live page not viewed: this session's network blocks the site.
NEXT: the same leftovers are likely in other guides (the "Toys rose most" FAQ is on 12 pages). Widen check.mjs/TRACK_RE to catch "rose from/dropped to/briefly hit/have held at" as a site-wide change once the current tests allow.

## 31 Dec 22:20 check (21:31)
FOUND: ChatGPT links single-product deal pages for "<x> deals uk" (blender, monitor, toothbrush, running shoes: all CheckedDeals /d/ pages). BUG in ours: 502 of 2,188 product pages with a real Amazon cut (10%+) showed no "was" price or % off, because only asin= lookups were read. Now 66, mostly out of stock later in the day.
CHANGED on /price/ pages: title and heading say "deal, X% off" when Amazon shows a cut of 10%+; answers sit above the adverts; products with no price today no longer show an old one. Judge 7 Jan: /price/ visits from ChatGPT, and blender/monitor/toothbrush searches.
COMPLIANCE: dated prices and "down from £X last week" stripped from guides at build (noHist, 88 mentions to 31, rest general or other shops); prices-after-black-friday-2026-uk (a price study) removed, redirects to January sales.
Tracking: 26 monitors, blenders, running shoes, walking pads and doorbells added.

## 1 Jan 07:30 morning review
- FOUND: Amazon pays per qualifying click ("Sponsored Products for Creators", inside Creator Connections) on top of commission. Started by itself 18 Dec: 37 clicks, £14.18, 38p each. Listed maximums: Roborock Qrevo S Pro £1.70, dehumidifiers £1-1.50, ghd Platinum+ £1.68, Blueair £1.35, Tineco £1.21. Policy read (updated 17 Sep 2026): normal tagged links count, disclosure needed, claims must be accurate, invalid clicks are clawed back. Used to choose searches only.
- MY MISTAKE: taking /price/ out of sitemap.xml on 31 Dec also stopped their nightly IndexNow submission (the script read only that file). Fixed; everything resubmitted 06:52.
- FOUND: no guide linked to any product page. 99 guides now list theirs near the foot (1,158 links). Judge 8 Jan.
- January sales: Very ends 2 Jan; Currys has no end date (our 4 January was unsupported, removed).
- Year change: Christmas and Boxing Day labels reworded to 1 Oct (offSeason in build.mjs), 10 titles.
- Trends: best torches uk +250% (built best-torches-uk), gaming laptop deals +250%, kindle deals +70%, soundbar +250% (pages exist).
- Dehumidifier guide: table and 4 more picks. Google requests: mens-trail, womens running, robot vacuum, dehumidifier, january sales. Next free 07:05 on 2 Jan. Google had crawled the last three and left them out ("crawled, currently not indexed"): quality or trust, not discovery.
- Torches and 25 more products tracked.

## 1 Jan 09:00 clicks per page
Owner sent a reel of 5 connectors (Perplexity, Playwright, Composio, Firecrawl, PostHog). None installed. PostHog pointed at a real gap: we could not see which page sends clicks to Amazon. Built our own counter: /src/go-<page>/ in Cloudflare paths, no cookies, no new account.

## 1 Jan 09:25 reel music (owner)
Every reel since December shared one soundtrack that sounded like Christmas. New tool tiktok/reel_music.py writes a different track for each; 1, 2 and 3 Jan reels redone. Posted reels can't have their music changed.

## 1 Jan 20:13 evening run (winners and fixed searches, no new pages)
FOUND, COMPLIANCE (6(y)): price history that the build filter misses was live. "Amazon's AirPods 4 price has moved between £95 and £169" was in the AirPods 4 meta description, so it also showed on every related-guide card pointing there (AirPods Pro, AirPods 4 vs 5 and others). Also live: Apple Watch Series 12 cards ("moved between £409.99 and £419 this week", "moved between £245 and £294.99"), PlayStation Portal FAQ, Shark vs Dyson card ("far above its November price"), Kindle vs Paperwhite opening (November Signature price), hair dryer and heated throw pages, a MEATER card. All rewritten at source. The last 3 "Toys rose most" Black Friday study FAQs (AirPods 4, LEGO, Galaxy Tab) and two "lowest price we've tracked" descriptions (AirPods 4, iPad Air) replaced. History removed at source from the robot vacuum and air fryer openings too; the build already hid it, so those live openings are unchanged (tests intact).
AIRPODS OPENING: the source claimed the Pro 3 "were £179 for most of December and went up on 30 December"; the build dropped the whole sentence, so the live opening had lost the Pro 3 line. Now "The AirPods Pro 3 are £189 against Apple's £219." Bold short answer otherwise the same.
WRONG PRODUCT: Series 11 card on the Series 12 page is a renewed listing and wasn't named as one; now "(Renewed)".
RANGES (openings untouched, both test groups respected): coffee machines 6 to 12 cards (Dolce Gusto Piccolo XS, Stilosa, Magnifica ECAM222, Philips 3300 LatteGo, Ninja Luxe, red Dedica because the black one went out of stock at 15:27), table, and pods vs beans cost worked from today's prices, lattes with no practice, grinder. Blenders 6 to 12 (Philips 3000, nutribullet Power Core, Ninja BN750, Ninja soup maker, Salter soup maker, BlendBoss), table, jug/personal/hand, ice. Monitors 6 to 13 (cheapest 24", cheapest QHD, USB-C, 4K, ultrawide for work, UltraSharp, first OLED), table, resolution, one-cable laptop, OLED, PS5 (Sony's support page as source). Video doorbells: table with power and whether clips need a plan, and three real questions in place of the stock "When are Video doorbell prices lowest?" and capitalisation fix. "Cheapest here" labels corrected where a new card undercut them.
WINNERS: AirTag 3 to 7 cards (the page said "you'll need a holder" and sold none): Belkin, Apple FineWoven, wallet and collar holders; battery FAQ with Apple's two support pages as sources (CR2032; bitter-coated cells may not work). Garmin 8 to 14 cards (Forerunner 70 and 570, Venu 3S, 265S, Instinct 3 Solar, Venu X1), battery table from Garmin's listings, 70/165/265, small wrists, longest battery; fixed an unlinked "See Fitbit vs Garmin". Oral-B table: removed an iO6 row that had shown an empty price cell.
NOT CHANGED: PS5 page still says consoles come in short drops at other shops; that rests on the 26 Dec stock page and no console has an Amazon price in our data. TechRadar and GamesRadar now say stock is easy to find; the 06:30 run should recheck it. Old October/November daily posts still quote "last year's Black Friday price"; not winner pages, left for a site-wide pass.
Checks: build, check.mjs (exit 0), audit_checks 6 PASS, stale_claims 0, own_links 35, look.py clean at 390px, no "moved between" left in dist. answers.py still flags the same 3 old Christmas pages. Script: tools/evening_0101_2013.py.

## 2 Jan 12:31 check (finished 13:45)
**BIGGEST FIND: ChatGPT answers from stored copies of our pages, some weeks old, even when asked to open the page (one ask each).** Date on the copy it used: electric blankets 8 November, toothbrushes 7 December, air fryers 29 December, robot vacuums 30 December, coffee machines today. So a fix made today may not reach it for weeks, except where it re-reads. Coffee, the one it re-read, is the one search of ours that placed this morning. That is one case, not proof. Next: which pages were re-read since 31 Dec and why (links in, visits, IndexNow, Bing's own recrawl?), and get the busy ones re-read. It also weakens the 3 to 10 January test: show each page's copy date beside its result.
**Shopper check (pages picked by search size: Cloudflare only lists the top 15 paths, and no kitchen, home or health page is in it):**
- air-fryer: led with £159.98 while the same size and settings in gunmetal was £125 further down. Cheaper one leads, marketplace seller stated.
- electric-toothbrush: led with the £55 iO3. iO2 is £31.50 for one person; the Duo has two handles for £54.99. Both now in the opening; "2 handles" shown in the table.
- electric-blanket: opening named a blanket that is out of stock. Now the £40 Silentnight double and £29.99 Dimplex.
- robot-vacuum: £169.99 eufy C10 was missing from the opening though logged as added at 08:50. Added.
- blood-pressure-monitor: "the cheapest" now says "of the five here". Taken out of the site's top strip.
- mattress: listings without a size dropped, size now shown in names.
- coffee, cordless, dehumidifier, scales, carpet cleaner, steam iron: first picks fine, no change.
- Site-wide: 283 openings ended without a full stop; fixed.
ChatGPT listed only our own products for all five pages: 0 from other pages.
**Searches, one run each: 0 of 5.** best amazon deals today uk: CheckedDeals 9 of 10 links, one of them its page called "deals-today". best deals today uk: Independent 6, Good Housekeeping 3, CheckedDeals 1. january sales end: Independent only. carpet cleaner: CheckedDeals 5 of 9. steam iron: CheckedDeals 4 of 6.
/prices/ is now titled "Best Amazon Deals Today UK (date)" with the picks first; same address.
**Amazon rule (boss task 1) brought forward from 16:31:** see TASKS.md. Two Boxing Day pages also compared Amazon's prices over December; gone.
**Links: 0 emails sent.** the5krunner and CoolCuration publish no email (forms only), and CoolCuration asks not to be sent AI-made products. TapSmart publishes one but asks people to write only if they fit its list, and we don't. Need a list of sites with published addresses first.
Trends (deals, UK shopping, 24h): prezzo, john lewis laptop, argos tv. Nothing Amazon can win.

## 2 Jan 16:31 check (finished 17:20)
**CORRECTION to 12:31: ChatGPT's old copies of our pages refresh within hours of being read.** The 12:31 note said a fix might take weeks to reach it. At 13:35 its copies were dated 8 Nov (electric blanket), 7 Dec (toothbrush), 29 Dec (air fryer), 30 Dec (robot vacuum). By 16:50 all four were dated today, with today's new first picks. So the first person to ask after a quiet spell can get the old page, and the next gets the new one. Five busy pages (iPad, OLED, Pokemon TCG, Apple Watch, January sales) were dated 1 or 2 January. Limit: we had opened all four ourselves, so we don't know if it was our asking or other people's.
- OpenAI's own crawler (OAI-SearchBot) had fetched the blanket page 7 times since 27 Dec while the copy still said 8 Nov. Being crawled does not refresh the copy it answers from; being read seems to.
- Fits the rival: CheckedDeals' links for "ninja af300uk price" and "dyson v8 cyclone price" have today's date (0102) in the address. A new address has no old copy. We tried stamped addresses in December without a lasting win, so not repeating it.

**ANSWER to the boss's 16:31 question: yes, many visitors come without a live read of the page. Drop "visits per read".**
Landing pages from Cloudflare > Web analytics > Visits (UK), which counts arrivals, not clicks round the site. Reads are ChatGPT-User for the same day and page.

| Page, day | UK arrivals | ChatGPT reads |
|---|---|---|
| Meta Quest 3S price page, 26 Dec | 21 | 8 |
| January sales, 1 Jan | 32 | 21 |
| OLED TV, 26 Dec | 13 | 13 |
| Brand page Apple, 26 Dec | 10 | 24 |

- At least 13 of 21 and 11 of 32 arrivals can't have had a read of their own. A read can serve more than one person through the stored copy.
- Watch instead: UK arrivals per page per day, and links won per search asked.
- **26 Dec, 464 UK arrivals, top 15 pages (178 arrivals):** Quest price 21, Boxing Day Apple 19, Boxing Day iPad 16, Apple Watch 15, Amazon Boxing Day 15, OLED 13, Series 11 12, brand Apple 10, PS Portal 9, Quest 3S guide 9, Boxing Day Watch 8, laptops 8, 65in TV 8, Boxing Day Quest 8, Boxing Day sales 7. 156 of the 178 are on pages mainly over 150 pounds.
- **1 Jan, 134 arrivals:** January sales 32, iPad 6, home 5, Ecovacs price page 4, 55in TV 3, brand Sage 3, then 2s. 2 Jan to 16:30, 112: January sales 10, Pokemon TCG 9, then 3s and 2s.
- Against the 06:30 explanation: the top page on 26 Dec was one product's price page, so people do open us for a single price when the product is dear and wanted.
- Can't see: pages below the top 15 (286 of 464 arrivals on 26 Dec), or what was asked. Not done: reads for all 20 pages.
- Tool: the AI crawler page takes `&path=/guides/x/` and `&crawler=ChatGPT-User` in the address with `from=2026-12-26T00:00:00&to=...` (no Z). No more picking by hand. 26 Dec drops out within a day.

**Five openings rewritten** (pick, price, who it's for): OLED TV, 55-inch TV, 65-inch TV, treadmill (was a list of unknown makes), PlayStation Portal. Live page check found two more earlier-price sections on the coffee and Le Creuset Black Friday pages and a "flat for three months" line on treadmills: removed, and added to the gate.

**Searches, one run each: 0 of 6, plus electric blanket (extra): linked, 7th of 7.** ninja af300uk price: CheckedDeals only. dyson v8 cyclone price: CheckedDeals only. best air fryer on amazon uk: Amazon 4, BBC Good Food, Good Housekeeping. hair straightener: CheckedDeals 2 of 2. electric shaver: CheckedDeals 5 of 5. bathroom scales: CheckedDeals 2, Argos.
**Google:** 44 pages indexed, 2,136 not; 28 clicks since mid October. /prices/ and electric-toothbrush were unknown to Google; air fryer and electric blanket crawled early December and left out. All four requested. Robot vacuum was asked for on 1 January. Past requests got pages crawled, not indexed.
**Links: 0 sent.** Alastair Running publishes an address, but for paid work, and we don't pay. Directory sites hide the addresses. Two checks today, no fit: suggest the boss cuts this avenue or aims it at facts sites already get wrong.
Trends, 7 days: kindle 99p deals, kindle monthly deals (up 300 to 350 per cent). 24 hours: nothing for Amazon.
