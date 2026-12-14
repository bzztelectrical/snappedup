import json
# Week 14–20 Dec 2026. No prices on slides and NO budgets in hooks this week (the 10 Dec dad reel had to be skipped when an item went over its budget).
# Every pick is on Amazon. One reel per day for TikTok (/tt) and Instagram (/ig), same design.
FOLLOW="Follow for a new list every day"
D=[
("14-mon-1930-her","mon",{
 "kicker":"LAST-MINUTE GIFTS FOR HER","hook":"3 last-minute gifts she'll actually love","sub":"Prime one-day delivery picks","countup":True,
 "picks":[
  {"label":"COSY","shop":"Amazon","big":"SNUG","name":"Teddy fleece dressing gown","line":"The thing she'll wear every evening until March."},
  {"label":"PAMPER","shop":"Amazon","big":"SPA","name":"Sanctuary Spa gift set","line":"Bath and body treats in a box that's already gift-ready."},
  {"label":"TREAT","shop":"Amazon","big":"CHOC","name":"Hotel Chocolat Selectors","line":"Posh chocolates that look like you planned ahead."}],
 "tip":{"label":"LAST-MINUTE RULES","title":"Make sure it arrives","rows":["Check the delivery date before you pay","Prime items usually arrive next day","Out of time? An Amazon e-gift card arrives instantly"]},
 "endq":"What's the best last-minute gift you've ever given?","endsub":"Today's price on every pick",
 "caption":"3 last-minute Christmas gifts she'll actually love 🎁 A teddy dressing gown, a Sanctuary Spa set and Hotel Chocolat Selectors. Check the delivery date before you order.\n\nType {url} into your browser for today's prices.\n\n(We may earn commission from links on our site.)\n\n#giftsforher #lastminutegifts #christmasgiftsuk #giftideas #ukdeals"}),
("15-tue-1930-him","tue",{
 "kicker":"LAST-MINUTE GIFTS FOR HIM","hook":"3 last-minute gifts he'll actually use","sub":"Prime one-day delivery picks","countup":True,
 "picks":[
  {"label":"EVERY MORNING","shop":"Amazon","img":"../img/oneblade.png","name":"Philips OneBlade 360","line":"Trims, edges and shaves with one tool."},
  {"label":"NEVER LOSE KEYS","shop":"Amazon","big":"AIRTAG","name":"Apple AirTag","line":"Clip it to his keys. Finds them with an iPhone."},
  {"label":"FOR THE WHISKY FAN","shop":"Amazon","big":"ICE","name":"Whisky glasses and stones set","line":"Chills a drink without watering it down."}],
 "tip":{"label":"BEFORE YOU BUY","title":"Check two things","rows":["AirTag needs an iPhone","Check the delivery date before you pay","Gift receipt in the card"]},
 "endq":"What does he say he wants? (Nothing.)","endsub":"Today's price on every pick",
 "caption":"3 last-minute Christmas gifts he'll actually use 🎁 Philips OneBlade 360, an Apple AirTag and a whisky glasses set. Check the delivery date before you order.\n\nType {url} into your browser for today's prices.\n\n(We may earn commission from links on our site.)\n\n#giftsforhim #lastminutegifts #christmasgiftsuk #giftideas #ukdeals"}),
("16-wed-1930-audible","wed",{
 "kicker":"ENDS TOMORROW","hook":"Audible for 99p a month ends tomorrow","sub":"For eligible members · 3 months","countup":True,
 "picks":[
  {"label":"THE OFFER","shop":"Audible via Amazon","big":"99p","name":"99p a month for 3 months","line":"Audible's Christmas offer for eligible members. Ends 17 December."},
  {"label":"BONUS","shop":"Audible","big":"+£10","name":"Plus a £10 Audible bonus","line":"Extra Audible credit on top, for eligible members."},
  {"label":"REMEMBER","shop":"Audible","big":"CANCEL","name":"Set a reminder","line":"It renews at the normal price after 3 months unless you cancel. Books you get are yours to keep."}],
 "tip":{"label":"GOOD TO KNOW","title":"Before you sign up","rows":["Sign up in a web browser, not the app","Eligibility depends on past trials","You can cancel any time"]},
 "endq":"Best audiobook you've ever listened to?","endsub":"How to claim + how to cancel","footpre":"How to claim → ",
 "caption":"Last chance: Audible for 99p a month ends tomorrow, 17 December 🎧 3 months at 99p plus a £10 bonus, for eligible members. Set a reminder to cancel if you only want the 3 months.\n\nType {url} into your browser for how to claim.\n\n(We may earn commission from links on our site.)\n\n#audible #audiobooks #booktok #christmasuk #ukdeals"}),
("17-thu-1930-stocking","thu",{
 "kicker":"STOCKING FILLERS","hook":"3 stocking fillers that aren't rubbish","sub":"Small, useful, actually wanted","countup":True,
 "picks":[
  {"label":"CLASSIC","shop":"Amazon","big":"ORANGE","name":"Terry's Chocolate Orange","line":"Christmas isn't Christmas without one."},
  {"label":"BRAIN TEASER","shop":"Amazon","big":"3×3","name":"Rubik's Cube, the original","line":"Keeps them busy until the turkey's ready."},
  {"label":"BATH NIGHT","shop":"Amazon","big":"FIZZ","name":"Bath bombs gift set","line":"Twelve fizzers that make bath time an event."}],
 "tip":{"label":"STOCKING RULES","title":"Fill it, don't stuff it","rows":["One edible, one useful, one fun","Batteries for the big present","Socks are allowed"]},
 "endq":"Best thing you ever found in your stocking?","endsub":"Today's price on every pick",
 "caption":"3 stocking fillers that aren't rubbish 🎄 Terry's Chocolate Orange, the original Rubik's Cube and a bath bombs set.\n\nType {url} into your browser for today's prices.\n\n(We may earn commission from links on our site.)\n\n#stockingfillers #christmasstocking #christmasgiftsuk #giftideas #ukdeals"}),
("18-fri-1930-instant","fri",{
 "kicker":"TOO LATE TO POST?","hook":"3 Christmas gifts that arrive instantly","sub":"For when delivery runs out","countup":True,
 "picks":[
  {"label":"BY EMAIL","shop":"Amazon","big":"E-GIFT","name":"Amazon e-gift card","line":"Arrives by email in minutes. They pick what they want."},
  {"label":"FOR READERS","shop":"Amazon","big":"BOOK","name":"A Kindle book as a gift","line":"Send any Kindle book straight to their email."},
  {"label":"FOR LISTENERS","shop":"Audible","big":"LISTEN","name":"An Audible membership gift","line":"Months of audiobooks, sent by email."}],
 "tip":{"label":"GOOD TO KNOW","title":"Make it feel like a gift","rows":["Schedule it to arrive on Christmas morning","Print the email and put it in a card","Add a small stocking filler"]},
 "endq":"Gift card: thoughtful or lazy?","endsub":"Instant gifts that still feel special",
 "caption":"Too late to post? 3 Christmas gifts that arrive instantly 🎁 An Amazon e-gift card, a Kindle book sent by email, or an Audible membership. Schedule it for Christmas morning.\n\nType {url} into your browser for more last-minute ideas.\n\n(We may earn commission from links on our site.)\n\n#lastminutegifts #giftcards #christmasgiftsuk #christmasuk #ukdeals"}),
("19-sat-1930-kids","sat",{
 "kicker":"LAST-MINUTE KIDS' GIFTS","hook":"3 kids' gifts that still arrive before Christmas","sub":"Prime one-day delivery picks","countup":True,
 "picks":[
  {"label":"AGE 3–8","shop":"Amazon","big":"TILES","name":"Magnetic building tiles","line":"The toy that still gets played with in February."},
  {"label":"ANY AGE","shop":"Amazon","big":"SQUISH","name":"Squishmallows plush","line":"The soft toy every kid already knows the name of."},
  {"label":"AGE 7+","shop":"Amazon","big":"BLOCKS","name":"LEGO Minecraft set","line":"A small build for the Minecraft fan."}],
 "tip":{"label":"LAST-MINUTE RULES","title":"Make sure it arrives","rows":["Check the delivery date before you pay","Follow the age on the box","Buy the batteries now"]},
 "endq":"What's top of your kids' list this year?","endsub":"Today's price on every pick",
 "caption":"3 kids' gifts that still arrive before Christmas 🎁 Magnetic building tiles, a Squishmallow and a LEGO Minecraft set. Check the delivery date before you order.\n\nType {url} into your browser for today's prices.\n\n(We may earn commission from links on our site.)\n\n#kidsgifts #lastminutegifts #christmasgiftsuk #giftideas #ukdeals"}),
("20-sun-1930-boxingday","sun",{
 "kicker":"BOXING DAY SALES","hook":"Boxing Day: what to buy and what to skip","sub":"Plan it now, save on the 26th","countup":True,
 "picks":[
  {"label":"WAIT FOR IT","shop":"Amazon","big":"TV","name":"TVs and soundbars","line":"Some of the year's best prices come back on Boxing Day."},
  {"label":"WAIT FOR IT","shop":"Amazon","big":"TECH","name":"Headphones, tablets and smartwatches","line":"Black Friday prices often return in the January sales."},
  {"label":"BUY NOW","shop":"Amazon","big":"GIFTS","name":"Anything for Christmas Day","line":"Don't gamble on a sale that starts after the 25th."}],
 "tip":{"label":"BOXING DAY RULES","title":"Don't get caught out","rows":["Make a list before the 26th","Check the price history, not the 'was' price","Returns windows still apply"]},
 "endq":"Are you a Boxing Day shopper?","endsub":"We track the prices every day",
 "caption":"Boxing Day sales: what to buy and what to skip 🛍️ Wait for TVs, headphones, tablets and smartwatches; buy anything for Christmas Day now. We'll show the real price drops on the 26th.\n\nType {url} into your browser for today's prices.\n\n(We may earn commission from links on our site.)\n\n#boxingday #boxingdaysales #januarysales #christmasuk #ukdeals"}),
]
caps={}
for name,day,S in D:
    cap=S.pop("caption")
    for ch,u in (("tt","snappedupdeals.co.uk/tt"),("ig","snappedupdeals.co.uk/ig")):
        s=dict(S); s["swipe"]="Watch for all 3 ↓"; s["url"]=u; s["foot"]=S.get("footpre","Today's price → ")+u; s["follow"]=FOLLOW
        json.dump(s,open(f"{name}.{ch}.json","w"),indent=1,ensure_ascii=False)
    caps[name]={"day":day,"time":"19:30 TikTok / 19:00 Instagram","caption_tt":cap.replace("{url}","snappedupdeals.co.uk/tt"),"caption_ig":cap.replace("{url}","snappedupdeals.co.uk/ig")}
json.dump(caps,open("captions.json","w"),indent=1,ensure_ascii=False)
