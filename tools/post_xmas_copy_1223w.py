# Weekly growth run 23 Dec: copy that turns false on 26 Dec, on all-year pages (slugs without christmas/stocking/
# secret-santa/advent/hamper/last-minute: those get the "Christmas has been and gone" notice instead).
# Uses the {{until:2026-12-25|now|after}} token, so nothing changes on the pages before Boxing Day (WINNER FREEZE:
# no visible change before the 24-25 Dec reading). "this Christmas" -> "right now"; sentences and FAQs about
# arriving/delivery before Christmas disappear after the 25th. Idempotent.
import json, glob, re
SKIP = re.compile(r"christmas|stocking|secret-santa|advent|hamper|last-minute|boxing-day|black-friday-2026-live")
PH = re.compile(r"before Christmas|in time for Christmas|Christmas deliver|for Christmas Day|by Christmas\b|arrive for Christmas", re.I)
U = lambda a, b="": "{{until:2026-12-25|" + a + "|" + b + "}}"
def sents(par):
    if par.startswith(("#", "-", "*", "1.")) or "{{" in par or "|" in par or "](/" in par or not PH.search(par): return par
    parts = re.split(r"(?<=[.!?])\s+(?=[A-Z*\[])", par)
    out = [U(s) if PH.search(s) and "](/" not in s else s for s in parts]
    if all(o.startswith("{{until") for o in out): return U(par)
    return " ".join(out)
def fix(text):
    if not text or "{{until:2026-12-25|" in text: return text, 0
    t = re.sub(r"\bthis Christmas\b(?![^{]*\}\})", "{{until:2026-12-25|this Christmas|right now}}", text)
    # FAQ blocks whose question is about Christmas delivery
    blocks = re.split(r"(?m)^(?=### )", t); nb = []
    for b in blocks:
        head = b.split("\n", 1)[0]
        paras = b.split("\n\n")
        if head.startswith("### ") and PH.search(head) and len(paras) >= 2 and not any(c in "".join(paras[:2]) for c in "|}") and "](/" not in paras[1]:
            rest = "\n\n".join(paras[2:])  # links/see-also after the answer stay
            nb.append(U(paras[0] + "\n\n" + paras[1].rstrip("\n")) + ("\n\n" + rest if rest.strip() else "\n\n"))
        else: nb.append("\n\n".join(sents(x) for x in b.split("\n\n")))
    t = "".join(nb)
    return t, int(t != text)
n = pages = 0
for f in glob.glob("content/posts/*.json"):
    raw = open(f).read(); p = json.loads(raw)
    if p.get("type") != "guide" or p.get("archived") or SKIP.search(p.get("slug", "")): continue
    c = 0
    for k in ("intro", "body"):
        if isinstance(p.get(k), str): p[k], x = fix(p[k]); c += x
    for d in p.get("deals") or []:
        if isinstance(d.get("note"), str): d["note"], x = fix(d["note"]); c += x
    if c:
        pages += 1; n += c
        open(f, "w").write(json.dumps(p, ensure_ascii=False, indent=2 if raw.startswith("{\n  ") else None) + ("\n" if raw.endswith("\n") else ""))
print(f"post-Christmas copy: {n} fields on {pages} pages")
