# How we get the searches (research, 1 January 2027)

**Summary**
1. We win Apple and Pokémon, and almost nothing else. ChatGPT linked us in 6 of 7 recorded runs on those, 0 of 9 on other brands and 2 of 37 on broad categories ("robot vacuum deals uk").
2. Most of our effort goes on those broad categories, where CheckedDeals took 92 of 167 links. Our few wins there come and go when the search is repeated.
3. Page count and the 16 December link change do not explain the fall on their own. Our best day (428 visits, 26 December) had over 900 guides and posts, and plain Amazon links.
4. Since then ChatGPT reads us half as often, and visits per read fell from 13.0% to about 4.7%. The second part is the bigger loss, and its cause is unknown.
5. Keep the freeze, add a comparison group to the test, hold tomorrow's bigger product harvest, then build out from Apple. 650 clicks a day by 1 February is not supported by anything we have measured.

How sure: **Measured** means it is in our data. **Likely** means the data leans that way but has another explanation. **Guess** means untested.

## 1. Win and loss table

### Main record: data/questions.json, 31 Dec and 1 Jan
53 runs over 38 searches; 62 of the 100 searches have never been asked. Most were asked once. "Won" means at least one link to us.

| Type | Searches | Runs | Runs won | Our links / all links | Who won instead |
|---|---|---|---|---|---|
| Apple | 6 | 6 | **5** | 8 / 22 | John Lewis, Apple, Idealo, Argos, Currys |
| Pokémon cards | 1 | 1 | **1** | 1 / 3 | DexCompare |
| Other brands or models | 9 | 9 | **0** | 0 / 55 | Currys, Argos, Smyths, specialist shops; CheckedDeals on Kindle and Fire TV |
| Category deals | 22 | 37 | **2** | 4 / 167 | CheckedDeals in 26 of 37 runs (92 links), then John Lewis, Argos, AO |
| "Best X" | 0 | 0 | - | - | not asked |
| Price question ("how much is…") | 0 | 0 | - | - | never asked |
| Seasonal | 0 | 0 | - | - | "january sales end dates" is listed but never asked |
| **All** | **38** | **53** | **8** | **13 / 247** | CheckedDeals in 30 of 53 runs (99 links) |

- Brands together won 6 of 16, categories 2 of 37. That gap is unlikely to be luck (about 1 chance in 150), but the runs are not fully independent.
- The true category rate could be anywhere from 1% to 18%. One win in one run proves nothing: blender was listed first on 30 Dec and missing on 31 Dec.
- The two category wins were air fryer (1 of 2 runs) and robot vacuum (1 of 5).

### Earlier runs, from SCORECARD.md and data/demand.json (29 to 31 Dec)
Hand-counted, one run each, with slightly different wording, so weaker.

| Type | Runs | Won | Notes |
|---|---|---|---|
| Apple | 7 | 3 | iPad twice, AirPods once; lost Apple Watch twice, AirPods Pro, MacBook Air |
| Other brands | 2 | 1 | Garmin won, Dyson lost. Garmin was then lost the same day |
| Category deals | 30 | 4 | robot vacuum twice, blender, keyboard (through our **Logitech** page) |
| "Best X" | 8 | 0 | five were robot vacuum; two gave no links to anyone |
| Seasonal | 2 | 0 | shops, Which?, TechRadar, Independent |

**Both records together:** Apple 8 of 13, other brands 1 of 11, categories 6 of 67.

## 2. What our wins have in common

### Measured
- **Subject.** Six of the eight wins are Apple or Pokémon. CheckedDeals appears in none of those six answers. We win where they are absent.
- **Page age.** Pages first published before 8 December won 8 of 26 runs. Pages published since won **0 of 27** (19 different pages). Five of the six Apple and Pokémon winners date from 21 October to 18 November; AirTag dates from 7 December.
- **Age is not enough.** Among the older pages outside Apple and Pokémon, only 2 of 13 won anything. New pages have won now and then: blender within a day, and `airpods-4-deals-uk` was our fourth busiest ChatGPT landing page a day after launch.
- **More deals does not help by itself.** The six winning pages link to 22 to 31 of our product pages. The ten fixed-search pages link to 58 to 77 and mostly lose. (Counted on today's pages, not as they stood on the day.)
- **Title format is not the secret.** Pages titled "From £X Today (Checked…)" won 2 of 20 runs. (Today's titles; some changed on 31 December.)
- **Opening answer, checked date and "deals uk" address are on winners and losers alike,** so they do not separate them. Two winners still have "black-friday" in the address.
- **Link type did not produce the wins.** The 31 December wins came while product links went straight to Amazon. The 3-of-5 robot vacuum result was saved in the same 13:40 update that switched links to our own pages; the later runs were 0 of 5 and 0 of 6.

### Likely
- Established pages on a subject with few UK comparison sites win. Age and Apple overlap heavily, so these runs cannot separate them.
- Pages listing choices get visits; pages giving one price get read and not visited. On 28 December `echo-show-8` and similar pages had 20 to 39 reads and under 4 visits each, while `apple-watch-deals-uk` had 7 and 7. Counter-example: the Quest 3S product page was a top-two landing page on Boxing Day.

### Guesses
- That CheckedDeals wins because ChatGPT sees links to its own product pages.
- That rebuilding our product pages will change who gets picked.
- That the December growth was mostly Christmas and Boxing Day demand. Visits support it; no data proves it.

### Outside evidence (correlation only)
- [Ahrefs, 1.4 million prompts](https://ahrefs.com/de/blog/why-chatgpt-cites-pages/): pages cited from search results were typically about 500 days old, and titles closer to the question were cited more. Being in the search results at all mattered most.
- [SE Ranking, 129,000 sites](https://www.searchenginejournal.com/new-data-top-factors-influencing-chatgpt-citations/561954/): links from other sites were the strongest signal, but the jump came at about 32,000 linking sites. Recently updated pages did better, which partly conflicts with Ahrefs on age.
- [OpenAI](https://help.openai.com/en/articles/12627856-publishers-and-developers-faq?web=1): any public site can appear if its crawler is allowed in. Ours is. The page gives no ranking recipe.

## The fall: testing our own explanations

| Date | Guides and posts | ChatGPT visits | Product links in our pages |
|---|---|---|---|
| 14 to 16 Dec | 357 to 405 | about 345 to 370 | mostly Amazon searches until 16 Dec 11:51 |
| 17 Dec | 535 (130 added that day) | 265 | Amazon product pages |
| 18 Dec | 587 | 122 | same |
| 22 Dec | 763 | 48 | same |
| **26 Dec** | **941** | **428** | **same** |
| 31 Dec | 1,164 | 64 | same |

- **"Too many pages caused it"**: not as the only cause. The record day came with more than twice the pages of 16 December.
- **"Amazon links caused it"**: not as the only cause, for the same reason.
- **Growth had stopped first.** Visits were flat at about 345 from 14 to 16 December, before either change. The 17 December log says so.
- **The drop after Boxing Day:** reads by ChatGPT fell from 2,940 to 1,470 a day, and visits per read from 13.0% to 4.7% (30 Dec). It was already at 7.2% at midday on 28 December, before the 28 and 29 December changes.
- Either cause could still have hurt us under the Christmas peak. They just cannot carry the whole story.

## 3. Coverage

### All-year searches with no page
UK Bing searches over three months, from our own log:
induction hob 3,600, electric guitar 3,600, DAB radio 3,000, fish tank 1,700, juicer 1,200, hand blender 1,100, wine cooler 980, electric cooker 970, bird feeder 730, hair curler 730, rabbit hutch 650, high chair 500, dog crate 490.
- There is also no general "phone deals" or "iPhone deals" page, only `best-phone-uk` and a leftover Boxing Day one. Size unknown.
- Electric scooter (4,800) is listed in questions.json with no page. Leave it: specialist shops took every link.
- Guitar had 5 usable products and juicer 4; the minimum is 6.

**All 13 gaps add up to about 210 Bing searches a day.** Filling them will not reach the target, and new category pages have the worst record we have.

### Real demand, but only a "best X" page
`best-sofa-bed-uk` (7,900), `best-fan-uk` (4,300), `best-trampoline-uk` (3,700), `best-electric-bike-uk` (3,000), `best-bread-maker-uk` (2,900), `best-moisturiser-uk` (2,500), `best-pillow-uk` (1,800). In all, 170 "best" pages have no matching deals page. Broad "best X" questions have won 0 of 8.

### Our own pages competing for the same search
In most rows, the newer page is the one we score or push, while the older one carries much the same title.

| Search | Older page | Newer page |
|---|---|---|
| Kindle deals | `kindle-black-friday-deals-2026` (19 Oct) | `kindle-deals-uk` (19 Dec) |
| TV deals | `tv-black-friday-deals-2026` (23 Oct) | `tv-deals-uk` (29 Dec) |
| Coffee machine deals | `coffee-machine-black-friday-deals-2026` (31 Oct) | `coffee-machine-deals-uk` (29 Dec) |
| Ninja deals | `ninja-black-friday-deals-2026` (19 Oct) | `ninja-deals-uk` (29 Dec) |
| Dyson deals | `dyson-black-friday-deals-2026` (20 Oct) | `dyson-deals-uk` (29 Dec) |
| Shark deals | `shark-black-friday-deals-2026` (19 Oct) | `shark-deals-uk` (29 Dec) |
| Ninja air fryer deals | `air-fryer-black-friday-deals-2026` (26 Oct) | `ninja-air-fryer-deals-uk` (17 Dec) |
| Mattress deals | `mattress-black-friday-deals-2026` (1 Nov) | `mattress-deals-uk` (29 Dec) |
| KitchenAid, Smeg | the two `-black-friday-deals-2026` pages | `kitchenaid-deals-uk`, `smeg-deals-uk` (18 Dec) |
| Nespresso | `nespresso-deals-uk` (7 Dec) | `nespresso-machine-deals-uk` (17 Dec) |
| Roomba | `best-roomba-uk` (27 Dec) | `irobot-roomba-deals-uk` (28 Dec) |
| iPad, Apple Watch, Apple | `ipad-deals-uk`, `apple-watch-deals-uk`, `apple-deals-uk` | three `boxing-day-…` pages. **Leave these:** ChatGPT linked the iPad one five times on 31 Dec |

Another 46 products have both a "best X" and an "X deals" page (monitor, tablet, mattress, slow cooker and so on). Those ask different questions, so they are a smaller worry.

## 4. What a small new site can win

| Kind of search | Verdict | Evidence |
|---|---|---|
| Apple products and single Apple models | **Winnable** | 8 of 13 runs |
| Pokémon cards | **Probably** | 1 of 1, plus a top-five landing page in mid-December |
| Dated sale events (Boxing Day) | **Winnable for a few days** | 3 of the top 6 landing pages on 27 Dec were Boxing Day ones |
| Single models from other brands | **Untested** | several were landing pages; no scored runs |
| Garmin, Quest 3S, Fire TV, Kindle | **Possible** | past landing pages, but lost on 31 Dec |
| Home and kitchen categories | **Held by CheckedDeals** | 6 of 67 |
| PS5 and Switch 2 consoles | **Shops** | Currys, Argos, Smyths, EE; Amazon gives us no PS5 console price |
| Running shoes, boots, perfume, mattresses, mirrors | **Shops** | 0 wins; specialist shops own the sizes and the sale prices |
| Large appliances, heaters, dehumidifiers | **Shops** | Appliances Direct, Argos, AO, Currys |
| "Best X uk" | **Publishers or no links** | 0 of 8 |

**Bing and Google:** Bing showed us for 48 searches in a week, with 4 clicks; January sale dates sat at positions 1 to 7. Google had 44 of our pages indexed and gave 11 clicks in 28 days. Neither can supply hundreds of clicks by February.

## 5. The plan, in order

### 1. Make the 3 to 10 January test able to give an answer
- **Files:** `data/questions.json`, `tools/questions.py` (scoring only, nothing on the site).
- **Do:** alongside the 10 fixed searches, ask 12 comparison searches 3 times each on the same days: iPad, Apple Watch, AirPods, AirPods Pro, AirTag, Pokémon, Garmin, Kindle, AirPods 4, Apple Watch Series 11, iPad Air, Pokémon Elite Trainer Box. Record **which of our addresses** was linked; today we only store a count.
- **Why:** as set, the test needs 6 of 30. If the change really lifted us to 20%, it would still fail about 43% of the time. Without a comparison group, a general rise or fall looks like our doing.
- **Effect:** no extra visits, but it stops another wrong turn. **Confidence: high.**
- **Proves it wrong:** if the comparison group stays level all week, it was not needed.
- **Earliest:** 2 January.

### 2. Build outwards from Apple and Pokémon, using pages that exist
- **Pages:** `ipad-air-deals-uk`, `ipad-pro-deals-uk`, `airpods-4-deals-uk`, `airpods-5-deals-uk`, `airpods-max-deals-uk`, `apple-watch-se-3-deals-uk`, `apple-watch-series-11-deals-uk`, `apple-watch-series-12-deals-uk`, `macbook-air-deals-uk`, `macbook-neo-deals-uk`, `pokemon-elite-trainer-box-deals-uk`. Then Garmin: `garmin-deals-uk`, `garmin-forerunner-165-deals-uk`.
- **Do:** ask for each model by name first. Then improve only the ones we lose: which model for whom, real differences, every colour and size in stock. Leave the five winning Apple pages alone apart from keeping prices right.
- **Effect:** in the week to 17 December the top five landing pages brought about 80 visits a day between them, at peak season. So perhaps tens of visits a day, not hundreds. **Confidence: medium.**
- **Proves it wrong:** three runs of each model search by 10 January. Under 25% linked means the lead is five pages, not a subject.
- **Earliest:** asking 2 January, edits 11 January.

### 3. Hold the harvest, then stop pushing thin product pages
- **Files:** `data/harvest.json`, `tools/harvest_terms.mjs`; later `build.mjs` (`sitemap-prices.xml`, `llms.txt`) and `.github/workflows/indexnow.yml`.
- **Do now:** put the harvest back to its size before the 17:10 change (907 Amazon calls a day, not 1,457) and hold it there until 10 January. Widening it tomorrow changes product pages and deal tables across the site during the "clean" test.
- **Do after 10 January:** stop submitting product pages that have nothing of our own on them. Keep them working for visitors.
- **Why:** we have 9,231 product pages, up from 5,461 on 29 December. About 6,500 contain our stock line "Amazon UK price on [date]", which is used where there is no note. ChatGPT's search crawler makes about 1,300 to 1,500 reads a day, so one pass over our roughly 10,200 listed addresses takes a week or more. Our log already says ChatGPT holds old copies.
- **Risk:** [Google's spam rules](https://developers.google.com/search/docs/essentials/spam-policies) name mass-produced pages and copied merchant text as problems. We block Google from these pages, so this is a caution, not a finding.
- **Effect:** fresher copies of pages that matter. **Confidence: medium on the crawl arithmetic, low on extra visits.**
- **Proves it wrong:** look in Cloudflare at what that crawler reads. If under a fifth is product pages, they are not crowding out the guides.
- **Earliest:** hold on 2 January, the rest 11 January.

### 4. Merge duplicates in a small, reversible test
- **Pages:** Kindle, TV, coffee machine and Ninja from the table above. Keep Dyson, Shark, mattress and Ninja air fryer unmerged as the comparison.
- **Do:** fold the newer page into the **older address** with a permanent redirect, keeping the better content. First check which address ChatGPT links; on 31 December three merged Apple pages had to be put back.
- **Effect:** one stronger page per search. **Confidence: low to medium.** It rests on the page-age finding, which Apple partly explains.
- **Proves it wrong:** three runs of all eight searches before, and again 7 days after. No difference between the two groups means stop.
- **Earliest:** 11 January.

### 5. Earn links from other sites
- **Pages:** `cheapest-heater-to-run-uk`, `heated-clothes-airer-deals-uk`, `dehumidifier-deals-uk`; pitches through OUTREACH.md.
- **Do:** offer news desks a checked running-cost table at the January energy rate. No price history, so it is safe with Amazon. Keep to one pitch per desk a week.
- **Why:** Bing knew of 2 links to us on 17 December. Google reads our pages and declines to index them, which our own log blames on trust.
- **Effect:** slow; little before February. **Confidence: medium that it matters, low on timing.**
- **Proves it wrong:** four pitches and no link by 31 January.
- **Earliest:** 2 January, using facts already on the pages.

**After these:** the next dated event is Amazon's spring sale in March. Use `when-is-the-next-amazon-sale-uk`; do not build a cluster.

## The target
- From 24 to 30 December we had about 150 ChatGPT visits and 112 Amazon clicks a day, so 0.75 clicks a visit. At that rate 650 clicks needs about **870 visits a day**: roughly twice our best day ever, and nearly 14 times 31 December.
- Getting visits per read back to 13% would give about 190 visits a day at today's reading level. That is the largest single gain in sight, and we do not know how to get it.
- No forecast is offered, because nothing we have measured supports one.

## The freeze
It is right, and the new-guide part should outlast 10 January. Pages added since 8 December have won 0 of 27 runs. The weakness is the test, not the freeze: live tables went onto more than 300 guides at 16:25 on 1 January, hours after the links and product pages changed. It therefore measures three changes together, and a good result will not say which one worked.

## 6. Wasted effort and wrong beliefs
- **Spending most runs on CheckedDeals' home ground.** Robot vacuum alone has had at least 12 runs, for about 900 Bing searches in three months. AirPods Pro 3 has about 6,000. The extra Amazon pay per click is a fair reason to keep a few, not ten.
- **New category pages.** 759 guides and posts were added between 17 and 31 December. The ones we tested have not won a scored run.
- **"The flood killed us" and "the links killed us".** Both are written down almost as fact. Boxing Day contradicts both as single causes.
- **Copying the rival's shape:** 48-row lists, price bands, date-stamped addresses (`/t/…`), a product page for everything. None has produced a lasting win. The stamped addresses only redirect to make an old page look new; drop them after the test.
- **Scaling product pages because CheckedDeals has them.** Our 28 December finding was that single-price pages get read, not visited. Scaling came before testing.
- **Changing several things a day.** `build.mjs` changed 19 times on 31 December. No result from that day can be credited to anything.
- **Calling 12 products "winners".** Seven of the 12 lost their scored run. The proven list is iPad, Apple Watch, AirPods, AirTag and Pokémon.
- **"Improve a page after every loss."** With one run per search, that is reacting to noise.
- **134 pages still have Christmas, Black Friday, Boxing Day or 2026 addresses.** Some are our best pages, so do not delete them in bulk. Several still advertise finished sales, including `smeg-`, `sim-only-`, `broadband-`, `edifier-` and `mattress-black-friday…`.
- **Social video.** Two visits in the week to 27 December. It is not a search channel.

## What could not be checked
- **CheckedDeals' pages.** They would not open from here, so nothing here on its age, links or page design is new; it comes from our own logs.
- **Our live site.** I used the built copy from 17:10 on 1 January.
- **Which of our pages ChatGPT linked.** Not recorded.
- **Cloudflare, Bing and Search Console.** Figures come from our logs.
- **How many people ask ChatGPT each question.** Nobody publishes it; Bing sizes are a stand-in.
- **Price questions, and model searches beyond the main Apple lines.** Never scored.
- ChatGPT was not queried for this, and no Amazon page was opened.
