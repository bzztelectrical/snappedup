"""Growth run 9 Dec 2026: expired Black Friday / Cyber Monday copy on evergreen gift and product guides.
Titles and descriptions still said "at Black Friday prices" ten days after the sale ended (Google shows those
words in the snippet), and several intros told readers to "wait for Black Friday". Cards are re-checked every
morning, so the copy now says that instead. Black Friday guides themselves (slug has black-friday) are untouched.
"""
import json, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GENERIC = [
    (r"\b(?:at|with) (?:today's )?(?:UK )?(?:Amazon's )?(?:Black Friday|Cyber Monday)(?: weekend)? prices", "with prices checked daily"),
    (r"\bat today's UK Cyber Monday weekend prices", "with prices checked daily"),
    (r"10 Black Friday bargains", "10 bargains, prices checked daily"),
    (r"(deals|offers) this Black Friday( weekend)?", r"\1 for Christmas"),
    (r", with prices checked on Cyber Monday 2026", ", with prices checked daily"),
    (r"checked at Amazon on Cyber Monday", "checked at Amazon daily"),
    (r" See also \[every Black Friday 2026 guide\]\(/black-friday/\) and our", " See also our"),
    (r", \[every Black Friday 2026 guide\]\(/black-friday/\) and our", " and our"),
    (r" and \[every Black Friday 2026 guide\]\(/black-friday/\)", ""),
    (r" ?(?:Black Friday prices usually run|They usually last) to Cyber Monday \(30 November\)\.", ""),
    (r" ?Amazon's Black Friday Week runs to 30 November and some prices need Prime\.", ""),
    (r" ?Amazon's Black Friday Week ends on Cyber Monday, 30 November, so these prices may not last past then\.", ""),
    (r"Prices can change quickly during Black Friday Week", "Prices change quickly in December"),
    (r"Prices are changing daily until Cyber Monday \(30 November\)", "Prices change daily in December"),
    (r", which (?:runs to 30 November|ends on Cyber Monday \(30 November\))", ""),
    (r" \(to 30 November\)| \(19–30 November\)", ""),
]
# A sentence about when prices were first published, made honest about the daily re-check.
NOTE = " Amazon cards are re-checked every morning and show today's price if it has changed."
PUB = re.compile(r"(Every price below (?:was|is|comes)[^.\n]*?(?:Black Friday|Cyber Monday)[^.\n]*\.)")
SPECIFIC = {
    "treadmill-deals-uk": [("Unless you need one today, wait for Black Friday on 27 November or the January sales.", "Unless you need one today, the January sales are the next likely time for a bigger drop.")],
    "airpods-pro-deals-uk": [("If you can wait, Amazon's Black Friday Week (19 to 30 November) is the most likely time for a drop back towards £175 to £189.", "If you can wait, the Boxing Day and January sales are the next likely times for a drop.")],
    "kindle-vs-kindle-paperwhite": [(" Black Friday is on 27 November, so we'll update this page as prices change.", ""), ("Audible's Black Friday offer is", "Audible's current offer (to 17 December) is")],
    "prime-video-free-trial-uk": [("Start it today (25 November) and it runs to about 25 December, so it covers Black Friday, Cyber Monday, your Christmas deliveries and most of December's new releases.", "Start it today and the 30 days cover your Christmas deliveries, Christmas viewing and the Boxing Day sales.")],
    "prime-student-uk": [("six free months take you through Black Friday Week (to 30 November), Christmas and the January sales.", "six free months take you through Christmas, the January sales and beyond."), ("six free months take you through Black Friday Week, Christmas and the January sales.", "six free months take you through Christmas, the January sales and beyond."), (" Plus the best Black Friday buys for students.", " Plus the best Amazon buys for students.")],
    "samsung-galaxy-tab-deals-uk": [("this Black Friday weekend", "for Christmas")],
    "stocking-fillers-under-5": [("You don't need to wait for Black Friday for these.", "These are cheap all year, so there's no sale to wait for.")],
    "christmas-gifts-under-30-uk": [("Christmas gifts under £30 UK 2026: 10 Black Friday bargains", "Christmas gifts under £30 UK 2026: 10 bargains, prices checked daily")],
    "lego-gifts-for-adults-uk": [("12 gift ideas at Cyber Monday prices", "12 gift ideas, prices checked daily")],
    "christmas-gifts-for-mum-2026": [("11 ideas at Black Friday prices", "11 ideas, prices checked daily")],
    "oled-tv-deals-uk": [],
    "bean-to-cup-coffee-machine-deals-uk": [],
}
n_pages = n_sub = 0
for f in sorted(os.listdir(os.path.join(ROOT, "content/posts"))):
    fp = os.path.join(ROOT, "content/posts", f)
    p = json.load(open(fp))
    if p.get("type") != "guide" or "black-friday" in p["slug"] or "cyber-monday" in p["slug"]:
        continue
    before = json.dumps(p, ensure_ascii=False)
    for fld in ["title", "seoTitle", "description", "intro"]:
        s = p.get(fld)
        if not isinstance(s, str):
            continue
        for a, b in SPECIFIC.get(p["slug"], []):
            s = s.replace(a, b)
        for a, b in GENERIC:
            s = re.sub(a, b, s)
        if fld == "intro" and NOTE.strip() not in s:
            s = PUB.sub(lambda m: m.group(1) + NOTE, s, count=1)
        p[fld] = s
    after = json.dumps(p, ensure_ascii=False)
    if after != before:
        n_pages += 1
        open(fp, "w").write(json.dumps(p, ensure_ascii=False, indent=2))
print(f"fixed expired Black Friday copy on {n_pages} guides")
