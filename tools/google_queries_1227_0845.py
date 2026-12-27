# 27 Dec 08:45 (owner sent a reel on this method): Search Console queries (3 months, 512 of them) matched to the page that shows for each, and answered on it.
src=open("tools/stale_1227_0630.py").read(); exec(src[:src.index('redo("beats')])
src2=open("tools/stale_1227_0630.py").read(); i=src2.index("def sec("); exec(src2[i:src2.index('W="### Will the Ninja"')])
def qas(s,items):  # add Q&As just before "See also:"; skip ones already there
    p=load(s); b=p["body"]; t="".join(f"### {q}\n\n{a}\n\n" for q,a in items if f"### {q}\n" not in b)
    k=b.rfind("See also:"); p["body"]=(b[:k]+t+b[k:]) if k>=0 else b.rstrip()+"\n\n"+t.rstrip()
    p["updated"]="2026-12-27"; save(s,p)
def meta(s,**kw): p=load(s); p.update(kw); p["updated"]="2026-12-27"; save(s,p)
# 1 Dyson Airwrap (94 impressions, position 14.6): "will the dyson airwrap go on sale", "how much does the dyson airwrap cost", "cheapest place to buy dyson airwrap", "buy dyson airwrap", "dyson airwrap sale uk"
meta("dyson-airwrap-deals-uk",title="Dyson Airwrap price UK: today's cost, the best sale price and when it goes on sale",seoTitle="Dyson Airwrap Price & Sale UK: {{p:B0HKY6WT94}} Today (Cost Checked {{checked}})",
 description="How much does the Dyson Airwrap cost in the UK, where is it cheapest and when does it go on sale? Amazon prices for the i.d., Origin and Co-anda 2x, checked every morning.")
qas("dyson-airwrap-deals-uk",[("When do Dyson Airwraps go on sale?","The biggest cuts come in Black Friday week, the Boxing Day and January sales, and Amazon's Prime events. Prices also dip in between: on Amazon, the Origin was £266.11 for a day in early December."),
 ("Where is the cheapest place to buy a Dyson Airwrap?",f"Compare Amazon with Dyson's own outlet, Argos, Boots and John Lewis on the day, because the lowest price moves around. On Amazon UK today the i.d. is {P('B0HKY6WT94')} and the Origin is {P('B0HBBN8LF1')}. Avoid prices far below these from sellers you don't know, as fake Airwraps are common.")])
# 2 Kindle Unlimited (137, position 16.7): "kindle unlimited uk free trial", "30 day free trial", "free trial 3 months 2026", "student discount", "offer 2026"
p=load("kindle-unlimited-free-trial-uk")
KP,KB,KC="B0CFPWLGF2","B0G4SM81G1",None
p["title"]="Kindle Unlimited free trial UK: 30 days free, 3-month offers, cost and how to cancel"; p["seoTitle"]="Kindle Unlimited Free Trial UK: 30 Days Free or 3 Months?"
p["description"]="Kindle Unlimited UK free trial: 30 days free, then £9.49 a month. When the 3-month offers come round, whether students get a discount, and how to cancel."
p["intro"]=f"**Kindle Unlimited's UK free trial is 30 days, then it's £9.49 a month, and you can cancel at any time. Some accounts are offered three months instead, free or for 99p, usually around Prime events, Black Friday and Christmas. Open Amazon's sign-up page to see which one your account gets now.**\n\nYou don't need a Kindle: the free Kindle app works on any phone or tablet. If you want one, on Amazon UK today ({{{{checked}}}}) the **Kindle Paperwhite is {T(KP)}** and the **basic Kindle is {T(KB)}**."
b=p["body"]; i=b.index("### Is there a Kindle Unlimited deal for Christmas 2026?"); j=b.find("\n###",i+5); p["body"]=b[:i]+(b[j+1:] if j>0 else "")
keep=p["deals"][0]; p["deals"]=[keep,pcard("Amazon Kindle Paperwhite, 16GB",KP,"Best Kindle for most people"),pcard("Amazon Kindle, 16GB",KB,"Cheapest Kindle")]; p["updated"]="2026-12-27"; save("kindle-unlimited-free-trial-uk",p)
qas("kindle-unlimited-free-trial-uk",[("Can I get 3 months of Kindle Unlimited free?","Sometimes. Amazon offered three months free to some Prime members in October 2026, and three months for 99p in Black Friday week. These offers are for selected accounts, mostly people who haven't subscribed recently. Sign in and open the Kindle Unlimited page to see yours."),
 ("Is there a Kindle Unlimited student discount?","Not in the UK, as far as we can find. Students can get [Prime Student](/guides/prime-student-uk/) free for six months, which includes Prime Reading, a smaller library of free books.")])
# 3 Treadmills (142): "treadmills sale" 12.6, "treadmill sale uk" 11, "treadmill sale" 25.9, "treadmill sales", "running machine", "discount treadmill"
meta("treadmill-deals-uk",title="Treadmill sale UK: best January deals on treadmills and walking pads",seoTitle="Treadmill Sale UK: January Deals from {{p:B0DN5LCDCM}} (Checked {{checked}})",
 description="Treadmills on sale in the UK now: today's Amazon prices for walking pads and folding running machines, what a good price is, and which type to buy.")
p=load("treadmill-deals-uk"); have={d["url"][-10:] for d in p["deals"]}
for c in [("Folding treadmill, 1 to 12km/h, 3.0HP","B0H6JSRN4G","Best cheap one for jogging","Goes up to 12km/h as listed."),("Foldable walking pad, 15% incline","B0H558V4Q4","Steepest incline")]:
    if c[1] not in have: p["deals"].insert(3,pcard(*c))
p["intro"]=f"**Short answer (checked {{{{checked}}}}): the cheapest treadmill worth a look on Amazon UK is the Citysports walking pad at {T('B0DN5LCDCM')}. For jogging, a folding treadmill that reaches 12km/h is {T('B0H6JSRN4G')}, and the Mobvoi 2-in-1 is {T('B0DRHVSHQY')}. For regular running you need a bigger running machine, usually £400 or more.**\n\nPrices for Very, Currys and Decathlon below are from our November check, so confirm them on the shop's page."
b=p["body"]; i=b.index("## When treadmill prices drop"); j=b.index("## Prices to aim for")
p["body"]=(b[:i]+"## When do treadmills go on sale?\n\nBlack Friday and the January sales are the two big ones. January is also when most people want a treadmill, so some prices go up. Compare the exact model at two or three shops, and ignore 'up to £600 off' claims until you've seen what it sold for before.\n\n"+b[j:]).replace("More guides are on our [Black Friday 2026 hub](/black-friday/).\n\n","").replace("adidas Run Pad:** £399 is a good price now. Don't pay £449.","adidas Run Pad:** £399 or less. Don't pay £449.").replace("Usually, yes. It's when the most fitness brands run sales, and the January sales are the other good time. Today most treadmills are at standard prices, so waiting a few weeks is worth it.","Usually, yes. The January sales are the other good time to buy.")
p["updated"]="2026-12-27"; save("treadmill-deals-uk",p)
qas("treadmill-deals-uk",[("Are there any treadmills on sale now?",f"Yes. On Amazon UK today, walking pads start at {P('B0DN5LCDCM')} and a folding treadmill for jogging is {P('B0H6JSRN4G')}. Sports shops and Currys usually run fitness sales through January."),("How much should I pay for a treadmill?","About £100 to £200 for a walking pad, £400 to £700 for a folding running machine, and £1,000 or more if you run several times a week."),("Where can I find a cheap treadmill in the UK?","Check Amazon, Decathlon, Argos and Currys first. Used ones are worth a look too, because many are hardly touched, but try it at full speed before you pay.")])
# 4 Robot vacuums: "best robot vacuum deals uk" (position 6), "robot vacuum sale", "best robot vacuum deal"
L50,RQ,SN,RM="B0GT1X2B1P","B0GHNCY7VZ","B0HKNR8PLX","B0HF5FJ2S6"
meta("robot-vacuum-deals-uk",title="Best robot vacuum deals UK: today's sale prices",seoTitle="Best Robot Vacuum Deals UK Today: Dreame {{p:B0GT1X2B1P}}, Roborock {{p:B0GHNCY7VZ}}",
 description="The best robot vacuum deals in the UK today: Dreame, Roborock, Shark, Roomba and eufy sale prices on Amazon, compared with what they cost earlier in December.",
 intro=f"**Short answer (checked {{{{checked}}}}): the best robot vacuum deals on Amazon UK are the Dreame L50 Ultra AE at {T(L50)} (it was £549 earlier in December), the Roborock Qrevo S Pro at {T(RQ)} (it was £429.99) and the Shark Navigator robot vacuum and mop at {T(SN)} (it was £414.99).**\n\nAll three empty themselves. {AMZ}",
 deals=[pcard("Dreame L50 Ultra AE robot vacuum and mop",L50,"Best robot vacuum deal","Washes its own mop with hot water."),pcard("Roborock Qrevo S Pro robot vacuum and mop",RQ,"Best Roborock deal"),pcard("Shark Navigator 2-in-1 robot vacuum and mop",SN,"Cheapest self-emptying"),pcard("iRobot Roomba Max 775 Combo",RM,"Best Roomba deal","Made for pet hair."),pcard("Dreame X50 Ultra Complete","B0DRVK9TZ3","Best top-end deal"),pcard("Shark Matrix Plus robot vacuum and mop","B0D6C16JC6","Best for mapping")])
sec("robot-vacuum-deals-uk","## Which to buy","### Is a robot","""## Which to buy

- **Best for most homes:** Dreame L50 Ultra AE. It empties its bin and washes its mop.
- **Close alternative:** Roborock Qrevo S Pro.
- **Spend less:** Shark Navigator, which also empties itself.
- **Pet hair:** Roomba Max 775 Combo.

""")
sec("robot-vacuum-deals-uk","### Will robot vacuums be cheaper","### What is the best","### Is there a robot vacuum sale on now?\n\nYes, Amazon's January prices are live, and several robot vacuums are well below what they cost before Christmas. Each card shows its price history, so you can see which cuts are real.\n\n")
sec("robot-vacuum-deals-uk","### What is the best robot vacuum deal","### Will the robot vacuum be",f"### What is the best robot vacuum deal right now?\n\nThe Dreame L50 Ultra AE at {P(L50)}. It was £549 on Amazon earlier in December.\n\n")
# 5 Home security: "ring pricing" (position 21.5), "ring vs simplisafe uk", "ring alarm cost", "simplisafe plans", "best ring alarm"
DB,I2,AL="B0FHJ91JY5","B0C22B3M2J","B08L5TWL9D"
meta("home-security-deals-uk",title="Home security deals UK: Ring prices, Ring Alarm cost and Ring vs SimpliSafe",seoTitle="Ring Prices & Home Security Deals UK: Doorbell {{p:B0FHJ91JY5}}, Alarm {{p:B08L5TWL9D}}",
 description="Ring prices in the UK today: doorbells, cameras and the Ring Alarm, what the monthly plans cost, and how Ring compares with SimpliSafe.",
 intro=f"**Short answer (checked {{{{checked}}}}): on Amazon UK the Ring Battery Doorbell 2K is {T(DB)} (it was £79.99 earlier in December), the Ring Indoor Camera 2-pack is {T(I2)} (it was £69.99) and the five-piece Ring Alarm is {T(AL)}. A Ring plan to save video starts at £4.99 a month.**\n\n{AMZ}",
 deals=[pcard("Ring Battery Video Doorbell 2K",DB,"Best doorbell deal","No wiring needed."),pcard("Ring Indoor Camera (2nd gen), 2-pack",I2,"Best camera deal"),pcard("Ring Wired Video Doorbell 2K","B0FJJM9R3Z","Cheapest doorbell","Needs doorbell wiring."),pcard("Ring Outdoor Camera Battery (Stick Up Cam)","B0C5QXCP7Z","Best outdoor camera"),pcard("Ring Alarm 5-piece kit",AL,"Best alarm for a flat or small home"),pcard("Ring Alarm Pack XL with outdoor siren","B092BBK1GF","Best alarm for a bigger house")])
sec("home-security-deals-uk","### Will Ring be cheaper","### SimpliSafe or Ring?","")
sec("home-security-deals-uk","### SimpliSafe or Ring?","See also:",f"""### How much does Ring cost in the UK?

The device is a one-off price: doorbells start at {P('B0FJJM9R3Z')} on Amazon today and the Ring Alarm at {P(AL)}. Live view and alerts are free. To save and watch back video you need a plan. Ring Solo, for one device, is £4.99 a month on Ring's UK site. Ring Multi, for every device at one address, was £7.99 a month when The Independent checked in early 2026.

### How much does a Ring Alarm cost?

The five-piece kit is {P(AL)} on Amazon UK today, and the XL pack with an outdoor siren is {P('B092BBK1GF')}. Ring's plans are optional.

### Ring vs SimpliSafe: which is better in the UK?

Ring is cheaper to buy and works well if you want cameras and a doorbell in one app. SimpliSafe is better if you want people watching the alarm for you: its UK site lists professional monitoring from 66p a day with no contract. Both are easy to fit yourself.

""")
# 6 Garmin (84, position 45): "garmin sale", "garmin watch deals", "garmin forerunner deal"
V3="B0CDC6H66Y"
meta("garmin-deals-uk",title="Garmin sale UK: best Garmin watch deals today",seoTitle="Garmin Sale UK: Watch Deals from {{p:B0953X73TP}} (Checked {{checked}})",
 description="The best Garmin watch deals in the UK today: sale prices on Forerunner, Venu, Instinct and fēnix, compared with earlier in December.",
 intro=f"**Short answer (checked {{{{checked}}}}): the best Garmin deal on Amazon UK is the Venu 3 (45mm) at {T(V3)}, its lowest price this December. For runners, the Forerunner 165 is {T('B0CT3SGHXL')} and the Forerunner 265 is {T('B0BS1T9J4Y')}. The cheapest Garmin here is the Forerunner 55 at {T('B0953X73TP')}.**\n\n{AMZ}",
 deals=[pcard("Garmin Venu 3 (45mm)",V3,"Best Garmin deal","Health tracking, calls and an AMOLED screen."),pcard("Garmin Forerunner 165 (43mm)","B0CT3SGHXL","Best for most runners"),pcard("Garmin Forerunner 265 (46mm)","B0BS1T9J4Y","Best for serious training"),pcard("Garmin Forerunner 55","B0953X73TP","Cheapest"),pcard("Garmin Instinct E (45mm)","B0DSC72873","Best tough watch"),pcard("Garmin Instinct 3 AMOLED (45mm)","B0DSC8JF59","Tough, with a better screen"),pcard("Garmin Venu 4 (45mm)","B0FRG18TLS","Newest Venu"),pcard("Garmin fēnix 8 AMOLED (47mm)","B0DC6ZD31R","Top of the range")])
qas("garmin-deals-uk",[("Which Garmin Forerunner is the best deal?",f"The Forerunner 165 at {P('B0CT3SGHXL')} suits most runners. The 265 at {P('B0BS1T9J4Y')} adds more training tools and more accurate GPS.")])
# 7 Dyson V15: page said no Amazon price; it has one
V="B0CJRWZPP5"
meta("dyson-v15-deals-uk",title="Dyson V15 best price UK: today's Amazon price and cheaper Dysons",seoTitle="Dyson V15 Detect Best Price UK: {{p:B0CJRWZPP5}} Today (or V10 {{p:B0GR5PGML1}})",
 description="The best Dyson V15 Detect Absolute price on Amazon UK today, the price worth waiting for, and the cheaper Dyson cordless vacuums on sale now.",
 intro=f"**Short answer (checked {{{{checked}}}}): the Dyson V15 Detect Absolute is {T(V)} on Amazon UK. It was £449 to £479 at several shops in November, so wait for under £500 if you can. The better Dyson deal today is the V10 Konical with its auto-empty dock at {T('B0GR5PGML1')}, down from £549.**\n\n{AMZ}",
 deals=[pcard("Dyson V10 Konical with Auto-empty Dok","B0GR5PGML1","Best Dyson deal"),pcard("Dyson V15 Detect Absolute",V,"The V15: wait for under £500"),pcard("Dyson V12 Detect Slim Absolute","B0B1PCD8SN","Lighter than a V15"),pcard("Dyson V8 Cyclone","B0GX6VQ15Y","Cheapest new Dyson here")])
p=load("dyson-v15-deals-uk"); p["body"]=p["body"].replace("(£394 today)",f"({P('B0GR5PGML1')} today)").replace("the V8 Cyclone (£288)",f"the V8 Cyclone ({P('B0GX6VQ15Y')})")
save("dyson-v15-deals-uk",p)
sec("dyson-v15-deals-uk","### What is the best Dyson V15 deal","### Will the Dyson V15",f"### What is the best price for a Dyson V15 Detect Absolute?\n\nIt's {P(V)} on Amazon UK today. A good price is under £500: it sold for £449 to £479 at several shops in mid-November.\n\n")
# 8 Soundbars: "soundbar deals uk", "soundbar offers uk"
meta("soundbar-deals-uk",title="Soundbar deals UK: best offers today",intro=f"**Short answer (checked {{{{checked}}}}): the best soundbar deal for most people on Amazon UK is the Sonos Ray at {T('B09ZYCBWYF')}. For full surround sound, the Hisense AX5125H comes with a subwoofer and rear speakers for {T('B0CWVLR5YV')}, and the Sony HT-S2000 with Dolby Atmos is {T('B0C4Q3CQ23')}. The Sonos Beam was £339 before Christmas and is {T('B09B12MGXM')} now, so wait for that one.**\n\n{AMZ}",
 seoTitle="Soundbar Deals UK: Best Offers Today, Sonos Ray {{p:B09ZYCBWYF}}, Hisense {{p:B0CWVLR5YV}}",
 deals=[pcard("Sonos Ray","B09ZYCBWYF","Best for most TVs"),pcard("Hisense AX5125H 5.1.2 with sub and rear speakers","B0CWVLR5YV","Best full surround kit"),pcard("Amazon Fire TV Soundbar Plus","B0D1ZSC62P","Cheapest with Dolby Atmos"),pcard("Sony HT-S2000","B0C4Q3CQ23","Best small Dolby Atmos bar"),pcard("Bose Smart Soundbar","B0D8C118YL","Best for voices"),pcard("Sonos Arc Ultra","B0DDZC1KP7","Best sound"),pcard("Sonos Beam (Gen 2)","B09B12MGXM","Wait: it was £339")])
sec("soundbar-deals-uk","## Which to buy","### Is the Sonos",f"""## Which to buy

- **Best for most TVs:** Sonos Ray ({P('B09ZYCBWYF')}).
- **Surround sound for less:** Hisense AX5125H with subwoofer and rear speakers ({P('B0CWVLR5YV')}).
- **Small Dolby Atmos bar:** Sony HT-S2000 ({P('B0C4Q3CQ23')}).
- **Clear voices:** Bose Smart Soundbar ({P('B0D8C118YL')}).
- **Best sound:** Sonos Arc Ultra ({P('B0DDZC1KP7')}).

### What are the best soundbar offers right now?

The Sonos Ray at {P('B09ZYCBWYF')} for most people, and the Hisense AX5125H at {P('B0CWVLR5YV')} if you want speakers behind you too.

""")
sec("garmin-deals-uk","## Which to buy","### Is Garmin worth",f"""## Which to buy

- **Health and everyday wear:** Venu 3 ({P('B0CDC6H66Y')}).
- **First running watch:** Forerunner 165 ({P('B0CT3SGHXL')}).
- **Training for races:** Forerunner 265 ({P('B0BS1T9J4Y')}).
- **Cheapest:** Forerunner 55 ({P('B0953X73TP')}).
- **Tough, long battery:** Instinct E ({P('B0DSC72873')}).
- **Adventure:** fēnix 8 ({P('B0DC6ZD31R')}).

""")
print("done")
