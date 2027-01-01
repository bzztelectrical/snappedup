# How Snapped Up becomes the top pick (research, 1 January 2027)

**Summary**
1. We are rarely picked and almost never first. ChatGPT linked us in 10 of 65 recorded runs (16 of 305 links). Only one of those runs is recorded as putting us first: AirPods, 31 December.
2. We do best where CheckedDeals is absent: 7 of 30 runs, against 3 of 35 when it is there. Our wins are the main Apple and Pokémon searches (6 of 6). Single models are 2 of 11.
3. The vacuum strip fix is incomplete. All 1,089 guides still print 14 mostly unrelated products twice, above the heading. Most of the rebuilt Apple pages also still carry an old date for Bing.
4. Google, Bing, Copilot and probably Claude hold us back for a different reason: few indexed pages and almost no links from other sites. 26 press pitches have produced no reply on record and no recorded link.
5. Nothing measured supports 650 clicks a day by 1 February. My guess is 70 to 120 if the plan works. Fix the top of the page on 2 January, freeze 3 to 10 January, then build on Apple and Pokémon.

**Labels.** *Documented*: the operator says so. *Study*: someone measured it. *Ours*: in our data or built pages. *Guess*: untested.
I used the built copy of 21:45 on 1 January, not the live site.

## 1. Engine by engine

### ChatGPT (about 1,500 page reads and 40 to 70 visits a day)
**How it picks**
- *Documented:* any public site can appear if OAI-SearchBot is allowed in ([OpenAI publisher FAQ](https://help.openai.com/en/articles/12627856-publishers-and-developers-faq?web=1), undated).
- *Documented, read second-hand:* relevance, recency and the searcher's intent affect which results appear and how prominently. Outside search providers can affect link order, as can memory and location. Site authority is not on the list, and no placement is promised ([Search Engine Journal on OpenAI's help page, 24 Dec 2026](https://searchenginejournal.com/openai-explains-how-chatgpt-search-ranks-web-results/603007)). I could not open OpenAI's own page.
- *Study:* across 1.4 million prompts, cited pages had titles closer to the question, and plain-word addresses did slightly better. Cited pages had a median age of about 500 days. It did not study order ([Ahrefs, April 2026](https://ahrefs.com/blog/why-chatgpt-cites-pages/)).
- *Guess:* that Bing's index alone feeds it. Our iPad page won visits while Bing had not crawled it, so OpenAI's own crawler must matter (our log, 17 December).

**Where we stand (ours)**
- Access is fine: robots.txt lets it in, prices are in the raw HTML, and titles match the searches.
- **The page does not start with its subject.** A typical guide has 284 words before the heading. Most are the "Today's deals" ticker: AirPods, Kindle, Switch 2, an Instant Pot, a toothbrush and a torch, listed twice. ChatGPT already read one unrelated strip as iPad deals.
- **Caution:** the ticker has been there since 19 November, including our best days. It is a fault, not a proven cause of the fall.
- The opening sentence is wrong or says "out of stock" on up to about 200 pages (AUDIT.md orders 1 to 3).
- Visits per read fell from 13.0% on 26 December to 4.7% on 30 December. Cause unknown.

### Bing and Copilot
**How it picks**
- *Documented:* accurate "last changed" dates help Bing decide what to re-read, and freshness affects how soon changes reach search and AI answers. It warns against stamping pages that have not changed ([Bing, 31 July 2025](https://blogs.bing.com/webmaster/July-2025/Keeping-Content-Discoverable-with-Sitemaps-in-AI-Powered-Search)).
- *Documented:* for citations it suggests depth, clear headings and tables, evidence, and fresh content. Its citation counts do not show position ([Bing, 10 Feb 2026](https://blogs.bing.com/webmaster/February-2026/Introducing-AI-Performance-in-Bing-Webmaster-Tools-Public-Preview?utm_source)).

**Where we stand (ours)**
- 80 pages indexed on 22 December, the latest count I found. 4 clicks a week. Two sites link to us. Copilot cited us 36 times from 20 to 25 December.
- **Six of the eight rebuilt Apple pages have old sitemap dates:** iPad Pro, AirPods Max, Watch SE 3 and MacBook Neo say 17 December; Watch Series 11 and MacBook Air say 26 December. IndexNow only sends guides dated today or yesterday, so it skips all six.
- The same pages tell readers and schema they changed on 1 January. Dates disagree on 1,045 of 1,089 guides, mostly because prices refresh daily.
- The nightly IndexNow run would send 10,818 addresses, 10,361 of them product pages, and is cut at 10,000. That buries the pages that really changed.

### Google search and Google's AI answers
**How it picks**
- *Documented:* AI answers use the normal Search ranking and index. A page must be indexed and allowed a snippet. No special schema, llms.txt or page chopping is needed, and making many pages mainly to influence rankings or AI answers breaks its spam rules ([Google, updated 2 Dec 2026](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide)).
- *Study:* only 12% of pages cited by AI tools rank in Google's top 10 for the original question ([Ahrefs](https://ahrefs.com/blog/ai-search-overlap/?authuser=2); headline only, I did not read the study).

**Where we stand (ours)**
- 44 pages indexed on 28 December and 11 clicks in 28 days. Googlebot makes roughly 10 to 20 visits a day.
- 119 weak guides and all product pages are hidden from Google on purpose. That is sensible; leave it until the 14 January check.
- A typical guide has only about 21% of its text found on no other guide. iPad Pro is 24%, `best-budget-laptop-uk` 10%, the heater cost page 52%.
- Being first here by February is not realistic.

### Gemini
- *Guess:* it leans on Google's index, so the Google gap applies. I did not check Gemini's own documentation. No visits recorded in the top sources.

### Perplexity
- *Study, very small:* it always searched the web and mostly used the searcher's literal words ([one author, 8 captures, June 2026](https://www.searchenginejournal.com/how-perplexity-actually-picks-sources-i-read-the-stream-not-the-answers)). I found no official account of how it ranks.
- *Ours:* its crawler reads us about 900 to 1,200 times a day but sends only a few visits. Reading is not the gap; being chosen is.

### Claude
- *Documented:* Claude-SearchBot improves search results and Claude-User fetches pages when someone asks. Blocking either can reduce visibility ([Anthropic, 4 Nov 2026](https://support.claude.com/en/articles/8896518-does-anthropic-crawl-data-from-the-web-and-how-can-site-owners-block-the-crawler)). We block neither.
- *Reported, not confirmed:* Claude's web search uses Brave ([TechCrunch, March 2025](https://techcrunch.com/2025/03/21/anthropic-appears-to-be-using-brave-to-power-web-searches-for-its-claude-chatbot/)).
- *Ours:* about 75 user reads a day in late December, no visible visits.

### Brave
- *Documented:* with no rule of its own, Brave's crawler follows the **Googlebot** rules. Pages can be submitted for re-reading ([Brave](https://search.brave.com/help/brave-search-crawler), undated).
- *Ours:* **our Googlebot rule blocks `/price/`, so Brave is kept out of every product page by accident.** Guides are open. We submit 5 pages a day.

## 2. What stops us being first

**The file does not record position.** It stores how many links were ours, the total, and who else appeared. "First" appears once, in a note. Our own address is recorded in 2 runs.

| Group | Runs | Linked | Our links / all | Usually there instead |
|---|---|---|---|---|
| Main Apple and Pokémon searches | 6 | 6 | 9 / 24 | John Lewis, Apple, Argos, Idealo |
| Single Apple and Pokémon models | 11 | 2 | 3 / 47 | Apple, John Lewis, Argos, Costco, Macworld |
| Everything else | 48 | 2 | 4 / 234 | CheckedDeals, Argos, Currys, AO |
| **All** | **65** | **10** | **16 / 305** | CheckedDeals in 35 runs |

- **Weak evidence.** Most searches were asked once. The main Apple searches all ran on 31 December and the models all on 1 January, so the day may explain part of the gap.
- **We were linked, but rarely led.** In 7 of the 10 runs we had one link among two to four. We had most of the links once (robot vacuum, 3 of 5), and that search then gave us 0 of 5 and 0 of 6.
- **Two different problems:**
  - *Home and kitchen:* CheckedDeals fills the answer with its own product pages. We have copied that shape without a lasting win.
  - *Apple:* shops take the other links because people can buy there. Being first needs a better answer than a shop's page: which model, at what price, and when not to buy from Amazon. (Guess.)
- New pages can win. iPad Air is dated 17 December and was linked **before** tonight's rebuild, so the rebuild gets no credit.

## 3. Myths and poor uses of time
- **llms.txt:** Google ignores it. Ours is 857 KB and opens with torches and trail shoes. Stop tuning it.
- **Date-stamped `/t/` addresses** in llms.txt: made to look new to AIs, no lasting win. Drop them on 11 January.
- **More schema or FAQ blocks.** We have plenty. Google says none is needed for AI answers.
- **Changing dates on unchanged pages.** Bing warns against it.
- **More product pages, more categories, longer tables.** No sign that they win.
- **Improving a page after one lost run.** That is reacting to noise.
- **Chasing a fixed first place in ChatGPT.** Answers vary by person and by run. Aim for a share of runs.

## 4. The plan: 7 actions, by likely extra clicks
Click figures are guesses, not forecasts. Today is about 60 a day.

### 1. Make the top of every guide true and about that page (2 January)
- **Helps:** all engines, ChatGPT most.
- **Files:** `build.mjs` lines 875 to 945 (ticker), 1140 ("Latest deals"), 1055 and 1058; then AUDIT.md orders 1 to 3.
- **Do:**
  - On guides, fill the ticker with that page's own products and print it once. Don't delete it: clicks rose when it arrived with two other changes in November.
  - Remove the "Latest deals" cards at the foot of every guide. They still show 2 and 4 December prices (Ninja Crispi £99, Ninja Slushi £170.98).
  - Change "Lowest price" to "Cheapest today" on the eight rebuilt pages.
- **Effort:** half a day, plus the audit orders.
- **Extra clicks:** 5 to 25 a day. **Sure:** high that it is a fault, low to medium that it brings clicks.
- **Proves it wrong:** ask ChatGPT to list the deals on 5 guides; any product from another page means it failed. If visits per read stay under 6% over a week, it was not what held us back. If clicks per visit fall below 0.6 over 200 visits, put the old ticker back.
- **Could show:** 3 to 10 days.

### 2. Turn the Apple and Pokémon lead into first place (score from 2 January, edit from 11 January)
- **Helps:** ChatGPT, then Bing.
- **Pages:** `ipad-deals-uk`, `apple-watch-deals-uk`, `airpods-black-friday-deals-2026`, `airpods-pro-deals-uk`, `airtag-deals-uk`, `pokemon-tcg-black-friday-deals-2026`; then the models that lost. Add iPad mini as the first new page after the freeze.
- **Do:** open with one clear pick, its price, who should skip it, and when another shop is the better choice. Check other shops by hand and date it. Check Amazon's terms before putting other shops' prices beside Amazon's; if unclear, give the reason without a price.
- **Effort:** about an hour a page. Change three, leave three alone as a comparison.
- **Extra clicks:** 5 to 20 a day. **Sure:** medium on the subject, low on reaching first.
- **Proves it wrong:** 3 runs of each page's search before and a week after. If the changed pages are not first more often than the unchanged ones, stop.
- **Could show:** 18 to 25 January.

### 3. Point our own links at pages that win (11 January)
- **Helps:** Google and Bing most, ChatGPT perhaps.
- **Files:** footer "Popular" links and the home page lists in `build.mjs`.
- **Do:** all 1,089 guides link to finished Christmas pages, including gifts for men, Secret Santa and stocking fillers. Only 30 link to `ipad-deals-uk`, 18 to `ipad-air-deals-uk` and 8 to the Elite Trainer Box page. Replace the Christmas links with iPad, Apple Watch, AirPods, AirTag, Pokémon and Garmin.
- **Why wait:** it would lift the comparison group during the test.
- **Effort:** an hour. **Extra clicks:** 0 to 10 a day. **Sure:** medium that it is right, low on clicks.
- **Proves it wrong:** no rise in Bing or Google impressions for those pages by 1 February.
- **Could show:** 2 to 4 weeks.

### 4. Tell Bing and Brave the truth (6 dates and robots.txt on 2 January; the rest on 11 January)
- **Helps:** Bing, Copilot, Brave, possibly Claude.
- **2 January:** set `updated` to 1 January in the six files named above, because they did change. Add a `BraveSearchBot` group to robots.txt (written in `build.mjs`) that blocks only `/src/` and `/api/`.
- **11 January:** in `.github/workflows/indexnow.yml`, send product pages only when the price or stock changed. Make the sitemap date the last day the page's own prices or words changed.
- **Effort:** under an hour, then half a day. **Extra clicks:** 0 to 5 a day. **Sure:** high on the fault, low on clicks.
- **Proves it wrong:** Bing's last-crawled date on the six pages is unchanged a week later, or its indexed count is still about 80 on 25 January.
- **Could show:** 3 to 14 days.

### 5. Earn a few real links (start 2 January; no site change, so the freeze does not apply)
- **Helps:** Google and Bing most.
- **Page to offer:** `cheapest-heater-to-run-uk`, our most original tested page. Its sums are right at 32.69p a unit (65p an hour for 2kW). First fix "Electricity goes up… than it does now", which is out of date. Later, offer the all-year iPad and Apple Watch "which one" pages.

| Kind of UK site | Why it might link | Odds |
|---|---|---|
| Local news money desks | a dated local-bills story with checked sums | low |
| Community energy groups, housing associations, council cost-of-living pages | a plain cost-per-hour table for residents | low; many avoid sites that earn commission |
| Student money and university IT advice pages | which iPad or laptop is enough for study | low to medium |
| Independent UK Apple, running-watch and Pokémon blogs | a source for a fact they already write about | medium |
| Small-business press near the owner | a founder's honest story of building a deals site with AI | medium, best first try |

- **Do:** two personal emails a day at most, to published addresses, each about one page on their site. State the commission. Offer no swap, payment or voucher. One follow-up.
- **Expect:** 26 first pitches, no links recorded. Twenty better-aimed emails might bring 0 to 2.
- **Effort:** 30 minutes a day, plus the owner's approval of any personal story.
- **Extra clicks:** 0 to 5 a day by February, more later. **Sure:** medium that links matter, low on timing.
- **Proves it wrong:** 20 emails and no link by 31 January.

### 6. Merge near-copies in a small test (11 January)
- **Helps:** Google and Bing, perhaps ChatGPT.
- **Pages:** `best-budget-laptop-uk` with `laptop-deals-uk` (76% shared wording), `best-microphone-uk` with `microphone-deals-uk` (75%), `best-ssd-uk` with `ssd-deals-uk` (73%). Leave the duvet, router and suitcase pairs alone as a comparison.
- **Do:** check visits and who gets linked first. Keep the stronger address, and redirect the other openly.
- **Note:** this replaces the Kindle, TV, coffee and Ninja merge in SEARCHES.md, which would touch pages being scored. Do that one later.
- **Effort:** half a day. **Extra clicks:** 0 to 5 a day. **Sure:** low.
- **Proves it wrong:** no gain over the three untouched pairs after 14 days.

### 7. Record who is first (2 January)
- **Helps:** the decisions, not clicks.
- **Files:** `tools/questions.py`, `data/questions.json`.
- **Do:** save the position of our first link, whether we are named in the text, and which address was linked. Report "first in X of Y runs".
- **Effort:** under an hour. **Extra clicks:** 0. **Sure:** high. Without it "top pick" cannot be measured.
- **Proves it wrong:** if first and linked always move together over 60 runs, drop it.

### By date
- **2 January:** action 1 and the audit orders, 7, the quick half of 4, first emails for 5, first scoring for 2.
- **3 to 10 January:** scoring and emails only.
- **11 January onwards:** 2, 3, 6, the rest of 4.

### The freeze
Keep it. The page-building code changed in 15 commits on 1 January, so nothing can be credited to one change. But the test is weaker than it looks:
- **It can say whether we are linked more, not why.** Links, tables, product pages and openings all changed first.
- **The comparison group is not clean.** iPad Air and Watch Series 11 were rebuilt tonight, and action 1 touches every guide.
- **A second test is running.** `data/demand.json` has a title test on 16 pages, judged 7 January. Four are in the two scored groups: air fryer, dehumidifier, Apple Watch and Kindle. Hold those titles steady and move that verdict to 10 January.
- **If action 1 slips past 2 January, start the test the day after it lands.**
- **I would ask the owner for one exception:** fixing a wrong product, a false statement or an Amazon-rule breach at once, and logging it.

### The target
At 0.68 to 0.75 Amazon clicks per ChatGPT visit, 650 clicks needs about 870 to 950 visits a day. Our best day was 428. Getting visits per read back to 13% at today's reading level gives about 190 visits, or roughly 140 clicks. I know of no proven way to do even that.

## 5. Tonight's changes, reviewed
**Good**
- Taking the vacuum strip off 1,024 guides. Right, but the ticker is the same fault and remains.
- Listing every size and colour, with the opening written from the same rows. It fixed a real error: iPad Pro was shown at £1,299 when one cost £1,163.02.

**Likely to hurt, or unfinished**
1. **"Lowest price" wording was added to all eight rebuilt pages,** twice each. It means "cheapest today", but it is the phrase the owner's Amazon rule avoids.
2. **Old "lowest price" claims are still live in guide text:** `best-toys-for-5-year-olds-2026`, `christmas-gifts-for-grandparents-uk`, `prime-video-free-trial-uk`. The gate misses "its lowest price". Widen audit order 1 to cover all guide text, not only cards.
3. **Six of the eight pages kept old dates,** so Bing was not told.
4. **iPad Air was changed about an hour after it won.** If it now loses, we will not know why. Leave it alone until 10 January.
5. **The eight pages now share one template.** iPad Pro's wording is 24% unique. Fine for a test; do not roll it out further without a result.
6. **iPad Pro still lists the 5G model as plain "256GB, £1,299"** in "Also compare" (audit).
7. **AirPods 4 and 5 were not rebuilt.** The AirPods 4 page opens by recommending AirPods 5 and has no price in its title.

**Also stop:** OUTREACH.md plans a pitch for 4 January at 09:10 built on December price movements. That breaks the price-history rule, and the three study pages now redirect to the January sales page. Cancel it. A correction is still owed on the AirPods 4 price (£95.25) emailed on 27 December; send it as a plain correction with no new pitch.

## 6. Not checked
- The live site, Cloudflare, Bing Webmaster, Search Console and Amazon. Those figures come from our logs, and some are over a week old.
- CheckedDeals' pages, age and links.
- OpenAI's own ranking page and shopping page (would not open). Bing's full webmaster guidelines, and Gemini's documentation (not read).
- Whether the scheduled 4 January pitch is still active.
- Amazon's rules on showing other shops' prices beside its own.
- Whether any named kind of site would link to us. I contacted nobody and checked no individual site.
- How much of the ticker's clicks we would lose. They are not recorded separately in what I read.
