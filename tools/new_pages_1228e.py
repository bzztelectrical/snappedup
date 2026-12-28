# 28 Dec 2026 evening run: 5 hand-built "<model> deals UK" pages for high-paying beauty and home models the family generator
# can't group (each compares the model with its nearest rivals, PAGE RULE 28 Dec). Prices: data/amz-prices.json dated 27-28 Dec only
# (asserted). No browser this run, so no /api/amz.
# Left out: Philips Lumea 9900 Pro £719.99 (no price history before 23 Dec, can't check it's plausible); Galaxy Z Flip 8 / Fold 8
# (listing titles look like resellers, and phones pay 3%); Fire TV Soundbar (no Amazon price since 23 Dec: switched by stock token).
import json, re, os
D = json.load(open("data/amz-prices.json"))
BY = {}
for v in D.values():
    a = v.get("asin")
    if a and v.get("p") and (a not in BY or v["at"] > BY[a]["at"]): BY[a] = v
def price(a):
    v = BY[a]; assert v["at"][:10] >= "2026-12-27", (a, v["at"]); assert not re.search(r"renewed|refurb|\(Re\b", v["title"], re.I), a
    return v["p"]
TODAY = "2026-12-28"
NOTE = "Amazon price refreshed every morning."
A = lambda a: f"https://www.amazon.co.uk/dp/{a}"
P = lambda a: "{{p:" + a + "}}"
R = lambda a: "{{range:" + a + "}}"
NEW = []
def page(slug, model, lead, short, picks, table, faqs, see, tags):
    assert not os.path.exists(f"content/posts/guide-{slug}.json"), slug
    ds = [{"name": n, "retailer": "Amazon", "price": price(a), "url": A(a), "verdict": v, "verdictLevel": l, "note": f"{note} {NOTE}"} for (n, a, v, l, note) in picks]
    buy = "\n".join(f"- **{v}:** {n} ({P(a)}). {note}" for (n, a, v, l, note) in picks)
    tab = "| Model | Today on Amazon | Our daily checks | Best for |\n|---|---|---|---|\n" + "\n".join(f"| {n} | {P(a)} | {R(a)} | {b} |" for n, a, b in table)
    body = (f"## Which {model} to buy\n\n{buy}\n\n## How they compare\n\n{tab}\n\n" + "\n\n".join(f"### {q}\n\n{x}" for q, x in faqs)
            + "\n\nSee also: " + ", ".join(f"[{t}](/guides/{s}/)" for t, s in see) + ".")
    p = {"type": "guide", "date": TODAY, "updated": TODAY, "slug": slug, "tags": list(tags),
         "title": f"{model} deals UK: today's cheapest prices",
         "seoTitle": f"{model} Deals UK: Cheapest Price Today {P(lead)} (Checked {{{{checked}}}})",
         "description": f"{model} deals in the UK: today's Amazon price for every version, how it compares with its nearest rivals, and whether to buy now or wait. Checked every morning.",
         "intro": f"**Short answer (checked {{{{checked}}}}): {short}**\n\nAmazon prices on each card refresh every morning.", "body": body, "deals": ds}
    json.dump(p, open(f"content/posts/guide-{slug}.json", "w"), indent=2, ensure_ascii=False); NEW.append(slug)
g, o = "great", "good"
WAIT = "Amazon's biggest cuts usually come in the January sales, Prime Day (July) and Black Friday. The table above shows the lowest and highest prices we've recorded for each model, so you can see whether today is a good day."

page("dyson-airstrait-deals-uk", "Dyson Airstrait", "B0HF8HGQGP",
 f"the Dyson Airstrait is {P('B0HF8HGQGP')} on Amazon UK today, and the limited-edition Plum Copper is {P('B0HKY7DK3Y')}. It dries and straightens wet hair with air instead of hot plates. If you want the same wet-to-dry idea for less, the ghd Duet Style is {P('B0BRYP7SWH')}; if you want curls and volume too, the Shark FlexStyle is {P('B0FMRYXSQG')}.",
 [("Dyson Airstrait dryer and straightener", "B0HF8HGQGP", "The Airstrait", g, "Wet to dry in one step, no hot plates."),
  ("Dyson Airstrait, Plum Copper (limited edition)", "B0HKY7DK3Y", "Gift colour", o, "Same tool, different finish: buy whichever is cheaper."),
  ("ghd Duet Style wet to dry straightener", "B0BRYP7SWH", "Cheaper rival", o, "Also straightens from wet; uses heated plates with air."),
  ("Shark FlexStyle 5-in-1 air styler", "B0FMRYXSQG", "Curls as well", o, "Dryer, curlers and brushes rather than a straightener.")],
 [("Dyson Airstrait", "B0HF8HGQGP", "Straight hair from wet, gentlest on hair"),
  ("Dyson Airstrait Plum Copper", "B0HKY7DK3Y", "Same as above, gift finish"),
  ("ghd Duet Style", "B0BRYP7SWH", "Wet-to-dry straightening for less"),
  ("Shark FlexStyle 5-in-1", "B0FMRYXSQG", "Drying, curls and volume")],
 [("Is the Dyson Airstrait worth it?", "It's worth it if you straighten your hair most days and want to skip a separate dry: it goes from wet to straight in one pass with air, so there are no hot plates touching your hair. If you only straighten now and then, a ghd or a cheaper straightener does the job for much less."),
  ("Dyson Airstrait or ghd Duet Style?", f"Both straighten from wet. The Airstrait uses air only and is gentler; the ghd Duet Style ({P('B0BRYP7SWH')}) adds heated plates, gives a sleeker finish on thick hair and costs less today."),
  ("Dyson Airstrait or Airwrap?", "The Airstrait is for straight styles. The Airwrap is for curls, waves and volume. Pick by the style you wear most."),
  ("What's the cheapest Dyson Airstrait in the UK today?", f"On Amazon UK it's {P('B0HF8HGQGP')} (checked {{{{checked}}}}). Buy from Amazon itself, or from Dyson's own store on Amazon, for the two-year Dyson warranty."),
  ("Will the Dyson Airstrait be cheaper soon?", WAIT)],
 [("Dyson Supersonic deals", "dyson-supersonic-deals-uk"), ("Dyson Airwrap deals", "dyson-airwrap-deals-uk"), ("Dyson hair care deals", "dyson-hair-care-deals-uk"), ("hair straightener deals", "hair-straightener-deals-uk"), ("ghd deals", "ghd-deals-uk")], ("beauty",))

page("philips-lumea-deals-uk", "Philips Lumea IPL", "B08WK68Y3V",
 f"the cheapest Philips Lumea on Amazon UK today is the Lumea 7000 at {P('B08WK68Y3V')}. The Lumea 9900 Series is {P('B0DGXNP9ZH')} and the newer Lumea 9000 {P('B0H2DT5TJ9')}. Its closest rival, the Braun Silk-expert Pro 5, is {P('B07N1DGYSC')}. Check your skin and hair colour against the listing first: IPL doesn't work on very dark skin or on blonde, grey or red hair.",
 [("Philips Lumea 7000 Series IPL", "B08WK68Y3V", "Best value", g, "Body and face attachments; the one most people should buy."),
  ("Philips Lumea 9900 Series IPL", "B0DGXNP9ZH", "More attachments", o, "Adds attachments for more areas and a skin sensor."),
  ("Philips Lumea 9000 IPL", "B0H2DT5TJ9", "Newest", o, "Latest model; only worth it if the price gap is small."),
  ("Braun IPL Silk-expert Pro 5", "B07N1DGYSC", "Main rival", o, "Smaller window, very quick on legs.")],
 [("Philips Lumea 7000", "B08WK68Y3V", "Best value"),
  ("Philips Lumea 9900 Series", "B0DGXNP9ZH", "More areas, more attachments"),
  ("Philips Lumea 9000", "B0H2DT5TJ9", "Newest model"),
  ("Braun Silk-expert Pro 5", "B07N1DGYSC", "Rival brand, similar price")],
 [("Which Philips Lumea should I buy?", f"The Lumea 7000 ({P('B08WK68Y3V')}) for most people. Pay for the 9900 or 9000 only if you want the extra attachments for smaller areas and the price gap today is small."),
  ("Philips Lumea or Braun Silk-expert?", "Both are good home IPL devices. Philips includes more attachments for different body areas; Braun's Pro 5 is quick and adjusts its power to your skin automatically. See our Braun vs Philips Lumea guide for the full comparison."),
  ("Does the Philips Lumea work on dark skin?", "IPL is not suitable for very dark skin tones or for light blonde, red, grey or white hair. Each listing has a skin and hair colour chart: check it before you buy."),
  ("Is the Philips Lumea worth it compared with salon laser?", "It costs about the same as a few salon sessions and you keep it, but results take a few months of regular use and need top-ups. Follow the instructions and do a patch test first."),
  ("When is the Philips Lumea cheapest?", WAIT)],
 [("Braun vs Philips Lumea IPL", "braun-vs-philips-lumea-ipl-uk"), ("Braun shavers and IPL deals", "braun-deals-uk"), ("electric shaver deals", "electric-shaver-deals-uk")], ("beauty",))

page("shark-speedstyle-deals-uk", "Shark SpeedStyle", "B0DD4HX69Z",
 f"the Shark SpeedStyle Pro hair dryer is {P('B0DD4HX69Z')} on Amazon UK today, and the SpeedStyle Pro FLEX with the folding handle is {P('B0DD4G1LMS')}. Shark's Glossi 2-in-1 hot tool is {P('B0GJ6LSX8T')}. For comparison, the cheapest Dyson Supersonic (Origin) is {P('B0HD1NWZ79')}.",
 [("Shark SpeedStyle Pro hair dryer", "B0DD4HX69Z", "Cheapest SpeedStyle", g, "Fast dryer with styling attachments."),
  ("Shark SpeedStyle Pro FLEX (folding handle)", "B0DD4G1LMS", "Best for travel", o, "Folds in half; same idea, more compact."),
  ("Shark Glossi 2-in-1 hot tool and air glosser", "B0GJ6LSX8T", "For smoothing", o, "A styling tool, not a main dryer."),
  ("Dyson Supersonic Origin", "B0HD1NWZ79", "The Dyson option", o, "Dyson's cheapest Supersonic.")],
 [("Shark SpeedStyle Pro", "B0DD4HX69Z", "Everyday fast drying"),
  ("Shark SpeedStyle Pro FLEX", "B0DD4G1LMS", "Travel and small drawers"),
  ("Shark Glossi", "B0GJ6LSX8T", "Smoothing and shine"),
  ("Dyson Supersonic Origin", "B0HD1NWZ79", "If you want a Dyson")],
 [("Is the Shark SpeedStyle worth it?", "For most people, yes: it dries fast, comes with styling attachments and costs well under a Dyson. It's heavier and louder than a Supersonic."),
  ("Shark SpeedStyle or Dyson Supersonic?", f"The Supersonic is lighter, quieter and better made, and the Origin model is {P('B0HD1NWZ79')} today. If the gap is more than about £60, the SpeedStyle is the better value."),
  ("SpeedStyle Pro or Pro FLEX?", "Same drying power. The FLEX folds in half for travel and storage; buy it if that matters and the price gap is small."),
  ("Shark SpeedStyle or FlexStyle?", "The SpeedStyle is a hair dryer with attachments. The FlexStyle is an air styler that also curls and smooths. See our Shark FlexStyle deals page."),
  ("Will the Shark SpeedStyle be cheaper soon?", WAIT)],
 [("hair dryer deals", "hair-dryer-deals-uk"), ("Shark FlexStyle deals", "shark-flexstyle-deals-uk"), ("Dyson Supersonic deals", "dyson-supersonic-deals-uk")], ("beauty",))

page("ghd-duet-style-deals-uk", "ghd Duet Style", "B0BRYP7SWH",
 f"the ghd Duet Style wet-to-dry straightener is {P('B0BRYP7SWH')} on Amazon UK today in black and {P('B0BRYPC9XD')} in white. It dries and straightens in one step. If you straighten dry hair, the ghd Chronos is {P('B0CZ6WRH55')} and the Platinum+ {P('B0CFFXF7WB')}; Dyson's air-only Airstrait is {P('B0HF8HGQGP')}.",
 [("ghd Duet Style, black", "B0BRYP7SWH", "The Duet Style", g, "Dries and straightens from wet."),
  ("ghd Duet Style, white", "B0BRYPC9XD", "Other colour", o, "Same tool: buy whichever colour is cheaper today."),
  ("ghd Chronos straightener", "B0CZ6WRH55", "For dry hair", o, "ghd's fastest standard straightener."),
  ("ghd Platinum+ straightener", "B0CFFXF7WB", "Cheaper ghd", o, "Older but still excellent plates."),
  ("Dyson Airstrait", "B0HF8HGQGP", "Air-only rival", o, "No hot plates; gentler, dearer.")],
 [("ghd Duet Style (black)", "B0BRYP7SWH", "Wet to straight in one step"),
  ("ghd Duet Style (white)", "B0BRYPC9XD", "Same, white"),
  ("ghd Chronos", "B0CZ6WRH55", "Straightening dry hair"),
  ("ghd Platinum+", "B0CFFXF7WB", "A ghd for less"),
  ("Dyson Airstrait", "B0HF8HGQGP", "Air only, gentlest")],
 [("Is the ghd Duet Style worth it?", "If you wash and straighten your hair most days, yes: it skips the blow-dry. If you only straighten dry hair, a ghd Chronos or Platinum+ costs less and is just as good."),
  ("ghd Duet Style or Dyson Airstrait?", f"The Duet Style uses heated plates as well as air, so it gives a sleeker finish on thick or curly hair and costs less today ({P('B0BRYP7SWH')} against {P('B0HF8HGQGP')}). The Airstrait uses air only and is gentler."),
  ("ghd Duet Style or ghd Chronos?", "The Chronos is a straightener for dry hair. The Duet Style also dries your hair. Buy the Duet Style only if you want to skip the hair dryer."),
  ("Where is the ghd Duet Style cheapest?", f"On Amazon UK today it's {P('B0BRYP7SWH')} (checked {{{{checked}}}}). Buy from Amazon or ghd's own store on Amazon for the warranty."),
  ("Will the ghd Duet Style be cheaper soon?", WAIT)],
 [("ghd deals", "ghd-deals-uk"), ("ghd Chronos deals", "ghd-chronos-deals-uk"), ("hair straightener deals", "hair-straightener-deals-uk"), ("Dyson Airstrait deals", "dyson-airstrait-deals-uk")], ("beauty",))

page("fire-tv-soundbar-deals-uk", "Amazon Fire TV Soundbar", "B0D1ZSC62P",
 f"the Fire TV Soundbar Plus is {P('B0D1ZSC62P')} on Amazon UK today. {{{{below:B0CWVZRMCX:9999|The smaller Fire TV Soundbar is {P('B0CWVZRMCX')}.|The smaller Fire TV Soundbar has no Amazon price today (out of stock), so the Plus is the one to buy.}}}} For a bigger step up, the Sony HT-S2000 with Dolby Atmos is {P('B0C4Q3CQ23')} and the JBL Bar 300 MK2 {P('B0FDKS3XHH')}.",
 [("Amazon Fire TV Soundbar Plus (3.1, Dolby Atmos)", "B0D1ZSC62P", "The one to buy", g, "Centre channel for clearer speech, Dolby Atmos."),
  ("Sony HT-S2000 3.1 soundbar", "B0C4Q3CQ23", "Step up", o, "Compact, Dolby Atmos, Sony sound."),
  ("JBL Bar 300 MK2 5.0 soundbar", "B0FDKS3XHH", "Biggest sound", o, "Five channels, Dolby Atmos.")],
 [("Fire TV Soundbar Plus", "B0D1ZSC62P", "Fire TV homes, clearer dialogue"),
  ("Fire TV Soundbar", "B0CWVZRMCX", "Smaller rooms, smallest budget"),
  ("Sony HT-S2000", "B0C4Q3CQ23", "Better sound, still compact"),
  ("JBL Bar 300 MK2", "B0FDKS3XHH", "Bigger rooms and films")],
 [("Is the Fire TV Soundbar Plus worth it?", "Yes if you mainly want clearer speech and fuller sound than your TV's speakers: it has a centre channel and Dolby Atmos, and it's set up with one HDMI cable. It doesn't need a Fire TV, but works best with one."),
  ("Fire TV Soundbar or Soundbar Plus?", "The basic Soundbar is a 2.0 bar for small rooms. The Plus adds a centre channel, so voices are clearer, and Dolby Atmos. If the basic one is out of stock or the gap is small, buy the Plus."),
  ("Fire TV Soundbar Plus or Sony HT-S2000?", f"The Sony sounds richer and has better build quality; the Fire TV Soundbar Plus is cheaper ({P('B0D1ZSC62P')} against {P('B0C4Q3CQ23')} today) and the easiest to set up with a Fire TV."),
  ("Does the Fire TV Soundbar work with any TV?", "Yes: it connects to any TV with HDMI ARC or an optical port, and the TV remote can control the volume."),
  ("Will the Fire TV Soundbar be cheaper soon?", "Amazon cuts its own devices hardest on Prime Day (July) and Black Friday. " + WAIT.split(". ", 1)[1])],
 [("soundbar deals", "soundbar-deals-uk"), ("Fire TV Stick deals", "fire-tv-stick-deals-uk"), ("Sony headphones deals", "sony-headphones-deals-uk")], ("tech",))

# Link each new page from its parent guides (append to the last See also line).
PARENT = {"dyson-airstrait-deals-uk": ["dyson-hair-care-deals-uk", "dyson-airwrap-deals-uk", "hair-straightener-deals-uk"],
          "philips-lumea-deals-uk": ["braun-vs-philips-lumea-ipl-uk"],
          "shark-speedstyle-deals-uk": ["hair-dryer-deals-uk", "shark-flexstyle-deals-uk", "dyson-supersonic-deals-uk"],
          "ghd-duet-style-deals-uk": ["hair-straightener-deals-uk", "ghd-chronos-deals-uk"],
          "fire-tv-soundbar-deals-uk": ["soundbar-deals-uk"]}
NAMES = {"dyson-airstrait-deals-uk": "Dyson Airstrait deals", "philips-lumea-deals-uk": "Philips Lumea deals", "shark-speedstyle-deals-uk": "Shark SpeedStyle deals",
         "ghd-duet-style-deals-uk": "ghd Duet Style deals", "fire-tv-soundbar-deals-uk": "Fire TV Soundbar deals"}
n = 0
for s, parents in PARENT.items():
    for h in parents:
        f = f"content/posts/guide-{h}.json"
        if not os.path.exists(f): continue
        p = json.load(open(f))
        if p.get("generated") == "model_pages" or f"/guides/{s}/" in p.get("body", ""): continue
        b = p["body"]; link = f"[{NAMES[s]}](/guides/{s}/)"
        m = list(re.finditer(r"See also: (.*)$", b, re.M))
        if m:
            x = m[-1]; line = x.group(1).rstrip()
            b = b[:x.start(1)] + (line[:-1] if line.endswith(".") else line) + f", {link}." + b[x.end(1):]
        else: b = b.rstrip() + f"\n\nSee also: {link}."
        p["body"] = b; json.dump(p, open(f, "w"), indent=2, ensure_ascii=False); n += 1
print(len(NEW), "pages:", " ".join(NEW), "| parent links:", n)
