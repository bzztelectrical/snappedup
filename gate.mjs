// The gate. Runs at the end of every build, including on Cloudflare: if a rule breaks, the build fails and the last good site stays up.
// Limits live in data/locks.json. Loosening one before its date needs the owner's yes, quoted in "why". The daily audit checks that file's history.
import fs from "node:fs"; import path from "node:path";
export function gate(ROOT, OUT, flags) {
  const L = JSON.parse(fs.readFileSync(path.join(ROOT, "data/locks.json"), "utf8")), today = new Date().toISOString().slice(0, 10), bad = [], n = { guides: 0, answer: 0, own: 0, amazon: 0, untagged: 0, history: 0, price: 0, priced: 0 }, where = {};
  const hist = /lowest (?:price )?(?:we['’]ve|we have) (?:tracked|recorded|seen)|(?:free|our) price history|price alerts?\b|we track(?:ed)? (?:amazon|the|every|its) ?prices?|was £[\d.,]+ earlier this (?:week|month)/i;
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
  const posts = fs.readdirSync(path.join(ROOT, "content/posts")).filter((f) => /^guide-/.test(f)).length;
  const on = (k) => L[k] && (!L[k].until || today < L[k].until);
  if (on("ownLinks") && (!flags.ownLinks || n.own < L.ownLinks.min || n.amazon > L.ownLinks.maxAmazon)) bad.push(`ownLinks: product links must point at our own pages until ${L.ownLinks.until} (own ${n.own}, straight to Amazon ${n.amazon})`);
  if (on("pageFreeze")) { const max = L.pageFreeze.guides + Math.max(0, Math.round((Date.parse(today) - Date.parse(L.pageFreeze.from)) / 864e5)) * L.pageFreeze.perDay; if (posts > max) bad.push(`pageFreeze: ${posts} guides, at most ${max} until ${L.pageFreeze.until}`); }
  if (on("answers") && n.answer < L.answers.min) bad.push(`answers: only ${n.answer} guides still have their opening answer (at least ${L.answers.min})`);
  if (on("untagged") && n.untagged > L.untagged.max) bad.push(`untagged: ${n.untagged} Amazon links without our tag`);
  if (on("history") && n.history > L.history.max) bad.push(`history: ${n.history} guides mention price history or tracking (at most ${L.history.max})`);
  if (on("pricePages") && n.price < L.pricePages.min) bad.push(`pricePages: ${n.price} product pages, expected ${L.pricePages.min}+ (is the price file damaged?)`);
  console.log("gate", JSON.stringify(n));
  if (bad.length) { console.error("\nGATE FAILED, not publishing:\n- " + bad.join("\n- ") + "\n" + JSON.stringify(where).slice(0, 1500)); process.exit(1); }
}
