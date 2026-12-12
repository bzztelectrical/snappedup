# 12 Dec 2026 (generator copied from 1211): pages for today's hot topics (Google autocomplete UK: secret santa for men/work, best gifts for 1/2 year olds,
# 6 year old girl; ChatGPT landing on Apple Watch). Prices are live tokens {{p:ASIN}} so text stays in step with the cards.
import json
T="Amazon price refreshed every morning."
A=lambda a:f"https://www.amazon.co.uk/dp/{a}"
def page(slug,title,seo,desc,short,buy,faqs,see,deals,tags=("christmas",)):
    ds=[{"name":n,"retailer":"Amazon","price":p,"url":A(a),"verdict":v,"verdictLevel":l,"note":f"{note} {T}"} for (n,a,p,v,l,note) in deals]
    body="## Which to buy\n\n"+"\n".join(f"- {b}" for b in buy)+"\n\n"+"\n\n".join(f"### {q}\n\n{a}" for q,a in faqs)+"\n\nSee also: "+", ".join(f"[{t}](/guides/{s}/)" for t,s in see)+"."
    p={"type":"guide","date":"2026-12-12","updated":"2026-12-12","slug":slug,"tags":list(tags),"title":title,"seoTitle":seo,"description":desc,
       "intro":f"**Short answer (checked {{{{checked}}}}): {short}**\n\nAmazon prices on each card refresh every morning.","body":body,"deals":ds}
    json.dump(p,open(f"content/posts/guide-{slug}.json","w"),indent=2,ensure_ascii=False)
P=lambda a:"{{p:"+a+"}}"


C={
"ipad":("Apple iPad 11-inch (A16, 128GB, Wi-Fi)","B0DZ77X9FQ",391.97),
"mini":("Apple iPad mini (A17 Pro, 128GB, Wi-Fi)","B0FH2X4BHH",409.01),
"ppro":("Apple Pencil Pro","B0D3J7CKFR",99),
"p2":("Apple Pencil (2nd generation)","B0DX253H7T",129),
"pusbc":("Apple Pencil (USB-C)","B0CL7DZXB2",59),
"case":("Fintie slim case for iPad A16 11-inch","B0BKZJVS5V",6.99),
"airtag":("Apple AirTag (2nd generation)","B0GJTCB2QM",20.5),
"airtag4":("Apple AirTag 4-pack (2nd generation)","B0GJTMMWRS",77),
"ap4":("Apple AirPods 4 with Active Noise Cancellation","B0DGHYDYJL",129),
"app3":("Apple AirPods Pro 3","B0FQF32239",175),
"se3":("Apple Watch SE 3 GPS 40mm","B0HJ9SC198",219),
"s11":("Apple Watch Series 11 GPS 46mm","B0FQFM22W2",280.33),
"magsafe":("Apple MagSafe Charger (1m)","B0DGHXKNVD",28.99),
"adapter":("Apple 20W USB-C power adapter","B0CX23VR2L",19),
"monitor":("Blemil baby monitor with camera, 6-inch screen","B0DG2QS4GG",42.49),
"prep":("Tommee Tippee Perfect Prep machine","B0DVT7SH8P",99.79),
"dadmug":("'New dad' funny mug","B0FDKPGRTF",14.99),
"dadkit":("Dad survival kit keepsake bag","B0848NSYGQ",5.99),
"mumhamper":("New mum pamper hamper, 10 pieces","B0FR832HZ8",29.99),
"pillow":("Nursing pillow for breast and bottle feeding","B0173WU0PM",16.95),
"carrier":("Infantino Flip Advanced 4-in-1 baby carrier","B00M0DWQYI",24.99),
"vertuo":("Nespresso Vertuo Pop by De'Longhi","B0BB7KK5Y6",47),
"neom":("NEOM Wellbeing Pod diffuser","B0B9T5G52P",85),
"teamkit":("Team leader survival kit (novelty)","B077LQ4P5X",7.99),
"heroes":("Cadbury Heroes share box, 2kg","B095SZJGWH",20.9),
"celebs":("Celebrations sharing box, 1.4kg","B0F9Z2WND8",13.99),
"lindt3":("Lindt Christmas chocolates, 3-pack","B0CNTRVCFM",19.99),
"bauble":("'First Christmas in our new home' decoration","B0HCNHYY9N",5.99),
"candle":("'Smells like I own the place' new home candle","B0H3FHVL4T",7.99),
"doormat":("Personalised doormat","B0CFXSZ7Z4",19.99),
"knives":("D.Perlla 7-piece self-sharpening knife set","B0DM7XZ9BL",40.98),
"lecreuset":("Le Creuset cast iron casserole 22cm","B00VWMETF2",209),
}
def cards(spec):
  return [(C[k][0],C[k][1],C[k][2],l,v,n) for k,l,v,n in spec]
def bul(spec): return [f"**{l}:** {C[k][0]}." for k,l,*_ in spec]
G=("christmas",)
T=("tech",)
s=[("ppro","iPad Air M2/M3, iPad Pro M4/M5, iPad mini A17 Pro","great","Squeeze, haptics, Find My."),("pusbc","iPad A16 and budget pick","great","Works with every current iPad; no pressure sensitivity."),("p2","Older iPad Air/Pro only","wait","Only buy for an older iPad that needs it.")]
page("apple-pencil-deals-uk","Apple Pencil deals UK: which one fits your iPad",
 "Apple Pencil Deals UK: Which Pencil for Which iPad? (Prices Checked {{checked}})",
 "Apple Pencil deals on Amazon UK today: Apple Pencil Pro, Apple Pencil USB-C and 2nd generation, with which iPad each one works with. Prices checked every morning.",
 f"Apple Pencil Pro is {P('B0D3J7CKFR')} and works with iPad Air (M2 and later), iPad Pro (M4 and later) and iPad mini (A17 Pro); the Apple Pencil USB-C is {P('B0CL7DZXB2')} and works with every current iPad, including the iPad A16. Only buy the 2nd generation ({P('B0DX253H7T')}) for an older iPad Air or Pro that needs it.",
 bul(s),
 [("Which Apple Pencil works with the iPad A16?","The Apple Pencil USB-C (and the 1st generation). The Pencil Pro does not work with the iPad A16."),("Is the Apple Pencil Pro worth the extra?","On an iPad Air, Pro or mini, yes if you draw or annotate a lot: it adds pressure sensitivity, squeeze and Find My. For notes only, the USB-C Pencil is fine."),("Which Pencil works with the iPad mini A17 Pro?","Apple Pencil Pro and Apple Pencil USB-C.")],
 [("iPad deals UK","ipad-deals-uk"),("iPad vs iPad mini","ipad-vs-ipad-mini-uk"),("Apple deals UK today","apple-deals-uk")],
 cards(s),T)
s=[("ipad","Bigger screen","good","11-inch, A16, USB-C Pencil."),("mini","Portable","great","8.3-inch, A17 Pro, Pencil Pro."),("pusbc","Pencil for either","great","Works with both."),("ppro","Pencil Pro (mini only)","good","Not for the iPad A16."),("case","Cheap case","good","For the iPad A16.")]
page("ipad-vs-ipad-mini-uk","iPad vs iPad mini UK 2026: which should you buy?",
 "iPad vs iPad mini UK 2026: Which to Buy? (Prices Checked {{checked}})",
 "iPad (A16, 11-inch) vs iPad mini (A17 Pro, 8.3-inch): screen, chip, Apple Pencil support and today's Amazon UK prices compared.",
 f"on Amazon UK today the iPad 11-inch (A16) is {P('B0DZ77X9FQ')} and the iPad mini (A17 Pro) is {P('B0FH2X4BHH')}. Get the iPad for a bigger screen for streaming and schoolwork; get the mini if you want it to fit in a bag or coat pocket, and for its faster A17 Pro chip and Apple Pencil Pro support.",
 bul(s),
 [("Is the iPad mini faster than the iPad?","Yes. The mini's A17 Pro is faster than the iPad's A16 and supports Apple Intelligence; the A16 iPad does not."),("Which is better for kids?","The 11-inch iPad: bigger screen and usually cheaper. Add a sturdy case."),("Which Apple Pencil do they use?","iPad A16: Apple Pencil USB-C. iPad mini A17 Pro: Apple Pencil Pro or USB-C.")],
 [("iPad deals UK","ipad-deals-uk"),("Apple Pencil deals","apple-pencil-deals-uk"),("Apple deals UK today","apple-deals-uk")],
 cards(s),T)
s=[("airtag","Under £25","great","2nd generation."),("airtag4","Family pack","good","Four trackers."),("ap4","Earbuds","good","With noise cancelling."),("app3","Best earbuds","great","AirPods Pro 3."),("se3","Watch","great","Watch SE 3."),("s11","Best watch","good","Series 11, 46mm."),("mini","iPad","great","iPad mini A17 Pro."),("ppro","Pencil","great","Apple Pencil Pro."),("magsafe","Charger","good","MagSafe 1m."),("adapter","Plug","good","20W USB-C.")]
page("apple-deals-uk","Apple deals UK today: AirPods, AirTag, Apple Watch, iPad",
 "Apple Deals UK Today: AirPods, AirTag, Watch & iPad Prices (Checked {{checked}})",
 "Today's Apple prices on Amazon UK: AirTag, AirPods 4 and AirPods Pro 3, Apple Watch SE 3 and Series 11, iPad mini, Apple Pencil, MagSafe. Checked every morning.",
 f"today on Amazon UK: AirTag {P('B0GJTCB2QM')}, AirPods 4 with ANC {P('B0DGHYDYJL')}, AirPods Pro 3 {P('B0FQF32239')}, Apple Watch SE 3 {P('B0HJ9SC198')}, iPad mini (A17 Pro) {P('B0FH2X4BHH')} and Apple Pencil Pro {P('B0D3J7CKFR')}. Each links to its price history.",
 bul(s),
 [("Does Amazon UK sell genuine Apple products?","Yes, Apple sells through Amazon UK; check the seller says 'Amazon' or 'Apple' and avoid 'Renewed' listings unless you want refurbished."),("When are Apple products cheapest on Amazon?","Black Friday and Prime Day, then the Boxing Day sale. Our price pages show the lowest we've tracked for each.")],
 [("iPad deals UK","ipad-deals-uk"),("Apple Watch deals UK","apple-watch-deals-uk"),("AirTag deals UK","airtag-deals-uk")],
 cards(s),T)
s=[("monitor","Sleep easier","great","Camera monitor, no Wi-Fi."),("prep","Night feeds","good","Bottle in 2 minutes."),("carrier","Hands free","good","4-in-1 carrier."),("vertuo","Caffeine","great","Coffee for the 3am shift."),("dadmug","Funny","good","Dad jokes mug."),("dadkit","Keepsake","good","Survival kit bag.")]
page("gifts-for-new-dads-uk","Gifts for new dads UK 2026",
 "Gifts for New Dads UK 2026: 6 Ideas He'll Actually Use (Prices Checked Today)",
 "Gifts for new dads on Amazon UK: baby monitor with camera, Tommee Tippee Perfect Prep, baby carrier, Nespresso Vertuo Pop, funny dad mug, dad survival kit. Prices checked every morning.",
 f"the most useful gift for a new dad is a baby monitor with camera ({P('B0DG2QS4GG')}) or a coffee machine for the night shifts (Nespresso Vertuo Pop, {P('B0BB7KK5Y6')}); for a laugh, a 'new dad' mug is {P('B0FDKPGRTF')}.",
 bul(s),[("What do new dads actually want?","Sleep and coffee. Anything that makes night feeds quicker (Perfect Prep) or lets them keep an eye on the baby (monitor) gets used every day.")],
 [("gifts for new mums","gifts-for-new-mums-uk"),("Christmas gifts for dad","christmas-gifts-for-dad-2026"),("gifts for 1 year olds","best-gifts-for-1-year-olds-2026")],
 cards(s),G)
s=[("mumhamper","Pamper","great","10-piece hamper."),("pillow","Feeding","good","Breast or bottle."),("neom","Calm","good","Wellbeing Pod diffuser."),("vertuo","Coffee","great","Vertuo Pop."),("carrier","Hands free","good","4-in-1 carrier."),("monitor","Peace of mind","good","Camera monitor.")]
page("gifts-for-new-mums-uk","Gifts for new mums UK 2026 (that aren't for the baby)",
 "Gifts for New Mums UK 2026: 6 Ideas That Aren't for the Baby (Prices Checked Today)",
 "Gifts for new mums on Amazon UK: pamper hamper, nursing pillow, NEOM Wellbeing Pod, Nespresso Vertuo Pop, baby carrier, baby monitor. Prices checked every morning.",
 f"a gift for the new mum herself: a pamper hamper ({P('B0FR832HZ8')}), a NEOM Wellbeing Pod ({P('B0B9T5G52P')}) or a Nespresso Vertuo Pop ({P('B0BB7KK5Y6')}); practical picks are a nursing pillow ({P('B0173WU0PM')}) and a baby carrier.",
 bul(s),[("What do new mums really want?","Something just for them (pampering, calm, coffee) and things that make feeding and carrying easier.")],
 [("gifts for new dads","gifts-for-new-dads-uk"),("Christmas gifts for mum","christmas-gifts-for-mum-2026"),("gifts for 1 year olds","best-gifts-for-1-year-olds-2026")],
 cards(s),G)
s=[("celebs","Share box","great","1.4kg of Celebrations."),("heroes","Big team","good","2kg Heroes."),("lindt3","Nicer chocolate","good","3 Lindt Christmas packs."),("teamkit","Joke gift","good","Team leader survival kit."),("magsafe","Useful","good","MagSafe charger."),("adapter","Desk essential","good","20W USB-C plug.")]
page("christmas-gifts-for-team-at-work-uk","Christmas gifts for your team at work UK 2026",
 "Christmas Gifts for Your Team at Work UK 2026: Share Boxes & Ideas (Prices Checked Today)",
 "Christmas gifts for a team at work on Amazon UK: Celebrations and Heroes share boxes, Lindt packs, team leader survival kit, MagSafe charger and USB-C plug. Prices checked every morning.",
 f"the easiest gift for a whole team is a big share box: Celebrations 1.4kg ({P('B0F9Z2WND8')}) or Cadbury Heroes 2kg ({P('B095SZJGWH')}); for individual gifts under £20, a Lindt Christmas 3-pack is {P('B0CNTRVCFM')}.",
 bul(s),[("How much should a manager spend on team Christmas gifts?","£5–£15 per person, or one big share box for the office."),("Is chocolate OK as a team gift?","Yes, but keep a non-chocolate option for anyone with dietary needs.")],
 [("Secret Santa gifts for work","secret-santa-gifts-for-work"),("Secret Santa under £10","secret-santa-gifts-under-10"),("stocking fillers for adults","stocking-fillers-for-adults-uk")],
 cards(s),G)
s=[("bauble","First Christmas","great","New home decoration."),("candle","Funny","good","New home candle."),("doormat","Personal","good","Custom doormat."),("knives","Kitchen","good","7-piece set."),("vertuo","Coffee","great","Vertuo Pop."),("lecreuset","Splurge","good","Le Creuset casserole.")]
page("gifts-for-new-homeowners-uk","Gifts for new homeowners UK 2026",
 "Gifts for New Homeowners UK 2026: Housewarming Ideas (Prices Checked Today)",
 "Housewarming gifts on Amazon UK: first Christmas in new home decoration, new home candle, personalised doormat, knife set, Nespresso Vertuo Pop, Le Creuset casserole. Prices checked every morning.",
 f"for a first Christmas in a new home, a 'first Christmas' decoration is {P('B0HCNHYY9N')} and a new home candle {P('B0H3FHVL4T')}; useful bigger gifts are a personalised doormat ({P('B0CFXSZ7Z4')}) or a Nespresso Vertuo Pop ({P('B0BB7KK5Y6')}).",
 bul(s),[("What is a good housewarming gift?","Something for the house they'll use (coffee machine, knives, a casserole dish) or a keepsake for the first Christmas there.")],
 [("gifts for new dads","gifts-for-new-dads-uk"),("gifts for women who have everything","gifts-for-women-who-have-everything-uk"),("Christmas gifts for grandparents","christmas-gifts-for-grandparents-uk")],
 cards(s),G)
