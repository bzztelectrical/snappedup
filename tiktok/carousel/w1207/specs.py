import json
# Week 7–13 Dec 2026. No prices on slides (they go stale); budgets in hooks verified against Amazon API prices of 6 Dec.
# Every pick is on Amazon. One reel per day for TikTok (/tt) and Instagram (/ig), same design.
FOLLOW="Follow for a new list every day"
D=[
("07-mon-1930-teens","mon",{
 "kicker":"GIFTS FOR TEENS","hook":"3 gifts for teens under £25 they won't roll their eyes at","sub":"Amazon picks, checked this week","countup":True,
 "picks":[
  {"label":"FOR THE BUS","shop":"Amazon","big":"BASS","name":"Soundcore P20i earbuds","line":"Wireless earbuds from Anker that sound far better than the price."},
  {"label":"FOR THE 1% PHONE","shop":"Amazon","big":"10K","name":"Anker 10,000mAh power bank","line":"Two full phone charges in a pocket-sized brick."},
  {"label":"FOR THE GAMER","shop":"Amazon","img":"../img/dualsense.png","name":"Minecraft for PS5","line":"The game every 8 to 15 year old still plays. Disc version."}],
 "tip":{"label":"TEEN RULES","title":"Don't guess the cool thing","rows":["Useful beats trendy: chargers and earbuds get used","Check their console before buying a game","Gift receipt in the card, always"]},
 "endq":"What did you want for Christmas at 15?","endsub":"Today's price on every pick",
 "caption":"3 gifts for teens under £25 they won't roll their eyes at 🎁 Soundcore P20i earbuds, an Anker power bank and Minecraft for PS5.\n\nType {url} into your browser for today's prices.\n\n(We may earn commission from links on our site.)\n\n#giftsforteens #teengifts #christmasgiftsuk #giftideas #ukdeals"}),
("08-tue-1930-mum","tue",{
 "kicker":"CHRISTMAS GIFTS FOR MUM","hook":"3 gifts for mum that aren't another candle","sub":"Cosy, calm and clever","countup":True,
 "picks":[
  {"label":"COSY","shop":"Amazon","big":"WARM","name":"Electric heated throw","line":"Warm on the sofa without heating the whole house."},
  {"label":"CALM","shop":"Amazon","big":"ORCHID","name":"LEGO Botanicals Orchid","line":"An evening build that ends up as a flower that never dies."},
  {"label":"CLEVER","shop":"Amazon","big":"ALEXA","name":"Echo Pop","line":"Radio, timers and reminders by voice, for the kitchen."}],
 "tip":{"label":"BEFORE YOU BUY","title":"Make it hers","rows":["Throw: check it has an auto shut-off","LEGO Botanicals suit adults who've never built LEGO","Echo needs home Wi-Fi"]},
 "endq":"What's the best gift your mum ever got?","endsub":"Today's price on every pick",
 "caption":"3 Christmas gifts for mum that aren't another candle 🎁 A heated throw, the LEGO Botanicals Orchid and an Echo Pop.\n\nType {url} into your browser for today's prices.\n\n(We may earn commission from links on our site.)\n\n#giftsformum #christmasgiftsformum #christmasgiftsuk #giftideas #ukdeals"}),
("09-wed-1930-audible","wed",{
 "kicker":"ENDS 17 DECEMBER","hook":"Audible for 99p a month: last 8 days","sub":"For eligible members · 3 months","countup":True,
 "picks":[
  {"label":"THE OFFER","shop":"Audible via Amazon","big":"99p","name":"99p a month for 3 months","line":"Audible's Christmas offer for eligible members. Ends 17 December."},
  {"label":"BONUS","shop":"Audible","big":"+£10","name":"Plus a £10 Audible bonus","line":"Extra Audible credit on top, for eligible members."},
  {"label":"REMEMBER","shop":"Audible","big":"CANCEL","name":"Set a reminder","line":"It renews at the normal price after 3 months unless you cancel. Books you get are yours to keep."}],
 "tip":{"label":"GOOD TO KNOW","title":"Before you sign up","rows":["Sign up in a web browser, not the app","Eligibility depends on past trials","You can cancel any time"]},
 "endq":"Best audiobook you've ever listened to?","endsub":"How to claim + how to cancel","footpre":"How to claim → ",
 "caption":"Last 8 days to get Audible for 99p a month 🎧 3 months at 99p plus a £10 bonus, for eligible members, until 17 December. Set a reminder to cancel if you only want the 3 months.\n\nType {url} into your browser for how to claim.\n\n(We may earn commission from links on our site.)\n\n#audible #audiobooks #booktok #christmasuk #ukdeals"}),
("10-thu-1930-dad","thu",{
 "kicker":"CHRISTMAS GIFTS FOR DAD","hook":"3 gifts for dad under £25 he'll actually use","sub":"Amazon picks, checked this week","countup":True,
 "picks":[
  {"label":"EVERY MORNING","shop":"Amazon","img":"../img/oneblade.png","name":"Philips OneBlade","line":"Trims, edges and shaves with one tool."},
  {"label":"NEVER LOSE KEYS","shop":"Amazon","big":"AIRTAG","name":"Apple AirTag","line":"Clip it to his keys. Finds them with an iPhone."},
  {"label":"ONE FOR HIM","shop":"Amazon","big":"FACE","name":"Bulldog skincare set","line":"Face wash, moisturiser and scrub. He'll use it, he just won't buy it."}],
 "tip":{"label":"BEFORE YOU BUY","title":"Check two things","rows":["AirTag needs an iPhone","OneBlade blades last about 4 months","Gift receipt in the card"]},
 "endq":"What does your dad say he wants? (Nothing.)","endsub":"Today's price on every pick",
 "caption":"3 Christmas gifts for dad under £25 he'll actually use 🎁 Philips OneBlade, an Apple AirTag and a Bulldog skincare set.\n\nType {url} into your browser for today's prices.\n\n(We may earn commission from links on our site.)\n\n#giftsfordad #christmasgiftsfordad #christmasgiftsuk #giftideas #ukdeals"}),
("11-fri-1930-secretsanta10","fri",{
 "kicker":"SECRET SANTA","hook":"Secret Santa under £10 that doesn't look cheap","sub":"Office party season","countup":True,
 "picks":[
  {"label":"SAFE BET","shop":"Amazon","big":"LINDOR","name":"Lindt Lindor big box","line":"The gift nobody has ever been disappointed by."},
  {"label":"FOR THE WHISKY FAN","shop":"Amazon","big":"ICE","name":"Whisky stones set","line":"Chills a drink without watering it down."},
  {"label":"FOR THE COMMUTER","shop":"Amazon","big":"HOT","name":"Thermos travel mug","line":"Keeps tea hot on the way in. Fits car cup holders."}],
 "tip":{"label":"SECRET SANTA RULES","title":"Cheap but not rubbish","rows":["Something they'll use, not just unwrap","Check for allergies before chocolate","Gift receipt in the card"]},
 "endq":"Worst Secret Santa you've ever had?","endsub":"Today's price on every pick",
 "caption":"Secret Santa under £10 that doesn't look cheap 🎁 A big box of Lindor, whisky stones and a Thermos travel mug.\n\nType {url} into your browser for today's prices.\n\n(We may earn commission from links on our site.)\n\n#secretsanta #secretsantagifts #christmasgiftsuk #giftideas #ukdeals"}),
("12-sat-1930-kids20","sat",{
 "kicker":"KIDS' GIFTS","hook":"3 kids' gifts under £20 that get played with","sub":"Toddlers to 10 year olds","countup":True,
 "picks":[
  {"label":"AGE 1–3","shop":"Amazon","big":"1-2-3","name":"LEGO DUPLO Number Train","line":"Big bricks that teach counting while they build."},
  {"label":"AGE 4–7","shop":"Amazon","big":"GUESS","name":"Hedbanz Junior PAW Patrol","line":"A silly guessing game the whole family can play."},
  {"label":"AGE 8+","shop":"Amazon","big":"88 MPH","name":"LEGO Back to the Future DeLorean","line":"A Speed Champions set dads will want to build too."}],
 "tip":{"label":"BEFORE YOU BUY","title":"Check the box","rows":["Follow the age on the box: small parts matter","Batteries? Buy them now","Hide it somewhere they won't look"]},
 "endq":"What toy did you love most as a kid?","endsub":"Today's price on every pick",
 "caption":"3 kids' gifts under £20 that actually get played with 🎁 LEGO DUPLO Number Train, Hedbanz Junior PAW Patrol and the LEGO Back to the Future DeLorean.\n\nType {url} into your browser for today's prices.\n\n(We may earn commission from links on our site.)\n\n#kidsgifts #christmasgiftsforkids #christmasgiftsuk #giftideas #ukdeals"}),
("13-sun-1930-delivery","sun",{
 "kicker":"12 DAYS TO CHRISTMAS","hook":"Don't get caught out by Christmas delivery","sub":"3 things to do this week","countup":True,
 "picks":[
  {"label":"THIS WEEK","shop":"Any shop","big":"ORDER","name":"Order the big gifts now","line":"Delivery slows every year in the last week before Christmas."},
  {"label":"PRIME TRIAL","shop":"Amazon","big":"FREE","name":"30-day Prime free trial","line":"Free one-day delivery on Prime items. Cancel before it ends if you don't want it."},
  {"label":"JUST IN CASE","shop":"Any shop","big":"RECEIPT","name":"Ask for gift receipts","line":"Christmas returns usually run into January."}],
 "tip":{"label":"GOOD TO KNOW","title":"Before you order","rows":["Check the delivery date on the product page","Prime trial: set a reminder to cancel","Gift wrap costs extra: wrap it yourself"]},
 "endq":"Are you done with your Christmas shopping?","endsub":"Christmas gifts that arrive in time",
 "caption":"12 days to Christmas: don't get caught out by delivery 🎄 Order the big gifts this week, use a Prime free trial for free one-day delivery on Prime items (set a reminder to cancel), and ask for gift receipts.\n\nType {url} into your browser for gifts that arrive in time.\n\n(We may earn commission from links on our site.)\n\n#christmasdelivery #christmasshopping #christmasuk #amazonprime #ukdeals"}),
]
caps={}
for name,day,S in D:
    cap=S.pop("caption")
    for ch,u in (("tt","snappedupdeals.co.uk/tt"),("ig","snappedupdeals.co.uk/ig")):
        s=dict(S); s["swipe"]="Watch for all 3 ↓"; s["url"]=u; s["foot"]=S.get("footpre","Today's price → ")+u; s["follow"]=FOLLOW
        json.dump(s,open(f"{name}.{ch}.json","w"),indent=1,ensure_ascii=False)
    caps[name]={"day":day,"time":"19:30 TikTok / 19:00 Instagram","caption_tt":cap.replace("{url}","snappedupdeals.co.uk/tt"),"caption_ig":cap.replace("{url}","snappedupdeals.co.uk/ig")}
json.dump(caps,open("captions.json","w"),indent=1,ensure_ascii=False)
