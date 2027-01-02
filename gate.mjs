// The gate. Runs at the end of every build, including on Cloudflare: if a rule breaks, the build fails and the last good site stays up.
// Limits live in data/locks.json. Loosening one before its date needs the owner's yes, quoted in "why". The daily audit checks that file's history.
import fs from "node:fs"; import path from "node:path";
export function gate(ROOT, OUT, flags) {
  const L = JSON.parse(fs.readFileSync(path.join(ROOT, "data/locks.json"), "utf8")), today = new Date().toISOString().slice(0, 10), bad = [], n = { guides: 0, answer: 0, own: 0, amazon: 0, untagged: 0, history: 0, price: 0, sameName: 0, noPriceOpening: 0 }, where = {}, seenH = new Set();
  const hist = /(?:its|the|their) lowest price (?:yet|so far|ever|on record|it(?:['’]s| has) (?:ever |been|had|sold|gone))|lowest price (?:yet|so far)|lowest price it has|(?:has|have) moved (?:between|from|by about) £|£[\d.,]+ every day since|(?:has|have) been as low as|record low|all-time low|(?:three|six|3|6)[- ]month (?:low|range)|lowest (?:price )?(?:ever|we|since|this (?:month|year|week)|in (?:\w+ )?(?:days|weeks|months))|(?:have|has|had|['’]ve) been (?:about |around |as low as )?£[\d.,]+ (?:this|last|earlier|in|before|at)|price history|price alerts?\b|since the start of the month|was £[\d.,]+ (?:earlier|last week|yesterday)|(?:fell|dropped) (?:from|to) £[\d.,]+ (?:on|in|last)|we track(?:ed)? (?:amazon|the|every|its) ?prices?|PriceSpy|CamelCamelCamel|\bKeepa\b/i;
  for (const d of fs.readdirSync(path.join(OUT, "guides"), { withFileTypes: true })) {
    if (!d.isDirectory()) continue; const f = path.join(OUT, "guides", d.name, "index.html"); if (!fs.existsSync(f)) continue;
    const h = fs.readFileSync(f, "utf8"); n.guides++;
    const t = h.replace(/<(script|style)[\s\S]*?<\/\1>/g, " ").replace(/<[^>]+>/g, "");
    if (/Short answer/i.test(t)) n.answer++;
    if (hist.test(t)) { n.history++; (where.history ||= []).push(d.name); }
    n.own += (h.match(/href="\/price\//g) || []).length; n.amazon += (h.match(/href="https:\/\/www\.amazon\.co\.uk\/dp\//g) || []).length;
    for (const m of h.match(/href="https:\/\/www\.amazon\.co\.uk\/[^"]*"/g) || []) if (!/tag=snappedup-21/.test(m)) { n.untagged++; (where.untagged ||= []).push(d.name + " " + m.slice(6, 90)); }
  }
  for (const d of fs.readdirSync(path.join(OUT, "price"))) { n.price++; }
  for (const s of ["deals", "spotlight", "price"]) if (fs.existsSync(path.join(OUT, s))) for (const d of fs.readdirSync(path.join(OUT, s), { withFileTypes: true })) { const f = path.join(OUT, s, d.name, "index.html"); if (!d.isDirectory() || !fs.existsSync(f)) continue; const h = fs.readFileSync(f, "utf8"); if (hist.test(h.replace(/<(script|style)[\s\S]*?<\/\1>/g, " ").replace(/<[^>]+>/g, ""))) { n.history++; (where.history ||= []).push(s + "/" + d.name); } if (s === "price") { const k = (h.match(/<h1[^>]*>([\s\S]*?)<\/h1>/) || [])[1]; if (k && !/content="noindex/.test(h)) { const q = k.replace(/ (?:deal: \d+% off at Amazon UK today|price UK(?: today)?)$/, ""); if (seenH.has(q)) n.sameName++; seenH.add(q); } } }
  for (const d of fs.readdirSync(path.join(OUT, "guides"))) { const f = path.join(OUT, "guides", d, "index.html"); if (fs.existsSync(f) && /<strong>Short answer(?:(?!<\/p>)[\s\S])*(?:no price today|not priced today)/.test(fs.readFileSync(f, "utf8"))) n.noPriceOpening++; }
  // 2 Jan (audit order 1): no old prices. Ended daily posts and spotlights carry no prices at all; no box or card shows a price "when last checked" or quotes a dated Amazon price.
  n.oldPrice = 0; const lim = new Date(Date.now() - 3 * 864e5).toISOString().slice(0, 10), dated = /when last checked|[Rr]ecord-low|at Amazon (?:when we checked )?on \d{1,2} (?:September|October|November|December)|£[^.]{0,80}\((?:TechRadar|T3|Which\?)[^()]*\d{1,2} (?:September|October|November|December)|£[\d.,]+ at Amazon (?:on|in|during|at) (?:Black Friday|Cyber Monday|Prime)|£[\d.,]+ (?:at|on|during|in) (?:Amazon['’]s )?(?:Black Friday|Cyber Monday|(?:September|October|November|December) 20\d\d)|(?:below|under|above|over|close to|around) (?:its|their|last year['’]s)[^.]{0,25}(?:Black Friday|Cyber Monday|usual) price|(?:good|usual) prices? (?:to aim for|(?:this|last) )|Amazon charged £|(?:about|around) £[\d.,]+ last (?:year|Black Friday|Christmas)|was £[\d.,]+ (?:around|at|on|in) (?:Christmas|Boxing Day|Black Friday)|£[\d.,]+ on (?:Black Friday|Boxing Day|Cyber Monday)|lowest prices? seen|based on last year['’]s (?:Black Friday|sales)|price has been flat/;
  for (const s of ["deals", "spotlight", "guides"]) if (fs.existsSync(path.join(OUT, s))) for (const d of fs.readdirSync(path.join(OUT, s), { withFileTypes: true })) { const f = path.join(OUT, s, d.name, "index.html"); if (!d.isDirectory() || !fs.existsSync(f)) continue; const h = fs.readFileSync(f, "utf8"), body = h.slice(h.indexOf("<article")).replace(/<(script|style)[\s\S]*?<\/\1>/g, " ").replace(/<[^>]+>/g, ""); const other = /^(?:broadband|full-fibre|sim-only|christmas-hampers|cult-beauty|beauty-advent|ps5-stock)/.test(d.name); if ((!other && dated.test(body)) || (s === "deals" && d.name.slice(0, 10) < lim && /class="deal[ "]/.test(h))) { n.oldPrice++; (where.oldPrice ||= []).push(s + "/" + d.name); } }
  const posts = fs.readdirSync(path.join(ROOT, "content/posts")).filter((f) => /^guide-/.test(f)).length;
  const on = (k) => L[k] && (!L[k].until || today < L[k].until);
  if (on("ownLinks") && (!flags.ownLinks || n.own < L.ownLinks.min || n.amazon > L.ownLinks.maxAmazon)) bad.push(`ownLinks: product links must point at our own pages until ${L.ownLinks.until} (own ${n.own}, straight to Amazon ${n.amazon})`);
  if (on("pageFreeze")) { const max = L.pageFreeze.guides + Math.max(0, Math.round((Date.parse(today) - Date.parse(L.pageFreeze.from)) / 864e5)) * L.pageFreeze.perDay; if (posts > max) bad.push(`pageFreeze: ${posts} guides, at most ${max} until ${L.pageFreeze.until}`); }
  if (on("answers") && n.answer < L.answers.min) bad.push(`answers: only ${n.answer} guides still have their opening answer (at least ${L.answers.min})`);
  if (on("untagged") && n.untagged > L.untagged.max) bad.push(`untagged: ${n.untagged} Amazon links without our tag`);
  if (on("history") && n.history > L.history.max) bad.push(`history: ${n.history} guides mention price history or tracking (at most ${L.history.max})`);
  if (on("oldPrice") && n.oldPrice > L.oldPrice.max) bad.push(`oldPrice: ${n.oldPrice} pages quote an old Amazon price`);
  if (on("pricePages") && n.price < L.pricePages.min) bad.push(`pricePages: ${n.price} product pages, expected ${L.pricePages.min}+ (is the price file damaged?)`);
  if (on("openings") && n.noPriceOpening > L.openings.max) bad.push(`openings: ${n.noPriceOpening} guides open with "no price today"`);
  if (on("names") && n.sameName > L.names.max) bad.push(`names: ${n.sameName} product pages share another page's heading`);
  n.files = fs.readdirSync(OUT, { recursive: true, withFileTypes: true }).filter((x) => x.isFile()).length;
  if (on("files") && n.files > L.files.max) bad.push(`files: ${n.files}, Cloudflare's free plan stops at 20,000. Lower "cap" in data/harvest.json`);
  console.log("gate", JSON.stringify(n));
  if (bad.length) { console.error("\nGATE FAILED, not publishing:\n- " + bad.join("\n- ") + "\n" + JSON.stringify(where).slice(0, 1500)); process.exit(1); }
}
