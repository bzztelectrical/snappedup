import json
FOLLOW="Follow for a new list every day"
D=[
("01-mon-1230-cybermonday", "mon","12:30","12:00", {
 "kicker":"CYBER MONDAY · ENDS TONIGHT","hook":"Cyber Monday: our 3 most-checked deals","sub":"Amazon's sale ends at midnight","countup":True,
 "picks":[
  {"label":"AUDIO","shop":"Amazon · Apple","img":"../img/airpods-pro3.png","name":"AirPods Pro 3","line":"Our most-read page this week. We check the price every day."},
  {"label":"GAMING","shop":"Amazon · Argos · Currys","img":"../img/dualsense.png","name":"PS5 bundles + pads","line":"Consoles, bundles and the DualSense pad, compared across shops."},
  {"label":"HAIR","shop":"Amazon · Argos · Dyson","img":"../img/airwrap-id.png","name":"Dyson Airwrap i.d.","line":"Which shop is cheapest today, and which Airwrap to get."}],
 "tip":{"label":"BEFORE MIDNIGHT","title":"Check 3 things","rows":["Compare with last month's price, not the 'was' price","Check who sells it: Amazon or a shop you know","Buying a gift? Check the returns date runs past Christmas"]},
 "endq":"Did you buy anything this Black Friday?","endsub":"Today's price on every pick",
 "caption":"Cyber Monday ends tonight 🚨 These are the 3 deals people checked most on our site this week: AirPods Pro 3, PS5 bundles and the Dyson Airwrap i.d. Prices checked daily.\n\nType {url} into your browser for today's prices.\n\n(We may earn commission from links on our site.)\n\n#cybermonday #cybermondayuk #airpodspro3 #ps5 #ukdeals"}),
("02-tue-1930-secretsanta20","tue","19:30","19:00",{
 "kicker":"SECRET SANTA","hook":"Secret Santa gifts under £20 they'll keep","sub":"Amazon prices checked 30 Nov","countup":True,
 "picks":[
  {"label":"FOR THE DESK","shop":"Amazon","big":"LEGO","name":"LEGO Botanicals Happy Plants","line":"A quick build that ends up as plants nobody has to water."},
  {"label":"FOR THE TIRED ONE","shop":"Amazon","big":"SHHH","name":"Loop Quiet 2 ear plugs","line":"Soft, reusable ear plugs for the commute, the office or a snoring partner."},
  {"label":"FOR THE 80s KID","shop":"Amazon","big":"88 MPH","name":"LEGO Back to the Future Time Machine","line":"The DeLorean as a Speed Champions set. Pure nostalgia under £20."}],
 "tip":{"label":"SECRET SANTA RULES","title":"Cheap but not rubbish","rows":["Something they'll use, not just unwrap","Put a gift receipt in the card","Order early: December delivery gets busy"]},
 "endq":"What's the worst Secret Santa you've ever had?","endsub":"Today's price on every pick",
 "caption":"3 Secret Santa gifts under £20 that people actually keep 🎁 LEGO Happy Plants, Loop Quiet 2 ear plugs and the LEGO Back to the Future DeLorean. Amazon prices checked 30 Nov.\n\nType {url} into your browser for today's prices.\n\n(We may earn commission from links on our site.)\n\n#secretsanta #secretsantagifts #christmasgiftsuk #giftideas #ukdeals"}),
("03-wed-1930-gamers50","wed","19:30","19:00",{
 "kicker":"GIFTS FOR GAMERS","hook":"Gamer gifts under £50 they'll actually use","sub":"Amazon prices checked 30 Nov","countup":True,
 "picks":[
  {"label":"PLAYSTATION","shop":"Amazon","img":"../img/dualsense.png","name":"PS5 DualSense controller","line":"Pads wear out, and a second one means someone else can play too."},
  {"label":"XBOX + PC","shop":"Amazon","img":"../img/xbox.png","name":"Xbox Wireless Controller","line":"Works with Xbox, Windows PCs and phones, so it suits PC gamers too."},
  {"label":"FOR SWITCH 2","shop":"Amazon","big":"45W","name":"INIU 45W power bank","line":"Fast enough to charge a Switch 2 on the go. Under £20."}],
 "tip":{"label":"BEFORE YOU BUY","title":"Check the console first","rows":["PS5 pads don't work on Xbox, and Xbox pads don't work on PS5","Check the colour they already have","Gift cards beat guessing the game"]},
 "endq":"PlayStation or Xbox?","endsub":"Today's price on every pick",
 "caption":"Gamer gifts under £50 they'll actually use 🎮 A DualSense, an Xbox controller and a power bank fast enough for a Switch 2. Amazon prices checked 30 Nov.\n\nType {url} into your browser for today's prices.\n\n(We may earn commission from links on our site.)\n\n#gamergifts #ps5 #xbox #christmasgiftsuk #ukdeals"}),
("04-thu-1930-audible","thu","19:30","19:00",{
 "kicker":"ENDS 17 DECEMBER","hook":"Audible for 99p a month: 2 weeks left","sub":"For eligible members · 3 months","countup":True,
 "picks":[
  {"label":"THE OFFER","shop":"Audible via Amazon","big":"99p","name":"99p a month for 3 months","line":"Audible's Christmas offer for eligible members. Ends 17 December."},
  {"label":"BONUS","shop":"Audible","big":"+£10","name":"Plus a £10 Audible bonus","line":"Extra Audible credit on top, for eligible members."},
  {"label":"REMEMBER","shop":"Audible","big":"CANCEL","name":"Set a reminder","line":"It renews at the normal price after 3 months unless you cancel. Books you get are yours to keep."}],
 "tip":{"label":"GOOD TO KNOW","title":"Before you sign up","rows":["Sign up in a web browser, not the app","Eligibility depends on past trials","You can cancel any time"]},
 "endq":"Best audiobook you've ever listened to?","endsub":"How to claim + how to cancel","footpre":"How to claim → ",
 "caption":"2 weeks left to get Audible for 99p a month 🎧 3 months at 99p plus a £10 bonus, for eligible members, until 17 December. Set a reminder to cancel if you only want the 3 months.\n\nType {url} into your browser for how to claim.\n\n(We may earn commission from links on our site.)\n\n#audible #audiobooks #booktok #christmasuk #ukdeals"}),
("05-fri-1930-him50","fri","19:30","19:00",{
 "kicker":"CHRISTMAS GIFTS FOR HIM","hook":"3 gifts for him under £50 he'll use every week","sub":"Prices checked 30 Nov","countup":True,
 "picks":[
  {"label":"EVERY MORNING","shop":"Amazon","img":"../img/oneblade.png","name":"Philips OneBlade 360","line":"Trims, edges and shaves with one tool. The blade lasts about 4 months."},
  {"label":"EVERY FILM NIGHT","shop":"Amazon","big":"4K","name":"Fire TV Stick 4K Plus","line":"Turns any TV with HDMI into a fast 4K smart TV."},
  {"label":"EVERY WEEKEND","shop":"Currys","big":"JBL","name":"JBL Go 5 speaker","line":"Small, loud and waterproof. Goes from the shower to the garden."}],
 "tip":{"label":"BEFORE YOU BUY","title":"Pick what he'll use","rows":["Beard? OneBlade. Old TV? Fire Stick","Check his TV has a spare HDMI port","Gift receipt in the card"]},
 "endq":"What's the best gift you've given a bloke?","endsub":"Today's price on every pick",
 "caption":"3 Christmas gifts for him under £50 he'll use every week 🎁 Philips OneBlade 360, Fire TV Stick 4K Plus and the JBL Go 5. Prices checked 30 Nov.\n\nType {url} into your browser for today's prices.\n\n(We may earn commission from links on our site.)\n\n#giftsforhim #christmasgiftsforhim #christmasgiftsuk #giftideas #ukdeals"}),
("06-sat-1930-her","sat","19:30","19:00",{
 "kicker":"CHRISTMAS GIFTS FOR HER","hook":"3 gifts for her that feel like more than they cost","sub":"Cosy, sweet and a treat","countup":True,
 "picks":[
  {"label":"COSY","shop":"Dunelm","big":"WARM","name":"Dunelm Fleece Electric Throw","line":"A heated throw for the sofa. Cheaper to run than the heating."},
  {"label":"SWEET","shop":"John Lewis","big":"29 PIECES","name":"Hotel Chocolat Everything box","line":"A bit of every Hotel Chocolat favourite in one box."},
  {"label":"TREAT","shop":"John Lewis","big":"GLOW","name":"Charlotte Tilbury Pillow Talk set","line":"The famous Pillow Talk shades in one gift set."}],
 "tip":{"label":"BEFORE YOU BUY","title":"Get it right","rows":["Check the throw size fits her sofa","Chocolate: check for allergies first","Make-up: Pillow Talk suits most skin tones"]},
 "endq":"Cosy, sweet or treat?","endsub":"Today's price on every pick",
 "caption":"3 Christmas gifts for her that feel like more than they cost 🎁 A Dunelm heated throw, the Hotel Chocolat Everything box and the Charlotte Tilbury Pillow Talk set.\n\nType {url} into your browser for today's prices.\n\n(We may earn commission from links on our site.)\n\n#giftsforher #christmasgiftsforher #christmasgiftsuk #giftideas #ukdeals"}),
("07-sun-1930-stocking","sun","19:30","19:00",{
 "kicker":"STOCKING FILLERS","hook":"Stocking fillers for adults that aren't rubbish","sub":"Amazon prices checked 30 Nov","countup":True,
 "picks":[
  {"label":"FOR THE OLD TV","shop":"Amazon","big":"HD","name":"Fire TV Stick HD","line":"Turns any TV with HDMI into a smart TV. Under £20."},
  {"label":"FOR THE COMMUTE","shop":"Amazon","big":"POP+","name":"JLab Go Air Pop+ earbuds","line":"Cheap wireless earbuds that don't feel cheap. Under £25."},
  {"label":"FOR EVERYONE","shop":"Amazon","big":"USB-C","name":"Anker USB-C cables","line":"Nobody ever has enough cables. Fast-charging and tough."}],
 "tip":{"label":"STOCKING RULES","title":"Small, useful, fun","rows":["One useful thing, one fun thing, one treat","Check their phone charges by USB-C","Keep receipts: Christmas returns run into January"]},
 "endq":"Best stocking filler you've ever had?","endsub":"Today's price on every pick",
 "caption":"Stocking fillers for adults that aren't rubbish 🧦 Fire TV Stick HD, JLab Go Air Pop+ earbuds and Anker USB-C cables. Amazon prices checked 30 Nov.\n\nType {url} into your browser for today's prices.\n\n(We may earn commission from links on our site.)\n\n#stockingfillers #stockingfillersforadults #christmasgiftsuk #giftideas #ukdeals"}),
]
caps={}
for name,day,tt,ig,S in D:
    cap=S.pop("caption")
    for ch,u in (("tt","snappedupdeals.co.uk/tt"),("ig","snappedupdeals.co.uk/ig")):
        s=dict(S); s["swipe"]="Swipe for all 3 →"; s["url"]=u; s["foot"]=S.get("footpre","Today's price → ")+u; s["follow"]=FOLLOW if ch=="tt" else "Follow for a new list every day"
        json.dump(s,open(f"{name}.{ch}.json","w"),indent=1,ensure_ascii=False)
    caps[name]={"day":day,"tiktok_time":tt,"instagram_time":ig,"caption_tt":cap.replace("{url}","snappedupdeals.co.uk/tt"),"caption_ig":cap.replace("{url}","snappedupdeals.co.uk/ig")}
json.dump(caps,open("captions.json","w"),indent=1,ensure_ascii=False)
