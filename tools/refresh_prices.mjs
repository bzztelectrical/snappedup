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
const save = () => { fs.mkdirSync("data", { recursive: true }); fs.writeFileSync("data/amz-prices.json", JSON.stringify(out, null, 0)); };
const last = (k) => { const h = out[k] && out[k].h; return h && h.length ? h[h.length - 1][0] : ""; };
const order = [...keys].sort((a, b) => last(a).localeCompare(last(b)) || a.localeCompare(b));
let n = 0, saved = 0;
for (const k of order) {
  if (Date.now() > deadline) { console.log("time budget reached after", n, "keys"); break; }
  n++;
  const i = k.indexOf("="), t = k.slice(0, i), v = k.slice(i + 1);
  try {
    const r = await fetch(`https://snappedupdeals.co.uk/api/amz?${t}=${encodeURIComponent(v)}`, { headers: { "User-Agent": "Mozilla/5.0 (SnappedUp price refresh)" }, signal: AbortSignal.timeout(20000) });
    const j = await r.json();
    if (j.ok && j.price != null) {
      // 6 Dec: keep a 30-day price history per product so the site can publish genuine daily price drops.
      const day = new Date().toISOString().slice(0, 10);
      const h = ((out[k] && out[k].h) || []).filter((x) => x[0] !== day);
      // 16 Dec: each day's price carries its product ID, so a search key whose top result changes never mixes two products.
      h.push([day, j.price, j.asin || (t === "asin" ? v : "")]);
      out[k] = { p: j.price, at: j.at, title: String(j.title || "").slice(0, 80), img: j.img || (out[k] && out[k].img) || undefined, asin: j.asin || (out[k] && out[k].asin) || undefined, h: h.slice(-30) };
      ok++;
    }
    else { fail++; if (/paused|rate/.test(j.error || "")) { console.log("stopping:", j.error); break; } }
  } catch (e) { fail++; }
  if (ok - saved >= 100) { save(); saved = ok; }
  await new Promise((r) => setTimeout(r, 1200));
}
save();
console.log(`keys ${keys.size}, ok ${ok}, failed ${fail}`);
if (ok === 0) process.exit(1);
