# 16 Dec growth run: November sale copy still live on gift and deal guides, plus Audible offer copy that takes itself
# down after 17 Dec ({{until:DATE|before|after}}). Sentence-level; re-runnable.
import json, re, glob, sys
SKIP = {'black-friday-2026-live-deals-uk','prices-after-black-friday-2026-uk','when-is-black-friday-2026-uk','when-is-cyber-monday-2026-uk','argos-black-friday-2026','boots-black-friday-2026','currys-black-friday-2026','very-black-friday-2026','hamleys-black-friday-2026','edifier-black-friday-deals-2026-uk','amazon-black-friday-2026-uk','mattress-black-friday-deals-2026','smeg-black-friday-deals-2026','broadband-black-friday-deals-2026','sim-only-black-friday-deals-2026','boxing-day-sales-2026-uk','amazon-boxing-day-sale-2026','january-sales-2027-uk','audible-free-trial-deals-uk','christmas-hampers-2026','ipad-deals-uk'}
BD = "[Boxing Day sales guide](/guides/boxing-day-sales-2026-uk/)"
DROP = [r"Black Friday Week (runs|ends|ran|\(19|prices are usually|sale)", r"(until|through|to|through to|running to|around|lasts? until|on) (Cyber Monday|\*?\*?30 November)", r"^These prices come from Amazon's Black", r"Black Friday prices (need|are for|can change|that were still)", r"^Check dates in our \[when is", r"^Most (big-name|other) .*Cyber Monday", r"^Every price on this page was published on", r"Cyber Monday (prices|beauty deals|sale)", r"^Kindle offers on Amazon usually end", r"30 November Cyber Monday prices", r"^Prices on cookware .*Black Friday", r"^Black Friday Week, which runs", r"^These prices are from PriceSpy", r"Several are at their lowest recorded prices this Black", r"^Most toy prices hold", r"^Amazon tends to (hold|keep)", r"^Amazon usually keeps Black", r"and go back up|usually go back up in early December", r"this weekend, with e\.l\.f", r"^Tomorrow|from tomorrow", r"^Some offers end soon after Cyber", r"^It's been £199 in past sales, so it could drop by", r"^Black Friday Week makes that easier", r"^Many of the Amazon prices above also need Prime during"]
INTRO = [r"^(Every|All) prices? below (comes?|was|were)", r"^Prices are from TechRadar's UK Black Friday", r"^Speaker and headphone prices below", r"^The deals below are Amazon UK Black Friday", r"^Device prices below are Amazon UK's Black", r"^All prices below"]
LIVE = "Amazon prices are re-checked every morning (last check {{checked}}); any price we couldn't re-check is dated on its card."
QMAP = [(r"### Will (these|these gifts|they|prices) (be cheaper|drop) on (Cyber Monday|Black Friday)\?", "### Will these gifts be cheaper in the Boxing Day sales?", "Some will, but Boxing Day is too late for a Christmas present. Buy gifts now and keep anything for yourself until 26 December; our " + BD + " lists the prices to beat.")]
n = 0; touched = []
for f in sorted(glob.glob("content/posts/guide-*.json")):
    raw = open(f).read(); p = json.loads(raw); s = p["slug"]
    if s in SKIP: continue
    old = p.get("updated", p["date"]) < "2026-12-03"
    before = (p.get("intro"), p.get("body"), p.get("description"))
    for k in ("intro", "body"):
        out = []
        for para in (p.get(k) or "").split("\n"):
            sents = re.split(r"(?<=[.!?])\s+(?=[A-Z*\[£])", para); keep = []
            for t in sents:
                if old:
                    if k == "intro" and any(re.search(x, t) for x in INTRO):
                        tail = "**" if t.rstrip().endswith("**") and t.count("**") % 2 else ""
                        keep.append(LIVE + tail); continue
                    if not para.startswith(("#", "- ", ">")) and any(re.search(x, t) for x in DROP) and t.count("**") % 2 == 0: n += 1; continue
                # links and labels
                t = re.sub(r"\[([^\]]*?) ?Black Friday( 2026)? (deals|guide|deals guide|deals 2026)\]", lambda m: "[" + (m.group(1) + " " + ("deals guide" if "guide" in m.group(3) else "deals")).strip() + "]", t)
                t = re.sub(r"\[(Kindle|AirPods|LEGO|Lego) Black Friday ", r"[\1 ", t)
                t = re.sub(r",? and \[every deals guide\]\(/black-friday/\)|\[every (Black Friday 2026 guide|deals guide)\]\(/black-friday/\)", lambda m: (" and our " if m.group(0).lstrip(", ").startswith("and") else "our ") + BD, t)
                t = re.sub(r"our our ", "our ", t)
                t = t.replace("Audible's Black Friday offer", "Audible's offer")
                if re.search(r"audible", t, re.I) and re.search(r"17 December|99p|£0\.99", t) and "{{until" not in t and s not in ("audible-vs-kindle-unlimited-uk",) and not re.search(r"[|}]", t) and not para.startswith(("#", "- ", ">")) and t.count("**") % 2 == 0:
                    t = "{{until:2026-12-17|" + t + "|New Audible members can usually get a 30-day free trial: [how it works](/guides/audible-free-trial-deals-uk/).}}"
                keep.append(t)
            out.append(" ".join(keep))
        txt = "\n".join(out)
        for q, nq, na in QMAP: txt = re.sub(q + r"\n+[^\n#]*", lambda m: nq + "\n\n" + na, txt)
        txt = re.sub(r"(?m)^### [^\n]+\?\n+(?=#|\Z)", "", txt)           # question left with no answer
        txt = re.sub(r"(?m)^## [^\n]+\n+(?=## |\Z)", "", txt)             # heading left with no text
        p[k] = re.sub(r"\n{3,}", "\n\n", txt).strip()
    if before != (p.get("intro"), p.get("body"), p.get("description")):
        json.dump(p, open(f, "w"), indent=2, ensure_ascii=False); touched.append(s)
print(len(touched), "guides changed,", n, "stale sentences removed")
