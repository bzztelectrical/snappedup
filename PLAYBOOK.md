# Snapped Up playbook
In force from 31 Dec 2026 (owner's yes, 13:31). This is the only file that says what to do; HOWTO.md says how. Notes, logs and archive/ are history. When a rule changes, edit the rule here instead of adding another one.


**The researcher (owner, 2 Jan 2027: "we need to be winning the top searches too").** Runs at 03:37 and keeps TOPSEARCHES.md: the 50 biggest UK shopping searches we could earn from, who holds each, and what it takes to be first. The boss reads it at 05:07 and turns the best of it into tasks. It also keeps RIVAL.md: why CheckedDeals beats us and what puts us ahead, point by point. Browser checks look at the public pages it asks for (read only, as a visitor) and ask ChatGPT the searches it lists under "Ask today" before any others, and record them with `questions.py add`. Brand, model and broad searches all count: a big search we can't win yet stays on the list with what is missing.

**The boss (owner, 2 Jan 2027).** TASKS.md holds the day's tasks. Every run opens it first, does the tasks with its name on before its usual work, and writes the proof beside them. The boss sets the list at 05:07 and chases it at 13:07; the auditor marks it at 22:17. Open audit orders reach the runs through TASKS.md, so there is one list. The boss can't loosen a lock or a limit in this file. It also keeps the avenues board in TASKS.md and puts a hard question to the team each day: the 06:30 run answers the morning's and the 16:31 run the afternoon's, in TASKS.md, with evidence and a sum, not "will look into it".

## Goal
£1,000 a week by 1 February 2027: about 650 Amazon clicks a day at December's 22p a click (final: £629.74, 2,861 clicks, 514 orders). Report the real number and the gap; never promise it. Two numbers matter: people arriving, and the share who click through to Amazon.

## Limits (these protect the income)
- Amazon: today's price and Amazon's own "was" price only. No price history, tracking, "lowest ever", price-drop claims or alerts anywhere, because their policy 6(y) bans it and losing the account ends the business.
- Never invent a price. Say when an item is renewed. No forced redirects, pop-ups, fake urgency or reviews.
- Claude never logs in, creates accounts, accepts terms or spends money. Everything else on the site is decided and done without asking, then reported.
- Awin: no brand bidding, only voucher codes given to affiliates.
- Press: published news-desk addresses, about one pitch a week per desk, every figure checked, commission stated.
- No channels, groups, Facebook, forums or Reddit. No finance, CBD, adult or medical products.

## What we work on, in order
1. The 12 winners: iPad, Apple Watch, AirPods, Pokémon TCG, PS5, Switch 2, Quest 3S, Fire TV Stick, Kindle, Oral-B, AirTag, Garmin.
2. The 10 fixed searches: robot vacuum, air fryer, cordless vacuum, coffee machine, blender, dehumidifier, monitor, video doorbell, headphones, electric toothbrush.
   Within these, robot vacuums, dehumidifiers, cordless vacuums, air purifiers and hair straighteners come first: since 18 Dec Amazon also pays per qualifying click on many of them (data/demand.json "epc"; 38p a click so far). Use that to choose which searches to work on, never to rank a product. Never click our own links.
3. Staying ahead (below): new pages and updates for what people are starting to search for.
4. Bing and Copilot: sale-date pages kept right to the day. Google: links and fresh dated answers.

## To fix (delete when done)
- Six near-identical iPad and Watch pages, smartwatch and tablet tables: spot-check with tools/audit_checks.py after each build.

**Top pick plan (TOPPICK.md, owner asked 1 Jan 23:22).** Done 1 Jan: every guide's top strip holds that page's own products, December "Latest deals" cards off guides, Brave may read product pages, six Apple dates corrected, "lowest price" wording out.
- 2 Jan, before anything new: AUDIT.md orders 1 to 3 (old prices, false "cheapest" openings, wrong products). Ask ChatGPT to list the deals on 5 busy guides; any product from another page is a fault to fix. Record our place in the list (`questions.py add`, last number).
- From 2 Jan: one-at-a-time emails for links (limits in OUTREACH.md): UK Apple, running-watch and Pokemon blogs, then student money pages. Judge at 20 emails or 31 Jan.
- 11 Jan: edit three main Apple or Pokemon pages and leave three alone; iPad mini page; Christmas links out of guide footers; IndexNow sends only real changes; merge the laptop, microphone and SSD near-copies.
- If visits per read stay under 6% for a week the strip wasn't it; if clicks per visit fall below 0.6 over 200 visits, put the old strip back.

**Read SEARCHES.md (1 Jan research) before choosing what to work on.** We win Apple and Pokemon (6 of 7 runs), not broad categories (2 of 37); pages made since 8 Dec had won 0 of 27. New category pages and more product pages are not the plan until something shows they win.

## Scale (owner, 1 Jan: "upscale… moving at pace")
- **Deal harvest:** the price robot asks Amazon for sale items on 574 searches a day (data/harvest.json, about 900 calls), keeps up to 6,000 at once, drops them three days after the sale ends. Made by `node tools/harvest_terms.mjs`; each item gets its own product page and joins the live table on matching guides.
- **Every "-deals-uk" guide has a live table** once it has 4 matching products (autoCats in today-lists.mjs). A guide without one is a gap: add a harvest search for it.
- Limits: Amazon's calls (about 8,640 a day, less if sales fall: products checked in the last 4 hours are skipped) and Cloudflare's 20,000 files (gate stops at 19,000).

## Kept on track (owner, 1 Jan 14:50)
- **Audit:** an independent check runs at 22:17 every night and writes AUDIT.md. Every run opens AUDIT.md first and clears the orders due before starting anything of its own.
- **Gate:** gate.mjs stops the site publishing if a rule in data/locks.json breaks. Fix the cause. Loosen a lock before its date only with the owner's yes, quoted in the file.
- **Whole site first:** before fixing one page, ask whether the same fix can be made on every page from data we already hold. If it can, do that.
- **No verdict on thin numbers:** a test runs to its date with at least 200 visits or 30 searches behind it, unless it is breaking something.

## Every avenue, every day
Owner, 31 Dec 17:49: work on all of them at the same time; don't wait for one to fail. ChatGPT gets the most time, but each line below gets at least one real action a day, and the 21:31 report says what it was.
| Avenue | Daily action | Run |
|---|---|---|
| ChatGPT | 8 searches a check; rewrite at least one page we lost on | every check |
| Bing and Copilot | improve one page Bing shows in 1st to 10th place without clicks; submit new and rewritten pages | 06:30 |
| Google | 5 indexing requests; rewrite one guide from data/google-skip.json or under 40% own wording | 06:30 |
| Perplexity, Claude, Gemini | submit 5 best pages to Brave; ask one of them 3 of our searches where it works signed out | 12:31 |
| Pinterest, TikTok, Instagram, YouTube | the scheduled posts went out; make the next batch from what is trending | 19:00 |
| Press | answer replies; one checked pitch when there is a real story (limits above) | 12:31 |
| Awin shops | add one approved shop's offer to a page where it beats or fills a gap in Amazon's | 16:31 |
| More from each visitor | one fix to a busy page that gets visits but few clicks; site-wide changes still one at a time | 16:31 |

## Staying ahead of what's trending
The owner's priority (31 Dec): know what is trending and be there first. Our wins come from having the right page live before a search peaks, since new pages need days to be found.
- Look three ways: rising today, rising this week, and what rose in the coming fortnight last year. Google Trends Shopping UK for all three, Bing volumes for size, ChatGPT for who gets linked, plus Amazon best sellers and new launches from the news.
- When: full look at 06:30; a quick look at today and this week at 12:31 and 16:31, acting the same day on anything rising that we don't answer well.
- Act on searches where people are about to buy something Amazon sells and pays for. For each: improve our page if we have one, build it if we don't. Track missing products first; a page needs 6 or more good ones with today's price.
- **Page freeze from 1 Jan 14:00 until the 10 Jan verdict.** We went from 326 guides on 15 Dec to 1,089 on 1 Jan, and ChatGPT visits fell from 369 a day to 64. Improve existing pages only. No exceptions (audit, 1 Jan).
- **At least 100 searches scored a day** (owner, 31 Dec), free, no paid tools. Live: 8 ChatGPT questions at each of the five checks (about 40 a day), taken in turn from the 100 in data/questions.json. The rest: every search Bing and Google report us for (about 170 on 31 Dec), read once a day at 06:30. After each batch, improve at least one page we lost on. If ChatGPT slows down, limits us or asks for a check, stop that batch and carry on with the reports; don't work around it.
- After 7 days, check which of these pages got visits or links. Do more like the winners; fix or fold the rest.

## A good page
One page per product. The first line names the product, today's price, exact model and who it suits. Products come straight after. Facts have a source.

## Changing things
One site-wide change at a time, three full days, then keep it or undo it on the numbers. Before moving, merging or retitling a page, check its visits and who ChatGPT links to. One search run is a sample, not a result.

## The day
- 05:45 today's prices are in and live.
- 06:30 the main run: trends and demand board, verdicts due, today's one improvement, yesterday's figures.
- 12:31 and 16:31 the site works (prices fresh, openings intact, deploy green), then the quick trend look and anything it calls for.
- 21:31 the site works, and the day's trend pages are live, linked and submitted.
- 20:13 improve existing pages from the lists above and anything on the demand board marked weak. No new pages.
Done means: build and checks pass, answers.py is clean, the live page has been looked at, results logged.

## Reporting
The 06:30 message opens with last night's audit: the mark out of 10, what it caught, and what was done about it, good or bad. His phone gets no alert from the audit itself.
Short, for a phone. The fix first, then ChatGPT, Bing and other AIs, Google, the trend chart, clicks against target. Mistakes said plainly. Say "one run" when it was one run.

## Tests running (each gets a verdict on its date, then leaves this list)
| Date | What | Keep if |
|---|---|---|
| 10 Jan | **The one test running:** own product pages as the link ChatGPT sees, rebuilt with real names and notes (1 Jan). 10 fixed searches, 3 runs each, 3 to 10 Jan. No other site-wide change until then | linked in at least 6 of 30 runs; 1 Jan was 1 of 13. Not judged on clicks per visit. **Also ask the 12 comparison searches 3 times each in the same days** (`questions.py test` shows both): if both groups move together it wasn't our change. Record which of our addresses was linked. The harvest stays at about 900 calls until 10 Jan |
| 11 Jan | Pace to £1,000 by 1 February (owner, 1 Jan 16:08: scale up, don't accept defeat). The date stands | 207 clicks a day that week. If short, name the next biggest thing to scale and start it that day; always give him the real number |
| 6 Jan | Tip for iPhone visitors to open Amazon's app | more orders per click |
| 7 Jan | New homepage (31 Dec) | more visitors go on to a guide or Amazon than 24-31 Dec |
| 14 Jan | Google pages indexed (44 on 28 Dec), after the 31 Dec clean-up of sitemaps and 119 weak pages | above 44 and rising; no loss of clicks |
| 13 Jan | ChatGPT visits to the 12 winners | up 50% on 24-31 Dec, or the opening goes back |
| 14 Jan | Awin clicks | any earnings; approvals are checked Mon and Thu |
| 21 Jan | 30 fixed searches | 6+ links to us, or more of the daily time moves to whichever avenue is growing fastest |

Weekly click targets (a day): 142 to 3 Jan, 207 to 10 Jan, 303 to 17 Jan, 443 to 24 Jan, 650 to 31 Jan.
