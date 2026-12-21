# 21 Dec 2026 trend pages (owner 10:13: "looking into what's trending… align to that… move rapidly"). Google Trends UK 24h:
# World Darts Championship (Luke Littler, 50K+ related searches) → buying intent "luke littler darts", "dartboard".
# Prices: /api/amz today (21 Dec 10:20). Third-party Raspberry Pi kits were checked and skipped (poor value vs the board alone).
exec(open("tools/_hdr1218b.py").read())
NEW = []
for a, p, t in [("B0HC7QWLS1", 109.95, "Target Darts Luke Littler Fallout Steel Tip 90% Tungsten Darts Set 24g"),
                ("B0D73GMH1T", 55.95, "Target Darts Luke Littler Cabinet Dartboard Set Player Edition"),
                ("B0DSWK74MZ", 45.95, "Mission Darts Horus 97.5% Tungsten Steel Tip Darts"),
                ("B07WQWCWWH", 15.99, "centaur 12 Pack Steel Tip Darts Set with Case"),
                ("B09HR1SV6C", 37.99, "WINMAU Blade 6 Dart Board"),
                ("B003V8AZ8K", 54.33, "Unicorn Dartboard Cabinet Striker Bristle Board"),
                ("B0018D9D4M", 44.99, "WINMAU Printed Black Dartboard Surround"),
                ("B01M09TGGG", 14.99, "Dayak Electronic Dartboard with LED Display")]:
    BY[a] = {"p": p, "at": "2026-12-21T10:20", "title": t, "asin": a}
SEE = [("Gifts for dad", "christmas-gifts-for-dad-2026"), ("Gifts for men", "christmas-gifts-for-men-2026"), ("Boxing Day sales 2026", "boxing-day-sales-2026-uk")]
SEE = [(t, s) for t, s in SEE if __import__("os").path.exists(f"content/posts/guide-{s}.json")] + [("Dartboard deals", "dartboard-deals-uk")]
page("luke-littler-darts-deals-uk", "Luke Littler darts deals UK: today's cheapest prices",
     "Luke Littler Darts Deals UK: Cheapest Price Today {{p:B0HC7QWLS1}} (Checked {{checked}})",
     "Luke Littler darts and dartboard deals in the UK: today's Amazon prices for the Target Littler darts, the Littler cabinet dartboard set and cheaper alternatives. Checked every morning.",
     f"Luke Littler's own Target 'Fallout' 90% tungsten darts are {P('B0HC7QWLS1')} on Amazon UK today. For a full set-up, the Target Luke Littler cabinet dartboard set is {P('B0D73GMH1T')}. On a budget, a 12-dart steel-tip set is {P('B07WQWCWWH')}",
     [("Target Luke Littler Fallout darts (24g, 90% tungsten)", "B0HC7QWLS1", "His signature darts", "good", "Steel tip, 24g."),
      ("Target Luke Littler cabinet dartboard set", "B0D73GMH1T", "Best gift set", "great", "Board, cabinet and darts."),
      ("Mission Horus 97.5% tungsten darts", "B0DSWK74MZ", "Cheaper pro darts", "good", "Steel tip."),
      ("centaur 12-pack steel tip darts with case", "B07WQWCWWH", "Budget pick", "good", "Spare sets for friends."),
      ("Winmau Blade 6 dartboard", "B09HR1SV6C", "The board the pros use", "great", "PDC tournament spec.")],
     [("What darts does Luke Littler use?", "Luke Littler throws Target darts; his signature 'Fallout' range is sold in steel-tip weights (the 24g set is on this page). Check the weight before buying: most adults start at 22-24g."),
      ("Is the Luke Littler dartboard set a good Christmas present?", "Yes, if they don't already have a board: the cabinet set includes the board, a cabinet that protects the wall and a set of darts. Add a surround if the wall matters."),
      ("When is the World Darts Championship final?", "The PDC World Darts Championship at Alexandra Palace runs over Christmas and New Year, with the final in early January."),
      ("Will darts be cheaper in the Boxing Day sale?", SALES)],
     SEE, ("sport", "gifts"))
page("dartboard-deals-uk", "Dartboard deals UK: today's cheapest prices",
     "Dartboard Deals UK: Winmau Blade 6 {{p:B09HR1SV6C}} Today (Checked {{checked}})",
     "Dartboard deals in the UK: today's Amazon prices for the Winmau Blade 6, cabinet sets, surrounds and electronic dartboards. Checked every morning.",
     f"the Winmau Blade 6, the board used at PDC events, is {P('B09HR1SV6C')} on Amazon UK today. For a cabinet set, the Unicorn Striker cabinet is {P('B003V8AZ8K')} and the Target Luke Littler set {P('B0D73GMH1T')}. For kids, an electronic soft-tip board is {P('B01M09TGGG')}",
     [("Winmau Blade 6 dartboard", "B09HR1SV6C", "Best board", "great", "PDC tournament spec."),
      ("Unicorn Striker dartboard cabinet", "B003V8AZ8K", "Cabinet set", "good", "Bristle board in a wooden cabinet."),
      ("Target Luke Littler cabinet dartboard set", "B0D73GMH1T", "Gift set", "great", "Board, cabinet and darts."),
      ("Winmau dartboard surround", "B0018D9D4M", "Protect the wall", "good", "Fits standard boards."),
      ("Dayak electronic dartboard", "B01M09TGGG", "For kids", "good", "Soft tip, scores itself.")],
     [("Which dartboard do the professionals use?", "PDC events use Winmau boards; the Blade 6 is the home version of that board and the most popular serious dartboard in the UK."),
      ("Do I need a surround or a cabinet?", "Yes, unless you don't mind holes in the wall: a surround catches missed darts, and a cabinet also closes over the board when it's not in use."),
      ("Is an electronic dartboard safer for children?", "Yes: they use soft-tip plastic darts and add up the score automatically."),
      ("Will dartboards be cheaper in the Boxing Day sale?", SALES)],
     [("Luke Littler darts", "luke-littler-darts-deals-uk")] + SEE[:-1], ("sport", "gifts"))
for s in NEW:
    p = json.load(open(f"content/posts/guide-{s}.json")); p["date"] = p["updated"] = "2026-12-21"; json.dump(p, open(f"content/posts/guide-{s}.json", "w"), indent=2, ensure_ascii=False)
print(NEW, SEE)
