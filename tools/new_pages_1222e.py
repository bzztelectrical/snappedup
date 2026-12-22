# 22 Dec 2026 evening growth run: 7 hand-built "<model> deals UK" pages for hot models the family generator can't group
# (Boxing Day headliners + post-Christmas upgrades). Prices: data/amz-prices.json dated 21-22 Dec (asserted in price()).
# Rejected tonight: Steam Deck OLED £839.99 (reseller, far above Valve's price), Google Pixel 10 £399 (implausible vs RRP),
# Armani Code 4.2oz (US-size listing), LEGO Millennium Falcon "Konstruktionsspielzeug" (German import), Galaxy Watch8 sizes only
# named where the tracker query proves it (44mm).
exec(open("tools/_hdr1218b.py").read())
import os
def price(a):  # page() looks price up by global name, so this replaces the header's 17 Dec check with a 21 Dec one
    v = BY[a]; assert v["at"][:10] >= "2026-12-21", (a, v["at"]); assert not re.search(r"renewed|refurb|\(Re", v["title"], re.I), a
    return v["p"]
NEW = []
ok = lambda see: [(t, s) for t, s in see if os.path.exists(f"content/posts/guide-{s}.json")]
BD = "Boxing Day (26 December) and the January sales are the next likely price cuts; the price at the top of this page is re-checked every morning, so you can see whether today is a good day to buy."

deals("delonghi-magnifica-deals-uk", "De'Longhi Magnifica", "B00400OMU0",
      [("De'Longhi Magnifica S (2 drinks)", "B00400OMU0", "Cheapest Magnifica", "great", "Espresso and a manual milk frother."),
       ("De'Longhi Magnifica Start (4 drinks)", "B0GPDP94CJ", "Newest entry model", "good", "One-touch drinks, simple controls."),
       ("De'Longhi Magnifica Evo Next (13 drinks)", "B0FBRSF4JC", "Best value for milk drinks", "great", "Automatic milk for lattes and cappuccinos."),
       ("De'Longhi Magnifica Duo (20 drinks)", "B0H2ND8B13", "Most drinks", "good", "Two-cup recipes and more options."),
       ("De'Longhi Magnifica Plus with LatteCrema", "B0CTR2XW68", "Top of the range", "good", "Touchscreen and LatteCrema milk system.")],
      f"the cheapest De'Longhi Magnifica on Amazon UK today is the Magnifica S at {P('B00400OMU0')}. For automatic milk drinks the Magnifica Evo Next is {P('B0FBRSF4JC')}, and the 20-drink Magnifica Duo is {P('B0H2ND8B13')}. We re-check every price each morning",
      [("Which De'Longhi Magnifica should I buy?", "If you mostly drink espresso or Americano, the Magnifica S is all you need. If you want lattes and cappuccinos at the touch of a button, the Evo Next is the sweet spot because it froths milk automatically."),
       ("What's the difference between the Magnifica S and the Magnifica Evo?", "The S has a manual steam wand: you froth the milk yourself. The Evo models add one-touch drinks, and the Evo Next froths milk automatically in a jug."),
       ("Is the De'Longhi Magnifica a bean-to-cup machine?", "Yes. Every Magnifica grinds whole beans for each cup, so you don't need pods."),
       ("Will the De'Longhi Magnifica be cheaper in the Boxing Day sale?", BD)],
      ok([("De'Longhi coffee machine deals", "delonghi-coffee-machine-deals-uk"), ("Bean to cup coffee machine deals", "bean-to-cup-coffee-machine-deals-uk"), ("Boxing Day coffee machine deals", "boxing-day-coffee-machine-deals-uk"), ("Sage Barista Express deals", "sage-barista-express-deals-uk")]))

deals("sage-barista-express-deals-uk", "Sage Barista Express", "B0B3F56DQ9",
      [("Sage Barista Express Impress", "B0B3F56DQ9", "Easiest to use", "great", "Assisted tamping does the hardest step for you."),
       ("Sage Barista Express", "B077YZXR1W", "The classic", "good", "Built-in grinder and steam wand."),
       ("Sage Bambino (no grinder)", "B09ZVJTNXS", "Cheaper, smaller", "good", "Needs ground coffee or a separate grinder."),
       ("Sage Bambino Plus (no grinder)", "B07Q2LS4XK", "Automatic milk", "good", "Auto-froths milk; no grinder.")],
      f"on Amazon UK today the Sage Barista Express Impress is {P('B0B3F56DQ9')} and the original Barista Express is {P('B077YZXR1W')}. If you don't need a built-in grinder, the Sage Bambino is {P('B09ZVJTNXS')}. Prices re-checked every morning",
      [("Barista Express or Barista Express Impress?", "The Impress adds assisted tamping and a dosing system that tells you when you've got the right amount of coffee, so it's easier to get a good shot. If the Impress is the same price or cheaper, as it can be on Amazon, get the Impress."),
       ("Is the Sage Barista Express worth it?", "For people who want proper espresso at home and don't mind a few minutes' learning, yes: it has a built-in grinder, so you only need beans."),
       ("Sage Barista Express or Bambino?", "The Bambino is smaller and heats up in seconds but has no grinder. Choose the Barista Express if you want one machine that does everything."),
       ("Will the Sage Barista Express be cheaper on Boxing Day?", BD)],
      ok([("Sage coffee machine deals", "sage-coffee-machine-deals-uk"), ("Sage Bambino vs De'Longhi Dedica", "sage-bambino-vs-delonghi-dedica-uk"), ("De'Longhi Magnifica deals", "delonghi-magnifica-deals-uk"), ("Boxing Day coffee machine deals", "boxing-day-coffee-machine-deals-uk")]))

deals("samsung-galaxy-watch-8-deals-uk", "Samsung Galaxy Watch8", "B0FBSDVZDG",
      [("Samsung Galaxy Watch8 (Sport Band, smaller case)", "B0FBSDVZDG", "Cheapest Watch8", "great", "Cheapest Galaxy Watch8 listing today."),
       ("Samsung Galaxy Watch8 44mm (Sport Band)", "B0FBSDVW1D", "Bigger screen", "good", "Larger case and battery."),
       ("Samsung Galaxy Watch8 Classic 46mm", "B0FBSCD5HV", "Rotating bezel", "good", "The classic look with a physical bezel.")],
      f"the cheapest Samsung Galaxy Watch8 on Amazon UK today is {P('B0FBSDVZDG')}; the 44mm is {P('B0FBSDVW1D')} and the Galaxy Watch8 Classic 46mm is {P('B0FBSCD5HV')}. Prices re-checked every morning",
      [("Does the Galaxy Watch8 work with an iPhone?", "No. Galaxy Watches need an Android phone. For an iPhone, look at the Apple Watch instead."),
       ("Galaxy Watch8 or Galaxy Watch8 Classic?", "Same health features. The Classic adds a rotating bezel, a bigger 46mm case and a more traditional look; the standard Watch8 is lighter and cheaper."),
       ("Which size Galaxy Watch8 should I get?", "The smaller case suits smaller wrists and costs less; the 44mm has a bigger screen and battery."),
       ("Will the Galaxy Watch8 be cheaper in the Boxing Day sale?", BD)],
      ok([("Samsung Galaxy Watch deals", "samsung-galaxy-watch-deals-uk"), ("Smartwatch deals", "smartwatch-deals-uk"), ("Apple Watch deals", "apple-watch-deals-uk")]))

deals("ghd-chronos-deals-uk", "ghd Chronos", "B0CZ6VJRHR",
      [("ghd Chronos hair straightener (White)", "B0CZ6VJRHR", "The Chronos", "great", "ghd's fastest straightener."),
       ("ghd Chronos hair straightener (Black)", "B0CZ6WRH55", "Black finish", "good", "Same straightener, black."),
       ("ghd Chronos Max wide plate festive gift set", "B0HFWTCWJD", "For long or thick hair", "great", "Wider plates, gift set."),
       ("ghd Chronos festive gift set (Black)", "B0HFWY8N3L", "Gift set", "good", "Chronos plus extras in a gift box."),
       ("ghd Platinum+ hair straightener", "B0CFFXF7WB", "Cheaper alternative", "good", "Previous flagship."),
       ("ghd Chronos Curve 26mm curling tong", "B0FM4KKJCS", "For curls", "good", "Curling tong, not a straightener.")],
      f"the ghd Chronos straightener is {P('B0CZ6VJRHR')} on Amazon UK today (white; black {P('B0CZ6WRH55')}). The wide-plate Chronos Max gift set is {P('B0HFWTCWJD')}, and the older ghd Platinum+ is {P('B0CFFXF7WB')}. Prices re-checked every morning",
      [("ghd Chronos or Platinum+?", "The Chronos heats faster and styles in fewer passes; the Platinum+ is the previous flagship and still excellent. Buy whichever is cheaper today if you're not sure."),
       ("ghd Chronos or Chronos Max?", "The Max has wider plates, which is quicker on long or thick hair. For short hair or fringes, the standard Chronos is easier to handle."),
       ("Is it safe to buy ghd on Amazon?", "Buy from listings sold by ghd or Amazon, and avoid unusually cheap listings from unknown sellers, because fake straighteners exist."),
       ("Will ghd be cheaper on Boxing Day?", BD)],
      ok([("ghd deals", "ghd-deals-uk"), ("Hair straightener deals", "hair-straightener-deals-uk"), ("Dyson hair care deals", "dyson-hair-care-deals-uk")]))

deals("dji-neo-2-deals-uk", "DJI Neo 2", "B0FJ1S18HF",
      [("DJI Neo 2 (drone only)", "B0FJ1S18HF", "Cheapest Neo 2", "great", "Palm take-off, 4K camera."),
       ("DJI Neo 2 Fly More Combo", "B0FJ1F5QZM", "Best bundle", "great", "Extra batteries for longer flying."),
       ("DJI Neo (1st gen) Fly More Combo", "B07FTRYVT5", "Previous model", "good", "Original Neo with extra batteries."),
       ("DJI Flip Fly More Combo (RC 2)", "B0DJ1FKDGP", "Step up", "good", "Foldable, with a screen controller.")],
      f"the DJI Neo 2 is {P('B0FJ1S18HF')} on Amazon UK today, and the Neo 2 Fly More Combo with extra batteries is {P('B0FJ1F5QZM')}. The original DJI Neo Fly More Combo is {P('B07FTRYVT5')}. Prices re-checked every morning",
      [("Do I need a licence to fly the DJI Neo 2 in the UK?", "The Neo 2 weighs under 250g, so you don't need a Flyer ID test, but you do need a CAA Operator ID because it has a camera. Registration is done online with the CAA."),
       ("DJI Neo 2 or DJI Neo?", "The Neo 2 is the newer model. If the original Neo Fly More Combo costs the same as the Neo 2 on its own, the bundle's extra batteries may be worth more to you."),
       ("Is the Fly More Combo worth it?", "Yes for most people: one battery gives a short flight, so the extra batteries in the combo make a real difference."),
       ("Will the DJI Neo 2 be cheaper on Boxing Day?", BD)],
      ok([("Drone deals", "drone-deals-uk"), ("DJI deals", "dji-deals-uk"), ("DJI Neo deals", "dji-neo-deals-uk"), ("DJI Mini 5 Pro deals", "dji-mini-5-pro-deals-uk")]))

deals("dji-mini-5-pro-deals-uk", "DJI Mini 5 Pro", "B0HFTH8BSR",
      [("DJI Mini 5 Pro with RC 2 (4 batteries, charging hub)", "B0HFTH8BSR", "Newest Mini", "great", "1-inch sensor, screen controller, 4 batteries."),
       ("DJI Mini 4 Pro (RC-N2)", "B0CFF38HMJ", "Previous model, cheaper", "good", "4K HDR, uses your phone as the screen."),
       ("DJI Flip Fly More Combo (RC 2)", "B0DJ1FKDGP", "Cheaper alternative", "good", "Foldable vlogging drone."),
       ("DJI Neo 2 Fly More Combo", "B0FJ1F5QZM", "Cheapest DJI pick", "good", "Small, simple, palm take-off.")],
      f"the DJI Mini 5 Pro bundle with the RC 2 screen controller, four batteries and charging hub is {P('B0HFTH8BSR')} on Amazon UK today. The previous DJI Mini 4 Pro is {P('B0CFF38HMJ')}, and the DJI Flip combo is {P('B0DJ1FKDGP')}. Prices re-checked every morning",
      [("DJI Mini 5 Pro or Mini 4 Pro?", "The Mini 5 Pro has a bigger 1-inch camera sensor, which helps in low light. The Mini 4 Pro still takes excellent 4K video and costs less."),
       ("Do I need to register the DJI Mini 5 Pro in the UK?", "You need a CAA Operator ID for any drone with a camera, and a Flyer ID if the drone weighs 100g or more. Check the CAA's drone code before you fly."),
       ("Is the RC 2 controller worth it?", "Yes if you don't want to use your phone: the RC 2 has its own bright screen, so set-up is quicker and calls won't interrupt your flight."),
       ("Will the DJI Mini 5 Pro be cheaper on Boxing Day?", BD)],
      ok([("Drone deals", "drone-deals-uk"), ("DJI deals", "dji-deals-uk"), ("DJI Neo 2 deals", "dji-neo-2-deals-uk")]))

deals("shark-stratos-deals-uk", "Shark Stratos", "B0B42QJL5B",
      [("Shark Stratos cordless Pet Pro", "B0B42QJL5B", "Cheapest Stratos", "great", "Anti hair wrap, pet tool."),
       ("Shark Stratos cordless IZ400UK", "B0B42KZTH2", "Stratos with more tools", "good", "Charcoal/rose gold."),
       ("Shark PowerDetect cordless (DuoClean Detect)", "B0H1J829WT", "Newer alternative", "good", "Detects dirt and boosts power."),
       ("Shark PowerDetect Speed Clean and Empty Pet Pro", "B0GNSQTYHY", "Self-emptying", "good", "Empties itself into the dock.")],
      f"the cheapest Shark Stratos cordless vacuum on Amazon UK today is the Pet Pro at {P('B0B42QJL5B')}; the IZ400UK is {P('B0B42KZTH2')}. The newer Shark PowerDetect cordless is {P('B0H1J829WT')}. Prices re-checked every morning",
      [("Shark Stratos or PowerDetect?", "The PowerDetect is newer and senses dirt to boost suction automatically. The Stratos is still a strong cleaner and is often cheaper; pick whichever is lower today if you're not sure."),
       ("Is the Shark Stratos good for pet hair?", "Yes. Its anti hair wrap brush roll stops long and pet hair tangling, and the Pet Pro version includes a pet tool."),
       ("Shark Stratos or Dyson?", "Similar cleaning for most homes; Shark is usually cheaper and includes the anti-hair-wrap roller. See our [Shark vs Dyson](/guides/shark-vs-dyson-cordless/) comparison."),
       ("Will the Shark Stratos be cheaper on Boxing Day?", BD)],
      ok([("Shark cordless vacuum deals", "shark-cordless-vacuum-deals-uk"), ("Shark PowerDetect deals", "shark-powerdetect-deals-uk"), ("Boxing Day vacuum deals", "boxing-day-vacuum-deals-uk"), ("Shark vs Dyson", "shark-vs-dyson-cordless")]))

for s in NEW:
    p = json.load(open(f"content/posts/guide-{s}.json")); p["date"] = p["updated"] = "2026-12-22"; json.dump(p, open(f"content/posts/guide-{s}.json", "w"), indent=2, ensure_ascii=False)
print(NEW)
