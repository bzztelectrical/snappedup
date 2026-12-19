# 19 Dec 2026 08:20 (owner: "be adaptive and understand what people are looking for… never be going backwards").
# Research (Google UK autocomplete, 19 Dec): "last minute christmas gifts for friends / coworkers / family / mother in law /
# boyfriend / dad who wants nothing", "gifts that arrive before christmas", "amazon gifts that arrive before christmas".
# Each page: picks with prices dated 18-19 Dec, instant digital options first-class, honest delivery advice (no invented dates).
exec(open("tools/_hdr1218b.py").read())
DELIV = ("Will it arrive before Christmas?", "Check the delivery date Amazon shows on each listing before you order: it's the only reliable cut-off. Prime members usually get the fastest dates. If the date says after the 25th, pick a digital code or e-gift card: they arrive by email in minutes and you can schedule them for Christmas morning.")
DIGI = ("What if I've left it too late?", "Go digital: an Amazon e-gift card, a Nintendo eShop or PlayStation Store code, or an Uber e-gift card arrive instantly. See our [digital Christmas gifts](/guides/digital-christmas-gifts-uk/) and [gift cards](/guides/gift-cards-christmas-uk/) guides.")
def lm(slug, who, title_who, picks, short, extra_faq, see):
    page(slug, f"Last minute Christmas gifts for {who} UK 2026 (that still arrive)",
         f"Last Minute Christmas Gifts for {title_who} UK 2026: From {{{{p:{min(picks, key=lambda x: price(x[1]))[1]}}}}} (Checked {{{{checked}}}})",
         f"Last minute Christmas gifts for {who} in the UK: {len(picks)} ideas on Amazon with today's prices, plus instant digital gifts if delivery is too late. Checked every morning.",
         short, picks, [DELIV, DIGI] + extra_faq, see, ("gifts", "christmas"))
SEE_LM = [("Last minute Christmas gifts", "last-minute-christmas-gifts-uk"), ("Digital Christmas gifts", "digital-christmas-gifts-uk"), ("Gift cards", "gift-cards-christmas-uk")]
lm("last-minute-christmas-gifts-for-friends-uk", "friends", "Friends",
 [("Lindt Lindor milk truffles 337g", "B0812562RR", "Under £10", "great", "Always welcome."),
  ("Owala FreeSip insulated bottle", "B0FJN3BTPV", "Useful", "good", "Keeps drinks cold for hours."),
  ("Yankee Candle Christmas votives set", "B0FH63DNM8", "Cosy", "good", "Festive scents."),
  ("Bedsure sherpa wearable blanket hoodie", "B08CK1Q29J", "Fun and cosy", "good", "A hit with everyone."),
  ("UNO card game", "B005I5M2F8", "Under £5", "good", "For games night.")],
 f"for a friend, Lindor truffles ({P('B0812562RR')}), an Owala bottle ({P('B0FJN3BTPV')}) or a wearable blanket ({P('B08CK1Q29J')}) are easy wins on Amazon today. Too late for delivery? An e-gift card arrives in minutes.",
 [("What's a good cheap gift for a friend?", f"Lindor truffles at {P('B0812562RR')} or UNO at {P('B005I5M2F8')}; pair either with a card for a thoughtful under-£10 gift.")],
 SEE_LM + [("Secret Santa gifts", "secret-santa-gifts-under-10")])
lm("last-minute-christmas-gifts-for-coworkers-uk", "coworkers", "Coworkers",
 [("Lindt Lindor milk truffles 337g", "B0812562RR", "Safe bet", "great", "Everyone likes chocolate."),
  ("Sanctuary Spa Signature Treats set", "B0CW1W968T", "Pamper", "good", "Neutral, nicely boxed."),
  ("Costa Coffee gift card", "B099B2YKRS", "For coffee lovers", "good", "Fits any office."),
  ("UNO card game", "B005I5M2F8", "Office games", "good", "Tiny price.")],
 f"for coworkers, keep it neutral: Lindor truffles ({P('B0812562RR')}), a Sanctuary Spa set ({P('B0CW1W968T')}) or a Costa gift card ({P('B099B2YKRS')}).",
 [("How much should I spend on a coworker's gift?", "Most UK offices stick to £5-£15, or whatever your Secret Santa limit is.")],
 SEE_LM + [("Secret Santa gifts", "secret-santa-gifts-under-10")])
lm("last-minute-christmas-gifts-for-family-uk", "the family", "the Family",
 [("Hotel Chocolat Selectors Collection", "B0HGYMSZ9X", "To share", "great", "Box for the table."),
  ("Lindt Lindor Silver truffles 600g", "B0CFTYNC77", "Big box", "good", "Goes a long way."),
  ("UNO card game", "B005I5M2F8", "Games night", "good", "All ages."),
  ("Nintendo Switch Online 12 months", "B07BB8L9LT", "Digital, instant", "good", "Code by email."),
  ("Amazon Echo Dot (newest gen)", "B0GMKJ3T9X", "For the house", "good", "Music and timers.")],
 f"for the whole family, a sharing box like Hotel Chocolat Selectors ({P('B0HGYMSZ9X')}), a game like UNO ({P('B005I5M2F8')}) or an Echo Dot ({P('B0GMKJ3T9X')}). Nintendo Switch Online ({P('B07BB8L9LT')}) arrives instantly.",
 [], SEE_LM)
lm("last-minute-christmas-gifts-for-mother-in-law-uk", "your mother-in-law", "Mother-in-Law",
 [("Hotel Chocolat Selectors Collection", "B0HGYMSZ9X", "Classy chocolates", "great", "Looks generous."),
  ("Yankee Candle Christmas votives set", "B0FH63DNM8", "Cosy", "good", "Festive scents."),
  ("isotoner popcorn mule slippers", "B075JF76PY", "Comfy", "good", "Warm and soft."),
  ("Sanctuary Spa Signature Treats set", "B0CW1W968T", "Pamper", "good", "Boxed and ready."),
  ("Amazon Kindle 16GB (newest gen)", "B0G4SHH6YH", "Bigger gift", "good", "For a keen reader.")],
 f"safe, well-received picks: Hotel Chocolat Selectors ({P('B0HGYMSZ9X')}), Yankee Candle votives ({P('B0FH63DNM8')}), isotoner slippers ({P('B075JF76PY')}); for a reader, a Kindle ({P('B0G4SHH6YH')}).",
 [], SEE_LM + [("Last minute gifts for mum", "last-minute-christmas-gifts-for-mum-uk")])
lm("last-minute-christmas-gifts-for-boyfriend-uk", "your boyfriend", "Boyfriend",
 [("Apple AirPods 4 with ANC", "B0DGHYDYJL", "Big gift", "great", "Noise cancelling."),
  ("Philips OneBlade Hybrid 360", "B0DXLBZF4Q", "Practical", "good", "Trim, edge, shave."),
  ("JBL GO 4 Bluetooth speaker", "B0CX5BN16V", "Fun", "good", "Small, loud, waterproof."),
  ("Apple AirTag (2nd generation)", "B0GJTCB2QM", "Clever", "good", "Never lose keys."),
  ("PlayStation Store £20 code", "B00GUXZUSS", "Instant", "good", "For a gamer.")],
 f"top picks on Amazon today: AirPods 4 with ANC ({P('B0DGHYDYJL')}), Philips OneBlade ({P('B0DXLBZF4Q')}), a JBL GO 4 ({P('B0CX5BN16V')}) or an AirTag ({P('B0GJTCB2QM')}). A PlayStation Store code ({P('B00GUXZUSS')}) arrives instantly.",
 [], SEE_LM + [("Gifts for boyfriend", "gifts-for-boyfriend-christmas-2026"), ("Last minute gifts for him", "last-minute-christmas-gifts-for-him-uk")])
page("gifts-for-dad-who-wants-nothing-uk", "Gifts for a dad who wants nothing: last minute ideas UK 2026",
 "Gifts for a Dad Who Wants Nothing UK 2026: Last Minute Ideas (Checked {{checked}})",
 "What to buy a dad who says he wants nothing: useful, consumable and experience-style gifts on Amazon UK with today's prices.",
 f"buy something he'll use up or use daily: a good bottle like Glenfiddich 12 ({P('B00871CV56')}) or Jameson 1L ({P('B002E2K2E6')}), Dunlop slippers ({P('B00QS9TZ76')}), a Victorinox knife ({P('B001U552GQ')}) or an AirTag for his keys ({P('B0GJTCB2QM')}).",
 [("Glenfiddich 12 Year Old, 70cl", "B00871CV56", "Consumable", "great", "Never wasted."),
  ("Jameson Irish whiskey 1L", "B002E2K2E6", "Cheaper bottle", "good", "Crowd-pleaser."),
  ("Dunlop Winston II slippers", "B00QS9TZ76", "Daily use", "good", "Warm and cheap."),
  ("Victorinox Spartan Swiss Army knife", "B001U552GQ", "Practical", "good", "Lasts for years."),
  ("Apple AirTag (2nd generation)", "B0GJTCB2QM", "Clever", "good", "For keys or wallet.")],
 [("What do you buy a dad who wants nothing?", "Things he'll use up (a good drink, chocolate), things he'll use daily (slippers, a knife), or a small fix for a daily annoyance (an AirTag for lost keys)."), DELIV, DIGI],
 [("Last minute gifts for dad", "last-minute-christmas-gifts-for-dad-uk"), ("Last minute gifts for him", "last-minute-christmas-gifts-for-him-uk")] + SEE_LM[1:], ("gifts", "christmas"))
page("gifts-that-arrive-before-christmas-uk", "Gifts that arrive before Christmas: Amazon picks and instant gifts UK 2026",
 "Gifts That Arrive Before Christmas UK 2026: Amazon + Instant Gifts (Checked {{checked}})",
 "Christmas gifts that still arrive in time: Amazon picks to check for delivery dates, plus digital gifts that arrive instantly by email.",
 f"for guaranteed on-time gifts, go digital: an Amazon gift card, a Nintendo eShop code ({P('B07VGTDH4G')}) or PlayStation Store code ({P('B00GUXZUSS')}) arrive in minutes. For physical gifts, check the delivery date on each Amazon listing: popular picks like Lindor truffles ({P('B0812562RR')}), an AirTag ({P('B0GJTCB2QM')}) or a Kindle ({P('B0G4SHH6YH')}) usually have fast Prime delivery.",
 [("Nintendo eShop £25 code", "B07VGTDH4G", "Instant", "great", "Arrives by email."),
  ("PlayStation Store £20 code", "B00GUXZUSS", "Instant", "great", "Arrives by email."),
  ("Lindt Lindor milk truffles 337g", "B0812562RR", "Fast delivery", "good", "Check the date shown."),
  ("Apple AirTag (2nd generation)", "B0GJTCB2QM", "Fast delivery", "good", "Check the date shown."),
  ("Amazon Kindle 16GB (newest gen)", "B0G4SHH6YH", "Fast delivery", "good", "Check the date shown.")],
 [DELIV, DIGI, ("Can I schedule a gift card for Christmas Day?", "Yes: Amazon e-gift cards let you pick a delivery date, so you can buy now and have it land on the 25th.")],
 [("Last minute Christmas gifts", "last-minute-christmas-gifts-uk"), ("Digital Christmas gifts", "digital-christmas-gifts-uk"), ("Gift cards", "gift-cards-christmas-uk"), ("What to buy with an Amazon gift card", "what-to-buy-with-amazon-gift-card-uk")], ("gifts", "christmas"))
print(NEW)
