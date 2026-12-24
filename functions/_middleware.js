// Permanent redirect www.snappedupdeals.co.uk → snappedupdeals.co.uk (same path and query).
// Added 22 Nov 2026: Web Analytics showed visits split across both hosts with no redirect.
// 23 Dec 2026: ChatGPT still opens old /price/ URLs for products that changed name or dropped out of the bot. Send a dead one to the
// same product (by ASIN), else the closest product name, else the price tracker. Runs only when the page is missing.
export async function onRequest(context) {
  const url = new URL(context.request.url);
  if (url.hostname === "www.snappedupdeals.co.uk") {
    url.hostname = "snappedupdeals.co.uk";
    return Response.redirect(url.toString(), 301);
  }
  // 24 Dec 2026: crawlers that run our scripts called /api/ 408 times in a day (robots.txt already disallows it) and used up the
  // Amazon allowance that real visitors and the price bot need. The prices are in the page HTML, so they lose nothing.
  if (url.pathname.startsWith("/api/") && /bot\b|crawler|spider|meta-external|facebookexternal|baidu|epochal|bytespider|gptbot|chatgpt-user|perplexity|claude|ccbot/i.test(context.request.headers.get("user-agent") || "")) {
    return new Response("Not for crawlers: prices are in the page HTML.", { status: 403, headers: { "X-Robots-Tag": "noindex" } });
  }
  const res = await context.next();
  if (res.status !== 404 || !url.pathname.startsWith("/price/")) return res;
  try {
    const slugs = await (await context.env.ASSETS.fetch(new URL("/price-slugs.json", url))).json();
    const to = closest(url.pathname.replace(/^\/price\/|\/+$/g, "").toLowerCase(), slugs);
    return Response.redirect(new URL((to ? `/price/${to}/` : "/prices/") + url.search, url).toString(), 302);
  } catch { return res; }
}
export function closest(slug, slugs) {
  const asin = (slug.match(/b0[a-z0-9]{8}$/) || [])[0];
  const same = asin && slugs.find((s) => s.endsWith(asin));
  if (same) return same;
  const w = slug.replace(/-?b0[a-z0-9]{8}$/, "").split("-").filter(Boolean);
  let best = null, n = 0;
  for (const s of slugs) { const v = s.split("-"); let i = 0; while (i < w.length && v[i] === w[i]) i++; if (i > n) { n = i; best = s; } }
  return n > 1 && n >= Math.min(w.length, Math.max(3, Math.ceil(w.length / 2))) ? best : null; // at least half the name (min 3 words) must match, so a LEGO Porsche never lands on a LEGO BMW
}
