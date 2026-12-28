import json
# Week 28 Dec 2026 - 3 Jan 2027. No prices or budgets on slides or hooks. Every product pick is on Amazon. Same design as w1221.
FOLLOW="Follow for a new list every day"
TT="Type snappedupdeals.co.uk/tt into your browser for "; IG="Tap the link in our bio for "; AD="(We may earn commission from links on our site.)"
D=[
("28-mon-1930-giftcard","mon",{
 "kicker":"GOT A GIFT CARD?","hook":"Got an Amazon gift card? Do this first","sub":"Before you spend it","countup":True,
 "picks":[
  {"label":"STEP 1","shop":"","big":"ADD IT","name":"Add it to your account","line":"The balance waits there, so you can't lose the card."},
  {"label":"STEP 2","shop":"","big":"WAIT","name":"Don't rush","line":"Make a list and watch the prices for a few days."},
  {"label":"STEP 3","shop":"","big":"CHECK","name":"Check the price history","line":"Some sale prices were lower before Christmas."}],
 "tip":{"label":"WORTH KNOWING","title":"Spend it well","rows":["You can use part of it and keep the rest","Pay the difference with your card","Check who sells it before you buy"]},
 "endq":"What are you spending yours on?","endsub":"Ideas for every gift card","footpre":"Gift ideas → "},
 "Got an Amazon gift card for Christmas? 🎁 Add it to your account so you can't lose it, make a list, and check the price history before you spend it.","gift card ideas and free price history.","#giftcard #amazonfinds #januarysales #moneysaving #ukdeals"),
("29-tue-1930-homecuts","tue",{
 "kicker":"SALES CHECK","hook":"3 sale buys worth checking this week","sub":"From our daily price tracking","countup":True,
 "picks":[
  {"label":"FLOORS","shop":"Amazon","big":"VACUUM","name":"Cordless vacuums","line":"Some Dyson prices really have dropped since Boxing Day."},
  {"label":"HARD FLOORS","shop":"Amazon","big":"MOP","name":"Wet and dry floor cleaners","line":"Vacuum and mop in one go. Big price swings this month."},
  {"label":"CARPETS","shop":"Amazon","big":"CARPET","name":"Carpet cleaners","line":"Good after a house full of guests."}],
 "tip":{"label":"BEFORE YOU BUY","title":"Is it a real deal?","rows":["Compare with last month, not the 'was' price","Check the exact model","Prices can change by lunchtime"]},
 "endq":"What are you waiting to go on sale?","endsub":"Today's price on every pick"},
 "3 sale buys worth checking this week 🧹 Cordless vacuums, wet and dry floor cleaners and carpet cleaners. We check Amazon prices every day, so you can see which ones really dropped.","today's prices and price history.","#januarysales #cleantok #dyson #homehacks #ukdeals"),
("30-wed-1930-returns","wed",{
 "kicker":"WRONG GIFT?","hook":"Unwanted gift? 3 things to do now","sub":"Don't leave it too late","countup":True,
 "picks":[
  {"label":"STEP 1","shop":"","big":"RECEIPT","name":"Find the gift receipt","line":"Without one, you may only be offered a voucher or nothing."},
  {"label":"STEP 2","shop":"","big":"DATE","name":"Check the last return date","line":"Many shops give extra time at Christmas, but not all."},
  {"label":"STEP 3","shop":"","big":"SEALED","name":"Keep it unopened","line":"Most shops want it unused, in its packaging."}],
 "tip":{"label":"IF IT'S FAULTY","title":"That's different","rows":["Ask the buyer to contact the shop","The shop has to deal with it, not the maker","Act quickly"]},
 "endq":"Return it, regift it or keep it?","endsub":"Christmas return dates by shop","footpre":"Return dates → "},
 "Unwanted Christmas gift? 🎁 Find the gift receipt, check the shop's last return date and keep it unopened.","Christmas return dates by shop.","#returns #christmasuk #moneysaving #lifehacks #ukdeals"),
("31-thu-1930-declutter","thu",{
 "kicker":"NEW YEAR RESET","hook":"3 small jobs for a tidier 2027","sub":"Ten minutes each","countup":True,
 "picks":[
  {"label":"JOB 1","shop":"Amazon","big":"DRAWER","name":"Sort one drawer","line":"Drawer dividers stop it filling back up."},
  {"label":"JOB 2","shop":"Amazon","big":"SHOES","name":"Clear the hallway","line":"A shoe rack by the door saves the most mess."},
  {"label":"JOB 3","shop":"Amazon","big":"BOXES","name":"Box up Christmas","line":"Label each box so next year is easy."}],
 "tip":{"label":"BEFORE YOU BUY","title":"Measure first","rows":["Measure the space and the door","Clear out before you buy storage","See-through boxes save time"]},
 "endq":"Which job are you putting off?","endsub":"Storage picks with today's prices","footpre":"Storage ideas → "},
 "3 small jobs for a tidier 2027 ✨ Sort one drawer, clear the hallway and box up Christmas with labels. Ten minutes each. Happy New Year's Eve!","storage ideas with today's prices.","#newyearreset #organisation #declutter #homehacks #ukdeals"),
("01-fri-1930-homegym","fri",{
 "kicker":"HAPPY NEW YEAR","hook":"Start a home gym with just 3 things","sub":"No big machine needed","countup":True,
 "picks":[
  {"label":"START HERE","shop":"Amazon","big":"MAT","name":"A yoga mat","line":"For stretching, core work and saving your knees."},
  {"label":"STRENGTH","shop":"Amazon","big":"BANDS","name":"Resistance bands","line":"They fit in a drawer and work your whole body."},
  {"label":"NEXT STEP","shop":"Amazon","big":"WEIGHTS","name":"Adjustable dumbbells","line":"One pair does the job of a whole rack."}],
 "tip":{"label":"KEEP IT GOING","title":"Start small","rows":["Pick two days a week","Leave the mat out where you'll see it","Buy more only when you need it"]},
 "endq":"What's your 2027 goal?","endsub":"Home fitness picks with today's prices","footpre":"Fitness picks → "},
 "Happy New Year! 🎉 Start a home gym with just 3 things: a yoga mat, resistance bands and adjustable dumbbells. No big machine needed.","home fitness picks with today's prices.","#newyear2027 #homegym #homeworkout #fitnessuk #ukdeals"),
("02-sat-1930-offseason","sat",{
 "kicker":"THINK AHEAD","hook":"3 summer things to look at in January","sub":"Before everyone else wants them","countup":True,
 "picks":[
  {"label":"HOT NIGHTS","shop":"Amazon","big":"FAN","name":"A tower fan","line":"Good ones can sell out in the first heatwave."},
  {"label":"WEEKENDS AWAY","shop":"Amazon","big":"TENT","name":"A tent","line":"Time to put it up once in the garden and check it."},
  {"label":"OUTSIDE","shop":"Amazon","big":"GARDEN","name":"Garden furniture","line":"More choice now than on the first sunny weekend."}],
 "tip":{"label":"BEFORE YOU BUY","title":"Plan it","rows":["Check you can store it until spring","Read how long the returns last","Watch the price for a few weeks"]},
 "endq":"What do you always buy too late?","endsub":"Today's price on every pick"},
 "3 summer things to look at in January ☀️ A tower fan, a tent and garden furniture, before everyone else wants them.","today's prices.","#moneysavingtips #planahead #summerprep #gardenuk #ukdeals"),
("03-sun-1930-backtowork","sun",{
 "kicker":"BACK TO WORK","hook":"3 swaps that save money every week","sub":"Easy ones for January","countup":True,
 "picks":[
  {"label":"COFFEE","shop":"Amazon","big":"MUG","name":"A travel mug","line":"Make it at home and take it with you."},
  {"label":"LUNCH","shop":"Amazon","big":"FLASK","name":"A food flask","line":"Last night's leftovers, still hot at lunchtime."},
  {"label":"DINNER","shop":"Amazon","big":"COOKER","name":"A slow cooker","line":"Put it on in the morning, skip the takeaway."}],
 "tip":{"label":"MAKE IT STICK","title":"The night before","rows":["Fill the kettle and set out the mug","Pack lunch while you clear up dinner","Cook double and freeze half"]},
 "endq":"What's your best money-saving swap?","endsub":"Today's price on every pick"},
 "Back to work tomorrow? 3 swaps that save money every week ☕ A travel mug, a food flask and a slow cooker.","today's prices.","#moneysaving #backtowork #januaryblues #mealprep #ukdeals"),
]
caps={}
for name,day,S,lead,cta,tags in D:
    for ch,u in (("tt","snappedupdeals.co.uk/tt"),("ig","snappedupdeals.co.uk/ig")):
        s=dict(S); s["swipe"]="Watch for all 3 ↓"; s["url"]=u; s["foot"]=S.get("footpre","Today's price → ")+u; s["follow"]=FOLLOW
        json.dump(s,open(f"{name}.{ch}.json","w"),indent=1,ensure_ascii=False)
    caps[name]={"day":day,"time":"19:30 TikTok / 19:00 Instagram","caption_tt":f"{lead}\n\n{TT}{cta}\n\n{AD}\n\n{tags}","caption_ig":f"{lead}\n\n{IG}{cta}\n\n{AD}\n\n{tags}"}
json.dump(caps,open("captions.json","w"),indent=1,ensure_ascii=False)
