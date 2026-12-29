// 29 Dec 2026: /t/<guide>-d<MMDDHH>/ → the guide itself. llms.txt lists each category guide at an address that changes with every price check,
// so an AI that saved an older copy fetches today's prices. Same page for everyone, nothing hidden: it just redirects.
export async function onRequest({ params, request }) {
  const s = String(params.slug || "").toLowerCase().replace(/-d\d{4,8}$/, "");
  if (!/^[a-z0-9-]{3,90}$/.test(s)) return new Response("Not found", { status: 404 });
  const r = Response.redirect(new URL(`/guides/${s}/`, request.url).toString(), 302), h = new Headers(r.headers);
  h.set("X-Robots-Tag", "noindex"); h.set("Cache-Control", "no-store");
  return new Response(null, { status: 302, headers: h });
}
