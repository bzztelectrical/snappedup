// Daily Amazon price refresh (4 Dec 2026): asks our own /api/amz (Creators API, edge-cached 24h) for every
// Amazon card on the site and stores the answers in data/amz-prices.json. build.mjs then prints today's Amazon
// price on each card (with the date), so Google and visitors see current prices without a Claude run.
// Runs from .github/workflows/prices.yml every morning; also runnable by hand: node tools/refresh_prices.mjs
import fs from "node:fs";
const dir = "content/posts";
const keys = new Set();
for (const f of fs.readdirSync(dir)) {
  if (!f.endsWith(".json")) continue;
  const p = JSON.parse(fs.readFileSync(`${dir}/${f}`, "utf8"));
  for (const d of p.deals || []) {
    const u = String(d.url || "");
    if (!/amazon\.co\.uk/.test(u) && !/^amazon$/i.test(d.retailer || "")) continue;
    const m = u.match(/\/(?:dp|gp\/product)\/([A-Z0-9]{10})/i);
    if (m) { keys.add("asin=" + m[1].toUpperCase()); continue; }
    let q = ""; try { q = new URL(u).searchParams.get("k") || ""; } catch {}
    if (!q && /amazon\.co\.uk/.test(u)) continue; // sign-up/landing page, not a product
    if (!q) q = String(d.name || "").replace(/\([^)]*\)/g, " ");
    q = q.replace(/[+]/g, " ").replace(/\s+/g, " ").trim();
    if (q) keys.add("q=" + q);
  }
}
// 7 Dec: plus the extra product list in data/track.json (feeds the /price/ pages).
try { for (const q of JSON.parse(fs.readFileSync("data/track.json", "utf8")).queries || []) keys.add("q=" + q); } catch {}
// 17 Dec: exact product IDs moved here by tools/prune_track.py when a search key only ever returned a product we already price by ID.
try { for (const a of JSON.parse(fs.readFileSync("data/track.json", "utf8")).asins || []) keys.add("asin=" + a); } catch {}
const out = fs.existsSync("data/amz-prices.json") ? JSON.parse(fs.readFileSync("data/amz-prices.json", "utf8")) : {};
let ok = 0, fail = 0;
// 13 Dec: 2,500+ keys at 1.2s each outgrew the workflow's 75-minute limit (12 and 13 Dec runs were cancelled and
// saved nothing). Now: least-recently-refreshed keys first, a time budget (PRICE_BUDGET_MIN, default 60) and a save
// every 100 answers, so a long run still commits what it fetched and the next run carries on where it stopped.
const deadline = Date.now() + (Number(process.env.PRICE_BUDGET_MIN) || 60) * 60e3;
const save = () => { for (const v of Object.values(out)) if (v) delete v.h; // 31 Dec 2026 compliance: latest price only, never a history (Amazon policy 6y)
  fs.mkdirSync("data", { recursive: true }); fs.writeFileSync("data/amz-prices.json", JSON.stringify(out, null, 0)); };
const today = () => new Date().toISOString().slice(0, 10);
const last = (k) => { const h = out[k] && out[k].h; return h && h.length ? h[h.length - 1][0] : ""; };
const UA = { headers: { "User-Agent": "Mozilla/5.0 (price refresh)" } };
const wait = (ms) => new Promise((r) => setTimeout(r, ms));
// 6 Dec: keep a 30-day price history per product so the site can publish genuine daily price drops.
// 16 Dec: each day's price carries its product ID, so a search key whose top result changes never mixes two products.
// 25 Dec: cutting titles at 80 characters hid "(Renewed)" at the end, so refurbished listings were not labelled on the site.
function shortTitle(t) {
  t = String(t || ""); const s = t.slice(0, 80), R = /\brenewed\b|refurb/i;
  return R.test(t) && !R.test(s) ? t.slice(0, 69) + " (Renewed)" : s;
}
const prevFacts = new Map(Object.values(out).filter((v) => v && v.asin && v.f).map((v) => [v.asin, { f: v.f, br: v.br }]));
function record(k, j, asin, searched) {
  const day = today(), hv0 = out[k] && out[k].hv;
  out[k] = { p: j.price, at: j.at, title: shortTitle(j.title), img: j.img || (out[k] && out[k].img) || undefined, asin: j.asin || asin || undefined, s: searched ? day : (out[k] && out[k].s) || undefined };
  if (hv0) out[k].hv = hv0;
  if (String(j.title || "").length > 80) out[k].tl = String(j.title).slice(0, 200); // 1 Jan audit: 80 characters cut off the model. title stays short because page addresses and the category lists are built from it
  // 29 Dec: Amazon's own list price and facts for the product pages (batch calls only; was/off always belong to this same check).
  const o = out[k];
  if (j.was > j.price) { o.was = j.was; o.wl = j.wasLabel; if (j.off) o.off = j.off; }
  const old = prevFacts.get(o.asin) || {};
  if (j.feats || old.f) o.f = j.feats ? j.feats.slice(0, 3).map((x) => [...x.normalize("NFKC").toWellFormed()].slice(0, 130).join("")) : old.f;
  if (j.brand || old.br) o.br = j.brand || old.br;
  if (j.seller) o.sl = j.seller;
  if (j.rank) { o.rk = j.rank; o.ri = j.rankIn; }
  if (!k.startsWith("asin=")) { delete o.f; delete o.sl; delete o.rk; delete o.ri; } // facts live on the product's own row
  ok++;
}
// 23 Dec, step 1: every key whose product ID we know, ten IDs per Amazon call (was one call per key, which covered
// under half the list per run). Oldest prices first.
const known = new Map();
for (const k of [...keys].sort((a, b) => last(a).localeCompare(last(b)) || a.localeCompare(b))) {
  const a = k.startsWith("asin=") ? k.slice(5) : out[k] && out[k].asin;
  if (a) known.set(a, [...(known.get(a) || []), k]);
}
// 23 Dec: also every product that has ever had a /price/ page (data/price-registry.json). ChatGPT still opens those pages,
// and ~1,180 had fallen off the list and showed old prices.
try { for (const a of Object.keys(JSON.parse(fs.readFileSync("data/price-registry.json", "utf8")))) if (/^[A-Z0-9]{10}$/.test(a) && !known.has(a)) known.set(a, ["asin=" + a]); } catch {}
// 1 Jan: harvested sale items (hv = day last seen on sale). Kept while seen on sale in the last 3 days, then dropped unless a guide uses them.
const old3 = new Date(Date.now() - 3 * 864e5).toISOString().slice(0, 10);
for (const [k, v] of Object.entries(out)) if (v && v.hv && !keys.has(k)) { const a = k.slice(5); if (v.hv < old3) { delete out[k]; if ((known.get(a) || []).every((x) => x === k)) known.delete(a); } else if (!known.has(a)) known.set(a, [k]); }
// 1 Jan: don't ask again about a product checked in the last 4 hours. Seven runs a day over 12,000 products would pass Amazon's daily allowance.
const fresh4 = new Date(Date.now() - 4 * 36e5).toISOString(), isFresh = (ks) => ks.every((k) => out[k] && ((out[k].np || "") > (out[k].at || "") ? out[k].np : out[k].at || "") > fresh4);
const allIds = [...known.keys()], ids = process.env.FORCE_ALL ? allIds : allIds.filter((a) => !isFresh(known.get(a))), noPrice = new Set();
console.log(`known products ${allIds.length}, due ${ids.length}`);
let calls = 0, stopped = false, badRow = 0;
for (let i = 0; i < ids.length && Date.now() < deadline; i += 10) {
  const part = ids.slice(i, i + 10);
  let j = null;
  for (let t = 0; t < 3; t++) {
    try { j = await fetch(`https://snappedupdeals.co.uk/api/amz?asins=${part.join(",")}&full=1`, { ...UA, signal: AbortSignal.timeout(20000) }).then((r) => r.json()); } catch { j = null; }
    if (j && j.ok) break;
    await wait(/paused|429/.test((j && j.error) || "") ? 65000 : 5000);
  }
  calls++;
  if (!j || !j.ok) { fail += part.length; console.log("batch failed:", (j && j.error) || "no answer"); if (++badRow >= 4) { stopped = true; break; } continue; }
  badRow = 0;
  for (const a of part) {
    const r = (j.items || {})[a];
    if (r && r.ok && r.price != null && !/amazon\s*(resale|warehouse)/i.test(r.seller || "")) for (const k of known.get(a)) record(k, r, a, false);
    else { noPrice.add(a); fail++; for (const k of known.get(a)) if (out[k] && out[k].asin === a) out[k].np = new Date().toISOString(); } // np = Amazon showed no price at this check; record() clears it
  }
  if (calls % 25 === 0) save();
  await wait(1200);
}
save();
console.log(`batches ${calls}, products ${ids.length}, no price ${noPrice.size}, keys priced ${ok}`);
// Step 2: searches, for keys with no product yet or whose product has no price; then re-check the search keys least
// recently searched, so a better or newer listing is still picked up. Capped to stay inside Amazon's daily allowance.
const MAX_SEARCH = Number(process.env.MAX_SEARCH) || 700;
const need = (k) => !(out[k] && out[k].asin) || noPrice.has(out[k].asin);
const tried = fs.existsSync("data/search-tried.json") ? JSON.parse(fs.readFileSync("data/search-tried.json", "utf8")) : {};
const when = (k) => tried[k] || (out[k] && out[k].s) || "";
const qs = [...keys].filter((k) => k.startsWith("q=") && when(k) !== today()).sort((a, b) => need(b) - need(a) || when(a).localeCompare(when(b)) || a.localeCompare(b));
let n = 0;
for (const k of qs) {
  if (stopped || n >= MAX_SEARCH || Date.now() > deadline) break;
  n++;
  try {
    const j = await fetch(`https://snappedupdeals.co.uk/api/amz?q=${encodeURIComponent(k.slice(2))}`, { ...UA, signal: AbortSignal.timeout(20000) }).then((r) => r.json());
    if (/paused|rate/.test(j.error || "")) { console.log("stopping:", j.error); break; }
    // A cached search answer can be up to a day old: never let it overwrite a price fetched later.
    const newer = out[k] && out[k].at && j.at && out[k].at > j.at;
    if (j.ok && j.price != null && !newer) { record(k, j, "", true); delete tried[k]; }
    else { tried[k] = today(); if (!j.ok) fail++; }
  } catch (e) { fail++; }
  if (n % 100 === 0) save();
  await wait(1200);
}
// Step 3 (1 Jan): the deal harvest. Once a day per search, oldest first: what is on sale now in every category and for every "-deals-uk" guide.
{
  const terms = JSON.parse(fs.readFileSync("data/harvest.json", "utf8")), log = fs.existsSync("data/harvest-log.json") ? JSON.parse(fs.readFileSync("data/harvest-log.json", "utf8")) : {};
  const MAX_CALLS = Number(process.env.MAX_HARVEST ?? 900), CAP = terms.cap || 6000, skip = new RegExp(terms.skip, "i");
  const jobs = terms.terms.flatMap((t) => Array.from({ length: t.pages }, (_, i) => ({ q: t.q, page: i + 1, id: `${t.q}|${i + 1}` }))).filter((x) => (log[x.id] || "") !== today()).sort((a, b) => (log[a.id] || "").localeCompare(log[b.id] || "") || a.page - b.page);
  let have = Object.values(out).filter((v) => v && v.hv).length, calls = 0, added = 0, seenN = 0, empty = new Set(), bad = 0;
  for (const x of jobs) {
    if (stopped || calls >= MAX_CALLS || Date.now() > deadline) break;
    if (empty.has(x.q)) { log[x.id] = today(); continue; }
    let j = null; calls++;
    try { j = await fetch(`https://snappedupdeals.co.uk/api/amz?deals=${encodeURIComponent(x.q)}&page=${x.page}`, { ...UA, signal: AbortSignal.timeout(20000) }).then((r) => r.json()); } catch { j = null; }
    if (!j || !j.ok) { if (calls < 4 || bad < 3) console.log("harvest:", x.id, (j && j.error) || "no answer"); if (++bad >= 6) { console.log("harvest stopped after 6 failures in a row"); break; } await wait(/paused|429/.test((j && j.error) || "") ? 65000 : 4000); continue; }
    bad = 0; log[x.id] = today(); if ((j.items || []).length < 10) empty.add(x.q);
    for (const it of j.items || []) {
      if (!it.asin || !(it.price >= 8) || !(it.was > it.price) || !(it.off >= 10) || it.off > 70 || skip.test(it.title || "") || /amazon\s*(resale|warehouse)/i.test(it.seller || "")) continue;
      const k = "asin=" + it.asin, was = out[k]; seenN++;
      if (!was && have >= CAP) continue;
      record(k, it, it.asin, false); if (!was) { added++; have++; } if (!was || was.hv) out[k].hv = today();
    }
    if (calls % 50 === 0) save();
    await wait(1200);
  }
  fs.writeFileSync("data/harvest-log.json", JSON.stringify(log));
  console.log(`harvest: ${calls} calls of ${jobs.length} due, ${seenN} sale items seen, ${added} new, ${have} held`);
}
fs.writeFileSync("data/search-tried.json", JSON.stringify(Object.fromEntries(Object.entries(tried).filter(([k]) => keys.has(k)))));
console.log(`searches ${n} of ${qs.length} due`);
save();
console.log(`keys ${keys.size}, ok ${ok}, failed ${fail}`);
if (ok === 0) process.exit(1);
