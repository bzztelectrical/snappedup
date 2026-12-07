# 7 Dec 2026 evening growth run: 12 new pages + 2 ChatGPT-queue rebuilds.
# Prices from data/amz-prices.json (Creators API, all dated 7 Dec 2026); every card is asserted against it below.
import json
src=open("tools/new_pages_1207.py").read().split('BOX="Will it')[0]
exec(src)
BOX="Will it be cheaper in the Boxing Day sale?"
BOXA="Possibly by 10–20%, but stock and delivery get tight. If it's a Christmas present, today's price is the one that arrives in time."
PR=json.load(open("data/amz-prices.json"))
OK={}
for k,v in PR.items():
    if v.get("asin") and (v.get("at") or "")[:10] in ("2026-12-06","2026-12-07"):
        OK.setdefault(v["asin"],set()).add(round(float(v["p"]),2))
_page=page
def page(slug,title,seo,desc,short,buy,faqs,see,deals,tags=("christmas",),keep=None):
    for (n,a,p,*_) in deals:
        assert a in OK and round(p,2) in OK[a], f"{slug}: {n} {a} £{p} not in today's API prices ({OK.get(a)})"
    _page(slug,title,seo,desc,short,buy,faqs,see,deals,tags)
    if keep:  # rebuild: keep original publish date and tags
        f=f"content/posts/guide-{slug}.json"; p=json.load(open(f)); p["date"]=keep["date"]; p["tags"]=keep["tags"]
        json.dump(p,open(f,"w"),indent=2,ensure_ascii=False)
AGE="You must be 18 or over to buy alcohol on Amazon, and someone 18+ must accept the delivery. Please drink responsibly ([drinkaware.co.uk](https://www.drinkaware.co.uk/))."

page("whisky-gifts-uk","Whisky gifts UK: best bottles on Amazon for Christmas 2026",
 "Whisky Gifts UK Today: Glenfiddich 12 £32, Jack Daniel's 1L £20.97 (Christmas 2026)",
 "Whisky prices on Amazon UK, checked 7 Dec 2026: Jack Daniel's 1L £20.97, Johnnie Walker Black Label £22, Monkey Shoulder £25, Jameson 1L £27, Glenfiddich 12 £32.",
 "the best whisky gift under £35 on Amazon is Glenfiddich 12 Year Old at £32; Johnnie Walker Black Label is £22 and a litre of Jack Daniel's £20.97.",
 ["**Single malt for a whisky fan:** Glenfiddich 12, £32.","**Crowd-pleaser:** Johnnie Walker Black Label 70cl, £22.","**Smooth, great for cocktails:** Monkey Shoulder, £25.","**Most whisky per pound:** Jack Daniel's 1 litre, £20.97.","**Irish:** Jameson 1 litre, £27."],
 [("What is a good whisky to buy as a gift?","Glenfiddich 12 is the safe single malt: easy-drinking and well known. For someone who mixes drinks, Monkey Shoulder or Jack Daniel's."),
  ("Can you send whisky as a gift from Amazon?",AGE),(BOX,BOXA)],
 [("gifts for men who have everything","gifts-for-men-who-have-everything-uk"),("Christmas gifts for dad","christmas-gifts-for-dad-2026"),("Christmas drinks deals","christmas-drinks-deals-uk")],
 [("Glenfiddich 12 Year Old Single Malt Scotch Whisky 70cl","B00871CV56",32,"Best whisky gift","great","Fresh pear and oak; the classic single malt present."),
  ("Johnnie Walker Black Label 70cl","B001TPAKHS",22,"Crowd-pleaser","great","Smoky, smooth blended Scotch for £22."),
  ("Monkey Shoulder Blended Malt Scotch Whisky 70cl","B001P4YYI4",25,"Smooth","good","Made for mixing and sipping."),
  ("Jack Daniel's Old No. 7 Tennessee Whiskey 1L","B007K9C5E8",20.97,"Best value","great","A full litre for about £21."),
  ("Jameson Irish Whiskey 1L","B002E2K2E6",27,"Irish","good","Triple distilled and easy-going.")],("christmas","food-drink"))

page("christmas-drinks-deals-uk","Christmas drinks deals UK: Baileys, gin and Prosecco on Amazon (2026)",
 "Christmas Drinks Deals UK Today: Baileys 1L £9.97, Gordon's 1L £18.50 (Amazon, Dec 2026)",
 "Christmas drinks prices on Amazon UK, checked 7 Dec 2026: Baileys 1L £9.97, Freixenet Prosecco £8.50, Aperol £13, Gordon's gin 1L £18.50, Tanqueray 1L £20, Disaronno 1L £20.97, Hendrick's £25.50.",
 "the best Christmas drinks deal on Amazon today is a litre of Baileys at £9.97; Gordon's gin 1L is £18.50 and Freixenet Prosecco £8.50.",
 ["**Baileys for the fridge:** Baileys Original 1L, £9.97.","**Gin:** Gordon's 1L, £18.50, Tanqueray 1L, £20, or Hendrick's for a gift, £25.50.","**Fizz:** Freixenet Prosecco, £8.50.","**Spritz season starter:** Aperol 70cl, £13.","**Amaretto:** Disaronno 1L, £20.97."],
 [("Is Baileys cheaper on Amazon?","At £9.97 for a litre (7 Dec 2026) it's one of the cheapest Baileys prices around this Christmas. Supermarket Clubcard-type deals sometimes match it."),
  ("Can Amazon deliver alcohol?",AGE),(BOX,BOXA)],
 [("whisky gifts","whisky-gifts-uk"),("Christmas chocolate deals","christmas-chocolate-deals-uk"),("Christmas hampers","christmas-hampers-2026")],
 [("Baileys Original Irish Cream 1L","B0049NYI7K",9.97,"Best deal","great","A full litre for under £10."),
  ("Gordon's Special Dry London Gin 1L","B01HZ6YAUW",18.5,"Gin value","great","The everyday G&T gin."),
  ("Tanqueray London Dry Gin 1L","B005RYHCUU",20,"Better gin","good","Crisp, juniper-led, a litre."),
  ("Hendrick's Gin 70cl","B004LLZP3Q",25.5,"Gift gin","good","Cucumber and rose; looks great wrapped."),
  ("Freixenet Prosecco DOC 75cl","B07YSHB2HX",8.5,"Fizz","good","Party Prosecco."),
  ("Aperol 70cl","B0029N5SEE",13,"Spritz","good","Add Prosecco and soda."),
  ("Disaronno Originale Amaretto 1L","B0050HEYDW",20.97,"Liqueur","good","Classic after-dinner amaretto.")],("christmas","food-drink"))

page("christmas-chocolate-deals-uk","Christmas chocolate deals UK: Quality Street, Celebrations and more (2026)",
 "Christmas Chocolate Deals UK Today: Quality Street 700g £12, Lindor £5 (Amazon, Dec 2026)",
 "Christmas chocolate prices on Amazon UK, checked 7 Dec 2026: Quality Street tin 700g £12, Celebrations 2 x 500g £13.97, Roses 240g £3.75, Lindor 200g £5, Toblerone 340g £4.75, Hotel Chocolat box £19.92.",
 "the Quality Street 700g Christmas tin is £12 on Amazon and two 500g Celebrations tubs £13.97; for a gift box, Hotel Chocolat's Everything Chocolate selection is £19.92.",
 ["**The Christmas tin:** Quality Street 700g, £12.","**Two tubs:** Celebrations 2 x 500g, £13.97.","**Stocking filler:** Toblerone 340g, £4.75, or Lindor 200g, £5.","**Proper gift box:** Hotel Chocolat 18-piece, £19.92.","**Classic box:** Thorntons Classic 449g, £11.50.","**Office share:** Cadbury Heroes 2kg box, £26.50."],
 [("Where is the cheapest Quality Street tin?","£12 for the 700g tin on Amazon (7 Dec 2026). Supermarkets often run it at £10–£12 in December, so anything under £12 is a good price."),
  ("Will chocolate arrive in time for Christmas?","With Prime next-day delivery, yes, up to Amazon's last order dates. Check the date shown on each product page."),(BOX,"Chocolate tins are usually cheapest in the run-up to Christmas, not after; leftovers get reduced after 25 December.")],
 [("stocking fillers for adults","stocking-fillers-for-adults-uk"),("Christmas gifts under £20","christmas-gifts-under-20-uk"),("Christmas drinks deals","christmas-drinks-deals-uk")],
 [("Quality Street Christmas Tin 700g","B0H6QKZ4X1",12,"The tin","great","Individually wrapped favourites."),
  ("Celebrations Sharing Tub 500g (pack of 2)","B0D2RSXGBZ",13.97,"Two tubs","great","A tub for you and one to give."),
  ("Hotel Chocolat Everything Chocolate Gift Box, 18 pieces","B0GH8M6471",19.92,"Gift box","good","Posh chocolates under £20."),
  ("Thorntons Classic Christmas Box 449g","B07WV5V488",11.5,"Classic box","good","39 chocolates."),
  ("Lindt Lindor Milk Truffles 200g gift box","B00NW479QO",5,"Stocking filler","great","£5 for 200g."),
  ("Toblerone Large Gift Block 340g","B0F2FQRYDT",4.75,"Stocking filler","great","The big triangle bar."),
  ("Cadbury Roses 240g","B0H5R9RW9P",3.75,"Cheapest","good","A small box for a teacher or neighbour."),
  ("Cadbury Heroes bulk share box 2kg","B095SZJGWH",26.5,"Office share","good","Enough for the whole team.")],("christmas","food-drink"))

page("aftershave-deals-uk","Aftershave deals UK: Dior Sauvage, 1 Million, Boss (Christmas 2026)",
 "Aftershave Deals UK Today: Boss Bottled Night 200ml £48, 1 Million £63 (Christmas 2026)",
 "Men's aftershave prices on Amazon UK, checked 7 Dec 2026: CK One £28, Boss Bottled Night 200ml £48, Paco Rabanne 1 Million 100ml £63, Armani Code 125ml £70.49, Dior Sauvage 200ml £154.99.",
 "the best aftershave deal on Amazon is Hugo Boss Bottled Night 200ml at £48; Paco Rabanne 1 Million 100ml is £63 and Dior Sauvage 200ml £154.99.",
 ["**Best value big bottle:** Boss Bottled Night 200ml, £48.","**Under £30:** CK One, £28.","**Party scent:** Paco Rabanne 1 Million 100ml, £63.","**Smart evening:** Armani Code 125ml, £70.49.","**The UK's favourite:** Dior Sauvage 200ml, £154.99."],
 [("What is the best aftershave for men 2026?","Dior Sauvage is still the best-seller; Boss Bottled and 1 Million are safe bets at half the price."),
  ("Is aftershave on Amazon genuine?","Buy where it says 'Dispatched from and sold by Amazon' or from the brand's own store on Amazon. Check the seller under the Buy button."),(BOX,BOXA)],
 [("Christmas gifts for men","christmas-gifts-for-men-2026"),("perfume deals for women","perfume-deals-uk"),("gifts for boyfriend","gifts-for-boyfriend-christmas-2026")],
 [("Hugo Boss Bottled Night Eau de Toilette 200ml","B005SQQF4Q",48,"Best value","great","A big 200ml bottle for under £50."),
  ("Calvin Klein CK One Eau de Toilette","B00S2WDIGG",28,"Under £30","good","Fresh, citrus, unisex."),
  ("Paco Rabanne 1 Million Eau de Toilette 100ml","B07GNWJSY9",63,"Party","good","Sweet, spicy, the gold bar bottle."),
  ("Armani Code Eau de Toilette 125ml","B0BTDCRCXF",70.49,"Evening","good","Citrus, lavender and tonka."),
  ("Dior Sauvage Eau de Toilette 200ml","B01IYNHHBY",154.99,"Best-seller","good","The biggest bottle of the UK's favourite.")],("beauty","christmas"))

page("perfume-deals-uk","Perfume deals UK: YSL Libre, Good Girl, Jo Malone (Christmas 2026)",
 "Perfume Deals UK Today: La Vie Est Belle £48.30, Good Girl £75 (Christmas 2026)",
 "Women's perfume prices on Amazon UK, checked 7 Dec 2026: Sol de Janeiro Jet Set £21, Jo Malone cologne discovery set £29.99, Lancôme La Vie Est Belle 30ml £48.30, Carolina Herrera Good Girl 50ml £75, YSL Libre 90ml £133.",
 "the best perfume gift under £50 on Amazon is Lancôme La Vie Est Belle 30ml at £48.30; Carolina Herrera Good Girl 50ml is £75 and YSL Libre 90ml £133.",
 ["**Under £25:** Sol de Janeiro Jet Set, £21.","**Try five scents:** Jo Malone cologne discovery set, £29.99.","**Under £50:** La Vie Est Belle 30ml, £48.30.","**Statement bottle:** Good Girl 50ml, £75.","**Big bottle:** YSL Libre 90ml, £133."],
 [("What perfume should I buy my girlfriend?","If you don't know her favourite, a discovery set (Jo Malone) lets her try several; La Vie Est Belle and Libre are the safest best-sellers."),
  ("Is perfume cheaper on Amazon?","Often, especially for the big brands sold by Amazon itself. Check the seller is Amazon or the brand's store."),(BOX,BOXA)],
 [("perfume gift sets","perfume-gift-sets-black-friday-2026"),("Christmas gifts for women","christmas-gifts-for-women-2026"),("aftershave deals","aftershave-deals-uk")],
 [("Lancôme La Vie Est Belle Eau de Parfum 30ml","B0DYR76626",48.3,"Under £50","great","Sweet iris and praline."),
  ("Carolina Herrera Good Girl Eau de Parfum 50ml","B01JEYRX8O",75,"Statement","good","The stiletto bottle."),
  ("YSL Libre Eau de Parfum 90ml","B0C6H16JQD",133,"Big bottle","good","Lavender and orange blossom."),
  ("Jo Malone London cologne discovery collection (travel size)","B0BT866B4R",29.99,"Discovery set","great","Five minis to find a favourite."),
  ("Sol de Janeiro Jet Set (Cheirosa '40)","B0CZMNGCSB",21,"Under £25","good","Travel-size body cream and mist set.")],("beauty","christmas"))

page("board-games-for-families-uk","Best board games for families UK: Christmas 2026",
 "Best Family Board Games UK 2026: Catan £20.49, Ticket to Ride £22.99, Uno £4.98",
 "Family board game prices on Amazon UK, checked 7 Dec 2026: Uno £4.98, Dobble £6.59, Pictionary Air £8, Exploding Kittens £16, Articulate £16.20, Monopoly £16.49, Codenames £17.14, Cluedo £19.99, Catan £20.49, Ticket to Ride £22.99.",
 "the best family board game for Christmas Day is Ticket to Ride (£22.99 on Amazon) for ages 8+; for a big group, Articulate (£16.20) or Codenames (£17.14), and Uno is £4.98.",
 ["**Best for the whole family (8+):** Ticket to Ride, £22.99.","**Strategy:** Catan, £20.49.","**Big groups:** Articulate, £16.20, or Codenames, £17.14.","**Laughs with teenagers:** Exploding Kittens, £16.","**Stocking fillers:** Uno, £4.98; Dobble, £6.59; Pictionary Air, £8.","**Classics:** Monopoly, £16.49; Cluedo, £19.99."],
 [("What is the best board game for Christmas Day?","Something quick to learn with everyone at the table: Articulate or Codenames for big groups, Ticket to Ride for four or five."),
  ("What board game is good for 6 year olds?","Dobble and Uno: fast rounds, no reading needed for Dobble."),(BOX,BOXA)],
 [("Christmas gifts for kids under £20","christmas-gifts-for-kids-under-20"),("best gifts for 10 year olds","best-gifts-for-10-year-olds-2026"),("stocking fillers for kids","stocking-fillers-for-kids")],
 [("Ticket to Ride (Asmodee, refresh edition)","B0F8PKN4B7",22.99,"Best family game","great","Ages 8+, 2–5 players, under an hour."),
  ("CATAN 6th Edition","B0DYK1ZH2D",20.49,"Strategy","good","Trade, build, argue about sheep."),
  ("Drumond Park Articulate","B00006L99R",16.2,"Big groups","great","Fast-talking describing game."),
  ("Codenames (2nd edition)","B0FJMQB63N",17.14,"Big groups","good","Team word game for 4–8+."),
  ("Exploding Kittens","B010TQY7A8",16,"Teens","good","Ages 7+, 15-minute rounds."),
  ("Monopoly with storage tray","B0DMW6778N",16.49,"Classic","good","The Christmas afternoon classic."),
  ("Cluedo (reimagined classic)","B0BSLFD2RC",19.99,"Classic","good","2–6 detectives."),
  ("Pictionary Air","B07SZ82JNP",8,"Under £10","great","Draw in the air on your phone or TV."),
  ("Dobble","B0031QBHMA",6.59,"Stocking filler","great","Fast spotting game for 6+."),
  ("UNO card game","B005I5M2F8",4.98,"Under £5","great","2–10 players.")],("toys","christmas"))

page("lego-botanicals-deals-uk","LEGO Botanicals deals UK: flowers and bonsai (Christmas 2026)",
 "LEGO Botanicals Deals UK Today: Happy Plants £11.99, Orchid £31.99 (Christmas 2026)",
 "LEGO Botanicals prices on Amazon UK, checked 7 Dec 2026: Happy Plants £11.99, Orchid £31.99, Bonsai Tree £32.99, Japanese Red Maple Bonsai £35.99, Wildflower Bouquet + Orchid bundle £69.98.",
 "the cheapest LEGO Botanicals set on Amazon is Happy Plants at £11.99 (on Amazon's top toys list this Christmas); the Orchid is £31.99 and the Bonsai Tree £32.99.",
 ["**Stocking filler (9+):** Happy Plants 10349, £11.99.","**Best for adults:** Orchid 10311, £31.99.","**Calm build:** Bonsai Tree 10281, £32.99, or Japanese Red Maple Bonsai 10348, £35.99.","**A bouquet that lasts:** Wildflower Bouquet + Orchid bundle, £69.98."],
 [("Are LEGO flowers a good gift?","Yes: they're one of LEGO's best-selling adult ranges, take an evening to build and stay on display all year."),
  ("Which LEGO Botanicals set is easiest?","Happy Plants (ages 9+) is the quickest; the Orchid and Bonsai take 2–4 hours."),(BOX,BOXA)],
 [("LEGO gifts for adults","lego-gifts-for-adults-uk"),("LEGO deals","lego-black-friday-deals-2026"),("Christmas gifts for women","christmas-gifts-for-women-2026")],
 [("LEGO Botanicals Happy Plants 10349","B0DWDRZDZC",11.99,"Under £12","great","Three cute potted plants; ages 9+."),
  ("LEGO Botanicals Orchid 10311","B09BNV2Q49",31.99,"Best for adults","great","Life-size orchid in a pot."),
  ("LEGO Botanicals Bonsai Tree 10281","B08G4PCG8F",32.99,"Calm build","good","Switch the green leaves for pink blossom."),
  ("LEGO Botanicals Japanese Red Maple Bonsai 10348","B0DWF6VKYB",35.99,"Newer bonsai","good","Red autumn leaves."),
  ("LEGO Wildflower Bouquet + Orchid bundle","B0BXG9ZFZ6",69.98,"Bundle","good","Two of the best sets together.")],("toys","christmas"))

page("echo-show-deals-uk","Echo Show deals UK: Echo Show 5, 8, 11 and 15 (Christmas 2026)",
 "Echo Show Deals UK Today: Echo Show 5 £64.99, Echo Spot £44.99 (Christmas 2026)",
 "Amazon Echo Show prices on Amazon UK, checked 7 Dec 2026: Echo Spot £44.99, Echo Show 5 £64.99, Echo Hub £74.99, Echo Show 11 £174.99, Echo Show 8 £199.99, Echo Show 15 £239.99.",
 "the cheapest Echo with a screen is the Echo Spot alarm clock at £44.99; the Echo Show 5 is £64.99, and the Echo Show 11 (£174.99) is cheaper today than the Show 8 (£199.99).",
 ["**Bedside:** Echo Spot, £44.99, or Echo Show 5, £64.99.","**Kitchen:** Echo Show 11, £174.99. Bigger screen and cheaper than the Show 8 today.","**Smart home control panel:** Echo Hub, £74.99.","**Family wall calendar and photos:** Echo Show 15, £239.99."],
 [("Which Echo Show should I buy?","Show 5 for a bedside clock, Show 11 for the kitchen (recipes, video calls), Show 15 for a family hub on the wall."),
  ("Can you watch Netflix on an Echo Show?","Yes on the Show 8, 11 and 15, plus Prime Video. The Show 5 screen is small for it."),(BOX,BOXA)],
 [("Echo Dot deals","echo-dot-deals-uk"),("smart home gifts","smart-home-gifts-uk"),("Ring doorbell deals","ring-doorbell-black-friday-deals-2026")],
 [("Amazon Echo Show 5 (newest gen), Charcoal","B09B2R18PG",64.99,"Bedside","good","Smart display and alarm clock."),
  ("Amazon Echo Spot","B0C2GGRBZR",44.99,"Cheapest","great","Smart alarm clock with a small screen."),
  ("Amazon Echo Show 11 (newest gen)","B0DTQM7MHB",174.99,"Best for the kitchen","good","Full HD 11-inch screen."),
  ("Amazon Echo Show 8 (newest gen)","B0DTQFN969",199.99,"Pricier than the 11 today","wait","Same features as the Show 11 on a smaller screen."),
  ("Amazon Echo Hub 8-inch smart home panel","B0BCR3Y2C9",74.99,"Smart home","good","Wall-mountable control for lights, cameras and plugs."),
  ("Amazon Echo Show 15 (newest gen)","B0C7XNR559",239.99,"Family hub","good","15.6-inch screen with Fire TV built in.")],("tech","christmas"))

page("kindle-scribe-deals-uk","Kindle Scribe deals UK: Scribe and Scribe Colorsoft (Christmas 2026)",
 "Kindle Scribe Deals UK Today: Scribe 64GB £499.99, Colorsoft £629.99 (Christmas 2026)",
 "Kindle Scribe prices on Amazon UK, checked 7 Dec 2026: Kindle Scribe 64GB (newest gen) £499.99, Kindle Scribe Colorsoft 64GB £629.99.",
 "the Kindle Scribe 64GB (newest generation) is £499.99 on Amazon and the Kindle Scribe Colorsoft £629.99; if they only read, a Paperwhite (£199.99) does that for far less.",
 ["**Read and write notes:** Kindle Scribe 64GB, £499.99.","**Colour notes and comics:** Scribe Colorsoft, £629.99.","**Just reading:** Kindle Paperwhite, £199.99."],
 [("Is the Kindle Scribe worth it?","If they take handwritten notes, mark up PDFs or journal, yes: it's a reader and notebook in one. For reading alone, it's too much money."),
  ("Kindle Scribe or reMarkable?","The Scribe is a better e-reader with the Kindle store built in; reMarkable is the better pure notebook."),(BOX,BOXA)],
 [("Kindle deals","kindle-black-friday-deals-2026"),("Kindle vs Kobo","kindle-vs-kobo-uk"),("gifts for book lovers","gifts-for-book-lovers-uk")],
 [("Amazon Kindle Scribe 64GB (newest generation)","B0FC254WQH",499.99,"Reader + notebook","good","11-inch paper-like screen with a pen."),
  ("Amazon Kindle Scribe Colorsoft 64GB","B0FC1ZVDRM",629.99,"Colour","good","Colour highlights and notes."),
  ("Amazon Kindle Paperwhite (2024)","B0CFPWLGF2",199.99,"Just reading","great","7-inch, waterproof, weeks of battery.")],("tech","christmas"))

page("kindle-vs-kobo-uk","Kindle vs Kobo: which e-reader to buy (UK, Christmas 2026)",
 "Kindle vs Kobo UK: Which E-Reader to Buy? (Prices Today: Kindle £134.99, Kobo Clara Colour £169.99)",
 "Kindle or Kobo? Amazon UK prices checked 7 Dec 2026: Kindle (2024) £134.99, Kindle 16GB newest gen £149.99, Paperwhite £199.99, Kindle Colorsoft £259.99, Kobo Clara Colour £169.99.",
 "buy a Kindle (from £134.99 on Amazon) if they'll buy books from Amazon or use Kindle Unlimited; buy a Kobo (Clara Colour £169.99) if they borrow library books or want colour for less than a Kindle Colorsoft (£259.99).",
 ["**Cheapest good e-reader:** Kindle (2024), £134.99.","**Best Kindle for most:** Paperwhite, £199.99 (waterproof, bigger screen).","**Colour, cheaper:** Kobo Clara Colour, £169.99.","**Colour Kindle:** Kindle Colorsoft, £259.99."],
 [("What's the difference between Kindle and Kobo?","The store. Kindles use Amazon's store and Kindle Unlimited; Kobos use Kobo's store and have the OverDrive/Libby library app built in."),
  ("Can you read Kindle books on a Kobo?","Not directly; Kindle books are locked to Kindle devices and apps."),(BOX,BOXA)],
 [("Kindle vs Kindle Paperwhite","kindle-vs-kindle-paperwhite"),("Kindle deals","kindle-black-friday-deals-2026"),("Kindle Unlimited free trial","kindle-unlimited-free-trial-uk")],
 [("Amazon Kindle 16GB (2024 model)","B0CP31VPZ1",134.99,"Cheapest","great","Light, 6-inch, with ads."),
  ("Amazon Kindle 16GB (newest gen)","B0G4SHH6YH",149.99,"Newest basic","good","Thinner, lighter and faster."),
  ("Amazon Kindle Paperwhite (2024)","B0CFPWLGF2",199.99,"Best Kindle","great","7-inch, waterproof."),
  ("Amazon Kindle Colorsoft 16GB","B0CX8MQF7R",259.99,"Colour Kindle","good","Colour covers and comics."),
  ("Kobo Clara Colour","B0CZY1LRT4",169.99,"Kobo","good","6-inch colour E Ink, library app built in.")],("tech","christmas"))

page("best-tablet-for-kids-uk","Best tablet for kids UK: Christmas 2026",
 "Best Tablet for Kids UK 2026: Fire HD 8 £88.42, Amazon Kids Tablet 8 £124.99",
 "Kids' tablet prices on Amazon UK, checked 7 Dec 2026: Fire HD 8 £88.42, Amazon Kids Tablet 8 £124.99, Galaxy Tab A9 £149.99, Kids Kindle £159.99, Lenovo Idea Tab £169.99.",
 "the best tablet for kids under 10 is the Amazon Kids Tablet 8 at £124.99 (case, two-year worry-free guarantee and a year of Amazon Kids+); the cheapest is a standard Fire HD 8 at £88.42.",
 ["**Ages 3–9:** Amazon Kids Tablet 8, £124.99. Kid-proof case, guarantee and Kids+ content.","**Cheapest:** Fire HD 8, £88.42 (add parental controls yourself).","**Older kids, Google apps:** Samsung Galaxy Tab A9, £149.99, or Lenovo Idea Tab 11-inch, £169.99.","**Reading only:** Kids Kindle, £159.99."],
 [("What is the best tablet for a 5 year old?","A kids' edition Fire tablet: the bumper case and two-year replacement guarantee matter more than specs at that age."),
  ("Do Fire tablets have YouTube and Roblox?","YouTube yes (and YouTube Kids); Roblox is in the Amazon Appstore. There's no Google Play store."),(BOX,BOXA)],
 [("best gifts for 10 year olds","best-gifts-for-10-year-olds-2026"),("Samsung Galaxy Tab deals","samsung-galaxy-tab-deals-uk"),("iPad deals","ipad-deals-uk")],
 [("Amazon Kids Tablet 8 (newest gen), ages 3+","B0FLB5ZSS2",124.99,"Best for kids","great","8.7-inch, kid-proof case, Amazon Kids+ included."),
  ("Amazon Fire HD 8 tablet 64GB","B0CVDW6RLG",88.42,"Cheapest","good","Standard Fire tablet; add a case."),
  ("Samsung Galaxy Tab A9 64GB","B0FBX84JS2",149.99,"Google apps","good","Android with Google Play and Samsung Kids."),
  ("Lenovo Idea Tab 11-inch","B0FQV6TCLP",169.99,"Older kids","good","2.5K screen for homework and films."),
  ("Amazon Kids Kindle 16GB (newest gen)","B0GP6R4X8R",159.99,"Reading","good","No apps or games, just books.")],("tech","toys","christmas"))

page("dash-cam-deals-uk","Dash cam deals UK: Nextbase and Garmin (Christmas 2026)",
 "Dash Cam Deals UK Today: Nextbase 222X £85.49, Garmin Mini 3 £94.99 (Christmas 2026)",
 "Dash cam prices on Amazon UK, checked 7 Dec 2026: Ring Automotive dash cam with GPS £48.99, Nextbase 222X front and rear £85.49, Garmin Dash Cam Mini 3 £94.99.",
 "the best dash cam deal on Amazon is the Nextbase 222X front-and-rear kit at £85.49; the tiny Garmin Dash Cam Mini 3 is £94.99.",
 ["**Front and rear:** Nextbase 222X, £85.49.","**Hidden behind the mirror:** Garmin Dash Cam Mini 3, £94.99.","**Under £50:** Ring Automotive dash cam with GPS, £48.99."],
 [("Do dash cams lower insurance?","Some UK insurers give a small discount, and footage helps settle claims either way."),
  ("Do I need a front and rear dash cam?","Rear footage helps with the commonest claim, being hit from behind, so it's worth it if the budget stretches."),(BOX,BOXA)],
 [("gifts for men who have everything","gifts-for-men-who-have-everything-uk"),("Christmas gifts for dad","christmas-gifts-for-dad-2026"),("tech gifts under £50","tech-gifts-under-50-uk")],
 [("Nextbase 222X front and rear dash cam","B082FFXS3W",85.49,"Front + rear","great","1080p front, 720p rear."),
  ("Garmin Dash Cam Mini 3","B0DDTCNLG7",94.99,"Discreet","good","Car-key sized, 1080p, voice control."),
  ("Ring Automotive dash cam with GPS","B0B91B9CM6",48.99,"Under £50","good","GPS speed and location on the footage.")],("tech","christmas"))

page("xbox-gifts-uk","Xbox gifts UK: controllers, headsets and gift cards (Christmas 2026)",
 "Xbox Gifts UK Today: Controller £49.99, £70 Gift Card £63, ROG Xbox Ally £475 (Christmas 2026)",
 "Xbox gift prices on Amazon UK, checked 7 Dec 2026: Xbox Wireless Controller £49.99, £70 Xbox gift card £63, Arctis Nova 1 headset £34.99, HyperX Cloud III £68.98, Turtle Beach Stealth 600 £84.95, ASUS ROG Xbox Ally £475.",
 "the best Xbox gift on Amazon is a second Xbox Wireless Controller at £49.99; a £70 Xbox gift card is £63, and the ASUS ROG Xbox Ally handheld is £475.",
 ["**Second controller:** Xbox Wireless Controller, £49.99.","**Let them choose:** £70 Xbox gift card for £63.","**Headset under £35:** SteelSeries Arctis Nova 1, £34.99.","**Better headset:** HyperX Cloud III, £68.98, or wireless Turtle Beach Stealth 600, £84.95.","**Xbox you can carry:** ASUS ROG Xbox Ally, £475."],
 [("What can I buy an Xbox gamer for Christmas?","A controller, a headset or a gift card are the safe picks: they work with any Xbox Series X|S and PC."),
  ("Does the ROG Xbox Ally play Xbox games?","It's a Windows handheld with the Xbox app: it plays Game Pass PC games and Steam, not Xbox console discs."),(BOX,BOXA)],
 [("gifts for gamers","gifts-for-gamers-uk"),("PS5 games deals","ps5-games-deals-uk"),("gaming monitor deals","gaming-monitor-deals-uk")],
 [("Xbox Wireless Controller – Carbon Black","B0F2NC69KK",49.99,"Best Xbox gift","good","Works with Series X|S, One, PC and phones."),
  ("Xbox gift card £70 (digital code)","B07VDGW9TW",63,"£7 off","great","£70 to spend for £63."),
  ("SteelSeries Arctis Nova 1 gaming headset","B0B7X7PK9S",34.99,"Under £35","great","Light wired headset for Xbox, PS5 and PC."),
  ("HyperX Cloud III wired gaming headset","B0C3BV19Q3",68.98,"Better headset","good","Comfortable, great mic."),
  ("Turtle Beach Stealth 600 wireless headset","B0CZX7MB48",84.95,"Wireless","good","Multiplatform wireless."),
  ("ASUS ROG Xbox Ally handheld","B0FLQ7MB16",475,"Handheld","good","Play Game Pass PC games anywhere.")],("gaming","christmas"))

# ---- ChatGPT queue rebuilds (GUIDES_PLAN.md) ----
def keep(slug):
    p=json.load(open(f"content/posts/guide-{slug}.json")); return {"date":p["date"],"tags":p.get("tags",["christmas"])}
k=keep("ninja-creami-deals-uk")
page("ninja-creami-deals-uk","Ninja Creami deals UK: today's prices (Christmas 2026)",
 "Ninja Creami Deals UK Today: Deluxe £179.99, NC300UK £189, Scoop & Swirl £249 (Christmas 2026)",
 "Ninja Creami prices on Amazon UK, checked 7 Dec 2026: Creami Deluxe NC501UK £179.99, original NC300UK £189, Scoop & Swirl soft serve £249.",
 "the best Ninja Creami deal on Amazon is the Creami Deluxe NC501UK at £179.99, cheaper today than the original NC300UK (£189); the Scoop & Swirl soft-serve model is £249.",
 ["**Best deal:** Creami Deluxe NC501UK, £179.99. Bigger tubs and more programmes for less than the original today.","**Original:** NC300UK, £189. Only if you prefer the smaller machine.","**Soft serve:** Creami Scoop & Swirl, £249."],
 [("What is the best Ninja Creami deal right now?","The Deluxe NC501UK at £179.99 on Amazon (7 Dec 2026): bigger 709ml tubs and frozen drinks programmes for less than the original."),
  ("Is the Ninja Creami worth it?","If you'll make ice cream or protein ice cream weekly, yes. You freeze the base for 24 hours first, so it's not instant."),(BOX,BOXA)],
 [("Ninja Slushi deals","ninja-slushi-deals-uk"),("Ninja deals","ninja-black-friday-deals-2026"),("gifts for people who love cooking","gifts-for-people-who-love-cooking-uk")],
 [("Ninja CREAMi Deluxe NC501UK","B0CRTL6WQ6",179.99,"Best Creami deal","great","10 programmes, 709ml tubs, makes frozen drinks too."),
  ("Ninja CREAMi NC300UK","B09BZS5RCD",189,"Original","good","7 programmes, 473ml tubs."),
  ("Ninja CREAMi Scoop & Swirl soft serve","B0FBM9JDM2",249,"Soft serve","good","Ice cream plus a soft-serve dispenser, 2 tubs.")],keep=k)
k=keep("ninja-slushi-deals-uk")
page("ninja-slushi-deals-uk","Ninja Slushi deals UK: today's prices (Christmas 2026)",
 "Ninja Slushi Deals UK Today: FS301UK £170.98, Stone Gold £199.99 (Christmas 2026)",
 "Ninja Slushi prices on Amazon UK, checked 7 Dec 2026: SLUSHi FS301UK Blue & Grey £170.98, Stone Gold £199.99, SLUSHi Twist £409.",
 "the cheapest Ninja Slushi on Amazon is the original FS301UK in Blue & Grey at £170.98; the Stone Gold version is £199.99 and the two-flavour Slushi Twist £409.",
 ["**Best deal:** SLUSHi FS301UK Blue & Grey, £170.98.","**Prettier colour:** Stone Gold, £199.99.","**Two flavours at once:** SLUSHi Twist, £409 on Amazon today (Ninja sold it for £309.99 in November, so it's not a good price)."],
 [("What is the best Ninja Slushi deal right now?","The FS301UK at £170.98 on Amazon (7 Dec 2026), well under the £249–£259 it cost elsewhere in November."),
  ("Is the Ninja Slushi worth it?","For families who'd buy slushies out, or for frozen cocktails at parties, yes. It takes 15–60 minutes per batch and is big on the worktop."),(BOX,BOXA)],
 [("Ninja Creami deals","ninja-creami-deals-uk"),("Ninja deals","ninja-black-friday-deals-2026"),("gifts for teenage boys","gifts-for-teenage-boys-2026")],
 [("Ninja SLUSHi FS301UK, Blue & Grey","B0DKXXSTJ1",170.98,"Best Slushi deal","great","1.9L, 5 presets: slush, frappé, frozen cocktails."),
  ("Ninja SLUSHi FS301UK, Stone Gold","B0FQPLTRTV",199.99,"Colour","good","Same machine in stone gold."),
  ("Ninja SLUSHi Twist (two vessels)","B0H847H9RP",409,"Wait","wait","Two flavours at once; £100 more than Ninja charged in November.")],keep=k)
print("ok")
