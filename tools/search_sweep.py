# 22 Dec 2026 (owner: "I don't think people are searching for so few things… there should be way more"). Full Google UK
# autocomplete sweep: every product we track + "boxing day <product>" + A-Z for seasonal phrases (~900-1,000 searches).
# Usage: python3 tools/search_sweep.py [extra seed prefixes...] → writes tools/sweep/run.js and tools/sweep/gaps.js
# In the browser: open https://www.google.co.uk/search?q=test (fetch to /complete/search works same-origin there;
# suggestqueries.google.com blocks fetch). Paste run.js with javascript_tool (fire-and-forget; ~2/s, ~8 min; poll
# window.__sd/window.__n). Then paste gaps.js: it writes the top 260 uncovered buying-intent searches into the page
# (score = sum of 10 - position over seeds); read with get_page_text. Build pages for the biggest gaps that day.
import os, re, json, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
slugs = [f[6:-5] for f in os.listdir(os.path.join(ROOT, "content/posts")) if f.startswith("guide-")]
prods = sorted({m.group(1).replace("-", " ") for s in slugs for m in [re.match(r"(?:boxing-day-)?(.+?)-(?:deals|prices|black-friday-deals)(?:-uk|-2026)?(?:-uk)?$", s)]
                if m and not re.search(r"\d{4}|gifts|christmas|under|stocking|secret|last-minute|for-", m.group(1))})
az = "abcdefghijklmnopqrstuvwxyz"
season = sys.argv[1:] or ["boxing day", "boxing day sales", "january sales", "gifts for", "cheap", "amazon"]
seeds = prods + [f"{s} {c}" for s in season for c in az] + [f"boxing day {p}" for p in prods] + ["what to buy with", "what to buy for", "what to buy in the january sales"]
run = "window.__sug={};window.__sd=0;const ALL=" + json.dumps(seeds) + ";window.__n=ALL.length;(async()=>{for(const q of ALL){try{const r=await fetch('/complete/search?client=firefox&hl=en-GB&gl=uk&q='+encodeURIComponent(q));const t=new TextDecoder('latin1').decode(await r.arrayBuffer());window.__sug[q]=JSON.parse(t)[1]}catch(e){window.__sug[q]='ERR'}window.__sd++;await new Promise(r=>setTimeout(r,120))}})();'started '+ALL.length"
open(os.path.join(ROOT, "tools/sweep/run.js"), "w").write(run)
gaps = open(os.path.join(ROOT, "tools/sweep/gaps_template.js")).read().replace("__SLUGS__", json.dumps(slugs))
open(os.path.join(ROOT, "tools/sweep/gaps.js"), "w").write(gaps)
print(len(seeds), "seeds;", len(slugs), "pages")
