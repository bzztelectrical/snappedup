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
    if (!q) q = String(d.name || "").replace(/\([^)]*\)/g, " ");
    q = q.replace(/[+]/g, " ").replace(/\s+/g, " ").trim();
    if (q) keys.add("q=" + q);
  }
}
// 7 Dec: plus the extra product list in data/track.json (feeds the /price/ pages).
try { for (const q of JSON.parse(fs.readFileSync("data/track.json", "utf8")).queries || []) keys.add("q=" + q); } catch {}
const out = fs.existsSync("data/amz-prices.json") ? JSON.parse(fs.readFileSync("data/amz-prices.json", "utf8")) : {};
let ok = 0, fail = 0;
for (const k of [...keys].sort()) {
  const i = k.indexOf("="), t = k.slice(0, i), v = k.slice(i + 1);
  try {
    const r = await fetch(`https://snappedupdeals.co.uk/api/amz?${t}=${encodeURIComponent(v)}`, { headers: { "User-Agent": "Mozilla/5.0 (SnappedUp price refresh)" } });
    const j = await r.json();
    if (j.ok && j.price != null) {
      // 6 Dec: keep a 30-day price history per product so the site can publish genuine daily price drops.
      const day = new Date().toISOString().slice(0, 10);
      const h = ((out[k] && out[k].h) || []).filter((x) => x[0] !== day);
      h.push([day, j.price]);
      out[k] = { p: j.price, at: j.at, title: String(j.title || "").slice(0, 80), img: j.img || (out[k] && out[k].img) || undefined, asin: j.asin || (out[k] && out[k].asin) || undefined, h: h.slice(-30) };
      ok++;
    }
    else { fail++; if (/paused|rate/.test(j.error || "")) { console.log("stopping:", j.error); break; } }
  } catch (e) { fail++; }
  await new Promise((r) => setTimeout(r, 1200));
}
fs.mkdirSync("data", { recursive: true });
fs.writeFileSync("data/amz-prices.json", JSON.stringify(out, null, 0));
console.log(`keys ${keys.size}, ok ${ok}, failed ${fail}`);
if (ok === 0) process.exit(1);
