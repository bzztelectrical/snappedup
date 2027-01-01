# How to run Snapped Up (reference; PLAYBOOK.md decides what to do)

## Publish
`git pull --rebase origin main` → edit → `python3 tools/og.py` (new pages) → `node build.mjs` → `node check.mjs` (exit code 0) → `python3 tools/answers.py` (missing openings, raw code) → `python3 tools/stale_claims.py` (ended cuts) → `python3 tools/own_links.py` (product links ChatGPT sees as Amazon's: under 40) → commit → pull --rebase → push → Cloudflare Pages check says success → look at the live page. Commit messages for notes only start with `[CF-Pages-Skip]`; Pages allows about 500 builds a month. Commit before browser work, which can stall.

## Pages
- One JSON file per page in content/posts/guide-<slug>.json: type, date, updated, slug, tags, title, seoTitle (60 characters, search words first), description, intro (starts "**Short answer (checked {{checked}}):**"), body (3-5 `### Question?` FAQs, "See also:" links), deals (name, retailer, price, url, verdict, verdictLevel great/good/wait, note). Use /dp/ASIN links; the builder adds the tag.
- Before a new page: `ls content/posts` for the slug. Pattern: tools/new_pages_1231_1231.py. Add its category to CATS in today-lists.mjs and link it from 2 or more related pages.
- Prices only through tokens: `{{p:ASIN}}`, `{{checked}}`, `{{until:DATE|a|b}}`, `{{below:ASIN:LIMIT|a|b}}`. `{{d:N}}` goes by card order, so prefer `{{p:}}`. `{{range:}}` is retired. Read full product titles: no renewed, used, Amazon Resale or accessory items passed off as new.
- Useful facts: a page that compares gets clicks, a page that states one price gets repeated by ChatGPT without a visit. Amazon pays about 5% on home and kitchen, 3-4% on tech and health, 1% on games.
- Merged pages: MERGE and KEEP_BD in build.mjs. 1 January year changes happen automatically.

## Prices
Price robot: `gh api -X POST repos/bzztelectrical/snappedup/actions/workflows/prices.yml/dispatches -f ref=main -f 'inputs[max_search]=1'` (about 13 minutes; 60 to look up new search terms). GitHub's own schedule runs hours late. Don't write to data/amz-prices.json while it runs. New products: data/track.json. About 1 in 10 products has no Amazon price at any time; that is normal.

## Numbers
- ChatGPT visits: Cloudflare Web Analytics, path /src/chatgpt/, exact times that are not in the future. Ranges over 3 days are a 10% sample. Real people: country=GB, bots excluded. Other sources: /src/<name>/ and referers. AI crawlers: AI Crawl Control → Metrics.
- Amazon: Associates home, month to date minus the last SCORECARD row; it resets on the 1st. Earnings arrive on dispatch, days after orders.
- Finished days go in data/daily-trend.json. Chart: last 7 days plus today, labelled part day; compare part days with the same time yesterday.
- Demand: data/demand.json; Google Trends Shopping UK (24 hours, 7 days, same fortnight last year); Bing Keyword Research, one term every 6 seconds. No bulk Google autocomplete: Google blocked it on 23 Dec.
- The 100 searches: `python3 tools/questions.py next 8`, ask them, `add` each result, then `score`. A search counts as ours when we're linked in more than half of the last 3 runs.
- Reports: Bing Webmaster → Search Performance → 7 D → Keywords (all pages of the table); Search Console → Performance → 28 days → Queries. Look for searches where we sit 1st to 10th without clicks.
- ChatGPT check: signed out, chatgpt.com/?q=<words>+deals+uk, wait 30 seconds, count links by site.
- Bing: URL Submission, 100 a day. Google Search Console (/u/1/): 5 indexing requests per rolling 24 hours. Mondays: queries at positions 5-30, tools/google_queries_1227_0845.py, save to data/gsc-pages.json.

## Being picked by AI search
Checked against the ai-seo skill in coreyhaines31/marketingskills (MIT, 29 Dec 2026). Its figures come mostly from companies selling AI-tracking tools, so treat them as leads.
- Each assistant reads a different index: ChatGPT a Bing-based one plus its own crawler, Copilot Bing, Google's AI Google, Claude Brave. A page missing from the index can't be picked. On 31 Dec Brave showed only 2 of our pages (search.brave.com, site:snappedupdeals.co.uk). Check Bing and Brave weekly.
- In August 2026 ChatGPT reportedly halved links to "best X" lists and cut "X vs Y" pages by a third, in favour of first-hand sources. So prefer "<product> deals uk" pages with live prices over more "best" and "vs" pages; those still help Google and Perplexity.
- What helps a page get picked: the direct answer first, sections that make sense alone, a table for anything compared, named sources with links, a true "checked" date.
- Links from other sites are the strongest pattern in the studies, which is our weakest area. Press corrections and pitches matter.
- Run each question 3 to 5 times before calling it a win or a loss.
- FAQ markup no longer earns anything in Google (stopped May 2026); keep questions because people ask them.

## Look
DESIGN.md has the rules; `python3 tools/look.py` checks them.

## Browser and accounts
One tab, closed after. Never open amazon.co.uk pages. If a site is signed out, say so and carry on. Gmail /u/1/ is the business inbox (hello@); /u/0/ is personal and stays unread. Sign as "Kyle, founder of Snapped Up", no surname.

## Other notes
OUTREACH.md press, AWIN_PROGRAMMES.md shops, INSTAGRAM.md TIKTOK.md PINTEREST.md social, SCORECARD.md numbers, GROWTH_LOG.md what was tried, GUIDES_PLAN.md old ideas list (its volume targets are cancelled).

## Google health (from claude-seo, 31 Dec)
- `python3 tools/seo_health.py` after a build shows sitemap faults and how much of each guide is its own wording. Weekly, and after any batch of new pages. Aim: at least 40% own wording; under 30% is a fault.
- A new page needs its own facts: real differences between the products, who each suits, what to avoid. Swapping the product name in a shared paragraph does not count.
- Sitemap dates are the last real edit, never a price refresh. Do not add price pages to sitemap.xml.
- `data/google-skip.json` lists weak guides hidden from Google only. People, Bing and ChatGPT still get them. Rewrite one, run with `--skip`, and it comes back. Never add a page Google already shows to people.
- HELD: `STOCK_CUT` in build.mjs removes four stock answers from ~275 guides and the second email box. Turn on after the 3 Jan layout verdict, then leave 3 days.
- Product pages (/price/) are what ChatGPT links for many "<x> deals uk" searches. After a price-code change, check that products with an Amazon "was" price show it (tracked cuts with a page vs titles containing "Deal UK"). To win a search, track the actual models on sale, not only the category.
- Looking for a new skill: Wednesdays only, and only for a problem we actually have that week. Search the web for skills.sh results or GitHub, read the text, take the useful rules, install nothing, never run its scripts. (Owner sent the find-skills reel 31 Dec 23:27; not installed.)
- Clicks per page (from 1 Jan 09:00): Cloudflare paths starting /src/go-<page>/ count taps on Amazon links from that page (100 searched pages by name; go-home, go-price, go-daily, go-guide-other, go-other for the rest). Compare with that page's own views to find busy pages that send few people to Amazon. Counts are close, not exact; Amazon's own total is the truth.
