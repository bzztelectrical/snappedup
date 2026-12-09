# 9 Dec 2026 evening growth run (generator copied from 1207/1209): 12 new pages for hot topics
# (Amazon top toys 2026 / Royal Mail letters to Santa coverage, STRATEGY.md "Next ideas": K-Pop Demon Hunters, Toy Story 5,
# LEGO Smart Play, Yoto vs Toniebox, beauty gift sets, Sol de Janeiro, Charlotte Tilbury, liqueurs, chocolate tubs, Lindt,
# Hotel Chocolat, Minecraft, gifts under £10).
# No browser this run, so every price is asserted against data/amz-prices.json (API prices dated 8-9 Dec).
# Prices in text are live tokens {{p:ASIN}} so they move with the cards every morning.
import json
T = "Amazon price refreshed every morning."
A = lambda a: f"https://www.amazon.co.uk/dp/{a}"
live = json.load(open("data/amz-prices.json"))
byasin = {}
for k, v in live.items():
    a = v.get("asin")
    if a and v.get("p") and (a not in byasin or v["at"] > byasin[a]["at"]): byasin[a] = v

def page(slug, title, seo, desc, short, buy, faqs, see, deals, tags=("christmas", "gifts")):
    if isinstance(tags, str): tags = (tags,)
    for (n, a, p, v, l, note) in deals:
        L = byasin.get(a); assert L and L["at"][:10] >= "2026-12-08", (slug, a)
        assert abs(L["p"] - p) < 0.01, (slug, a, p, L["p"])
    ds = [{"name": n, "retailer": "Amazon", "price": p, "url": A(a), "verdict": v, "verdictLevel": l, "note": f"{note} {T}"} for (n, a, p, v, l, note) in deals]
    body = "## Which to buy\n\n" + "\n".join(f"- {b}" for b in buy) + "\n\n" + "\n\n".join(f"### {q}\n\n{a}" for q, a in faqs) + "\n\nSee also: " + ", ".join(f"[{t}](/guides/{s}/)" for t, s in see) + "."
    p = {"type": "guide", "date": "2026-12-09", "updated": "2026-12-09", "slug": slug, "tags": list(tags), "title": title, "seoTitle": seo, "description": desc,
         "intro": f"**Short answer (checked {{{{checked}}}}): {short}**\n\nAmazon prices on each card refresh every morning.", "body": body, "deals": ds}
    json.dump(p, open(f"content/posts/guide-{slug}.json", "w"), indent=2, ensure_ascii=False)
P = lambda a: "{{p:" + a + "}}"

page("kpop-demon-hunters-toys-uk", "K-Pop Demon Hunters toys and gifts UK 2026",
 "K-Pop Demon Hunters Toys UK 2026: Dolls, Funko Pop and Monopoly Deal (Prices Checked Today)",
 "K-Pop Demon Hunters toys on Amazon UK for Christmas 2026: the Mattel Saja Boys Jinu doll, Rumi Funko Pop and Monopoly Deal KPop Demon Hunters card game. Prices checked every morning.",
 f"the cheapest K-Pop Demon Hunters gift on Amazon is Monopoly Deal: KPop Demon Hunters at {P('B0FVG4RV65')}; the Rumi Funko Pop is {P('B08HHBBK8Z')} and the Mattel Jinu fashion doll {P('B0GCBFNB5Z')}.",
 ["**Stocking filler:** Monopoly Deal KPop Demon Hunters card game.", "**Collector:** Funko Pop Rumi.", "**Doll fan:** Mattel Saja Boys Jinu fashion doll in his 'Soda Pop' outfit."],
 [("What K-Pop Demon Hunters toys are there?", "Mattel makes the official fashion dolls (HUNTR/X and the Saja Boys), Funko makes the Pops, and Hasbro has a Monopoly Deal edition. Watch for unofficial lookalikes; buy listings that name Mattel, Funko or Hasbro."),
  ("Are K-Pop Demon Hunters dolls selling out?", "Popular characters go in and out of stock in December. If the one you want shows a long delivery date, pick another character rather than paying a marketplace mark-up."),
  ("What age is K-Pop Demon Hunters for?", "The film is rated PG; the dolls are labelled 3+ and the card game 8+.")],
 [("trending toys Christmas 2026", "trending-toys-christmas-2026-uk"), ("best gifts for 7 year olds", "best-gifts-for-7-year-olds-2026"), ("gifts for teenage girls", "gifts-for-teenage-girls-2026")],
 [("Monopoly Deal: KPop Demon Hunters card game", "B0FVG4RV65", 4.9, "Stocking filler", "great", "Quick card game, 2-5 players."),
  ("Funko Pop! KPop Demon Hunters Rumi", "B08HHBBK8Z", 12.99, "Collector", "good", "Official Netflix merch."),
  ("Mattel KPop Demon Hunters Saja Boys Jinu fashion doll", "B0GCBFNB5Z", 22.99, "Doll fan", "good", "Wearing his 'Soda Pop' outfit.")], ("christmas", "gifts", "toys"))

page("yoto-vs-toniebox-uk", "Yoto vs Toniebox 2 UK: which kids' audio player to buy in 2026",
 "Yoto vs Toniebox UK 2026: Yoto Mini {{p:B0D541M5C6}} vs Toniebox 2 (Prices Checked Today)",
 "Yoto Player 3 and Yoto Mini vs Toniebox 2 and Toniebox Lite: prices on Amazon UK today, how the cards and figures work, and which suits which age. Prices checked every morning.",
 f"for most families the Yoto Mini ({P('B0D541M5C6')}) is the better buy for ages 3-12 because cards are cheaper and it's portable; for toddlers, the Toniebox 2 starter set ({P('B0H9Z4K785')} with Pikachu) is easier to use. The Yoto Player 3rd gen is {P('B0DCK7H8LV')} and Toniebox Lite {P('B0HHFFWFSS')}.",
 ["**Ages 3-12, portable:** Yoto Mini.", "**Bedside speaker, alarm and night light:** Yoto Player 3rd gen.", "**Toddlers who love figures:** Toniebox 2 starter set (Pikachu or Bluey).", "**Cheaper Tonies start:** Toniebox Lite My Story Set."],
 [("Is Yoto or Toniebox better?", "Toniebox is simpler for 1-4 year olds (place a figure, squeeze an ear); Yoto suits 3-12 year olds, is pocketable (Mini) and its cards cost less than Tonie figures."),
  ("Do Tonies work on Yoto?", "No. Tonies figures only play on a Toniebox and Yoto cards only play on a Yoto player, so choose the system you'll keep adding to."),
  ("Will Yoto or Toniebox be cheaper on Boxing Day?", "Both were discounted on Black Friday; we track them every morning, so check the card prices here before you decide to wait.")],
 [("Toniebox 2 deals", "toniebox-2-deals-uk"), ("best toys for 3 year olds", "best-toys-for-3-year-olds-2026"), ("best gifts for 4 year olds", "best-gifts-for-4-year-olds-2026")],
 [("Yoto Mini (2024 edition) portable kids' audio player", "B0D541M5C6", 64.99, "Best for most", "great", "Pocketable, screen-free, ages 3-12."),
  ("Yoto Player (3rd gen) kids' audio player", "B0DCK7H8LV", 71.99, "Bedside", "good", "Speaker, night light and alarm."),
  ("tonies Toniebox 2 starter set with Pokémon Pikachu", "B0H9Z4K785", 79.98, "Toddlers", "great", "Box plus a Pikachu figure."),
  ("Toniebox 2 starter set, Sky Blue, Bluey", "B0HBCWBZ28", 109.99, "Bluey fan", "good", "Box plus a Bluey figure."),
  ("tonies Toniebox Lite My Story Set", "B0HHFFWFSS", 59.99, "Cheaper start", "good", "Entry Toniebox.")], ("christmas", "gifts", "kids"))

page("toy-story-5-toys-uk", "Toy Story 5 toys UK 2026: Woody, Jessie and Bullseye",
 "Toy Story 5 Toys UK 2026: Woody, Jessie, Bullseye from {{p:B0FG4MDN6H}} (Prices Checked Today)",
 "Toy Story toys on Amazon UK ahead of Toy Story 5: Disney talking Sheriff Woody, Jessie Funko Pop and Mattel Bullseye weighted plush. Prices checked every morning.",
 f"the classic Toy Story present is the Disney talking Sheriff Woody figure ({P('B0DLH5JYBD')}); the Mattel Toy Story 5 Bullseye weighted plush is {P('B0GSRTXG27')} and a Jessie Funko Pop {P('B0FG4MDN6H')}.",
 ["**The big one:** Disney talking Sheriff Woody (39cm, pull-string).", "**Cuddly:** Mattel Toy Story 5 Bullseye weighted plush.", "**Stocking filler:** Jessie Funko Pop."],
 [("When does Toy Story 5 come out in the UK?", "Disney and Pixar's Toy Story 5 is a 2026 release; the new Mattel range is already on Amazon."),
  ("Is the talking Woody the same as in the film?", "It's the Disney Store pull-string Woody with film phrases, the closest thing to the toy in the films.")],
 [("trending toys Christmas 2026", "trending-toys-christmas-2026-uk"), ("best toys for 3 year olds", "best-toys-for-3-year-olds-2026"), ("best toys for 5 year olds", "best-toys-for-5-year-olds-2026")],
 [("Disney Store Sheriff Woody talking action figure, 39cm", "B0DLH5JYBD", 40.99, "Big present", "great", "Pull-string, film phrases."),
  ("Mattel Toy Story 5 Bullseye weighted plush", "B0GSRTXG27", 22.99, "Cuddly", "good", "Soft weighted plush."),
  ("Funko Pop! Toy Story Jessie", "B0FG4MDN6H", 8.99, "Stocking filler", "good", "Collectable vinyl figure.")], ("christmas", "gifts", "toys"))

page("lego-smart-play-deals-uk", "LEGO Smart Play (SMART Brick) deals UK 2026",
 "LEGO Smart Play Deals UK 2026: Star Wars SMART Brick Sets from {{p:B0FPXT4B9J}} (Prices Checked Today)",
 "LEGO SMART Play Star Wars sets on Amazon UK: Luke's Landspeeder, Luke's Red Five X-Wing (with SMART Brick) and Throne Room Duel & A-Wing (2 SMART Bricks). Prices checked every morning.",
 f"the cheapest way into LEGO Smart Play is Luke's Red Five X-Wing 75423 at {P('B0FPXSW7X1')}, which includes a SMART Brick and charger; Luke's Landspeeder ({P('B0FPXT4B9J')}) has no brick, so only buy it as an add-on. Throne Room Duel & A-Wing with two bricks is {P('B0FPXRW6LL')}.",
 ["**First Smart Play set:** Luke's Red Five X-Wing 75423 (SMART Brick included).", "**Two players:** Throne Room Duel & A-Wing 75427 (2 SMART Bricks).", "**Add-on only:** Luke's Landspeeder 75420 (needs a brick from another set)."],
 [("What is LEGO Smart Play?", "A SMART Brick with lights, sound and sensors that reacts to tagged minifigures and tiles in Smart Play sets; it charges with the included charger."),
  ("Does every Smart Play set include a SMART Brick?", "No. Check the listing: the Landspeeder says 'SMART Brick excluded', so you need a brick from another set for its effects."),
  ("Is LEGO Smart Play worth it?", "Yes if they already love Star Wars LEGO; start with one set that includes a brick, then add cheaper sets.")],
 [("LEGO Star Wars deals", "lego-star-wars-deals-uk"), ("LEGO deals", "lego-black-friday-deals-2026"), ("best gifts for 10 year olds", "best-gifts-for-10-year-olds-2026")],
 [("LEGO Star Wars SMART Play: Luke's Red Five X-Wing 75423", "B0FPXSW7X1", 67.99, "Start here", "great", "SMART Brick and charger included."),
  ("LEGO Star Wars SMART Play: Throne Room Duel & A-Wing 75427", "B0FPXRW6LL", 118.99, "Two bricks", "good", "2 SMART Bricks and charger."),
  ("LEGO Star Wars SMART Play: Luke's Landspeeder 75420", "B0FPXT4B9J", 23.99, "Add-on", "good", "SMART Brick not included.")], ("christmas", "gifts", "lego"))

page("liqueur-gifts-uk", "Liqueur gifts UK 2026: Baileys, Disaronno, Aperol, Tia Maria, Cointreau",
 "Liqueur Gifts UK 2026: Baileys 1L {{p:B0049NYI7K}}, Disaronno, Aperol (Prices Checked Today)",
 "Liqueur prices on Amazon UK for Christmas 2026: Baileys Original 1L, Disaronno 1L, Aperol, Tia Maria, Cointreau and Jägermeister. Prices checked every morning. 18+ only; please drink responsibly.",
 f"Baileys Original 1 litre is {P('B0049NYI7K')} on Amazon today, the best-value liqueur gift; Disaronno 1L is {P('B0050HEYDW')}, Aperol 70cl {P('B0029N5SEE')} and Tia Maria 1L {P('B002E2K0KM')}.",
 ["**Best value:** Baileys Original 1L.", "**Amaretto:** Disaronno Originale 1L.", "**Spritz lover:** Aperol (70cl or 1L).", "**Espresso martini:** Tia Maria 1L.", "**Cocktail maker:** Cointreau 1L.", "**Party:** Jägermeister 1L."],
 [("Is Baileys cheaper on Amazon at Christmas?", "Baileys 1L usually drops in December on Amazon; the card shows today's price and we re-check it every morning."),
  ("What liqueur makes a good Secret Santa gift?", "A 70cl Aperol or a Baileys bottle sits under most £15 budgets; pair Aperol with prosecco for a spritz kit."),
  ("Can Amazon deliver alcohol?", "Yes, to adults 18+; someone over 18 may need to show ID at delivery.")],
 [("Christmas drinks deals", "christmas-drinks-deals-uk"), ("gin gifts", "gin-gifts-uk"), ("whisky gifts", "whisky-gifts-uk")],
 [("Baileys Original Irish Cream Liqueur 1L", "B0049NYI7K", 9.97, "Best value", "great", "17% ABV, litre bottle."),
  ("Disaronno Originale Amaretto 1L", "B0050HEYDW", 20, "Amaretto", "great", "28% ABV."),
  ("Aperol Aperitivo 70cl", "B0029N5SEE", 13, "Spritz", "good", "11% ABV."),
  ("Aperol Aperitivo 1L", "B005WTDF0Q", 16, "Spritz, bigger", "good", "Better value per litre than 70cl at this price."),
  ("Tia Maria Coffee Liqueur 1L", "B002E2K0KM", 17, "Espresso martini", "good", "20% ABV."),
  ("Cointreau L'Unique orange liqueur 1L", "B00A17F2KA", 27.99, "Cocktails", "good", "Has been £21 in our tracking."),
  ("Jägermeister herbal liqueur 1L", "B076F7D3MK", 21.78, "Party", "good", "35% ABV.")], ("christmas", "gifts", "food-drink"))

page("beauty-gift-sets-uk", "Beauty gift sets UK 2026: Clinique, Elemis, Molton Brown, Rituals, Charlotte Tilbury",
 "Beauty Gift Sets UK 2026: Clinique, Elemis, Molton Brown from {{p:B0DNMJVTPN}} (Prices Checked Today)",
 "The best beauty gift sets on Amazon UK for Christmas 2026: Molton Brown 10-piece discovery set, Clinique 3-step, Elemis Midnight Glow, Rituals Sakura, Sol de Janeiro Jet Set, Jo Malone cologne discovery and Charlotte Tilbury. Prices checked every morning.",
 f"the best-value beauty gift set on Amazon today is the Molton Brown 10-piece Discovery collection at {P('B0DNMJVTPN')}; the Clinique Healthy Skin set is {P('B0H4MQXXF5')}, Jo Malone's cologne discovery collection {P('B0BT866B4R')} and the Charlotte Tilbury Iconic Hollywood set {P('B0H4RZMWLD')}.",
 ["**Under £20:** Molton Brown discovery body care (10 x 30ml) or NIVEA Moments of Joy.", "**Skincare fan:** Clinique 3-step or The Ordinary Brighten & Hydrate set.", "**Fragrance:** Jo Malone cologne discovery collection.", "**Smells amazing:** Sol de Janeiro Jet Set (Cheirosa '40).", "**Spa night:** Rituals Sakura small gift set.", "**Treat:** Elemis Midnight Glow or Charlotte Tilbury Iconic Hollywood set."],
 [("What is the best beauty gift set for Christmas 2026?", "For under £20 the Molton Brown discovery set gives ten full scents; for a 'wow' gift, Charlotte Tilbury's Iconic Hollywood set."),
  ("Are beauty gift sets on Amazon genuine?", "Buy listings sold or dispatched by Amazon or the brand's own store and check the seller line before you order."),
  ("Will beauty gift sets be cheaper after Christmas?", "Often, in the January sales, but the popular sets sell out first; if it's a present, buy now.")],
 [("beauty stocking fillers", "beauty-stocking-fillers-uk"), ("perfume deals", "perfume-deals-uk"), ("Christmas gifts for women", "christmas-gifts-for-women-2026")],
 [("Molton Brown Discovery Body Care Collection, 10 x 30ml", "B0DNMJVTPN", 18.75, "Best value", "great", "Ten mini bath and shower gels."),
  ("Clinique Healthy Skin Routine 3-step gift set (very dry to dry)", "B0H4MQXXF5", 26, "Skincare", "great", "Cleanser, lotion, moisturiser."),
  ("Jo Malone London cologne discovery collection", "B0BT866B4R", 29.99, "Fragrance", "great", "Limited-edition minis."),
  ("SOL DE JANEIRO Jet Set (Cheirosa '40)", "B0CZMNGCSB", 21, "Smells amazing", "good", "Travel-size set."),
  ("Rituals Sakura small gift set", "B0HHN5815F", 29.9, "Spa night", "good", "Cherry blossom bath and body."),
  ("The Ordinary Brighten & Hydrate set", "B0GGTJG9SR", 25.4, "Skincare fan", "good", "Glycolic acid and hyaluronic acid."),
  ("NIVEA Pampering Moments of Joy gift set, 5-piece", "B0FBGXH21F", 16.89, "Under £20", "good", "Has been £13.99 in our tracking."),
  ("ELEMIS Midnight Glow gift set", "B0DYPLGSZQ", 44, "Treat", "good", "Elemis skincare set."),
  ("Charlotte Tilbury Iconic Hollywood Beauty Secrets gift set", "B0H4RZMWLD", 54.25, "Wow gift", "good", "Charlotte Tilbury bestsellers.")], ("christmas", "gifts", "beauty"))

page("sol-de-janeiro-deals-uk", "Sol de Janeiro deals UK 2026: Bum Bum Cream, Cheirosa mists and gift sets",
 "Sol de Janeiro Deals UK 2026: Bum Bum Cream {{p:B013XKHA4M}}, Gift Sets (Prices Checked Today)",
 "Sol de Janeiro on Amazon UK: Brazilian Bum Bum Cream 240ml, Cheirosa 62 hair and body mist, the Jet Set travel set and Livin' A Vida Cheirosa mist gift set. Prices checked every morning.",
 f"the best Sol de Janeiro gift under £25 is the Jet Set (Cheirosa '40) at {P('B0CZMNGCSB')}; the Cheirosa 62 mist is {P('B09W18N3GT')}, Brazilian Bum Bum Cream 240ml {P('B013XKHA4M')} and the Livin' A Vida mist gift set {P('B0HJB76L94')}.",
 ["**Stocking filler:** Cheirosa 62 hair and body mist 90ml.", "**Gift set under £25:** Jet Set (Cheirosa '40).", "**The famous one:** Brazilian Bum Bum Cream 240ml.", "**Big gift:** Livin' A Vida Cheirosa mist gift set."],
 [("What's the most popular Sol de Janeiro product?", "Brazilian Bum Bum Cream and the Cheirosa 62 scent (pistachio and salted caramel)."),
  ("Is Sol de Janeiro cheaper on Amazon?", "Sometimes; the cards show today's Amazon price and we check it every morning. Buy from listings sold or dispatched by Amazon.")],
 [("beauty gift sets", "beauty-gift-sets-uk"), ("perfume deals", "perfume-deals-uk"), ("gifts for teenage girls", "gifts-for-teenage-girls-2026")],
 [("SOL DE JANEIRO Jet Set (Cheirosa '40)", "B0CZMNGCSB", 21, "Under £25", "great", "Travel-size set."),
  ("Sol de Janeiro Cheirosa 62 hair and body mist 90ml", "B09W18N3GT", 14.9, "Stocking filler", "great", "Pistachio and salted caramel."),
  ("Sol de Janeiro Brazilian Bum Bum Cream 240ml", "B013XKHA4M", 33.5, "The famous one", "good", "Full-size tub."),
  ("Sol de Janeiro Livin' A Vida Cheirosa mist gift set", "B0HJB76L94", 39, "Big gift", "good", "Limited edition.")], ("christmas", "gifts", "beauty"))

page("charlotte-tilbury-deals-uk", "Charlotte Tilbury deals UK 2026: Pillow Talk, Magic Cream and gift sets",
 "Charlotte Tilbury Deals UK 2026: Pillow Talk Lipstick {{p:B071CWB3CL}} (Prices Checked Today)",
 "Charlotte Tilbury on Amazon UK: Matte Revolution Pillow Talk lipstick, Charlotte's Magic Cream mini and the Iconic Hollywood Beauty Secrets gift set. Prices checked every morning.",
 f"Charlotte Tilbury Pillow Talk Matte Revolution lipstick is {P('B071CWB3CL')} on Amazon today; Charlotte's Magic Cream mini is {P('B07KFNR4JQ')} and the Iconic Hollywood Beauty Secrets gift set {P('B0H4RZMWLD')}.",
 ["**Stocking filler:** Pillow Talk lipstick (the bestselling shade).", "**Skincare:** Charlotte's Magic Cream mini 15ml.", "**Big gift:** Iconic Hollywood Beauty Secrets gift set."],
 [("Does Charlotte Tilbury ever go on sale?", "Rarely by much; Black Friday is the main event. Amazon's price moves a little day to day, which our cards track."),
  ("Is Charlotte Tilbury on Amazon genuine?", "Check the seller line on the listing and buy from Amazon or the brand's store.")],
 [("beauty gift sets", "beauty-gift-sets-uk"), ("beauty stocking fillers", "beauty-stocking-fillers-uk"), ("best Christmas gifts for wife", "best-christmas-gifts-for-wife-2026")],
 [("Charlotte Tilbury Matte Revolution lipstick, Pillow Talk", "B071CWB3CL", 23.47, "Stocking filler", "great", "Has been £21.45 in our tracking."),
  ("Charlotte's Magic Cream mini, 15ml", "B07KFNR4JQ", 24.99, "Skincare", "good", "Travel size."),
  ("Charlotte Tilbury Iconic Hollywood Beauty Secrets gift set", "B0H4RZMWLD", 54.25, "Big gift", "good", "Bestsellers in one box.")], ("christmas", "gifts", "beauty"))

page("chocolate-tubs-prices-uk", "Chocolate tub prices UK 2026: Quality Street vs Celebrations vs Heroes vs Roses",
 "Cheapest Chocolate Tubs UK 2026: Heroes {{p:B07TY8W4F4}}, Quality Street, Celebrations (Prices Checked Today)",
 "Christmas chocolate tub prices on Amazon UK today: Quality Street 700g tin, Celebrations 600g, Heroes 600g and Roses tub, plus price per 100g so you can see which is cheapest. Prices checked every morning.",
 f"the cheapest Christmas tub on Amazon today is Cadbury Heroes 600g at {P('B07TY8W4F4')}; Roses is {P('B07TW3ZQMK')}, Quality Street's 700g tin {P('B0H6QKZ4X1')} and Celebrations 600g {P('B0CDZFYHP2')}.",
 ["**Cheapest tub:** Cadbury Heroes 600g.", "**Most chocolate:** Quality Street 700g tin.", "**Family favourite:** Celebrations 600g.", "**Classic:** Cadbury Roses tub.", "**Two-pack:** Celebrations 500g x 2.", "**Bulk for the office:** Cadbury Heroes 2kg share box."],
 [("Which chocolate tub is cheapest at Christmas 2026?", "Compare price per 100g on the cards: Heroes and Quality Street are usually the cheapest per gram, but tubs swap places week to week."),
  ("When are Quality Street and Celebrations cheapest?", "Supermarkets and Amazon usually cut tub prices in the run-up to Christmas; buying in late November or early December is typically as cheap as it gets."),
  ("Is the 2kg Heroes box good value?", "Per gram it's competitive with the tubs; buy it for the office or a big family.")],
 [("Christmas chocolate deals", "christmas-chocolate-deals-uk"), ("luxury chocolate gifts", "luxury-chocolate-gifts-uk"), ("stocking fillers under £5", "stocking-fillers-under-5")],
 [("Cadbury Heroes chocolate tub, 600g", "B07TY8W4F4", 9.99, "Cheapest tub", "great", "Mini Cadbury favourites."),
  ("Quality Street Christmas tin, 700g", "B0H6QKZ4X1", 12, "Most chocolate", "great", "Individually wrapped."),
  ("Celebrations chocolate box tub, 600g", "B0CDZFYHP2", 13.25, "Family favourite", "good", "Mars minis."),
  ("Cadbury Roses tub", "B07TW3ZQMK", 10.95, "Classic", "good", "Brightly wrapped assortment."),
  ("Celebrations sharing tub 500g, pack of 2", "B0D2RSXGBZ", 15.98, "Two-pack", "good", "Has been £13.97 in our tracking."),
  ("Cadbury Heroes bulk share box, 2kg", "B095SZJGWH", 26.5, "Office", "good", "Bulk box.")], ("christmas", "food-drink"))

page("lindt-lindor-deals-uk", "Lindt Lindor deals UK 2026: truffle boxes from £5",
 "Lindt Lindor Deals UK 2026: 200g {{p:B00NW479QO}}, 600g {{p:B0CFTYNC77}} (Prices Checked Today)",
 "Lindt Lindor truffle prices on Amazon UK: 200g gift box, 337g milk and assorted, 600g silver assorted, the Christmas selection box and Lindt Excellence bars. Prices checked every morning.",
 f"a Lindt Lindor milk 200g box is {P('B00NW479QO')} on Amazon today, the 337g box {P('B0812562RR')} and the big 600g assorted box {P('B0CFTYNC77')}, which is the best value per truffle.",
 ["**Stocking filler:** Lindor milk 200g gift box.", "**Best value:** Lindor Silver Assorted 600g.", "**Mixed:** Lindor assorted 337g.", "**Christmas box:** Lindor milk Christmas selection.", "**Dark chocolate fan:** Lindt Excellence discovery 5-pack."],
 [("Which Lindor box is the best value?", "The 600g assorted box works out cheapest per truffle; the 200g box is the best small gift."),
  ("Are Lindor truffles cheaper at Christmas?", "Amazon and the supermarkets usually discount Lindor through December; the cards here update every morning.")],
 [("chocolate tub prices", "chocolate-tubs-prices-uk"), ("luxury chocolate gifts", "luxury-chocolate-gifts-uk"), ("secret Santa gifts under £10", "secret-santa-gifts-under-10")],
 [("Lindt Lindor milk chocolate truffles gift box, 200g", "B00NW479QO", 5, "Stocking filler", "great", "Classic milk."),
  ("Lindt Lindor Silver Assorted truffles box, 600g", "B0CFTYNC77", 12.79, "Best value", "great", "Big assorted box."),
  ("Lindt Lindor milk chocolate truffles box, 337g", "B0812562RR", 8, "Milk", "great", "Mid-size box."),
  ("Lindt Lindor assorted truffles box, 337g", "B07YSH9VF4", 8, "Assorted", "good", "Mixed flavours."),
  ("Lindt Lindor milk Christmas selection box, 234g", "B08FS8BK56", 10, "Christmas box", "good", "Festive box."),
  ("Lindt Excellence discovery selection, 5 x 100g bars", "B0796BVNPD", 18.14, "Dark chocolate", "good", "Five Excellence bars.")], ("christmas", "food-drink"))

page("hotel-chocolat-velvetiser-deals-uk", "Hotel Chocolat Velvetiser deals UK 2026",
 "Hotel Chocolat Velvetiser Deal UK 2026: {{p:B0FKNGS62F}} on Amazon (Price Checked Today)",
 "Hotel Chocolat Velvetiser hot chocolate machine price on Amazon UK today, plus the Everything Chocolate 18-piece gift box. Prices checked every morning.",
 f"the Hotel Chocolat Velvetiser (Pebble edition) is {P('B0FKNGS62F')} on Amazon today; for a smaller gift, the Everything Chocolate 18-piece selection box is {P('B0GH8M6471')}.",
 ["**Big gift:** Velvetiser hot chocolate machine.", "**Smaller gift:** Hotel Chocolat Everything Chocolate 18-piece box.", "**Cheaper hot chocolate gift:** Galaxy hot chocolate station (see Christmas Eve box ideas)."],
 [("Is the Velvetiser worth it?", "If they drink hot chocolate most days, yes: it whisks and heats in about 2.5 minutes with real flakes. For an occasional treat, a hot chocolate gift set is plenty."),
  ("Can you use any hot chocolate in the Velvetiser?", "Yes, any flakes or powder and milk; Hotel Chocolat's own flakes are designed for it.")],
 [("luxury chocolate gifts", "luxury-chocolate-gifts-uk"), ("gifts for coffee lovers", "gifts-for-coffee-lovers-uk"), ("Christmas Eve box ideas", "christmas-eve-box-ideas-uk")],
 [("Hotel Chocolat Velvetiser hot chocolate machine, Pebble edition", "B0FKNGS62F", 119.99, "Big gift", "good", "Whisks and heats in one."),
  ("Hotel Chocolat Everything Chocolate gift box, 18 pieces", "B0GH8M6471", 24, "Smaller gift", "good", "Has been £19.92 in our tracking.")], ("christmas", "gifts", "food-drink"))

page("minecraft-gifts-uk", "Minecraft gifts UK 2026: LEGO Minecraft, games and Nerf",
 "Minecraft Gifts UK 2026: LEGO Minecraft from {{p:B0FPXDBPSZ}}, Games, Nerf (Prices Checked Today)",
 "Minecraft gifts on Amazon UK for Christmas 2026: LEGO Minecraft Chicken Farm, Nether Portal Ambush, Wither Battle and Mushroom House, Minecraft for Switch and PS5, Nerf Minecraft bow. Prices checked every morning.",
 f"the best Minecraft gift under £15 is LEGO Minecraft Chicken Farm ({P('B0FPXDBPSZ')}) or the Nerf Minecraft bow ({P('B0D87KQ4TP')}); the game itself is {P('B07DG77KPX')} on Switch and {P('B0DCPC2N86')} on PS5, and the big LEGO set is the Wither Battle at {P('B0FPXCCCPT')}.",
 ["**Under £15:** LEGO Minecraft Chicken Farm or Nerf Minecraft bow.", "**The game:** Minecraft for Switch or PS5.", "**Mid-size LEGO:** Nether Portal Ambush.", "**Big LEGO:** Wither Battle (8+) or Mushroom House."],
 [("What's the best Minecraft gift for a 7 year old?", "LEGO Minecraft Chicken Farm (7+) is under £15 and easy to build; add the Nerf bow for active play."),
  ("Is Minecraft on Switch the same as PS5?", "Yes, it's the same Bedrock edition with cross-play; buy it for whichever console they have.")],
 [("LEGO Minecraft deals", "lego-minecraft-deals-uk"), ("best gifts for 7 year olds", "best-gifts-for-7-year-olds-2026"), ("gifts for gamers", "gifts-for-gamers-uk")],
 [("LEGO Minecraft Chicken Farm 21585", "B0FPXDBPSZ", 13.49, "Under £15", "great", "Ages 7+."),
  ("Nerf Minecraft bow dart blaster", "B0D87KQ4TP", 14.99, "Active", "good", "8 Nerf N1 darts."),
  ("Minecraft (Nintendo Switch)", "B07DG77KPX", 19.99, "Switch", "great", "Physical copy."),
  ("Minecraft (PS5, disc)", "B0DCPC2N86", 22.99, "PS5", "good", "Disc version."),
  ("LEGO Minecraft The Nether Portal Ambush", "B0CFVY61CL", 41.95, "Mid-size LEGO", "good", "Nether-themed build."),
  ("LEGO Minecraft Wither Battle 21590", "B0FPXCCCPT", 41, "Big LEGO", "good", "Ages 8+."),
  ("LEGO Minecraft The Mushroom House", "B09BNVFBPW", 54.99, "Big LEGO", "good", "Ages 8+.")], ("christmas", "gifts", "gaming"))

page("christmas-gifts-under-10-uk", "Christmas gifts under £10 UK 2026",
 "Christmas Gifts Under £10 UK 2026: 10 Amazon Ideas from {{p:B0FVG4RV65}} (Prices Checked Today)",
 "Christmas gifts under £10 on Amazon UK: Lindt Lindor, Baileys 1L, Ferrero Rocher, Thorntons, K-Pop Demon Hunters Monopoly Deal, Jessie Funko Pop, kids' headphones and Heroes tub. Prices checked every morning.",
 f"the best Christmas gifts under £10 on Amazon today are a litre of Baileys ({P('B0049NYI7K')}), a Lindt Lindor 200g box ({P('B00NW479QO')}), Ferrero Rocher 24 ({P('B016OVH9WK')}) and, for kids, Monopoly Deal KPop Demon Hunters ({P('B0FVG4RV65')}).",
 ["**For adults:** Baileys 1L, Lindor, Ferrero Rocher, Thorntons Continental.", "**For kids:** Monopoly Deal KPop Demon Hunters, Jessie Funko Pop, EarFun kids' headphones.", "**For the office:** Cadbury Heroes 600g tub.", "**Tiny budget:** Cadbury Roses 240g carton."],
 [("What can I get for under £10 for Christmas?", "Chocolate and drink gifts give the most for £10; for kids, small licensed toys and card games."),
  ("Are these still under £10 today?", "The cards show Amazon's price this morning; if something moves above £10 we swap it on the next refresh.")],
 [("Secret Santa gifts under £10", "secret-santa-gifts-under-10"), ("stocking fillers under £5", "stocking-fillers-under-5"), ("Christmas gifts under £20", "christmas-gifts-under-20-uk")],
 [("Baileys Original Irish Cream Liqueur 1L", "B0049NYI7K", 9.97, "Adults", "great", "18+ only."),
  ("Lindt Lindor milk truffles gift box, 200g", "B00NW479QO", 5, "Chocolate", "great", "Classic gift box."),
  ("Ferrero Rocher Christmas box, 24 chocolates", "B016OVH9WK", 7.5, "Chocolate", "great", "300g."),
  ("Thorntons Continental Christmas box, 24 chocolates", "B09D9N2ZRJ", 7.05, "Chocolate", "good", "264g."),
  ("Monopoly Deal: KPop Demon Hunters card game", "B0FVG4RV65", 4.9, "Kids", "great", "Trending film tie-in."),
  ("Funko Pop! Toy Story Jessie", "B0FG4MDN6H", 8.99, "Kids", "good", "Collectable."),
  ("EarFun kids' headphones, 85dB volume limit", "B0D2P5V6QT", 8.98, "Kids", "good", "Wired, hearing-safe."),
  ("Cadbury Heroes tub, 600g", "B07TY8W4F4", 9.99, "Office", "good", "Share it."),
  ("Cadbury Roses carton, 240g", "B0H5R9RW9P", 3.75, "Tiny budget", "good", "Small box.")], ("christmas", "gifts"))
