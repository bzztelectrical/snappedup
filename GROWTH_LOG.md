# Growth log (critical weekly review; user 22 Nov: "be super critical every week")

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
