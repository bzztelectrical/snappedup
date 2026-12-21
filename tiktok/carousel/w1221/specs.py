import json
# Week 21–27 Dec 2026. No prices on slides and NO budgets in hooks this week (the 10 Dec dad reel had to be skipped when an item went over its budget).
# Every pick is on Amazon. One reel per day for TikTok (/tt) and Instagram (/ig), same design.
FOLLOW="Follow for a new list every day"
D=[
("21-mon-1930-gamers","mon",{
 "kicker":"INSTANT GIFTS","hook":"3 gifts for gamers that arrive by email","sub":"No delivery needed","countup":True,
 "picks":[
  {"label":"NINTENDO","shop":"Amazon","big":"ESHOP","name":"Nintendo eShop code","line":"Code arrives by email. Spend it on any Switch game."},
  {"label":"PLAYSTATION","shop":"Amazon","big":"PSN","name":"PlayStation Store code","line":"Games, add-ons or PS Plus, their choice."},
  {"label":"XBOX","shop":"Amazon","big":"XBOX","name":"Xbox gift card","line":"Works for Game Pass or any Xbox game."}],
 "tip":{"label":"BEFORE YOU BUY","title":"Check their console","rows":["UK codes only work on UK accounts","Check which console they play","Write the code inside a card"]},
 "endq":"What console is under your tree?","endsub":"Instant gifts that still feel special","footpre":"Gift ideas → ",
 "caption":"3 Christmas gifts for gamers that arrive by email 🎮 A Nintendo eShop code, a PlayStation Store code or an Xbox gift card. No delivery needed.\n\nType {url} into your browser for more instant gift ideas.\n\n(We may earn commission from links on our site.)\n\n#gamergifts #lastminutegifts #christmasgiftsuk #giftcards #ukdeals"}),
("22-tue-1930-eve","tue",{
 "kicker":"CHRISTMAS EVE BOX","hook":"What goes in a Christmas Eve box","sub":"The night-before tradition","countup":True,
 "picks":[
  {"label":"MUST HAVE","shop":"Amazon","big":"PJS","name":"New Christmas pyjamas","line":"The whole family in matching ones, if you dare."},
  {"label":"TREAT","shop":"Amazon","big":"COCOA","name":"Hot chocolate kit","line":"Marshmallows, a mug and a film."},
  {"label":"COSY","shop":"Amazon","big":"SOCKS","name":"Fluffy socks or slippers","line":"Warm feet for Christmas morning."}],
 "tip":{"label":"EVE BOX RULES","title":"Keep it small","rows":["One thing to wear","One thing to eat","One thing to do before bed"]},
 "endq":"Do you do Christmas Eve boxes?","endsub":"Box ideas for kids, teens and adults","footpre":"Box ideas → ",
 "caption":"What goes in a Christmas Eve box 🎄 New pyjamas, a hot chocolate kit and fluffy socks. Small, cosy and done.\n\nType {url} into your browser for Christmas Eve box ideas.\n\n(We may earn commission from links on our site.)\n\n#christmaseve #christmasevebox #christmasuk #giftideas #ukdeals"}),
("23-wed-1930-digital","wed",{
 "kicker":"STILL TIME","hook":"3 gifts you can still buy on the 24th","sub":"They arrive by email","countup":True,
 "picks":[
  {"label":"FOR READERS","shop":"Amazon","big":"KINDLE","name":"Kindle Unlimited gift","line":"Months of books for a Kindle owner."},
  {"label":"FOR LISTENERS","shop":"Audible","big":"AUDIO","name":"An Audible membership","line":"Audiobooks for the commute or the gym."},
  {"label":"ANYONE","shop":"Amazon","big":"E-GIFT","name":"Amazon e-gift card","line":"Schedule it for Christmas morning."}],
 "tip":{"label":"MAKE IT FEEL LIKE A GIFT","title":"Wrap a digital gift","rows":["Print the email","Pop it in a card","Add a chocolate"]},
 "endq":"Digital gift: thoughtful or lazy?","endsub":"Instant gifts that still feel special","footpre":"Gift ideas → ",
 "caption":"3 Christmas gifts you can still buy on Christmas Eve 🎁 A Kindle Unlimited gift, an Audible membership or an Amazon e-gift card. They all arrive by email.\n\nType {url} into your browser for more instant gift ideas.\n\n(We may earn commission from links on our site.)\n\n#lastminutegifts #christmaseve #christmasgiftsuk #giftcards #ukdeals"}),
("24-thu-1930-tonight","thu",{
 "kicker":"CHRISTMAS EVE","hook":"Do these 3 things tonight","sub":"Save Christmas morning","countup":True,
 "picks":[
  {"label":"BATTERIES","shop":"Amazon","big":"AA","name":"Check the batteries","line":"Toys, remotes and controllers. Find them now, not at 7am."},
  {"label":"UPDATES","shop":"","big":"UPDATE","name":"Update new consoles","line":"Set up and update a Switch or PS5 tonight so it's ready to play."},
  {"label":"CHARGE","shop":"","big":"CHARGE","name":"Charge the gadgets","line":"Kindles, headphones and tablets: plug them in before bed."}],
 "tip":{"label":"ALSO","title":"Before bed","rows":["Keep gift receipts in one place","Hide the scissors (you'll need them)","Leave a mince pie out"]},
 "endq":"What's the first present you'll open?","endsub":"Merry Christmas from Snapped Up","footpre":"Setup guides → ",
 "caption":"Christmas Eve: do these 3 things tonight 🎄 Find the batteries, update new consoles and charge the gadgets, so Christmas morning just works.\n\nType {url} into your browser for setup guides.\n\n(We may earn commission from links on our site.)\n\n#christmaseve #christmastips #christmasuk #merrychristmas #ukdeals"}),
("25-fri-1930-kindle","fri",{
 "kicker":"MERRY CHRISTMAS","hook":"Got a new Kindle? Do this first","sub":"3 quick tips","countup":True,
 "picks":[
  {"label":"STEP 1","shop":"","big":"WI-FI","name":"Connect and register","line":"It updates itself and links to your Amazon account."},
  {"label":"STEP 2","shop":"","big":"FREE","name":"Find free books","line":"Thousands of classics cost nothing in the Kindle Store."},
  {"label":"STEP 3","shop":"","big":"SEND","name":"Send your own files","line":"Email PDFs and documents straight to your Kindle."}],
 "tip":{"label":"BONUS","title":"Worth knowing","rows":["Borrow ebooks from your library app","Turn on dark mode at night","A cover protects the screen"]},
 "endq":"What will you read first?","endsub":"Kindle tips and accessories","footpre":"Kindle guide → ",
 "caption":"Merry Christmas! 🎄 Got a new Kindle? Connect it to Wi-Fi, grab some free classics and email your own documents to it.\n\nType {url} into your browser for our Kindle setup guide.\n\n(We may earn commission from links on our site.)\n\n#kindle #merrychristmas #booktok #christmasuk #ukdeals"}),
("26-sat-1930-realdeal","sat",{
 "kicker":"BOXING DAY","hook":"How to spot a real Boxing Day deal","sub":"Not every 'was' price is real","countup":True,
 "picks":[
  {"label":"CHECK 1","shop":"","big":"HISTORY","name":"Check the price history","line":"Compare with the last few weeks, not the 'was' price."},
  {"label":"CHECK 2","shop":"","big":"MODEL","name":"Check the exact model","line":"Older or cut-down versions often get the biggest 'discount'."},
  {"label":"CHECK 3","shop":"","big":"SELLER","name":"Check who sells it","line":"Sold by Amazon is safest for returns."}],
 "tip":{"label":"OUR DATA","title":"We track Amazon prices daily","rows":["59% of 866 gifts changed price in 13 days","Some went UP before Christmas","Free price history on our site"]},
 "endq":"Best Boxing Day bargain you've ever had?","endsub":"Free Amazon price history","footpre":"Price history → ",
 "caption":"Boxing Day: how to spot a real deal 🛍️ Check the price history (not the 'was' price), the exact model and who sells it. We track Amazon prices every day: 59% of 866 popular gifts changed price in 13 days.\n\nType {url} into your browser for free price history.\n\n(We may earn commission from links on our site.)\n\n#boxingday #boxingdaysales #ukdeals #moneysaving #christmasuk"}),
("27-sun-1930-amazondevices","sun",{
 "kicker":"BOXING DAY SALES","hook":"3 Boxing Day buys that are usually worth it","sub":"Based on our price tracking","countup":True,
 "picks":[
  {"label":"READERS","shop":"Amazon","big":"KINDLE","name":"Kindles","line":"Amazon's own devices hit some of their lowest prices of the month."},
  {"label":"TV","shop":"Amazon","big":"FIRE TV","name":"Fire TV Sticks","line":"Cheap upgrade for any older TV."},
  {"label":"SMART HOME","shop":"Amazon","big":"ECHO","name":"Echo speakers and displays","line":"Often near their best prices in the sales."}],
 "tip":{"label":"BEFORE YOU BUY","title":"Check, then buy","rows":["Look at the price history","Newest generation is in the title","Returns still apply"]},
 "endq":"What are you buying in the sales?","endsub":"Today's price on every pick",
 "caption":"3 Boxing Day buys that are usually worth it 🛍️ Kindles, Fire TV Sticks and Echo devices: our tracking shows Amazon's own devices hit some of their lowest prices of the month.\n\nType {url} into your browser for today's prices.\n\n(We may earn commission from links on our site.)\n\n#boxingday #boxingdaysales #kindle #ukdeals #christmasuk"}),
]
caps={}
for name,day,S in D:
    cap=S.pop("caption")
    for ch,u in (("tt","snappedupdeals.co.uk/tt"),("ig","snappedupdeals.co.uk/ig")):
        s=dict(S); s["swipe"]="Watch for all 3 ↓"; s["url"]=u; s["foot"]=S.get("footpre","Today's price → ")+u; s["follow"]=FOLLOW
        json.dump(s,open(f"{name}.{ch}.json","w"),indent=1,ensure_ascii=False)
    caps[name]={"day":day,"time":"19:30 TikTok / 19:00 Instagram","caption_tt":cap.replace("{url}","snappedupdeals.co.uk/tt"),"caption_ig":cap.replace("{url}","snappedupdeals.co.uk/ig")}
json.dump(caps,open("captions.json","w"),indent=1,ensure_ascii=False)
