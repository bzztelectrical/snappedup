# Snapped Up strategy (29 Nov 2026) — read before every daily and weekly review

## AMAZON RULE THAT BEATS EVERY OTHER LINE HERE (31 Dec 2026)
Amazon UK Associates policies, participation requirement 6(y): "Unless otherwise agreed by Amazon, your Site must not have price tracking and/or price alerting functionality." Product data may be kept 24 hours. (affiliate-program.amazon.co.uk/help/operating/policiesoct1, checked by us 31 Dec.)
So: today's price and Amazon's own "was" price only. NO price history, "lowest we've tracked", "price drops", "up/down from £X", "it was £X on 24 December", price studies built from our Amazon data, or price alerts, on the site, in email, social or press. No Amazon price older than a day. build.mjs strips it (PX, noTrack, noOld), refresh_prices.mjs no longer stores it, check.mjs fails the build if it returns. Any older line below that says to use price history is cancelled. Only Amazon's written yes changes this.

## INDEPENDENT REVIEW 31 DEC (owner 10:24: "get an agent… to review what you're doing and be brutally honest"). ACCEPTED:
1. We build pages instead of an audience: 405 posts on 16 Dec, 1,159 now, visits down. **NO NEW GUIDES until 21 Jan** unless a newly approved shop needs one.
   This includes the 20:13 evening run: skip its steps 1 and 3 (new families, new model pages) and its lander refresh in step 4, whatever its saved text says. On 30 Dec it added 48 pages in one evening. It may fix faults and add missing products to existing List A and List B pages.
2. We break our own rules: changes stacked before the last was judged. **NO layout or list change until the 3 Jan verdict.** Today's removal of price tracking resets that baseline: judge 3 Jan on numbers from 1 Jan, and say so.
3. One-day numbers were treated as findings. Use 3-day averages or more.
4. No outside links and nothing a rival can't copy. The owner has ruled out a channel; press and page quality remain.
**WINNERS FIRST (owner 31 Dec 11:08: "it was working before… look at the old figures… I'm not starting stupid channels"; NO channel, NO community ideas again).** Evidence (Cloudflare UK page views): 14-17 Dec peak = iPad 170, Pokémon TCG 110, Apple Watch 50 in 4 days, one page per product. 24-31 Dec = iPad 25 + a Boxing Day copy 28 in 7 days. So:
- LIST A (first, every day): iPad, Apple Watch, AirPods, Pokémon TCG, PS5, Switch 2, Quest 3S, Fire TV Stick, Kindle, Oral-B, AirTag, Garmin. Hand-written pick + reason at the top, prices by token, checked every 06:30. LIST B (second): the 10 fixed searches.
- ONE page per product. 21 Boxing Day copies redirect to the original (MERGE in build.mjs); iPad, Apple and Apple Watch copies kept because ChatGPT links to them. Never build a second page for the same product or season.
- Bing + Copilot run on sale-date pages: january-sales-2027-uk = 54 of 119 Copilot citations in 7 days and position 5 on Bing. Re-check every shop's end date at 06:30 daily until 31 Jan. Next pages of this kind, on existing slugs only: Valentine's, Mother's Day (7 March), Easter, Prime Day.
- Copilot citations 27-29 Dec: 26, 21, 35 (record). Report this line daily.
- Page opening (all guides, live 31 Dec): title, one-paragraph answer, then products. FROZEN until judged 4 Jan against 1-3 Jan. Test on 4 Jan: List A + List B, 3 runs each.
- KILL/KEEP: List A visits from ChatGPT must beat 24-31 Dec's daily average by 50% on 7-13 Jan, or the opening goes back.
**The 10 fixed pages are the whole site job until 21 Jan:** first line after the title = top product, price, reason (move "Amazon prices on this page checked…" below it, once, after 3 Jan). KILL: fewer than 6 links to us across 30 fixed searches on 21 Jan = ChatGPT-first is over as the main plan.
**12:31, 16:31 and 21:31 are health checks only:** site up, prices fresh, links work, fix faults. No new ideas or pages. The 06:30 run is the only one that decides.
**Honest target:** reviewer's likely range by 1 Feb is £60 to £200 a week. £1,000 stays the owner's goal; report the gap plainly, never promise it.

## DEMAND BOARD (owner 31 Dec 11:29: "what's trending every day… this week… what search terms people will be using and how do we win those searches every time"). Part of EVERY 06:30 review, before anything else. File: data/demand.json.
1. **TODAY:** trends.google.com/trending?geo=GB&hours=24&category=16. Note anything buyable.
2. **THIS WEEK:** trends explore, date=now 7-d, geo=GB, cat=18, for q=best and q=deals. Related queries, Rising, all pages ("Next").
3. **NEXT TWO WEEKS (Mondays):** same, with last year's dates for the coming fortnight (date=2026-01-01%202026-01-14). It showed air purifier +2,500%, action cameras +300%, snow boots, gloves and budget running shoes +200% for early January. Build or refresh a page BEFORE its rise, not after.
4. **VOLUME:** Bing Keyword Research, UK, up to 27 terms, one every 6 seconds.
5. **WHO WINS:** ChatGPT signed out, "<term> deals uk", 6 terms a day in rotation, 3 runs a week each before calling it. Log links to us and each rival.
6. **ACT, same run:** MISS with proven demand = one page. WEAK = close the gap with the page that won. HIT = don't touch it. Biggest volume first.
7. **REPORT:** three lines: today, this week, next; plus "searches won: X of Y".
**First board, 31 Dec (one run each):** 11 searches answered, 47 links, 6 to us (iPad 5 of 7, Garmin 1 of 5). For home goods ChatGPT linked to shops' own SALE pages (Appliances Direct, Robert Dyas, Very), not to deal sites. For Apple, Garmin and LEGO it links to comparison sites, which is where we can win. CheckedDeals wins with one page per product. LEGO goes to BrickShopper/BrickCompare: one table per theme, every set, was/now, % off.
**RULE FROM TODAY'S MISTAKE:** I merged the Boxing Day iPad page at 11:17 and found at 11:50 that ChatGPT gave it 5 of 7 links. Restored. NEVER merge, move or retitle a page without first checking its visits and who ChatGPT links to for its search.
**NO-NEW-GUIDES RULE:** one exception, a MISS on this board with proven demand, at most 2 a day. First: winter gloves, snow boots, action cameras (products being tracked since 11:55; build at 12:31 if 6+ are priced).

## ONE PLAN, 31 DEC 2026 to 1 FEB (owner 31 Dec 07:28: "everything you're doing seems to not work and you're making a lot of mistakes… come up with a strategy… Start making things happen"). THIS OVERRIDES EVERYTHING BELOW AND ANY SCHEDULED MESSAGE.
**The sum:** December paid 22p an Amazon click (£615.69 / 2,797). £1,000 a week = £143 a day = about 650 clicks a day. We had 48 on 30 Dec. Three multipliers, worked in this order:
1. **MORE CLICKS FROM EACH VISIT** (0.68 now, target 1.5). Shipped 31 Dec 07:45: 8 deals with photo, price, % off and button at the top of 809 guides, clutter above removed. Judge 3 Jan, then 7 Jan.
2. **MORE CHATGPT LINKS** (us 2 of about 80 links over 20 searches on 30-31 Dec). Only home and kitchen electricals and tech with many brands on Amazon. Add what checkeddeals has and we lack: price-band pages ("monitors under £150"), more products per category (they show 48, we show up to 30), prices re-checked through the day. Judge by the SAME 10 searches, 3 runs each, twice a week (Mon, Thu): never single runs, never new terms each time.
   FIXED LIST: robot vacuum, air fryer, cordless vacuum, coffee machine, blender, dehumidifier, monitor, video doorbell, headphones, electric toothbrush (each + " deals uk").
3. **MORE £ PER CLICK** (7p on 30 Dec against 22p for the month): dear home/kitchen first in every grid.
**RULES: (a) one change to the template at a time, left alone 3 days, then kept or undone on the numbers. (b) no new page batches outside electricals/tech; no gift, fashion, perfume, decor pages. (c) pulses at 12:31, 16:31 and 21:31 work on the current step only: no hunting for new ideas. (d) check a claim twice before telling the owner; no wins from one run. (e) updates to him: what moved, what's next, under 150 words plus the chart.**
**BRUTAL CHECKS (owner 31 Dec 10:16: "be brutal with the checks and adaptations… improving expediently and taking out the competition"). Every review, in this order:**
1. **Verdict: KEEP, FIX or KILL** for every live change that has reached its date. Better than before = roll it out everywhere the same day. Flat or worse = undo it the same day. "Wait and see" is allowed once per change, never twice.
2. **Did the last check do what it promised?** Anything promised and not done gets named and done first.
3. **Target line:** Amazon clicks yesterday against the clicks needed for that week. If we're behind, name the ONE biggest reason and what is changing today.
4. **Go after ALL 10 fixed searches at once (owner 31 Dec 10:18: "not just one search… number one choice").** Every check: find the weakest of the 10 pages on product count, price freshness, price bands and title, and fix it. Every 06:30 review: all 10 pages looked at, not one. Retest Mon/Thu, 3 runs each. When we lead a search, add the next one from the biggest UK "deals" searches. Beat rivals with a better page only: never copy, never knock them.
5. **Fact check before anything goes live:** every figure and claim traced to a source. Read the button's row again before each click in a shared list.
Page fixes for step 4 happen at every check. Template changes still go one at a time with 3 clean days, or we can't tell what worked.
**AWIN:** check approvals Mon and Thu; link a new shop the day it says yes (AWIN_PROGRAMMES.md). Judge Awin clicks 14 Jan.
**DONE 31 Dec 10:45 (brought forward):** 12 price-range pages (tools/price_bands_1231.py; BANDS in today-lists.mjs), lists up to 48 on the 10 fixed searches, 133 more products tracked in the thin ones. So 12:31 = check the new products priced and are the right items (junk filter in today-lists.mjs), then compare the 10 pages with the rivals ChatGPT links; 16:31 = fix what that finds.
**ORDER OF WORK:** 31 Dec 12:31 price-band pages (6 to 8, electricals, 6+ priced products each) | 16:31 list length 30 → 48 and more tracked products for the 10 fixed categories | 1 Jan first 10 x 3 baseline | 3 Jan verdict on clicks per visit | 4 Jan press pitch.

## GOOGLE QUERY MATCHING (owner 27 Dec 08:34, from a reel: "Can you do this to move Google traffic faster")

Every Monday in the 06:30 review (first: 4 Jan): Search Console → Performance → 28 days → Queries and Pages, 500 rows, with average position. For pages in positions 5-30, answer the real searches on the page: title, short answer, one plain question each. Copy tools/google_queries_1227_0845.py. Write for a reader: no word repeated just for Google, no page per phrase.
**SAVE THE EXPORT (weekly review 30 Dec):** the same Monday run writes the Pages table (page, clicks, impressions, position) to data/gsc-pages.json with the date. Without it no browserless run can apply the 21-day kill rule or pick near-page-1 pages, which is why neither has ever been applied.
Baseline 27 Dec (3 months): 25 clicks, 2,670 impressions, position 40, 77 pages, 512 queries. Google showed us far more in November than it does now, so also watch impressions per day.

## WEEKLY REVIEW 30 DEC: what the evidence changed
1. **£ per click is the gap, not clicks per visitor.** 23-29 Dec: 782 clicks (+45% on the week before) but £88.52 (−62%): 11.3p a click, orders per click 5-9% against 18% in December. More pages won't fix that. Test the causes one at a time: (a) live 30 Dec: iPhone ChatGPT visitors told how to continue in Safari/the Amazon app, where they're signed in (judge 6 Jan, orders ÷ clicks); (b) next: dearer 5% home/kitchen cards first in January.
2. **1 January is automatic.** build.mjs rolls 2026 → 2027 in the titles, H1 and descriptions of all-year guides, and turns the 31 boxing-day-* product pages into "January Sale … 2027" pages on the same slugs. Daily runs: don't hand-edit those titles; opt a page out with "keepYear": true / "keepEvent": true. Preview: BUILD_DATE=2027-01-02 node build.mjs.
3. **A price we couldn't re-check makes no claim.** Cards with a price older than 5 days now say "Check today's price", with no % badge and no dated "down from" note. Don't add verdicts by hand to cards without a live price.
4. **Every new page gets 2+ links from siblings the same day** (38 had fewer than 2 on 30 Dec, mostly 26-29 Dec pages). Check: inbound-link count in the weekly run.

## CLOUDFLARE LIMITS (26 Dec 2026)

- Owner moved to Workers Paid on 26 Dec: 10M requests a month included (was 100,000 a day; we had 95,827 in 24h). Mostly crawlers, not people.
- `static/_routes.json` lets icons, images and the stylesheet skip the middleware, so they don't use the allowance. Don't add pages or /api/ to its exclude list.
- **Pages builds are a separate limit: 500 a month on Free, and the docs don't say Workers Paid raises it.** December had 376 commits by 26 Dec. Start the message of any commit that only changes notes (.md files) with `[CF-Pages-Skip]`, and push site changes in one go per run.
- Meta's crawlers read /guides/christmas-returns-2026-uk/ about 13,000 times in 24h on 26 Dec. Not people. Keep that page right and watch /src/meta-ai/.

## NOT ONLY CHATGPT (owner, 26 Dec 13:25: "Remember not to only focus on ChatGPT we need all other Ais and Google to be improving too")
## RIVAL CHECK: EVERY REVIEW (owner, 29 Dec 07:52: "on every review… work out why ChatGPT and everything else is picking these websites over us… we need to be better")
- **How (about 5 minutes):** Chrome → chatgpt.com signed out (reject cookies, never log in, accept nothing). One new chat per question (https://chatgpt.com/?q=words+here asks it by itself; wait 30s). **TERMS = WHAT PEOPLE SEARCH AND WHAT'S TRENDING (owner, 29 Dec 09:14: "I don't want my exact terms I want terms that people are searching and trending").** Pick them fresh each time: rising terms from Google Trends Explore (Shopping, GB, 7 days), biggest UK Bing volumes, and what ChatGPT-User reads most on our site. Use the "<popular product> deals uk" form: on 29 Dec "best X uk" (mattress, hoover) gave no links to anyone, while "deals" questions linked out. 06:30 review: 6 terms (2 rising, 3 biggest volume, 1 best payer), and repeat 2 of yesterday's. 12:31, 16:31, 21:31: 2 items each. 08:31: none. Read every link: `[...document.querySelectorAll('main a[href^=http]')]`, host + path.
- **Also:** 06:30 review, one item on Bing (Copilot answer) and one on Google: who's named and is it us? If a page asks for a CAPTCHA, a login or terms, skip it and say so.
- **ONE RUN PROVES NOTHING (29 Dec: I told the owner we were the top pick for robot vacuums from one search; his own phone showed the rival, and 5 more runs gave us 0 links).** Always say how many runs. Never say "we're the top pick" from one run.
- **Missing products:** list every product ChatGPT names; any that isn't in data/amz-prices.json gets its ASIN added to data/track.json (asins) the same day (find it with /api/amz?q= from our own page; skip accessories and renewed), then a price run.
- **Score:** links to us vs links to each rival, per item, logged in the RIVAL SCORE table in SCORECARD.md. First score 29 Dec 08:00, 7 items: **us 4, checkeddeals.co.uk 21.**
- **Then WHY, then FIX, same run:** open the page that won and ours side by side: product count, price, % off, photo, date, per-product links, page title. Fix the biggest gap on the TEMPLATE (all pages), not one page. No page for that item = build it.
- **Never copy** a rival's words, pictures or data, never use their API or feeds, never knock them publicly. Their inflated-looking discounts aren't ours to repeat: use Amazon's own list or previous price only.
- **Report one line every time:** "ChatGPT picks: us X, rivals Y (was …)" and what was fixed.

PRIORITY (owner, 26 Dec 13:38: "obviously ChatGPT is the priority but we shouldn't neglect the others"): 1) ChatGPT first: protect and grow it, fix its landing pages before anything else. 2) Bing + Copilot, then Perplexity, Claude and DuckDuckGo. 3) Google: links and crawl focus, a slow build. Never skip 2 and 3; never let them delay a ChatGPT fix.
EVERY pulse and review does and reports all three lines, with a number each: ChatGPT | Bing + Copilot + Perplexity + Claude + DuckDuckGo | Google. At least one action per check must be for a non-ChatGPT source.
BASELINE 26 Dec 13:40 (judge 2 Jan and 9 Jan):
- **Bing:** 206 impressions and 4 clicks 18-24 Dec (near zero 1-17 Dec), positions mostly 1-10. Bing Webmaster > Search Performance > 7 D > Pages.
- **Copilot:** 39 citations 18-24 Dec: january-sales-2027 22, tv-black-friday 6, boxing-day-sales 6, argos 3, hampers 2. Bing Webmaster > AI Performance.
- **Perplexity 5, DuckDuckGo 1, Google 1, Bing 1** UK page views in 24h (Cloudflare referers + /src/).
- **Google:** 48 indexed, 1,758 "discovered", 189 "crawled - not indexed"; 12 clicks / 715 impressions in 28 days, position 50; **0 external links in GSC**. Links are the gate; more guides won't fix it.
WHAT BING AND COPILOT LIKE: dated, factual sale pages (when does it start / end, which shops) at slugs they already know. So: (1) keep those slugs and roll them forward to the next event instead of making new ones; (2) refresh the text of the cited pages at every event; (3) answer the exact question in the first line with a date.
WHAT MOVES GOOGLE: links (27 Dec price study pitch, then January sales and Valentine's data), and its crawl going to guides (Googlebot can't fetch /price/ since 26 Dec; others can).

## THREE TRACKS (owner, 17 Dec 13:35 — every daily review answers all three)
Owner: "dont slow down, we need to increase ChatGPT volume, not just accept it, what are we doing to increase google traffic etc… we need to be moving exponentially and coming up with new things… if we lose ChatGPT we lose everything, so increase that whilst working on other things simultaneously… this needs to be in the every day review: whats working, how do we make that better and what do we need to do everywhere else."
Every daily review has three sections, each with a number that must move and today's action:
1. **CHATGPT — grow + protect (≈90% of traffic).** Metric: /src/chatgpt/ page views/day (17 Dec: ~350, flat 3 days). What's working (Cloudflare 7d, 17 Dec): single-product "<product> deals UK" pages win — ipad-deals 208, apple-watch-deals 134, airpods 79, pokemon-tcg 75, christmas-gifts-for-her-under-50 68, ps5 56, oral-b 48, airtag 42, meta-quest-3s 41, fire-tv-stick 40. No -vs- page is in the top 15. Make it bigger: (a) SCALE THE FORMAT — 10+ model-level "<model> deals UK" pages a day (17 Dec: iPad Air/Pro, MacBook Air/Neo/Pro, Mac mini, AirPods 4/Max, Kindle Paperwhite, Apple Watch SE 3), then Samsung, Sony, Nintendo, Dyson, Ninja, LEGO sets, Pokémon sets; (b) PROTECT — the top 10 landers get fresh prices daily (automatic) and a weekly rebuild; never change their slugs; (c) track which new pages become landers within 7 days and clone the winners again.
2. **GOOGLE + OTHER AI SEARCH — build.** Metrics: GSC clicks/7d (4), indexed pages (51+), Bing/Copilot citations (170 in Nov, 0 since 2 Dec). Honest cause: new domain, almost no backlinks; indexing requests alone won't fix it. Actions: digital PR for links (Boxing Day price study, needs owner yes per email batch), 10 GSC indexing requests + Bing 100/day on the best pages, find out why Copilot citations stopped, Pinterest daily (it's a search engine).
3. **EVERYWHERE ELSE — de-risk.** PINTEREST AT VOLUME (owner 17 Dec: "yes do all the pinterest in bulk"): ~15 pins/day via Settings > Bulk create Pins (tools/pin_bulk.py → static/pins + pinterest/bulk-MMDD.csv, upload after deploy). Batch 1: 86 pins scheduled 18–23 Dec. Next batch due 22 Dec (start 24 Dec). Judge on 7 Jan: Pinterest referrals in Cloudflare (must beat 10 visits/day or cut back). Owner to decide: connect an RSS feed for fully automatic pins (account setting, needs a yes). Metrics: email subscribers, Pinterest outbound clicks, social visits. Actions: email sign-up on the top 10 landers, one pin a day, IG/TikTok weekly verdict (cut if under 10 visits/week).
Daily report format: three lines (ChatGPT / Google+AI / Everywhere else) — number, what worked, what we're doing bigger.



## CHATGPT CLICK-THROUGH FIX (owner 21 Dec 07:45: "start working out how to fix it asap")
Finding 21 Dec: ChatGPT-User fetched our pages 413 times in 24h (more than ever) but /src/chatgpt/ visits fell 348 → 48/day: ChatGPT answers from our pages without the click. Daily metric from now: ChatGPT click-through = /src/chatgpt/ page views ÷ ChatGPT-User allowed requests (Cloudflare AI Crawl Control → Security, Last 24 hours). 21 Dec baseline: 48 / 413 = 12%.
Test A (live 21 Dec): 8 landers' titles promise what the answer can't contain ("Today's Cheapest + Price History"): ipad, airpods-pro, airtag, oral-b, robot-vacuum, samsung-galaxy-tab, apple-watch-series-11, airpods-4 (old titles kept in seoTitleOld). Control: apple-watch, meta-quest-3s, fire-tv-stick, pokemon-tcg, instant-pot keep price-in-title. Judge on 23 Dec by landing visits per page; keep the winner site-wide.
Test B (live 21 Dec): quick-picks note says prices change daily (study link) so users tap through for today's price.
/api/ disallowed in robots.txt (crawlers hit /api/amz ~1,500 times a day, wasting crawl budget).

## AGGRESSIVE PLAN (owner 20 Dec 07:35: "ramp things up… other AI searches, Google, Bing… really aggressive… £1000 a week by February no excuses")
Diagnosis (20 Dec): the site is ~2 months old with 2 known backlinks. Google has indexed 48 pages (1,758 "Discovered - not indexed"), Bing 61. Copilot, Gemini, Perplexity and Google AI Overviews all draw on those indexes, so authority is the gate for every non-ChatGPT source. On-page CTAs are already strong (checked on iPhone 14), so the click drop is visitor intent, not layout.
1. AUTHORITY (biggest lever): data-led digital PR. Our daily Amazon price checks are unique data. Study 1 live: /guides/amazon-christmas-price-changes-2026-study/ (866 gifts, 59% changed price in 13 days). Pitch to UK consumer/money journalists in batches (owner yes per batch). Next studies: Boxing Day "real vs fake discounts" (26-28 Dec), January sales, "Valentine's price creep" (Feb). Plus Qwoted/Featured requests daily.
2. CRAWL FOCUS: stop IndexNow spam (done 20 Dec: price pages once nightly, guides on change); thin pages noindex; sitemaps split; homepage links to top 30 pages.
3. CHATGPT: keep shipping model pages + demand-research pages daily (it's still ~40% of visits).
4. OTHER SOURCES: Pinterest 15/day; consider Google Merchant/free listings not applicable (affiliate); YouTube Shorts from the same reels (owner yes needed for a new channel).
Weekly target path: £150 (now) → £300 by 10 Jan (Boxing Day/January sales + model pages) → £600 by 31 Jan (indexing from links) → £1,000 by 28 Feb (Valentine's + search traffic).

## DAILY DEMAND RESEARCH + "NEVER GO BACKWARDS" (owner 19 Dec 08:16: "be adaptive and understand what people are looking for… we should never be going backwards… get smarter")
Every morning, BEFORE shipping anything:
1. **Drop alarm.** If yesterday's Amazon clicks or /src/chatgpt/ page views are >20% below the 7-day average, run the diagnosis first: (a) Amazon links on the top 10 landers (count tag=snappedup-21 in dist); (b) Cloudflare zone → AI Crawl Control → Metrics, status 4xx paths (19 Dec found ~1,050 crawler 404s from vanished /price/ pages; fixed with data/price-registry.json); (c) which landers lost traffic vs 7 days ago (Page views, Paths, 15 items); (d) did an intent shift happen (season, delivery cut-offs, Boxing Day)? Fix what's ours the same morning; say plainly what isn't.
2. **What are people looking for today?** Google UK autocomplete (open https://suggestqueries.google.com/complete/search?client=firefox&hl=en-GB&gl=uk&q=<seed> in the tab; fetch() is blocked by CORS) for the season's seeds (now: "last minute christmas gifts for", "gifts that arrive before christmas", "boxing day sales", "boxing day deals", "<top lander product> boxing day") + the new top landers in Cloudflare. Ship pages for every uncovered high-intent query that day.
3. **Follow the calendar ahead of demand:** 19–23 Dec last-minute + instant/digital; 24 Dec Christmas Eve/digital only; 25 Dec "what to buy with Amazon gift card"/"new Kindle/Switch/iPad setup + accessories"; 26 Dec–Jan Boxing Day + January sales by product; Jan: "returns", "New Year fitness", "Blue Monday" deals; Feb: Valentine's (pages exist).
4. **Other sources every day:** pins for every new page (PIN_ONLY=slug,... PIN_TIME=HH:MM python3 tools/pin_bulk.py YYYY-MM-DD N → upload CSV), Bing submit, GSC ×10.

## PATH TO £1,000/WEEK (owner 12 Dec: "I don't see the strategy to get to the £1000 target… it needs to be a critical analysis… every day needs to be massive improvements")
**The maths (from our own numbers, 12 Dec):**
- £1,000/week = **£143/day**.
- Earnings per Amazon click (EPC): 30 days £393.58 / 1,589 clicks = **£0.25**. Last 2 days ~£0.30 (Christmas baskets).
- Clicks per visit: ~141 clicks / ~300 visits = **0.47**.
- So today one visit is worth ~£0.12. At that rate £143/day needs **~1,200 visits/day**. We have ~280 (23%). Current run-rate ~£38/day ≈ **£265/week (27%)**; 30-day average £92/week.
**The three levers and targets (each multiplies the others):**
| Lever | Now (12 Dec) | 24 Dec | 31 Jan | 28 Feb | How |
|---|---|---|---|---|---|
| Visits/day | 280 | 600 | 900 | 1,200 | ChatGPT/Bing (product + brand + price pages) + Google from January |
| Clicks per visit | 0.47 | 0.55 | 0.55 | 0.60 | first card Amazon, sticky bar, price-history links, brand tables |
| £ per click | £0.25 | £0.30 | £0.22 (Jan dip) | £0.25 | higher-ticket tech/Apple pages, January sales |
| **£/day** | **~£38** | **~£99** | **~£109** | **~£180** | 1,200 × 0.60 × £0.25 = £180/day = **£1,260/week** |
**Critical risks (be honest about these every day):**
1. **Seasonal cliff on 25 Dec.** ~70% of our pages are Christmas gift lists that die after Christmas. If we don't build evergreen traffic now, January starts from near zero. → From 14 Dec every day ships at least 2 evergreen pages (product/brand deals, X vs Y, "best X 2027", price pages) for every Christmas page. Boxing Day/January sales pages live by 20 Dec; Valentine's by 10 Jan; Mother's Day (Sunday 7 Mar 2027, checked 16 Dec) by 25 Jan.
2. **Google is ~zero and getting worse** (28 days to 1 Dec: 12 clicks, 2,070 impressions, pos 39.9 → 7 days to 10 Dec: 2 clicks, 180 impressions, pos 62.5). See GOOGLE PLAN v2. Google can't carry Christmas; it has to carry February.
3. **One source**: ~90% of visits come via ChatGPT (fed by Bing). One change at OpenAI or Bing and we lose it. Google + returning visitors are the hedge.
4. **Volume vs quality**: thousands of similar generated pages help Bing/ChatGPT but can make Google judge the whole site low quality (115 pages "crawled, not indexed"). Every page must carry something unique (live price, our price history, a verdict, a clear answer).
**Every daily review must show (owner 12 Dec):** a PATH TO £1,000 table row — today's visits, clicks/visit, £/click, £/day, vs the next milestone, the gap in each lever, and which lever today's work moves and by how much it should move it. If a lever has not moved in 3 days, the review must change the approach, not repeat it.

## WEEKLY REVIEW 23 DEC: what the evidence changed
1. **Clicks are the early warning, earnings lag.** 16-22 Dec earned £232.82 (best week yet) while Amazon clicks fell 41% (916 → 541) and daily clicks went 197 → 30. Report clicks first; don't call a week good on dispatch-lagged earnings.
2. **Volume stopped working.** Guides went ~331 → 811 in a week while ChatGPT visits fell ~83% and Google indexed nothing new (48). Until the 25 Dec reading says otherwise: no new page batches; new pages only for an evidenced query or an upcoming date peak, each with live prices and links to its hub + siblings.
3. **Date-peak pages early** (Copilot cites "when is" answers): christmas-returns-2026-uk, mothers-day-2027-uk, valentines-day-2027-uk live 23 Dec; Pancake Day (9 Feb) next week once pans are priced; Easter (28 Mar) by 1 Feb.
4. **Unique data = authority.** /boxing-day-price-check-2026/ builds itself 26 Dec - 10 Jan from our own December prices. It is the URL for the 27 Dec journalist pitch (needs the owner's yes); repeat for the January sales if it gets read.
5. **Date-gated copy, not hand edits:** use {{until:YYYY-MM-DD|now|after}} for anything that expires (done for 63 all-year pages' Christmas copy). Simulate with BUILD_DATE before every event change.
6. **Price claims stay inside the 1.6x cap everywhere** (top-picks chips fixed 23 Dec). A "high" or "was" figure more than 1.6x today's price is another listing, never shown as a saving.

## WEEKLY REVIEW 16 DEC: what the evidence changed
1. **Fix the click before buying more traffic.** The audit found the last step broken in ways no new page would fix: 431 search-link cards sent people to a results page, 39 guides (incl. Fire TV, AirTag and Apple Pencil landers) had no Amazon button above the fold, and the script on the page could swap sign-up buttons (Audible £20, Prime, KU) for unrelated products. Run `python3 tools/leak_audit.py` after every build; new leaks go to zero before new pages ship.
2. **Realistic maths.** Last 7 days (9-15 Dec): £189, 916 clicks, £0.21 a click. At today's 0.39 clicks/visit, £1,000/week needs ~1,770 visits/day, not 1,200. 1,200 only works if clicks/visit reaches 0.60 and £/click £0.25.
3. **New evergreen cluster: energy.** Ofgem's cap goes up 26% on 1 Jan (electricity 26.32p → 32.69p). "Cost to run X" pages are exact, quotable, high-commission home products and nobody needs a gift reason to buy. Hub: cheapest-way-to-keep-warm-uk. Extend with one running-cost page a day in January (air fryer vs oven, tumble dryer vs heated airer, slow cooker, electric shower, dehumidifier 20L).
4. **25 Dec switch is automatic** (XMAS flag in build.mjs): homepage, footer, Prime ad and an "over" notice on gift pages change by date. Preview any day with `BUILD_DATE=2026-12-27 node build.mjs`.
5. **Unique data is the moat.** {{range:ASIN}} prints what this exact product has cost on our daily checks. Use it on every new product or sale page: no other site has it, and it's what Google's "crawled, not indexed" pages lacked.
6. **Cut:** 11 expired pages that earn nothing are archived (noindex, out of sitemap and llms.txt): Argos, Boots, Currys, Very, Hamleys, Edifier, SIM-only, mattress and SMEG Black Friday, two beauty advent pages. Set `"archived": "<date>"` on a post to do the same.

## GOOGLE PLAN v2 (12 Dec)
**Diagnosis (GSC 12 Dec):** 51 pages indexed; 115 "crawled – currently not indexed" (Google read them and chose not to index them: quality/duplication/authority signal), 7 discovered not indexed, 29 redirects. Google last read our sitemap on 5 Dec (151 URLs); we now have ~1,900. The index report itself lags (data to ~29 Nov). Impressions have fallen ~65% since November because the Black Friday/hamper queries we ranked for have expired.
**Causes, in order:** (1) no backlinks: a 7-week-old domain with no other site linking to it; (2) many near-identical generated pages (same template, same products recycled across gift lists); (3) the queries we ranked for were seasonal and are gone; (4) Google hasn't seen most new pages (old sitemap).
**Actions:**
1. DONE 12 Dec: split sitemaps (sitemap-guides.xml, sitemap-prices.xml) in robots.txt and submitted in GSC so we can see the index rate per page type; brand hubs added to the sitemap.
2. Daily: request indexing for up to 10 money pages (quota ~10/rolling day), newest first; track indexed count weekly.
3. Backlinks (the biggest Google lever; no owner yes needed since 27 Dec): the price-data studies (Prices after Black Friday; next: Boxing Day vs Black Friday on 27 Dec, January sales tracker 2–5 Jan) pitched to UK consumer/money journalists; follow-ups to batch 1 still waiting on the owner's yes.
4. Make every page unique: lead with a dated price and a verdict, our 30-day price history, and an answer no other page on the site gives; merge or noindex near-duplicates (daily posts already noindex after 7 days).
5. Target low-competition exact questions Google can rank a new site for ("<product> price UK today", "is <product> cheaper than last week", "<A> vs <B> UK", "<retailer> <thing> 2026") — the hamper pages proved these reach the top 10 within days.
6. Judge: GSC indexed pages 51 → 200 by 31 Dec → 600 by 31 Jan; Google clicks 28d 12 → 300 by 31 Jan → 1,500 by 28 Feb.

## THE STRATEGY IN ONE LINE (owner, 2 Dec 2026)
**Get more people onto the site and flowing through to Amazon.** Everything we do is judged by: (1) more visitors, mostly from Google; (2) more of them clicking through to Amazon (every Amazon visit can earn on anything they buy for 24h); (3) Amazon bounty ads earning on top.
- **Google rankings + click-through:** pages for what people are searching right now (trend scout every morning), refreshed before the peak; titles/descriptions written to win the click (the answer + "today's prices"), request indexing on every new/refreshed page; improve pages with impressions but low clicks first.
- **Flow to Amazon:** Amazon is the pick wherever it sells the item; quick picks and the first card above the fold; live Amazon photo + price on every card; clear "See deal on Amazon" buttons.
- **Bounty ads (built 2 Dec):** every post shows up to two labelled Amazon bounty ads (site.json bountyAds): Audible (£20/sign-up to 17 Dec) on gift/audio/book pages, then Music Unlimited, Prime Student (£10 Young Adults promo), Baby List, and Prime free trial (£3/sign-up) everywhere else as the second ad.
- **Traffic sources:** Google first (fresh pages + price refreshes every day), TikTok/Instagram reels 1/day. Pinterest 1 pin/day (owner 4 Dec; 55 impressions, 2 clicks in 30 days).

## HUNT WHAT'S HOT, EVERY RUN (owner 7 Dec 10:08: "you should be looking for what's hot on ChatGPT and Google and matching these… the daily critical review should be coming up with ideas constantly")
Sources, checked every morning and evening, each feeding new pages the same day:
1. **Bing Webmaster → AI Performance → Grounding queries**: the actual questions Copilot/ChatGPT-style answers used our site for. Every query there gets a page that answers it exactly, and its neighbours get pages too.
2. **Google Trends, Shopping, UK, past 24h** (trends.google.com/trending?geo=GB&hours=24&category=16) + **Google autocomplete** (suggestqueries.google.com/complete/search?client=firefox&hl=en-GB&gl=uk&q=<seed>) for seeds "best … uk", "… deals", "… vs", "gifts for", "what to buy".
3. **Amazon UK Movers & Shakers / Best Sellers** (gift categories): every riser goes into data/track.json (so it gets a /price/ page next morning) and, if it's a real trend, a guide.
4. **Cloudflare paths from /src/chatgpt/ visits**: which pages ChatGPT lands people on → build 3 neighbouring pages around each winner (vs, under-£X, accessories, alternatives).
5. **GSC queries at position 8–30**: page exists but isn't winning → add a section/FAQ that answers the exact query.
Output each run: list the 5 hottest topics found, the pages shipped for them, and 3 new ideas for the IDEAS PIPELINE.

- (10 Dec) Age × gender grid for every age 3–12 (boys and girls) built from tracked prices; age quick-picker chips on every age page; Popular footer links (shipped 10 Dec).

- (11 Dec) Shop-by-age row on every age page (shipped). Next: "best price this week" FAQ block on every /price/ page (price pages now land ChatGPT traffic); morning run checks last night's evening-run status and doubles up when it failed.

DAILY MIRROR ADDITIONS (owner asked 11 Dec for a harder review; these are part of every morning run):
- Google Search Console every morning (https://search.google.com/u/1/search-console/performance/search-analytics?resource_id=sc-domain%3Asnappedupdeals.co.uk&num_of_days=7): 7-day clicks, impressions, avg position, top queries. Baseline 11 Dec: 3 clicks, 196 impressions, avg position 60.8. Then request Google indexing for up to 10 money pages (newest pages + top ChatGPT landings): inspect box (600,26) → URL → Enter → wait 13s → REQUEST INDEXING (1182,286) → wait 30s → Dismiss (932,448). "Oops" = retry once later. Quota is about 10 requests per rolling day ("Quota exceeded" = stop for the day).
- Use ALL trend sources (autocomplete, Bing AI Performance, Google Trends, Cloudflare landing paths), not only autocomplete.
- 3-day rule: every new page is judged 3 days after its Bing submission. If it isn't a ChatGPT/Cloudflare landing path by then, rework its title/short answer to match the exact autocomplete wording, or fold it into a hub.
- Ideas must be judged by expected visits/clicks, not effort; at least one idea a day aimed at traffic volume (new page types, price pages, indexing), not cosmetics.

- (12 Dec) Apple deals hub (shipped). Next: last-minute gifts for wife/him/mum/dad pages from 14 Dec with delivery dates; X-vs-Y pages for every Apple/tablet pair from tracked prices.

- (13 Dec) Brand links from guides (shipped). Next: filter the German bot out of daily visits; winner cloning (3 neighbours for each top-10 ChatGPT landing page, same day).

## CONTENT AT SCALE (7 Dec)
- /price/<product>-<asin>/ pages: one per tracked Amazon product, rebuilt every morning from the API (today's price, lowest/highest tracked, buy-now verdict, history, related). data/track.json lists extra products to track; add 50+ a day (Movers & Shakers, trends, every product mentioned anywhere). Target: 2,000 price pages by 24 Dec.
- Guide cards already refresh daily from the API (prices bot → build) and are re-checked in the browser on page load.

## VOLUME RULE (owner 7 Dec 09:47: "you need to be adding more and more content not just amending")
- Every day ships at least 10 NEW pages (not rebuilds), each a real search/ChatGPT question with Amazon prices checked that day: "<product/brand> deals UK", "<A> vs <B>", "best <thing> under £<budget>", "gifts for <who>", game/console add-ons. Rebuilds are extra, never instead.
- Generator: tools/new_pages_1207.py is the template (page() helper: short answer, which-to-buy list, FAQs, see-also, Amazon cards). Copy it to tools/new_pages_<MMDD>.py with that day's pages.
- New pages go straight into Bing URL submission (100/day) and get linked from 1–2 related existing pages.
- 7 Dec: 20 new pages shipped (PlayStation Portal, Quest 3S, Beats, Sony, Bose, Nespresso, Shark FlexStyle, toothbrushes, straighteners, LEGO Star Wars, LEGO Harry Potter, Squishmallows, Stanley, Switch 2 games, PS5 games, JBL, Galaxy Buds, AirTag, PS5 vs Switch 2, AirPods 5 vs Pro 3).
- 7 Dec evening: 13 more (whisky, drinks, chocolate, aftershave, perfume, board games, LEGO Botanicals, Echo Show, Kindle Scribe, Kindle vs Kobo, kids' tablets, dash cams, Xbox gifts).
- 9 Dec evening: 13 more (K-Pop Demon Hunters, Yoto vs Toniebox, Toy Story 5, LEGO Smart Play, liqueurs, beauty gift sets, Sol de Janeiro, Charlotte Tilbury, chocolate tubs, Lindt Lindor, Velvetiser, Minecraft, gifts under £10).
- 11 Dec evening: 14 more (gifts for 3/4/11 year old boys and girls, Ninja Creami vs Slushi, Super Mario gifts, best soft toys 2026, kids' scooters, teacher gifts, Bluey toys, Peppa Pig toys, VTech KidiZoom).
- 12 Dec evening: 14 more (wooden toys, 7 year old boys, teen boys/girls stocking fillers, Spider-Man toys, craft kits, Sony XM5 vs XM6, AirPods Pro 3 vs WF-1000XM5, Roborock vs Dreame, last-minute gifts for wife/him, kids' headphones, gaming gifts under £25, gift cards).
- 13 Dec evening: 13 more, 10 evergreen (PS5 accessories, Switch 2 accessories, iPhone 17 accessories, which Echo Show, Apple Watch Series 11 vs 12, Garmin vs Apple Watch, kids' smartwatches, gaming headsets, Crocs, North Face, Jo Malone, digital Christmas gifts, teaching assistant gifts).
- 14 Dec evening: 13 more, 12 evergreen (iPad accessories, Kindle accessories, Kindle vs Colorsoft, Oral-B vs Sonicare, Ninja vs Cosori, Ninja CRISPi, Stanley vs Owala, home gym/New Year, massage guns, Sage Bambino vs Dedica, Vertuo Pop vs Next, Switch 2 vs OLED, last-minute kids).
- 15 Dec evening: 16 more, 15 evergreen (PS5 stock, Echo Dot vs Dot Max, MacBook Neo vs Air, Oura vs WHOOP vs Fitbit Air, Forerunner 70 vs 165 vs 265, 55-inch TVs, 65-inch TVs, hair dryers, power banks, wet/dry floor cleaners, instant cameras, electric shavers, sunrise alarms, Pixel 9a vs 10, JBL Flip 7 vs Charge 6, Kindle Scribe vs Colorsoft).
- 16 Dec evening: 15 more, all evergreen or sales (GTA 6 PS5 price, LED face masks, Braun vs Lumea IPL, SAD lamps, air purifiers, mini projectors, 43/50-inch TVs, Garmin Venu 3 vs 4, COROS Pace 3 vs 4, Mac mini M4 vs M6, DJI Mini 4K vs 4 Pro, nutribullet vs Ninja, Boxing Day air fryers/coffee machines/headphones).
- 8 Dec evening: 17 more (trending toys 2026, Pokémon gifts, Toniebox 2, Hot Wheels, Barbie Dreamhouse, Nerf, LEGO Technic, LEGO Minecraft, Paw Patrol, Fitbit, Fitbit vs Garmin, Ugg slippers, dressing gowns, gin gifts, luxury chocolate, Ring vs Blink, Fire TV vs Roku).
- Next ideas: K-Pop Demon Hunters toys, Toy Story 5 toys, Jellycat, LEGO Smart Play, Yoto vs Toniebox, beauty gift sets (Clinique/Elemis/Rituals/Molton Brown), liqueur gifts (Aperol/Disaronno/Baileys), chocolate tubs price watch, Kindle Paperwhite vs Kobo Libra, Apple TV vs Fire TV, Xbox consoles (need real ASINs), Apple iPhone cases/chargers, Garmin/Fitbit, Ninja Creami vs Slushi, Dyson vs Shark (exists), LEGO Technic, LEGO Icons flowers, Barbie, Hot Wheels, Nerf, Pokémon cards, perfume for him/her, Jo Malone, Charlotte Tilbury, Sol de Janeiro, Hotel Chocolat, Lindt, whisky gifts, gin gifts, slippers (Ugg), Ugg boots, North Face, Crocs, robe/dressing gowns, electric blankets (exists), heated clothes airer (exists), car gadgets, dashcams, Ring vs Blink, Fire TV vs Roku, Echo Show vs Nest Hub, Tile vs AirTag, Kindle vs Kobo, best tablet for kids, best headphones for kids, gifts for 13 year olds, gifts for 16 year olds, gifts for nurses, gifts for teachers.

## WORKING STYLE (owner 6 Dec 21:12)
"Stop asking me for approval, that slows things down" and "you're meant to be the pinnacle of intelligence and I seem to be the one coming up with most of the ideas".
- Decide and ship. Report what was done, not options. No approval requests, press emails included (owner 27 Dec: see OWNER PERMISSION).
- Every daily run must ship at least ONE new idea of our own aimed at the weakest number, from the IDEAS PIPELINE below, and add a fresh idea to it.

## IDEAS PIPELINE (Claude's own; execute, don't ask)

- (22 Dec evening) "Got a PS5/Switch 2/iPad/Kindle/Apple Watch for Christmas?" first-buys pages for 25-27 Dec; 10 more evergreen category families (air purifier, slow cooker, microwave, vacuum by type); Pinterest batch 3 led by new toy families (Jellycat, Bluey, KPop, Toy Story).
- [ ] 20 Dec evening (Track 1, ChatGPT): a games family in tools/model_pages.py keyed on title (one "<game> deals UK" page per top-30 Switch 2 / PS5 game, game card + download code + bundle). Tonight's Mario Kart World, Astro Bot, Hogwarts Legacy and Pokémon Legends: Z-A are the hand-built first four; Christmas Day is the biggest game-buying day for new consoles.
- [ ] 20 Dec evening (Track 2, Google + AI search): Product + Offer JSON-LD (price, priceCurrency GBP, availability, priceValidUntil tomorrow) on every generated family/model page if build.mjs doesn't emit it yet; AI answer engines and Google shopping snippets read structured prices first.
- [ ] 20 Dec evening (Track 3, everywhere else): Pinterest batch 2 (22 Dec) leads with the 20 Dec family pages that fit January intent (Tefal air fryer, Dreamland/Dimplex heating, Polar watches, Thermos, INSTAX film for new instant cameras) rather than more Christmas pins.
- [ ] 17 Dec evening (Track 1, ChatGPT): stale-copy check in check.mjs. Flag any top-10 lander whose text has a hard-coded £ price or "checked <date>" instead of a live token. Apple Watch, our #2 lander, quoted a price £50 too high for over a week.
- [ ] 17 Dec evening (Track 2, Google + AI search): "price just dropped" line at the top of each product deals page, written by the build when a product is 10%+ below its 7-day price. Dated, unique and quotable, and it re-dates the page only when something really changed.
- [ ] 17 Dec evening (Track 3, everywhere else): turn the families into "under £50 / £100 / £200" pages (headphones, air fryers, smartwatches, vacuums) for the January sales, and make each a Pinterest pin in the 22 Dec batch.
- [x] 6 Dec: Amazon search box under the header on every page (tagged search; any purchase after it earns).
- [x] 6 Dec: Christmas countdown + Prime free trial strip (Prime trial bounty; free one-day delivery is the December hook).
- [x] 6 Dec: daily price history in data/amz-prices.json → auto page /amazon-price-drops-today/ (goes live by itself once 6+ genuine drops ≥8% vs 14-day high exist). Then: add to nav, submit to Bing/GSC, pin it, make it the "Take me to the deal" target for daily posts.
- [x] 8 Dec: live price tokens {{p:ASIN}} / {{checked}} in titles, intros and descriptions — page text now updates with the cards every morning (generator tools/new_pages_1208.py uses them).
- [ ] Age-by-age gift pages 1–16 ("best gifts for N year old boy/girl") — Google autocomplete shows these every day; generate all 32 from one template with tracked products per age band.
- [ ] "Last-minute gifts" + "next-day delivery gifts" page set from 14 Dec, each card flagged with Prime delivery; refresh daily to 23 Dec.
- [x] 9 Dec: retrofit live tokens into older guides: {{d:N}} (deal N's refreshed price) via tools/retrofit_tokens.py — 772 prices + 96 dates on 129 guides. Re-run after any batch of hand-written pages.
- [ ] Amazon app-friendly links for iPhone visitors (most traffic is iPhone ChatGPT app): test whether amazon.co.uk/dp links open the app from the ChatGPT in-app browser; if not, add a "Open in Amazon app" link variant.
- [ ] "Best X under £Y" and "X vs Y" pages for the products ChatGPT already sends us (PS5 vs Switch 2, AirPods 5 vs Pro 3, Kindle vs Paperwhite exists) — comparison questions are what people ask ChatGPT.
- [ ] Gift-finder page: "gifts for [who] under £[budget]" quick picker, every result an Amazon link (high-intent December traffic, one tap to Amazon).
- [ ] Weekly "Amazon's top 10 gifts this week" from Movers & Shakers, refreshed every Monday (fresh, citable, ChatGPT/Bing-friendly).
- [ ] "Amazon's top toys 2026" page mirroring Amazon's list item by item with live prices (7 Dec evening).
- [ ] Price-watch block for December basket-fillers (Baileys, Quality Street, Celebrations: today vs last week) on hamper/gift pages (7 Dec evening).
- [x] 9 Dec: homepage "At their lowest price today" strip (8 guide products at lowest tracked price → /price/ page + Amazon).
- [ ] "Toy of the week" price card on the homepage: the trending toy with the biggest Amazon drop since yesterday (from data/amz-prices.json h[]), linking its /price/ page and guide (8 Dec evening).
- [ ] Every new guide auto-links to the /price/ pages of its cards ("price history" link under each card) — 1,088 price pages get internal links from ~250 guides (8 Dec evening).
- [ ] Brand hub pages (/brands/lego/, /brands/garmin/ …) generated from tags + price pages, so each brand query lands on one page listing every guide and price page (8 Dec evening).
- [ ] Re-cut the stocking-fillers reel with current prices; every new reel built from same-day API prices.
- [ ] "X vs Y" auto-pages where both products are tracked (Sony XM5 vs XM6, Dreame L40 vs Roborock Qrevo, AirPods Pro 3 vs WF-1000XM5) (9 Dec evening).
- [ ] Price per 100g / per litre on food and drink cards so "cheapest chocolate tub / Baileys" questions get a quotable answer (9 Dec evening).
- [ ] Character toy hubs generated from data/amz-prices.json titles (Bluey, Peppa, Gabby, Paw Patrol, Stitch, Spider-Man, Mario, Pokémon, Barbie): one template, 20+ self-refreshing "<character> toys UK" pages (11 Dec evening).
- [ ] Teacher-adjacent gift cluster for 14–18 Dec (teaching assistant, nursery staff, childminder, bus driver) from the teacher-gift cards (11 Dec evening).
- [ ] Digital gifts you can still send on Christmas Day page set for 22–25 Dec (game/Audible/Kindle Unlimited gift codes) (12 Dec evening).
- [x] (SHIPPED 16 Dec in build.mjs: Renewed label, variant and mismatch guard) Listing-quality guard in check.mjs: warn when a card's API title says Renewed/"(Re"/EU or names a different model (12 Dec evening).
- [ ] Auto X-vs-Y pages for same-brand, same-type pairs in the brand hubs within 40% on price (12 Dec evening).
- [~] (Quest 3S + Apple Watch shipped 14 Dec) Accessory pages for every top ChatGPT lander ("<product> accessories UK": iPad, AirPods, Kindle, Apple Watch straps, Steam Deck, Quest 3S) — accessories are cheap, impulse, high clicks/visit, and ChatGPT already trusts the parent page (13 Dec evening).
- [x] (SHIPPED 16 Dec as tools/leak_audit.py) Stale-card sweep in check.mjs: warn when a guide card still uses an /s?k= search URL or a price older than 3 days (tonight's laptop page showed a £719.97 "MacBook Pro M6") (13 Dec evening).
- [ ] "Is <product> cheaper than last week?" one-line answer under every card on X-vs-Y pages, pulled from h[] (ChatGPT quotes direct comparisons) (13 Dec evening).
- [ ] Evergreen-only from 17 Dec: ChatGPT took ~7 days to send visits to 7 Dec pages, so Christmas-only pages after ~17 Dec mostly miss (14 Dec).
- [x] 'Compare' box near the top of each top-10 ChatGPT lander linking its X-vs-Y page (14 Dec; SHIPPED 15 Dec on 27 pages).
- [x] (SHIPPED 16 Dec weekly run, all guides, build.mjs) Clicks/visit stuck at 0.39-0.40 for 3 days (16 Dec, 3-day rule). Every guide incl. -vs- pages already has the 'Our top picks' box, so the fix is not another button: put the winning pick's price and a 'See on Amazon' link inside the Short answer sentence itself (first thing ChatGPT visitors read), starting with the top 10 landers.
- [x] (exists: prime-student-uk, refreshed 16 Dec) Prime Student UK explainer page (GSC query 'amazon student prime deals', 16 Dec).
- [x] Stale-card sweep in check.mjs → data/stale-cards.json (17 Dec).
- [ ] Lander upgrade pass: rebuild the top 10 ChatGPT landers weekly (comparison table, FAQs worded like ChatGPT prompts, fresh prices) — visits flat 3 days, new neighbour pages aren't moving ChatGPT volume (17 Dec).
- [ ] Refresh/archive the 19 guides in data/stale-cards.json (treadmill, mattress first; advent calendars after 24 Dec) (17 Dec).
- [ ] Console prices by ASIN (/api/amz?asin=) for PS5 Pro, PS5 Slim, Xbox Series X so 'PS5 Pro vs PS5' (top autocomplete) can ship (15 Dec).
- [ ] 'For students' angle on Apple pages + Prime Student bounty before January term (15 Dec).
- [ ] Running-cost lines on coffee/toothbrush/air-fryer pages ("Vertuo pods cost ~Xp each", "iO heads £X each") computed from tracked refill-pack prices: a quotable answer ChatGPT gives for "is X expensive to run" (14 Dec evening).
- [ ] "January price-drop watch" auto page from 27 Dec: tracked products now below their Christmas-week price, ranked by % drop (evergreen January traffic, refreshes itself) (14 Dec evening).
- [ ] Trend feed for browserless runs: a GitHub Action at 18:00 writes Google UK autocomplete for our seed list to data/trends.json (6 of the last 7 evening runs had no browser, so trend hunting fell back to web search) (14 Dec evening).
- [ ] TV size pages for 43, 50, 75 inch once the API prices 4+ sets in each size (43/50/75-inch queries tracked from 15 Dec): "<size> inch tv deals uk" is an exact, repeatable question (15 Dec evening).
- [x] (SHIPPED 16 Dec, history backfilled from git) Store the ASIN with each day's price in h[] (refresh_prices.mjs), so "was" claims and "lowest tracked" never mix two products under one search key. Found 15 Dec: 'Braun Series 7' £49.99/£204.99 and 'Dyson Clean Wash Hygiene' £259 history came from other listings (15 Dec evening).
- [x] (SHIPPED 16 Dec evening) LED face mask page (Shark CryoGlow vs Philips ReAura vs CurrentBody): UK searches 21x since 2019 and about half of demand falls in Q4 (Blue Array, Oct 2026). Held back only because the prices were from 13 Dec; queries tracked (15 Dec evening).
- [ ] NeeDoh price and stock page: UK searches up about 1,700% on last October (Clicky, Nov 2026) and we have nothing. Queries tracked from 17 Dec; ship it the day the API prices 4+ genuine Schylling products, with a "how to spot a fake" section (16 Dec evening).
- [ ] "Wait" list: one self-refreshing page of tracked products priced 15%+ above their own December low (CRISPi PRO XL £218 vs £159.99, Philips 600 purifier £108.99 vs £69.99, XGIMI MoGo 2 Pro £409 vs £299). Honest, unique, and a hook for "should I buy X now or wait" questions before Boxing Day (16 Dec evening).
- [ ] Verdict follows price: let a card flip between "Wait" and "Good price" by itself when today's price is within 3% of its recorded low, so wait-cards don't go stale on Boxing Day (16 Dec evening; build before 24 Dec).
- [ ] 18:00 GitHub Action that prices a queue file (data/new_queries.json) via /api/amz, so browserless evening runs still get same-day prices (9 Dec evening).

## THE ONE METRIC ON THE PAGE (owner 6 Dec 09:37)
"The content of the website is the mechanism to get traffic to the website; once they're on the website we don't really care what they look at — the objective is to get them into Amazon so we get the buying window of anything they buy."
- Every page's job is a click into Amazon (any product, or Amazon's deals page): the 24-hour cookie earns on the whole basket.
- Measure: Amazon clicks ÷ visits (Associates clicks vs Cloudflare visits). 5 Dec: 72/241 = 30%. Target 60%+.
- Built 6 Dec: clickable product names, a sticky "Top pick … View on Amazon" bar on every page (generic "Amazon deals today" off guides), "Amazon deals today" header button, and a "See all X on Amazon / Today's Amazon deals" block after every guide's cards. All links tagged, labelled and rel="sponsored"; no cookie stuffing, no hidden or automatic redirects.

## CHATGPT PLAN (owner 5 Dec 20:15: "get loads more from ChatGPT whilst Google and stuff builds")
**Evidence:** ChatGPT is ~90% of visits (5 Dec 24h: /src/chatgpt/ 209 of 233). It lands people on single-product "X deals" pages: PS5 49 views, Switch 2 34, AirPods 25, Ninja Double Stack 18, TV. Mostly iPhone ChatGPT app. ChatGPT search leans on Bing's index, so Bing coverage = ChatGPT eligibility.
**Every day, without fail:**
1. **Bing URL Submission, 100 URLs** (bing.com/webmasters/submiturl, quota resets daily): new/updated pages first, then the rest of the guides. Set the textarea via the native value setter + input event, trim to 100 lines, Submit.
2. **Rebuild 4 pages from the CHATGPT QUEUE (GUIDES_PLAN.md)** in the "ChatGPT-ready" format (the 5 Dec Switch 2/PS5/TV/Ninja/iPad rebuilds are the template): Amazon-only cards with today's API prices (/api/amz), stale non-Amazon cards and "wait" padding removed, bold first-line "Short answer (checked <weekday date>): the best X deal on Amazon is … at £…", a "which to buy" list, 3 FAQs phrased as people ask ChatGPT ("Is X worth it?", "Will X be cheaper at Boxing Day?", "What is the best X deal right now?"), seoTitle "X Deals UK Today: <model> £<price> …", updated: today. Then request Google indexing for them and put them top of the next Bing submission.
3. **New product pages for gift-season product questions** we don't cover yet, but only when the API returns a sane price (reject marketplace mismatches: wrong model, absurd price).
4. **Judge by:** /src/chatgpt/ visits per day (5 Dec: 209). Target 500/day by 12 Dec, 1,000/day by 24 Dec. Check which paths ChatGPT lands on each morning and rebuild the next ones in the queue first.

## GOOGLE PLAN (4 Dec 2026, owner: "a strong strat to get google up… traffic 100 fold")

**Evidence (GSC 28 days to 1 Dec):** 12 clicks, 2,070 impressions, average position 39.9. 376 queries. Only 67 of 174 pages get any impressions.
- Broad head terms are hopeless for a 7-week-old site: "black friday 2026" 171 impressions at position 82; broadband BF pages ~85; "christmas gifts" ~82.
- Specific long-tail queries rank top-15 almost immediately: "john lewis christmas hampers 2026" 124 impr at **10.1**, "tesco xmas hampers 2026" **10.2**, "waitrose christmas hampers 2026 prices" **9.5**, "black friday prime" **9.8**, "will the dyson airwrap go on sale" **11.3**, "treadmills sale" **12.6**, "how much does the dyson airwrap cost" **8**.
- Cloudflare 30 days: 3.62k visits, 98% no referrer (mostly iPhone Safari on single product-deal pages: AirPods 550, PS5 260). Google sent ~12, social ~0, Pinterest 2. The no-referrer traffic is most likely AI assistants (ChatGPT/Meta AI app links open with no referrer; l.meta.ai shows up) and shared links; it follows fresh, specific product-deal pages.

**So the plan is: own thousands of specific, low-competition buying questions, not a few big ones.**
00. **Every source matters; double down on the ones that work (owner 4 Dec: "they all matter… we would be stupid not to"). ChatGPT is our #1 source (tracker, 4 Dec: ~2 in 3 visits), and Bing feeds it.** Daily: report /src/ counts for chatgpt, bing, google, perplexity, copilot, meta-ai; refresh the pages ChatGPT lands on; publish 'best X UK / X deals UK / X price today' pages for the products people ask assistants about. Built 4 Dec: llms.txt, Product ItemList schema with prices on every guide, dateModified/sitemap lastmod follow the daily price checks, 'Amazon prices checked <date>' line. ChatGPT search uses Bing's index: keep every page in Bing (IndexNow), write every page so it can be quoted (bold answer + today's price + date first, exact product names, FAQs), and keep the product-price pages it cites (Switch 2, AirPods, TV, robot vacuum) fresh every day.
0. **Search demand first (owner 4 Dec: "align with what's being searched on Google").** Pick topics from GUIDES_PLAN → SEARCH DEMAND QUEUE (Google UK autocomplete order = real search popularity), not from what we think is interesting. Every page title uses the exact wording people type.
1. **One page = one exact question**, answered in the first sentence with today's price: "<retailer> <thing> 2026" (each big retailer's hampers / advent calendars / gift sets get their own page), "will <product> go on sale", "cheapest <product> has been UK", "<product> price today UK", "<A> vs <B> UK", "best <thing> under £<N> UK", "is <product> worth it". Title = the query. FAQ answers worded like the query.
2. **Push the 5–20 pages to the top 3 first** (cheapest wins): hampers (split into John Lewis / Tesco / Waitrose / M&S / Sainsbury's / Aldi / Lidl hamper pages, each linked from the main hampers guide), Amazon Prime free trial (bounty), Dyson Airwrap ("will it go on sale", "cheapest it's been"), treadmills, Pokémon ETB. Re-check positions weekly in GSC; anything that reaches page 1 gets a refresh every 3 days.
3. **Freshness without Claude runs:** .github/workflows/prices.yml refreshes every Amazon price at 05:11 daily (data/amz-prices.json) and the build prints "Amazon price checked <date>" on every card. Pages stay current even when no run happens.
4. **Season calendar, published early so pages age:** Boxing Day sales 2026 (by 10 Dec), January sales 2027, Valentine's 2027 (by 10 Jan), Mother's Day UK (by 1 Feb). Retarget the dead Black Friday pages (broadband, treadmill, coffee) to "<thing> Boxing Day / January sales" keeping the URL.
5. **AI-answer friendly:** every page opens with a bold one-paragraph answer and a dated price; FAQ schema; product names exact. That's what assistants quote, and that's where our unexplained traffic seems to come from.
6. **Internal links:** home tiles → hubs → guides; every new page links to its hub and 2–3 siblings; the hampers guide links to every retailer hamper page.
7. **Volume target:** 3 new exact-question pages a day from the one daily Google run (20:13) and the weekly growth run; refresh 2 near-page-1 pages a day.
8. **Targets (owner 4 Dec: "more than 100 clicks a month… at least £1000 a week").** Today we earn ~£0.07 per visit (£265 from 3.6k visits in 30 days), so £1,000/week needs ~2,000 visits a day (~15x now) or better earnings per visit. Google targets: 1,000 clicks/28d by 31 Dec, 5,000 by 31 Jan, 15,000+ by end Feb (≈500/day), with the rest from AI assistants and reels. Judge weekly in GSC (impressions, queries in top 10, clicks) and daily in Cloudflare → Page views → paths /src/* (traffic sources, live from 4 Dec).

## THE DAILY MIRROR (owner, 4 Dec 2026, standing order: read this first, every run)
"Each day you need to remember the strategy, be super critical and push for the goal… every day should be a hard look in the mirror and make it happen."
1. **Goal:** at least £1,000/week by 1 Feb 2027 (= ~2,000 visits/day at ~7p/visit, or more per visit). Say each day how far off we are, in £/week and visits/day.
2. **Mirror:** name what went backwards or didn't move, the real cause, and what we stop doing. No soft language, no "promising" without a number.
3. **Make it happen:** ship at least one change aimed at the weakest number the same day, and say how it will be judged.
4. **Strategy:** STRATEGY.md → GOOGLE PLAN (long-tail exact-question pages, near-page-1 pushes, fresh prices) plus /src/ source tracking; double down on any source that grows.
5. **Weak channels stay small, not dead:** Pinterest 1 pin/day, Instagram 1 reel/day, TikTok 1 post/day. Don't spend more on them unless their numbers grow.

6. **Hit what people are searching for TODAY (owner, 4 Dec: "be looking at the top google searches… checking whats trending and hitting that search").** Every run checks Google Trends UK Trending Now (Shopping, then All categories for anything buyable), Google's autocomplete for "best … uk", "… deals", "… christmas 2026", Amazon Movers & Shakers and our own GSC queries. Pick the trending search we can genuinely answer with Amazon products, and publish or refresh a page with the search as its title the same morning (plus 1 pin, and it feeds the day's reel). Log it in GUIDES_PLAN → TRENDING TODAY so the evening Google run does the next one.

## OWNER RULES (2 Dec 2026, restated by the user: "keep most things in Amazon as any sales result in revenue" and "no going backwards… the strategy and review should be in support of continual progression")
1. **AMAZON FIRST.** Every product link goes to Amazon UK with tag snappedup-21 wherever Amazon sells it. The Amazon cookie earns on *anything* the visitor buys in the next 24 hours, not just the product clicked, so a brand programme's higher % on one item is usually worth less. PartnerBoost/brand links (pboost.me) are NOT used for products Amazon sells; all were switched back to Amazon on 2 Dec. Joined PartnerBoost programmes (Wavytalk, RayNeo) stay joined but unused unless the owner says otherwise. Other retailers only when Amazon doesn't sell the item or is clearly worse value (then Awin partners).
2. **CONTINUAL PROGRESSION.** Reviews measure progress on rolling totals, not single days: each morning compare the last 7 days (visits, Amazon clicks, ordered items) with the 7 days before. The plan for each day must be the next step up from what worked (more of the pages/topics that grew), not a change of direction. Amazon earnings are paid on dispatch and lag orders by days, so judge demand on clicks + ordered items; report earnings alongside, never as the only number.
3. Don't propose switching programmes, cutting Amazon links or "rethinking" what's working as a response to one weak day.
Goal: £1,000/week by 1 Feb 2027. Maths: ~£0.24 per Amazon click → ~590 clicks/day → ~1,500 real visits/day at our 30–45% click rate. Now: ~140–270 visits, 40–100 clicks. ~10x gap. Conversion is fine; TRAFFIC is the problem.

## Principle: be critical every day
Every morning: what went backwards, why (evidence), what we ship today to fix it. Every Wednesday: cut what isn't working, double down on what is. Never "it's normal". Never ship anything thin.

## The engine, in priority order
1. **Search that we can actually win (biggest long-term lever).**
   - Never chase head terms ("pokemon", "lego"). Target the buying version: "<product> deals uk", "best <x> under £y", "<x> vs <y>", "is <x> worth it", "<x> gifts for <person>", "cheapest <x> uk", "when is <sale>".
   - Trend scout every morning (Google Trends Shopping UK + Amazon Movers & Shakers) → refresh/write the matching buying-intent page the same day → Request indexing in Search Console the same day.
   - Freshness is our edge: live Amazon prices on cards, "updated today" on trending pages, dated prices.
   - Search Console every week: pages at positions 8–20 get rewritten first (title leads with the exact query, FAQ worded like the query, fresh prices). Page 1 beats new pages.
   - Topic clusters: hubs that link every page on a topic (Christmas gifts by person/budget, Pokémon, Kindle/Audible, LEGO, Dyson, Ninja, TVs, AirPods). Each new page links to its hub and 2–3 siblings.
   - Links from other sites are the missing signal: plan an approved outreach push once December numbers are worth showing.
2. **Pinterest: 1 pin/day from 4 Dec (owner)** (55 impressions, 2 outbound clicks in 30 days after ~45 pins; the time goes to Google page refreshes). Was: 15 pins/day, keyword-led titles matching searches, every pin → a guide. Read outbound clicks per pin weekly; make more of the winners' topics, drop the losers.
3. **Clicks per visit (on-site).** Official photos + live prices on Amazon cards (done 29 Nov). Next: a photo "top pick" box above the fold on every guide; the pinned Amazon bar; email capture. Target 45%+ visit→click.
4. **Owned audience.** Email list (Kit) on every page; first send needs the user's footer address; weekly → daily when the list is worth it. TikTok to 1,000 followers for the bio link; Instagram link from 19 Dec.
5. **Bigger tickets and bounties.** Prefer pages where one click earns more: Audible/Prime/KU bounties, TVs, Dyson, coffee machines, laptops.

## Seasonal calendar (write pages 2–4 weeks before the peak)
- Dec: Christmas gifts by person/budget, last order dates, stocking fillers, Boxing Day (pages ready by 15 Dec).
- Jan: January sales, Blue Monday, fitness/new year kit, Valentine's (by 20 Jan).
- Feb: Valentine's, Pancake Day, half-term, Mother's Day Sunday 7 Mar 2027 (by 25 Jan), Easter 28 Mar.

## Kill / fix list (review weekly)
- 9 Dec weekly: never hard-code a price or a date in title/description/intro again — use {{p:ASIN}}, {{d:N}}, {{checked}}. Never leave event copy ("Black Friday prices") past the event: run tools/fix_bf_copy_1209.py pattern for the next event (Christmas → Boxing Day, 27 Dec).
- 12 Dec checkpoint on the volume bet: if /src/chatgpt/ < 250/day and < 10 landing pages, cut new pages to 5/day and spend the time on Bing submission + refreshing cited pages.
- Edifier/PartnerBoost: ~200 clicks, 0 orders → let it lapse 30 Nov.
- Daily "deals" posts: check in Search Console whether they ever get Google clicks; if not, cut them to fund more guide refreshes.
- Any guide with 0 impressions after 21 days: rewrite the title/angle or merge into a stronger page.

## FULL SEARCH SWEEP (from 22 Dec; owner: "there should be way more [searches] no?")
- Daily, in the 08:31 review: `python3 tools/search_sweep.py` → paste tools/sweep/run.js on a google.co.uk/search tab (~930 Google UK autocomplete searches: every tracked product, "boxing day <product>", A-Z seasonal phrases), then tools/sweep/gaps.js → top 250 uncovered buying-intent searches. First run 22 Dec: 836 intent searches, 603 with no page.
- Gap types (22 Dec): "X vs Y" comparisons (150+), "for men/women/kids", gift sets/bundles/starter sets, Boxing Day sales questions (how long/when end/electronics). Build 10-20 pages a day from the top of the list; comparisons only state facts from Amazon listing titles, our price data or well-established specs; never invent; reject marked-up reseller listings.
- Queue after batch 1 (22 Dec): amazon kids tablet 8 vs 10; galaxy s26 ultra vs iphone 17 pro max (only if both priced sanely); apple watch se 3 vs series 12; beats studio pro vs solo 4; bose soundlink max vs jbl xtreme/charge 6; echo dot max vs echo studio; galaxy buds 4 pro vs airpods pro 3; garmin forerunner 165/265 vs coros pace 4; garmin 970 vs fenix 8; kitchenaid artisan vs classic; dyson v12 vs v15 (exists as v15-vs-v12-vs-v8); kindle scribe vs remarkable 2; ring battery doorbell vs plus; aftershave gift sets, perfume for women/men; gaming headset ps5/xbox/wireless; instant camera for kids; le creuset mugs; fisher price little people; paw patrol toys for girls/boys; disney toys for girls/boys.

## US / CANADA (parked 22 Dec 2026, owner: "park that for now")
- Real US visitors are small (~50 US page views/day in Web Analytics vs 180-210 UK; Cloudflare's 24.8k "US requests" are AI/search crawlers in US data centres). UK account shows US/Canada only because of Amazon's Dec 2026 global Storefront change; consolidated earnings 100% UK; no US/CA store IDs linked.
- To earn: owner signs up for Amazon.com and Amazon.ca Associates (separate accounts + tax info), links them at affiliate-program.amazon.co.uk/home/account/storeLink, then OneLink (Tools → OneLink → default tracking ID per store). Revisit when real US page views exceed ~100/day or US-specific pages are planned.

## WINNER FREEZE (23 Dec 2026, owner: "stop guessing, get more traffic") — overrides any instruction to refresh/rewrite landers
- Evidence: ChatGPT-User reads are at a 30-day high (~400/day) but /src/chatgpt/ visits fell 348 (17 Dec) → 44 (22 Dec). The loss is click-through, not discovery. It began 17-18 Dec, when landers were rewritten and guides went 331 → 711. Cause not proven, but Google Trends (23 Dec) shows UK shopping searches down only ~13% over the same week, so falling demand is not a good explanation.
- Do NOT rewrite title, intro or layout of a top-20 landing page. Prices only. Titles on landers must carry a real price token.
- Change ONE thing at a time site-wide, and log it with the time, so an effect can be read. No other template changes until the 25 Dec reading.
- No new batches of near-duplicate product-family/model pages until ChatGPT visits recover. New pages must answer a specific, evidenced demand from the DEMAND LOOP below, all-year or seasonal.
- 23 Dec change: 8 priced titles restored (title test of 21 Dec ended), "Above usual"/"Steady price" chips removed from top picks. Also live the same morning: last-minute strip.
- Judge on 24 and 25 Dec: /src/chatgpt/ visits and visits ÷ ChatGPT-User reads (baseline 44 / 396 = 11%).

### Priority order (owner, 23 Dec 07:33)
Every piece of work must raise one of two numbers: (1) people arriving, (2) share of them clicking to Amazon (24h cookie: anything they buy pays). Report both daily. The first thing on a phone screen of any page must be a product, its price and a working Amazon button; adverts never sit above it. No forced redirects, pop-ups or hidden clicks (breaks Associates rules).

## DEMAND LOOP (23 Dec, owner 07:53/07:56: "this shouldn't just be seasonal", "be adaptive… what are people searching at each one of the daily checks and are we hitting that search criteria") — runs in EVERY check, 08:31 / 12:31 / 16:31 / 21:31
Evidence 23 Dec (ChatGPT-User, 7 days): 1,153 different pages read; of the 990 listed, only ~11% of reads were Christmas/gift/Boxing Day/Black Friday pages; ~50% were /price/ product pages, 25% guides, 19% the homepage. Everyday products lead (Kindle Scribe, Fire TV 4K Max, Tineco, Instant Pot, AirPods, Paco Rabanne).
1. ASK (what do people want now?)
   a. ChatGPT / Perplexity: Cloudflare AI Crawl Control → Metrics, `?crawler=ChatGPT-User` (then PerplexityBot), last 24h/7d → Most crawled paths; also the 4xx tab = pages they wanted that we don't have. New risers = demand.
   b. Bing: Webmaster Keyword Research (type a category, Enter; UK impressions + Related/Question/Newly discovered). ~8 categories per check, rotating through the CATS list in tools/demand_check.py. AI Performance grounding queries once a day.
   c. Google Trends EXPLORE, every check (owner 23 Dec 08:11): https://trends.google.com/trends/explore?date=now%207-d&geo=GB&cat=18 (Shopping) and with q= rotating through "best", "deals", "price", "amazon", "gift card", "cheap", "sale" and 3-4 product categories; read Related/Search queries, Rising AND Top (trends-widget .item, "Next" button). Ignore news, sport, crypto, film. A few page views per check at normal pace, never bulk. Compare "Interest over time" with our traffic: on 16-23 Dec UK shopping searches fell only ~13% peak to peak while our ChatGPT visits fell ~87%, so the season does NOT explain our drop.
      Search Console queries. NO bulk autocomplete: on 23 Dec Google returned 403 "Sorry" after ~800 automated lookups. Do not run search_sweep.py / demand_check.py run scripts, and don't work around the block.
   d. Coming up: 6 weeks ahead (now: Boxing Day, January sales, New Year fitness/organising, GTA 6, Valentine's, Mother's Day).
2. SCORE: for each check list the top 20 demands and mark HIT (we have a page with a live price and button), WEAK (page exists, not matching the question) or MISS. Hit rate goes in the PULSE row.
3. BUILD: MISS → page or tracked product in the same check (tools/new_pages_1223.py best() pattern, live prices via /api/amz from our own site). WEAK → fix that page unless it is a frozen top-20 lander. Mix target: about 70% all-year, 30% seasonal/upcoming.
4. PUSH: Bing submit, up to 3 GSC, links from 2+ related pages, pin.
5. LEARN: 3 and 7 days later check which new pages ChatGPT reads and which get visits; do more of what lands, stop what doesn't.
Build next (all-year gaps seen 23 Dec): exercise bike, tumble dryer, mattress, bedding/duvet, food processor, soup maker, smart bulbs, smart thermostat, toothbrush heads, security camera without subscription, projector for home, laptop for students, tablet, monitor for work, desk lamp, knife set, dumbbells, running shoes, creatine, sunscreen, moisturiser (no health claims).

## OTHER AIs (owner 23 Dec 09:09: "don't forget to also focus on the other ais sending people too") — every check
- Report ChatGPT, Perplexity, Copilot, Gemini, Claude, Grok, Meta AI separately. /src/ now also tracks claude, grok, mistral, deepseek, other-ai, duckduckgo, brave, ecosia, yahoo (before 23 Dec 09:30 these were lumped in other-site).
- Access: none of the listed AI crawlers is blocked in Cloudflare; robots.txt allows all. 7 days to 23 Dec: PerplexityBot 4.83k, Meta 2.29k, Amazonbot 2.12k, Applebot 2.01k, ClaudeBot 1.82k, GPTBot 841.
- Copilot (runs on Bing): 190 citations in 3 months, rising again since ~20 Dec. Cited for "when is/when does <sale>" questions and AirPods deals → answer date questions early and exactly; check Bing → AI Performance (grounding queries + pages) once a day and build from it.
- Perplexity: reads widely but sends ~5 visits/day. It likes dated facts, tables and sources → price tables and studies.
- Gemini / AI Overviews: depend on Google's index (48 pages) → the Google work is the Gemini work.
- Claude, Grok, Meta AI: small so far; watch the new /src/ lines before spending time.

## TREND GRAPH IN EVERY UPDATE (owner 23 Dec 16:46: "do a clear trend graph showing the last 7 days and how it's trending today vs yesterday etc vs the last 7")
1. Cloudflare exact single-day counts: `…/web-analytics/overview/page-views?excludeBots=Yes&path=%2Fsrc%2Fchatgpt%2F&time=<start>Z/<end>Z` (calendar day, midnight to midnight). Never use a 7-day range: it is a 10% sample. Each update needs only 3 loads: today so far, yesterday to the SAME time, and (first run of the day) yesterday in full.
2. Save finished days in data/daily-trend.json (ChatGPT visits; Amazon clicks and earnings the morning after).
3. Show with chart_display_v0: chart 1 = ChatGPT visits, bars, last 7 full days + "Today so far"; chart 2 = Amazon clicks, last 7 days with data (08:31 review only, or when new). Label today as part of a day.
4. Under the chart, three comparisons: today so far vs yesterday at the same time; yesterday vs the day before; yesterday vs the 7-day average. Say up or down plainly. Never compare a part day with a full day without saying so.

## PATH TO £1,000 A WEEK BY 1 FEBRUARY (owner 23 Dec 16:53: "We need to hit it by feb 1, make it happen"; replaces the end-Feb date everywhere) — in EVERY review and pulse
Maths (23 Dec): £1,000/week = £143/day. About £0.33 per Amazon click for planning (£0.43 over 16-22 Dec, £0.27 for December) → ~430 clicks/day. On 22 Dec we had ~30. That is about +59% every week for 40 days. More visitors alone is unlikely to do it: work all three levers (visitors, clicks per visitor, pounds per click).
| By | Amazon clicks/day (7-day average) | About a week |
|---|---|---|
| 30 Dec | 48 | ~£110 |
| 6 Jan | 76 | ~£175 |
| 13 Jan | 121 | ~£280 |
| 20 Jan | 193 | ~£445 |
| 27 Jan | 308 | ~£710 |
| 1 Feb | 430 | ~£995 |
**REBASED 28 Dec (owner: "I don't see the uplift strategy"). This replaces the table above.** December paid £0.22 a click (£564.55 / 2,574); 21-27 Dec paid £0.11. £1,000/week needs ~650 clicks/day at £0.22, or ~1,300 at £0.11. Start: 97/day (67 without Boxing Day). That is about +46% every week: a stretch, not a forecast.
| Week ending | Clicks/day | At £0.22 a click |
|---|---|---|
| 3 Jan | 142 | ~£220 |
| 10 Jan | 207 | ~£320 |
| 17 Jan | 303 | ~£465 |
| 24 Jan | 443 | ~£680 |
| 31 Jan | 650 | ~£1,000 |
OWNER 28 Dec 09:47: "Stop focusing on seasonal stuff we need to be hitting everything… how can you just say it can't be done without even trying". So: ALL-YEAR FIRST. At least 80% of building time goes on things people buy every week of the year; dated events (Valentine's, Mother's Day) get one or two pages each and no more. Updates lead with what was done to close the gap; keep the numbers honest, but don't tell him it can't be done.
Four jobs, in order: (1) all-year, everything people buy: biggest uncovered UK searches, best-paying first (home, kitchen, health, clothing, beauty, garden, pets, baby), plus product-line pages for ChatGPT; (2) £ per click on the busiest pages; (3) Bing/Copilot/other AIs and Google, with press links; (4) stop what fails. PAGE RULE (28 Dec): every page must compare or help decide, never just state one price: ChatGPT repeats a lone price and nobody visits (evidence in GROWTH_LOG 28 Dec 14:00). £ PER CLICK IS THE BIGGEST GAP (29 Dec): 5.9p a click for 22-28 Dec against 21p for the month, with orders at 5.3% of clicks on 28 Dec against 18.3%. Likely causes to test one at a time: sale browsing after Christmas; Amazon opening signed-out inside ChatGPT's own browser instead of in the Amazon app. DECISION RULE 10 Jan: if the week is under 100 clicks/day or under £0.15 a click, routine page building stops and the time goes to press data stories and the top 20 landers. Morning message always shows this week's row, actual, and gap.

Every update must:
1. Say ON or OFF the path (latest clicks/day vs the row for this week) and the gap as a number. The morning review uses clicks; daytime pulses use ChatGPT visits x 0.5 clicks per visit as an estimate, labelled as one.
2. Name the ONE thing holding growth back most right now: people arriving, clicks per visitor, or pounds per click.
3. Ship ONE acceleration move aimed at that, bigger than routine pages, and say how it will be judged. When a move works, scale it the same day; when it fails after 3-7 days, stop it. Check that the last move was judged.
4. Off the path two reviews running → change the approach, not just the volume. Re-base the per-click figure weekly.
5. No forecasts dressed up as facts, and no shortcuts that risk the Amazon account or search standing (spam pages, fake urgency, redirects).

### Acceleration moves (one per review; judge, then scale or stop)
- **28 Dec: pick products by what they PAY, not only by search size.** Associates report, 28 Nov-27 Dec: Mobile phones 3%, Toys 3%, Computers 3%, Kindles 3%, Video games 1%, Health 4%, Sports 4%, Home 5%, Kitchen 5%, Clothing 6%, Luxury beauty 6%. On £400, a console pays £4 and a floor cleaner £20. Average item ordered: £21,593 / 534 = about £40, mostly NOT the product clicked (140 iPad clicks led to 27 items worth £664). So: (1) genuine cuts on dear home, kitchen, health and beauty items go first on the sale pages and get pages first; (2) phones, consoles and toys still bring the visitors, so keep them, but don't add more games pages; (3) rank the NEXT list by price x rate x searches. Judge 4 Jan: £ per click for 28 Dec-3 Jan against £0.11 for 21-27 Dec.
1. **23 Dec 17:00, visitors + clicks:** homepage "Today's Amazon UK prices on what people ask for most" table (18 products, guide link + Amazon button), Hot row on the same products, all-year title. Baseline: ~76 ChatGPT reads/day, 8 page views/day of "/". Judge 26 Dec: page views of "/" and landings on the 18 linked guides.
2. **23 Dec 18:30, freshness + capacity:** price bot now asks Amazon for ten products per call (`/api/amz?asins=`): all ~3,200 known products in 10 min (was ~1,800 keys an hour, so under half were refreshed each run), four runs a day, plus every product that ever had a /price/ page (~1,180 had gone stale; 2 of ChatGPT's 15 most-read pages were among them). Products with no Amazon price now say so and show similar ones with a price. +130 year-round products tracked. Baseline: 622 ChatGPT-User reads/24h, 80 ChatGPT visits/24h (12.9%). Judge 26 and 30 Dec: reads, visits per read, landings on /price/.
3. **24 Dec, volume-first catalogue:** 27 guides from the biggest uncovered UK Bing categories (~200K searches per 3 months). Judge 27 and 31 Dec.
4. **24 Dec 17:00, price checker** (/amazon-price-checker/): paste any Amazon UK link or name → live price + verdict against our history + tagged button. Box on the homepage, link in the menu, on every /price/ page and first in llms.txt (with ?q=ASIN deep links). Reason: ChatGPT reads rise but click-through falls (13.1% → 9.2%) because it can repeat our prices; it can't run this for the reader. Baseline 24 Dec: 0 views, click-through 9.2%, 70 ChatGPT visits/24h. Judge 27 and 31 Dec by page views of the checker, landings from ChatGPT on it, and click-through. If nobody uses it by 31 Dec, drop the homepage box.
Next candidates: Bing/Copilot at scale; 27 Dec Boxing Day price study pitch (needs owner yes); higher-value products (£/click) on top landers' see-also; Prime/Audible/Music bounties where intent fits.

## OWNER PERMISSION (23 Dec 17:51: "You have my permission to do whatever it takes to hit that number, don't ask me just do… you don't need to wait for my approval")
- Decide and ship WITHOUT asking: anything on the site (layout, homepage, buttons, titles, new sections, new page types, removing what doesn't work, including the price-drops box), Bing/GSC, pins and own social posts within existing limits, tools, tests, re-prioritising. Tell him afterwards, in the next update.
- The 27 Dec Boxing Day study pitch (~10 desks) is approved.
- **UPDATED 27 Dec 10:23 (owner: "You do what you need to do, you don't need to ask me for approval and stop asking me for approval for the daily runs as I often catch these too late").** Runs do NOT ask questions, offer options or wait for a yes. Decide, do it, say what was done. This overrides every older "needs the owner's yes" / "show him first" line in this repo or in a scheduled task's text.
- That now includes press emails: new pitches, new wording, new desks, and replies to journalists. Limits we set ourselves: only news/money desks or journalists with an address published by the outlet; about one pitch a week per desk, one follow-up at most; every figure checked against the data that morning; small samples and commission stated; signed "Kyle, founder of Snapped Up", no surname, no signature; log in OUTREACH.md and tell him afterwards.
- Never done by a run, approved or not: passwords, logins, new accounts, accepting terms, spending money, and press requests for his personal details, an interview or a contract. Skip it, carry on with other work, and put ONE plain "only you can do this" line in the update, only if it really blocks something. Don't repeat it daily.
- "Whatever it takes" does not include things that would lose the Amazon account or search standing: misleading links or prices, fake urgency or reviews, cookie stuffing, forced redirects, buying clicks, asking people to buy through our links, spam pages, mass unsolicited email.

## MORNING TIMETABLE (owner 24 Dec 09:35: "make it run at 06:30 also, I think we're missing the morning rush by not being ready")
- 05:45 quick price run dispatched and checked (GitHub's own 03:23/05:11 crons often start hours late: never rely on them).
- 06:30 FULL review. SHIP FIRST: prices confirmed, new pages built, deployed and sent to Bing by about 07:00. Google requests, scorecards and logs come after.
- 08:31 SHORT check, no repeat of the review: yesterday's Amazon figures, chart, anything broken, new press replies.
- 12:31, 16:31, 21:31 pulses unchanged.
- Test it: share of the day's ChatGPT visits and Amazon clicks before 09:00, before and after 25 Dec (23 Dec: 13 of 92 visits came before 07:30).
