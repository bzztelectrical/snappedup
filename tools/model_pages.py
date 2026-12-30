# 17 Dec 2026 (owner: "its all about volume… 1,2,7 sound good"): programmatic "<product family> deals UK" pages,
# the format ChatGPT cites most (every top-10 lander, Cloudflare 7d). One page per curated product family, built only from
# Amazon prices dated yesterday/today in data/amz-prices.json, and only when the family has >= 3 distinct priced products
# after removing accessories, Renewed/refurbished items and price outliers. Re-runnable: refreshes its own pages, never
# overwrites hand-written guides (pages it owns carry "generated": "model_pages").
import json, re, os, statistics, datetime
TODAY = datetime.date.today().isoformat()
YDAY = (datetime.date.today() - datetime.timedelta(days=1)).isoformat()
d = json.load(open("data/amz-prices.json"))
BY = {}
for k, v in d.items():
    a = v.get("asin")
    if not (a and v.get("p") and v.get("at", "")[:10] >= YDAY): continue
    if a not in BY or BY[a]["at"] < v["at"]: BY[a] = v  # newest reading wins, same as build.mjs
BAD = re.compile(r"advent calendar 202[0-5]|renewed|refurb|\(Re\b|pre-owned|used -|import|compatible|replacement|\bfor (apple|dyson|samsung|ninja|shark|sony|ps5|xbox|nintendo|switch|kindle|garmin|iphone|ipad|airpods|lego)\b|case\b|cover\b|screen protector|strap|band\b|sticker|skin\b|holder|mount|stand\b|cable|adapter|filter|brush heads?|refill|spare", re.I)
OVR = {  # 22 Dec: families where a BAD word is part of the product itself
 "hot-water-bottle-deals-uk": re.compile(BAD.pattern.replace(r"cover\b|", ""), re.I),
 "levoit-air-purifier-deals-uk": re.compile(BAD.pattern.replace(r"|filter|", "|"), re.I),
 "huawei-watch-deals-uk": re.compile(BAD.pattern.replace(r"band\b|", "").replace(r"case\b|", ""), re.I),
 "turtle-beach-deals-uk": re.compile(BAD.pattern.replace("|ps5|xbox|", "|"), re.I),
 "xgimi-projector-deals-uk": re.compile(BAD.pattern.replace(r"stand\b|", ""), re.I),
 "kenwood-deals-uk": re.compile(BAD.pattern.replace(r"stand\b|", ""), re.I),  # 30 Dec: "Stand Mixer" is the product
 "stand-mixer-deals-uk": re.compile(BAD.pattern.replace(r"stand\b|", ""), re.I),
 "brita-deals-uk": re.compile(BAD.pattern.replace(r"|filter|", "|").replace(r"|refill|", "|"), re.I),  # 29 Dec: jugs and cartridges are filters
}
# 30 Dec evening: listings dropped by hand after reading the lists (reseller duplicates, Amazon Global imports, generic copies)
DROP = {"B0874YJP92", "B07N1GCPC9", "B002KV383S", "B0DXF7DXBK", "B0000BZHGV", "B0G1V685WC", "B094BB1STS"}
# (slug, display name, include regex, extra exclude regex or None, see-also guide slugs)
F = [
 ("iphone-17-deals-uk", "iPhone 17", r"^apple iphone 17", None, ["apple-deals-uk", "iphone-17-accessories-uk"]),
 ("imac-deals-uk", "iMac", r"^apple imac", None, ["apple-deals-uk", "mac-mini-deals-uk"]),
 ("samsung-galaxy-s26-deals-uk", "Samsung Galaxy S26", r"galaxy s26", None, ["samsung-galaxy-tab-deals-uk"]),
 ("samsung-galaxy-watch-deals-uk", "Samsung Galaxy Watch", r"samsung galaxy watch", None, ["smartwatch-deals-uk"]),
 ("samsung-tv-deals-uk", "Samsung TV", r"^samsung .*\b(qled|oled|crystal|neo qled|frame|uhd)\b.*tv|^samsung \d\d.{0,4}inch|^samsung smart tv", r"monitor|inch class", ["tv-black-friday-deals-2026", "55-inch-tv-deals-uk"]),
 ("lg-tv-deals-uk", "LG TV", r"^lg .*(oled|qned|nanocell|uhd|smart tv)", r"monitor", ["oled-tv-deals-uk", "tv-black-friday-deals-2026"]),
 ("hisense-tv-deals-uk", "Hisense TV", r"^hisense", r"soundbar|monitor", ["tv-black-friday-deals-2026", "55-inch-tv-deals-uk"]),
 ("tcl-tv-deals-uk", "TCL TV", r"^tcl", None, ["tv-black-friday-deals-2026", "43-inch-tv-deals-uk"]),
 ("google-pixel-deals-uk", "Google Pixel", r"^google pixel (\d|10|9a)", r"buds|watch", ["google-pixel-9a-vs-pixel-10-uk"]),
 ("google-nest-deals-uk", "Google Nest and Google Home", r"^google (nest|home)", None, ["home-security-deals-uk"]),
 ("sony-wh-1000xm-deals-uk", "Sony WH-1000XM headphones", r"sony wh-1000xm", None, ["sony-headphones-deals-uk", "noise-cancelling-headphones-deals-uk"]),
 ("sony-bravia-tv-deals-uk", "Sony Bravia TV", r"sony bravia", None, ["tv-black-friday-deals-2026"]),
 ("dualsense-controller-deals-uk", "PS5 DualSense controller", r"dualsense", r"charg|grip|thumb", ["ps5-black-friday-deals-2026", "ps5-accessories-uk"]),
 ("xbox-controller-deals-uk", "Xbox controller", r"xbox (wireless|elite).*controller", r"charg|grip", ["gifts-for-gamers-uk"]),
 ("nintendo-switch-2-console-deals-uk", "Nintendo Switch 2 console", r"^nintendo switch 2 (console|\+|bundle)|^nintendo switch 2$", None, ["nintendo-switch-2-black-friday-deals-2026", "nintendo-switch-2-games-deals-uk"]),
 ("dyson-v8-deals-uk", "Dyson V8", r"^dyson v8", None, ["dyson-v15-vs-v12-vs-v8-uk", "dyson-black-friday-deals-2026"]),
 ("dyson-supersonic-deals-uk", "Dyson Supersonic", r"dyson supersonic", None, ["hair-dryer-deals-uk", "dyson-airwrap-deals-uk"]),
 ("dyson-purifier-deals-uk", "Dyson purifier fan", r"^dyson (purifier|pure|hot\+cool|cool|big\+quiet)", None, ["air-purifier-deals-uk"]),
 ("shark-cordless-vacuum-deals-uk", "Shark cordless vacuum", r"^shark .*(cordless|stick|stratos|detect|powerdetect)", r"robot|steam|air fryer|flexstyle|hair|fan\b", ["shark-black-friday-deals-2026", "shark-vs-dyson-cordless"]),
 ("shark-robot-vacuum-deals-uk", "Shark robot vacuum", r"^shark .*robot", None, ["robot-vacuum-deals-uk"]),
 ("ninja-air-fryer-deals-uk", "Ninja air fryer", r"^ninja .*(air fryer|airfryer|foodi max|dual zone|crispi)", r"liner|rack|accessor", ["air-fryer-deals-uk", "ninja-vs-cosori-air-fryer-uk"]),
 ("ninja-blender-deals-uk", "Ninja blender", r"^ninja .*(blender|blast|nutri)", None, ["nutribullet-vs-ninja-blender-uk"]),
 ("ninja-coffee-machine-deals-uk", "Ninja coffee machine", r"^ninja .*(coffee|espresso|\bluxe\b)", r"creami", ["bean-to-cup-coffee-machine-deals-uk"]),
 ("delonghi-coffee-machine-deals-uk", "De'Longhi coffee machine", r"^de'?longhi", r"descal|jug|cup|radiator|heater|fan\b|dehumid|kettle|toaster", ["bean-to-cup-coffee-machine-deals-uk", "sage-bambino-vs-delonghi-dedica-uk"]),
 ("nespresso-machine-deals-uk", "Nespresso machine", r"nespresso.*(vertuo|essenza|citiz|inissia|creatista|lattissima|pixie|machine)", r"pods|capsul", ["nespresso-deals-uk", "nespresso-vertuo-pop-vs-next-uk"]),
 ("philips-airfryer-deals-uk", "Philips Airfryer", r"^philips .*air ?fryer", None, ["air-fryer-deals-uk"]),
 ("philips-oneblade-deals-uk", "Philips OneBlade", r"oneblade", r"blade(s)? pack", ["electric-shaver-deals-uk"]),
 ("philips-sonicare-deals-uk", "Philips Sonicare", r"sonicare", r"heads", ["electric-toothbrush-deals-uk", "oral-b-vs-philips-sonicare-uk"]),
 ("philips-hue-deals-uk", "Philips Hue", r"philips hue", None, ["smart-home-gifts-uk"]),
 ("oral-b-io-deals-uk", "Oral-B iO", r"oral-b io", r"heads|handle only", ["oral-b-black-friday-deals-2026", "electric-toothbrush-deals-uk"]),
 ("garmin-forerunner-deals-uk", "Garmin Forerunner", r"garmin forerunner", None, ["garmin-deals-uk", "garmin-forerunner-70-vs-165-vs-265-uk"]),
 ("garmin-venu-deals-uk", "Garmin Venu", r"garmin venu", None, ["garmin-deals-uk", "garmin-venu-3-vs-venu-4-uk"]),
 ("garmin-fenix-deals-uk", "Garmin fēnix and Instinct", r"garmin (f[eē]nix|instinct|epix)", None, ["garmin-deals-uk"]),
 ("ring-camera-deals-uk", "Ring cameras and doorbells", r"^ring ", r"chime|solar panel", ["ring-doorbell-black-friday-deals-2026", "home-security-deals-uk"]),
 ("blink-camera-deals-uk", "Blink camera", r"^blink ", None, ["home-security-deals-uk"]),
 ("eufy-deals-uk", "eufy", r"^eufy", None, ["robot-vacuum-deals-uk", "home-security-deals-uk"]),
 ("kindle-colorsoft-deals-uk", "Kindle Colorsoft", r"kindle colorsoft", None, ["kindle-paperwhite-deals-uk", "kindle-vs-kindle-colorsoft-uk"]),
 ("amazon-kids-tablet-deals-uk", "Amazon Fire Kids tablet", r"^amazon .*(kids tablet|kids pro|fire .*kids)", None, ["best-tablet-for-kids-uk", "ipad-for-kids-uk"]),
 ("sonos-deals-uk", "Sonos", r"^sonos", None, ["soundbar-deals-uk", "bluetooth-speaker-deals-uk"]),
 ("edifier-speaker-deals-uk", "Edifier speakers and headphones", r"^edifier", None, ["bluetooth-speaker-deals-uk"]),
 ("soundcore-deals-uk", "Soundcore (Anker) earbuds and speakers", r"soundcore", None, ["wireless-earbuds-deals-uk"]),
 ("anker-charger-deals-uk", "Anker chargers and power banks", r"^anker .*(charger|power bank|maggo|nano|prime)", None, ["power-bank-deals-uk"]),
 ("logitech-mouse-deals-uk", "Logitech mouse", r"^logitech .*mouse", None, ["tech-gifts-under-100-uk"]),
 ("logitech-keyboard-deals-uk", "Logitech keyboard", r"^logitech .*keyboard", None, ["tech-gifts-under-100-uk"]),
 ("dji-deals-uk", "DJI drones and cameras", r"^dji", None, ["dji-mini-4k-vs-mini-4-pro-uk"]),
 ("gopro-deals-uk", "GoPro", r"^gopro", None, ["instant-camera-deals-uk"]),
 ("remington-deals-uk", "Remington", r"^remington", r"shaving head|foil|haargl|cutter", ["hair-straightener-deals-uk", "electric-shaver-deals-uk"]),
 ("babyliss-deals-uk", "BaByliss", r"^babyliss", None, ["hair-dryer-deals-uk", "hair-straightener-deals-uk"]),
 ("braun-deals-uk", "Braun shavers and IPL", r"^braun", None, ["electric-shaver-deals-uk", "braun-vs-philips-lumea-ipl-uk"]),
 ("ghd-deals-uk", "ghd", r"^ghd", None, ["ghd-black-friday-deals-2026", "hair-straightener-deals-uk"]),
 ("lumie-deals-uk", "Lumie light", r"^lumie", None, ["sad-lamp-deals-uk", "sunrise-alarm-clock-deals-uk"]),
 ("sandisk-deals-uk", "SanDisk memory and SSDs", r"^sandisk", None, ["tech-gifts-under-30-uk"]),
 ("amazfit-deals-uk", "Amazfit smartwatch", r"^amazfit", None, ["smartwatch-deals-uk", "fitness-tracker-deals-uk"]),
 ("lego-icons-deals-uk", "LEGO Icons", r"^lego icons", None, ["lego-black-friday-deals-2026", "lego-botanicals-deals-uk"]),
 ("lego-city-deals-uk", "LEGO City", r"^lego city", None, ["lego-black-friday-deals-2026"]),
 ("lego-friends-deals-uk", "LEGO Friends", r"^lego friends", None, ["lego-black-friday-deals-2026"]),
 ("lego-ninjago-deals-uk", "LEGO Ninjago", r"^lego ninjago", None, ["lego-black-friday-deals-2026"]),
 ("lego-marvel-deals-uk", "LEGO Marvel", r"^lego (marvel|super heroes)", None, ["lego-black-friday-deals-2026"]),
 ("lego-disney-deals-uk", "LEGO Disney", r"^lego (\| )?disney", None, ["lego-black-friday-deals-2026"]),
 ("lego-speed-champions-deals-uk", "LEGO Speed Champions", r"^lego speed champions", None, ["lego-black-friday-deals-2026"]),
 ("lego-duplo-deals-uk", "LEGO DUPLO", r"^lego duplo", None, ["lego-black-friday-deals-2026"]),
 ("cadbury-deals-uk", "Cadbury", r"^cadbury", None, ["christmas-chocolate-deals-uk"]),
 ("vtech-deals-uk", "VTech toys", r"^vtech", r"kidizoom", ["vtech-kidizoom-deals-uk"]),
 ("hasbro-games-deals-uk", "Hasbro games", r"^hasbro", r"nerf", ["board-games-for-families-uk"]),
 ("disney-toys-deals-uk", "Disney toys and gifts", r"^disney", r"gift card", ["trending-toys-christmas-2026-uk"]),
 # 17 Dec evening run: families checked against the live product list (regexes exclude add-ons, sizing kits, refills, resellers)
 ("jbl-headphones-deals-uk", "JBL headphones and earbuds", r"^jbl (tune|live|tour|soundgear|wave)", None, ["jbl-speaker-deals-uk", "noise-cancelling-headphones-deals-uk"]),
 ("bose-headphones-deals-uk", "Bose headphones and earbuds", r"^bose .*(headphones|earbuds)", None, ["bose-deals-uk", "noise-cancelling-headphones-deals-uk"]),
 ("ugreen-deals-uk", "UGREEN chargers and power banks", r"^ugreen", None, ["power-bank-deals-uk"]),
 ("razer-deals-uk", "Razer gaming headsets, mice and keyboards", r"^razer", None, ["gaming-headset-deals-uk", "gifts-for-gamers-uk"]),
 ("steelseries-deals-uk", "SteelSeries", r"^steelseries", None, ["gaming-headset-deals-uk", "gifts-for-gamers-uk"]),
 ("dreame-deals-uk", "Dreame vacuums", r"^dreame ", None, ["robot-vacuum-deals-uk", "wet-dry-vacuum-deals-uk"]),
 ("roborock-deals-uk", "Roborock", r"^roborock", None, ["robot-vacuum-deals-uk"]),
 ("tineco-deals-uk", "Tineco floor cleaner", r"^tineco", r"solution", ["wet-dry-vacuum-deals-uk"]),
 ("lenovo-laptop-deals-uk", "Lenovo laptop", r"^lenovo (ideapad|chromebook|yoga|thinkpad|loq)", None, ["laptop-deals-uk"]),
 ("lenovo-tablet-deals-uk", "Lenovo Idea Tab", r"^lenovo (idea ?tab|tab) ", None, ["samsung-galaxy-tab-deals-uk", "best-tablet-for-kids-uk"]),
 ("asus-laptop-deals-uk", "ASUS laptop", r"^asus .*laptop", r"monitor|ally", ["laptop-deals-uk"]),
 ("acer-laptop-deals-uk", "Acer laptop", r"^acer .*laptop", r"a514-54", ["laptop-deals-uk"]),
 ("chromebook-deals-uk", "Chromebook", r"chromebook", None, ["laptop-deals-uk"]),
 ("microsoft-surface-deals-uk", "Microsoft Surface", r"^microsoft surface (pro|laptop|go)", None, ["laptop-deals-uk"]),
 ("russell-hobbs-deals-uk", "Russell Hobbs", r"^russell hobbs", None, ["air-fryer-deals-uk"]),
 ("tower-air-fryer-deals-uk", "Tower air fryer", r"^tower .*air fryer", None, ["air-fryer-deals-uk"]),
 ("cosori-air-fryer-deals-uk", "COSORI air fryer", r"^cosori .*air fryer", None, ["air-fryer-deals-uk", "ninja-vs-cosori-air-fryer-uk"]),
 ("instant-pot-deals-uk", "Instant Pot", r"^instant pot", None, ["air-fryer-deals-uk"]),
 ("sage-coffee-machine-deals-uk", "Sage coffee machine", r"^sage (bambino|barista|oracle|dual boiler)", r"jug|grinder", ["bean-to-cup-coffee-machine-deals-uk", "sage-bambino-vs-delonghi-dedica-uk"]),
 ("nutribullet-deals-uk", "nutribullet", r"^nutribullet", None, ["nutribullet-vs-ninja-blender-uk"]),
 ("le-creuset-casserole-deals-uk", "Le Creuset casserole", r"^le creuset .*casserole", None, ["le-creuset-black-friday-deals-2026"]),
 ("silentnight-heated-throw-and-blanket-deals-uk", "Silentnight heated throws and blankets", r"^silentnight .*(heated throw|electric blanket)", None, ["electric-blanket-deals-uk", "heated-throw-deals-uk"]),
 ("yankee-candle-deals-uk", "Yankee Candle", r"^yankee candle", None, ["christmas-gifts-for-her-under-50"]),
 ("molton-brown-deals-uk", "Molton Brown", r"^molton brown", None, ["perfume-deals-uk", "christmas-gifts-for-her-under-50"]),
 ("barbie-deals-uk", "Barbie", r"^barbie", None, ["barbie-dreamhouse-deals-uk"]),
 ("playmobil-deals-uk", "Playmobil", r"^playmobil", None, ["trending-toys-christmas-2026-uk", "product-deals-uk"]),
 ("brio-deals-uk", "BRIO World train sets", r"^brio", None, ["wooden-toys-christmas-2026-uk"]),
 ("fisher-price-deals-uk", "Fisher-Price toys", r"^fisher-price", None, ["vtech-deals-uk"]),
 ("play-doh-deals-uk", "Play-Doh", r"^play-doh", None, ["trending-toys-christmas-2026-uk"]),
 ("sylvanian-families-deals-uk", "Sylvanian Families", r"^sylvanian families", None, ["trending-toys-christmas-2026-uk"]),
 ("melissa-and-doug-deals-uk", "Melissa & Doug wooden toys", r"^melissa & doug", None, ["wooden-toys-christmas-2026-uk"]),
 ("super-mario-switch-games-deals-uk", "Super Mario games for Nintendo Switch", r"^(super mario|mario (kart|party|tennis))", r"hot wheels|lego", ["nintendo-switch-2-games-deals-uk"]),
 ("yeti-deals-uk", "YETI Rambler", r"^yeti rambler", r"\blid\b", ["stanley-cup-deals-uk"]),
 ("theragun-deals-uk", "Theragun", r"therabody theragun", r"attachment", ["massage-gun-deals-uk"]),
 ("coros-deals-uk", "COROS watch", r"^coros (pace|apex|vertix|nomad)", None, ["coros-pace-3-vs-pace-4-uk", "garmin-deals-uk"]),
 ("oura-ring-deals-uk", "Oura Ring", r"^oura (smart )?ring", r"sizing", ["fitness-tracker-deals-uk"]),
 ("shokz-deals-uk", "SHOKZ open-ear headphones", r"^shokz", None, ["wireless-earbuds-deals-uk"]),
 ("nothing-ear-and-headphone-deals-uk", "Nothing and CMF earbuds and headphones", r"^(nothing (ear|headphone)|cmf .*buds)", None, ["wireless-earbuds-deals-uk"]),
 ("marshall-deals-uk", "Marshall speakers and headphones", r"^marshall", None, ["bluetooth-speaker-deals-uk"]),
 ("kobo-deals-uk", "Kobo eReader", r"^kobo", None, ["kindle-vs-kobo-uk", "kindle-paperwhite-deals-uk"]),
 ("tapo-deals-uk", "Tapo smart plugs, bulbs and cameras", r"^tapo", None, ["home-security-deals-uk", "smart-home-gifts-uk"]),
 ("nextbase-dash-cam-deals-uk", "Nextbase dash cam", r"^nextbase", None, ["dash-cam-deals-uk"]),
 ("instax-mini-camera-deals-uk", "Instax mini camera", r"instax mini (\d\d|evo|liplay)", r"film white", ["instant-camera-deals-uk"]),
 ("polaroid-camera-deals-uk", "Polaroid camera", r"^polaroid .*(now|go gen|flip|camera)", r"film for", ["instant-camera-deals-uk"]),
 ("whoop-deals-uk", "WHOOP", r"^whoop", None, ["fitness-tracker-deals-uk"]),
 ("amazon-echo-deals-uk", "Amazon Echo", r"^(amazon )?echo (dot|spot|show|studio|pop)", r"echo pop|kids", ["echo-dot-deals-uk", "echo-show-deals-uk"]),
 ("lg-ultragear-monitor-deals-uk", "LG UltraGear monitor", r"^lg .*ultragear", None, ["gaming-monitor-deals-uk"]),
 ("samsung-ssd-deals-uk", "Samsung SSD", r"^samsung .*ssd", None, ["ps5-accessories-uk"]),
 # 18 Dec evening: 16 more families (uncovered lines in the price feed with >=3 new, priced products)
 ("amazon-ember-tv-deals-uk", "Amazon Ember TV", r"^amazon ember \d\d", r"remote|soundbar", ["tv-black-friday-deals-2026", "43-inch-tv-deals-uk", "fire-tv-stick-deals-uk"]),
 ("amazon-alexa-tablet-deals-uk", "Amazon Alexa Tablet", r"^(all-new )?amazon alexa tablet", r"kids", ["amazon-kids-tablet-deals-uk", "best-tablet-for-kids-uk", "lenovo-tablet-deals-uk"]),
 ("hotel-chocolat-deals-uk", "Hotel Chocolat", r"^hotel chocolat", None, ["hotel-chocolat-velvetiser-deals-uk", "luxury-chocolate-gifts-uk", "christmas-chocolate-deals-uk"]),
 ("little-live-pets-deals-uk", "Little Live Pets", r"^little live pets", r"value pack", ["best-soft-toys-2026"]),
 ("kitchenaid-deals-uk", "KitchenAid", r"^kitchenaid", None, ["kitchenaid-black-friday-deals-2026"]),
 ("smeg-deals-uk", "Smeg", r"^smeg .*(kettle|toaster|blender|coffee|espresso|mixer|frother|juicer)", None, ["smeg-black-friday-deals-2026"]),
 ("lilo-and-stitch-toys-deals-uk", "Lilo & Stitch toys", r"\bstitch\b", r"cross.?stitch|stitch(ed|ing)", ["best-soft-toys-2026", "lego-disney-deals-uk"]),
 ("gabbys-dollhouse-toys-deals-uk", "Gabby's Dollhouse toys", r"gabby'?s dollhouse", None, ["best-gifts-for-3-year-olds-2026"]),
 ("tonies-deals-uk", "Tonies and Toniebox", r"^tonies", None, ["toniebox-2-deals-uk", "yoto-vs-toniebox-uk"]),
 ("logitech-g-gaming-deals-uk", "Logitech G gaming gear", r"^logitech g\b", r"microphone|blue yeti", ["logitech-mouse-deals-uk", "logitech-keyboard-deals-uk", "gifts-for-gamers-uk"]),
 ("dyson-hair-care-deals-uk", "Dyson hair care", r"^dyson (airstrait|corrale|airwrap|supersonic)", r"\(ren",  ["dyson-airwrap-deals-uk", "hair-dryer-deals-uk"]),
 ("meaco-dehumidifier-deals-uk", "Meaco dehumidifier", r"meaco", None, ["dehumidifier-deals-uk"]),
 ("philips-air-purifier-deals-uk", "Philips air purifier", r"^philips air purifier", None, ["air-purifier-deals-uk"]),
 ("bissell-deals-uk", "BISSELL carpet and floor cleaner", r"^bissell", None, ["wet-dry-floor-cleaner-deals-uk"]),
 ("elemis-deals-uk", "ELEMIS", r"^elemis", None, ["beauty-gift-sets-uk"]),
 ("ninja-kettle-and-toaster-deals-uk", "Ninja kettle, toaster and grill", r"^ninja .*(kettle|toaster|grill)", r"air fryer|knife", ["ninja-black-friday-deals-2026"]),
 ("xbox-game-pass-deals-uk", "Xbox Game Pass and gift cards", r"game pass|^xbox gift card", None, ["xbox-gifts-uk", "gifts-for-gamers-uk"]),
 # 19 Dec evening: 13 more families (uncovered lines in the price feed; resellers, multipacks and odd listings excluded)
 ("funko-pop-deals-uk", "Funko Pop", r"^(pop funko|funko)", None, ["kpop-demon-hunters-toys-uk", "stocking-fillers-uk"]),
 ("paco-rabanne-deals-uk", "Paco Rabanne aftershave", r"^paco rabanne", None, ["perfume-deals-uk", "aftershave-deals-uk"]),
 ("rainbow-high-deals-uk", "Rainbow High dolls", r"^rainbow high", None, ["barbie-deals-uk", "trending-toys-christmas-2026-uk"]),
 ("lego-ideas-deals-uk", "LEGO Ideas", r"^lego ideas", None, ["lego-icons-deals-uk", "lego-black-friday-deals-2026"]),
 ("lego-super-mario-deals-uk", "LEGO Super Mario", r"^lego super mario", None, ["super-mario-switch-games-deals-uk", "lego-black-friday-deals-2026"]),
 ("ember-mug-deals-uk", "Ember Mug", r"^ember mug", None, ["tech-gifts-under-100-uk", "gifts-for-coffee-lovers-uk"]),
 ("le-toy-van-deals-uk", "Le Toy Van wooden toys", r"^le toy van", None, ["wooden-toys-christmas-2026-uk", "melissa-and-doug-deals-uk"]),
 ("board-game-deals-uk", "Board and card games (Asmodee, Mattel)", r"^(asmodee|mattel games)", None, ["board-games-for-families-uk", "hasbro-games-deals-uk"]),
 ("zelda-games-deals-uk", "The Legend of Zelda games", r"^the legend of zelda", r"amiibo|guide", ["nintendo-switch-2-games-deals-uk", "super-mario-switch-games-deals-uk"]),
 ("michael-paul-dressing-gown-deals-uk", "Michael Paul men's dressing gown", r"^michael paul", None, ["dressing-gown-deals-uk"]),
 ("baileys-deals-uk", "Baileys", r"^baileys", r"fine irish whiskey|pack of", ["christmas-chocolate-deals-uk"]),
 ("sanctuary-spa-deals-uk", "Sanctuary Spa gift sets", r"^sanctuary spa", None, ["beauty-gift-sets-uk", "christmas-gifts-for-her-under-50"]),
 ("apple-magic-keyboard-and-mouse-deals-uk", "Apple Magic Keyboard, Mouse and Trackpad", r"^apple magic (keyboard|mouse|trackpad)", None, ["apple-deals-uk", "mac-mini-deals-uk", "macbook-air-deals-uk"]),
 # 20 Dec evening: 21 more families (uncovered brands in the price feed; resellers, multipacks, accessories and implausible prices excluded)
 ("tefal-air-fryer-deals-uk", "Tefal air fryer", r"^tefal .*(air fryer|easy fry)", None, ["air-fryer-deals-uk", "boxing-day-air-fryer-deals-uk"]),
 ("thermos-deals-uk", "Thermos flask and travel mug", r"^thermos ", None, ["stanley-cup-deals-uk", "owala-freesip-deals-uk"]),
 ("ferrero-rocher-deals-uk", "Ferrero Rocher and Ferrero Collection", r"^ferrero (rocher|collection)", r"moments|pack of", ["christmas-chocolate-deals-uk", "luxury-chocolate-gifts-uk"]),
 ("kodak-instant-camera-deals-uk", "KODAK instant camera", r"^kodak .*(camera|printomatic)", None, ["instant-camera-deals-uk", "polaroid-camera-deals-uk"]),
 ("micro-scooter-deals-uk", "Micro scooter", r"^micro, (mini|maxi|micro)", None, ["kids-scooter-deals-uk"]),
 ("disaronno-deals-uk", "Disaronno", r"^disaronno", r"pack of", ["liqueur-gifts-uk", "baileys-deals-uk"]),
 ("monopoly-deals-uk", "Monopoly", r"^monopoly", None, ["board-game-deals-uk", "board-games-for-families-uk"]),
 ("crayola-deals-uk", "Crayola", r"^crayola", None, ["kids-craft-kits-uk", "paw-patrol-toys-deals-uk"]),
 ("rituals-gift-set-deals-uk", "Rituals gift set", r"^rituals ", None, ["beauty-gift-sets-uk", "christmas-gifts-for-her-under-50"]),
 ("clinique-deals-uk", "Clinique", r"^clinique", None, ["beauty-gift-sets-uk", "perfume-deals-uk"]),
 ("neom-deals-uk", "NEOM candles and diffusers", r"^neom", None, ["yankee-candle-deals-uk", "beauty-gift-sets-uk"]),
 ("dimplex-deals-uk", "Dimplex heater and electric blanket", r"^dimplex", None, ["cheapest-heater-to-run-uk", "electric-blanket-deals-uk"]),
 ("dreamland-electric-blanket-deals-uk", "Dreamland electric blanket and heated throw", r"^dreamland", None, ["electric-blanket-deals-uk"]),
 ("hp-laptop-deals-uk", "HP laptop", r"^hp .*laptop", None, ["laptop-deals-uk", "lenovo-laptop-deals-uk"]),
 ("celebrations-chocolate-deals-uk", "Celebrations chocolates", r"^celebrations", r"pack of", ["chocolate-tubs-prices-uk", "christmas-chocolate-deals-uk"]),
 ("iniu-power-bank-deals-uk", "INIU power bank", r"^iniu .*(power bank|portable charger)", None, ["power-bank-deals-uk", "anker-charger-deals-uk"]),
 ("toblerone-deals-uk", "Toblerone", r"^toblerone", r"pack of", ["christmas-chocolate-deals-uk", "chocolate-tubs-prices-uk"]),
 ("haribo-deals-uk", "Haribo sweets", r"^haribo", r"pack of", ["stocking-fillers-uk", "chocolate-tubs-prices-uk"]),
 ("instax-film-deals-uk", "INSTAX film", r"^instax .*film", r"printer|camera", ["instax-mini-camera-deals-uk", "instax-mini-12-deals-uk"]),
 ("polar-watch-deals-uk", "Polar running watch and tracker", r"^polar (pacer|loop|h10|vantage|grit|ignite|verity)", None, ["garmin-deals-uk", "fitness-tracker-deals-uk"]),
 ("jlab-deals-uk", "JLab earbuds, headphones and speakers", r"^jlab", None, ["kids-headphones-deals-uk", "wireless-earbuds-deals-uk"]),
 # 21 Dec evening: 16 more families (brands/lines with >=3 fresh priced products and no page yet)
 ("whisky-deals-uk", "Whisky", r"\bwhiske?y\b", r"stones|glass|baileys|advent|personalised|liqueur|hip flask", ["whisky-gifts-uk", "christmas-drinks-deals-uk"]),
 ("gin-deals-uk", "Gin", r"\bgin\b", r"glass|crackers|liqueur|tasting|miniatures", ["gin-gifts-uk", "christmas-drinks-deals-uk"]),
 ("rum-deals-uk", "Rum", r"\brum\b", r"glass|raisin", ["christmas-drinks-deals-uk", "whisky-gifts-uk"]),
 ("pokemon-plush-deals-uk", "Pokémon plush", r"pok.{1,2}mon.*plush", r"tonies|funko|keychain|clip", ["pokemon-gifts-uk", "pokemon-tcg-black-friday-deals-2026"]),
 ("quality-street-deals-uk", "Quality Street", r"^quality street", r"pack of (\d\d|[3-9])", ["chocolate-tubs-prices-uk", "christmas-chocolate-deals-uk"]),
 ("dior-deals-uk", "Dior", r"\bdior\b", None, ["aftershave-deals-uk", "perfume-deals-uk"]),
 ("lego-wednesday-deals-uk", "LEGO Wednesday", r"^lego wednesday", None, ["lego-black-friday-deals-2026", "lego-gifts-for-adults-uk"]),
 ("lancome-deals-uk", "Lancôme", r"^lanc[oô]me", None, ["perfume-deals-uk", "perfume-gift-sets-black-friday-2026"]),
 ("chanel-deals-uk", "Chanel", r"^chanel", None, ["perfume-deals-uk", "aftershave-deals-uk"]),
 ("lavazza-deals-uk", "Lavazza", r"^lavazza", None, ["gifts-for-coffee-lovers-uk", "bean-to-cup-coffee-machine-deals-uk"]),
 ("bosch-deals-uk", "Bosch", r"^bosch", r"wiper|blade|bit set", ["gifts-for-dad-uk", "stocking-fillers-for-men"]),
 ("galt-deals-uk", "Galt", r"^galt", None, ["stocking-fillers-for-kids", "craft-kits-for-kids-uk"]),
 ("belkin-deals-uk", "Belkin", r"^belkin", None, ["anker-charger-deals-uk", "iphone-17-accessories-uk"]),
 ("lego-creator-deals-uk", "LEGO Creator", r"^lego creator", None, ["lego-black-friday-deals-2026", "lego-icons-deals-uk"]),
 ("fortnite-deals-uk", "Fortnite", r"fortnite", r"v-?bucks code generator", ["gaming-gifts-under-25-uk", "lego-black-friday-deals-2026"]),
 ("adidas-deals-uk", "adidas", r"^adidas", None, ["stocking-fillers-for-men", "gifts-for-teenage-boys-uk"]),
 # 22 Dec evening: 19 more families (Armani dropped: US-size listings) (brands/lines/categories with >=3 fresh priced products and no page yet)
 ("jellycat-deals-uk", "Jellycat", r"^jellycat", None, ["soft-toy-deals-uk", "gifts-for-1-year-olds-uk"]),
 ("minecraft-deals-uk", "Minecraft", r"minecraft", r"^lego", ["lego-minecraft-deals-uk", "minecraft-gifts-uk"]),
 ("bluey-deals-uk", "Bluey", r"\bbluey\b", None, ["bluey-toys-uk", "tonies-deals-uk"]),
 ("peppa-pig-deals-uk", "Peppa Pig", r"^peppa pig", None, ["peppa-pig-toys-uk", "best-gifts-for-2-year-olds-2026"]),
 ("harry-potter-deals-uk", "Harry Potter", r"harry potter", None, ["lego-harry-potter-deals-uk", "hogwarts-legacy-deals-uk"]),
 ("turtle-beach-deals-uk", "Turtle Beach", r"^turtle beach", None, ["gaming-headset-deals-uk", "xbox-gifts-uk"]),
 ("spidey-deals-uk", "Spidey and His Amazing Friends", r"spidey", None, ["disney-toys-deals-uk", "best-gifts-for-4-year-olds-2026"]),
 ("kpop-demon-hunters-deals-uk", "KPop Demon Hunters", r"kpop demon hunters", None, ["kpop-demon-hunters-toys-uk", "funko-pop-deals-uk"]),
 ("toy-story-deals-uk", "Toy Story", r"toy story", None, ["toy-story-5-toys-uk", "disney-toys-deals-uk"]),
 ("drone-deals-uk", "Drone", r"\bdrone\b", None, ["dji-deals-uk", "dji-neo-deals-uk"]),
 ("hot-water-bottle-deals-uk", "Hot water bottle", r"hot water bottle", r"chocolate", ["heated-throw-deals-uk", "electric-blanket-deals-uk"]),
 ("electric-heater-deals-uk", "Electric heater", r"\bheater\b|oil filled radiator|oil free portable radiator", r"cheaters|foil|thermostat|dyson|purifier", ["cheapest-heater-to-run-uk", "dimplex-deals-uk"]),
 ("kettle-deals-uk", "Kettle", r"\bkettle\b", r"kettlebell|kettle bell|barbecue|charcoal|cookbook", ["ninja-kettle-and-toaster-deals-uk", "smeg-deals-uk"]),
 ("toaster-deals-uk", "Toaster", r"\btoaster\b", r"cookbook|oven", ["ninja-kettle-and-toaster-deals-uk", "smeg-deals-uk"]),
 ("photo-printer-deals-uk", "Photo printer", r"photo printer", None, ["instax-mini-camera-deals-uk", "kodak-instant-camera-deals-uk"]),
 ("backpack-deals-uk", "Backpack", r"\bbackpack\b", r"^lego", ["north-face-deals-uk", "gifts-for-teenage-boys-uk"]),
 ("levoit-air-purifier-deals-uk", "Levoit air purifier", r"^levoit", None, ["air-purifier-deals-uk", "philips-air-purifier-deals-uk"]),
 ("huawei-watch-deals-uk", "Huawei Watch and Band", r"^huawei (watch|band)", None, ["smartwatch-deals-uk", "fitness-tracker-deals-uk"]),
 ("xgimi-projector-deals-uk", "XGIMI projector", r"^xgimi", None, ["mini-projector-deals-uk"]),
  # 28 Dec evening: 20 all-year families, home/kitchen/health/baby first (they pay 4-6% vs 1-3% for games and phones)
 ("tefal-pans-deals-uk", "Tefal pans and cookware", r"^tefal .*(frying pan|crepe pan|pancake pan|pots and pans|cookware set|saucepan|wok)", r"air fryer|pressure", ["best-frying-pan-uk", "le-creuset-casserole-deals-uk"]),
 ("silentnight-deals-uk", "Silentnight bedding", r"^silentnight", r"dog|cat\b|pet bed|mattress,", ["best-duvet-uk", "best-mattress-topper-uk", "best-pillow-uk", "silentnight-heated-throw-and-blanket-deals-uk"]),
 ("slumberdown-deals-uk", "Slumberdown bedding", r"^slumberdown", None, ["best-duvet-uk", "best-pillow-uk", "best-mattress-topper-uk"]),
 ("tower-kitchen-deals-uk", "Tower kitchen appliances", r"^tower .*(rice cooker|slow cooker|soup|pressure cooker|bread maker|iron)", r"air fryer", ["tower-air-fryer-deals-uk", "best-slow-cooker-uk", "best-rice-cooker-uk"]),
 ("joseph-joseph-deals-uk", "Joseph Joseph kitchen", r"^joseph joseph", None, ["best-frying-pan-uk"]),
 ("tassimo-deals-uk", "Tassimo machines and pods", r"^tassimo", None, ["nespresso-deals-uk", "bean-to-cup-coffee-machine-deals-uk"]),
 ("makita-drill-deals-uk", "Makita drill", r"^makita .*drill", None, ["best-cordless-drill-uk", "bosch-deals-uk"]),
 ("optimum-nutrition-deals-uk", "Optimum Nutrition protein and creatine", r"^optimum nutrition", None, ["best-protein-powder-uk", "best-creatine-uk"]),
 ("wahl-deals-uk", "Wahl clippers and trimmers", r"^wahl", None, ["best-hair-clippers-uk", "electric-shaver-deals-uk"]),
 ("irobot-roomba-deals-uk", "iRobot Roomba", r"^irobot roomba", None, ["best-roomba-uk", "robot-vacuum-deals-uk"]),
 ("vasagle-deals-uk", "VASAGLE furniture", r"^vasagle", None, ["best-standing-desk-uk", "best-bookcase-uk", "best-bedside-table-uk", "best-bed-frame-uk"]),
 ("epson-ecotank-deals-uk", "Epson EcoTank printer", r"^epson ecotank et-", None, ["best-printer-for-home-uk", "printer-ink-deals-uk"]),
 ("hp-printer-deals-uk", "HP printer", r"^hp .*printer", r"ink|cartridge", ["best-printer-for-home-uk", "printer-ink-deals-uk"]),
 ("tp-link-wifi-deals-uk", "TP-Link WiFi", r"^tp-link .*(router|mesh|extender|deco)", None, ["best-wifi-router-uk", "best-wifi-extender-uk"]),
 ("tommee-tippee-deals-uk", "Tommee Tippee", r"^tommee tippee", None, ["best-baby-monitor-uk"]),
 ("samsung-galaxy-a-deals-uk", "Samsung Galaxy A phones", r"^samsung .*galaxy a\d\d", r"/ds\b|dual-sim-free|^samsung a\d{3}", ["samsung-galaxy-s26-deals-uk"]),
 ("philips-baristina-deals-uk", "Philips Baristina", r"baristina", None, ["bean-to-cup-coffee-machine-deals-uk", "nespresso-deals-uk"]),
 ("dyson-wet-floor-cleaner-deals-uk", "Dyson wet floor cleaner", r"^dyson .*(wash|wet floor)", r"airstrait|hair|straighten", ["dyson-black-friday-deals-2026", "shark-cordless-vacuum-deals-uk"]),
  # 29 Dec evening: 20 more all-year families, kitchen/home/beauty/tools first
 ("morphy-richards-deals-uk", "Morphy Richards", r"^morphy richards", None, ["kettle-deals-uk", "best-slow-cooker-uk", "russell-hobbs-deals-uk"]),
 ("breville-deals-uk", "Breville", r"^breville", None, ["kettle-deals-uk", "toaster-deals-uk", "russell-hobbs-deals-uk"]),
 ("dualit-deals-uk", "Dualit toasters and kettles", r"^dualit", None, ["toaster-deals-uk", "kettle-deals-uk", "smeg-deals-uk"]),
 ("salter-deals-uk", "Salter", r"^salter", None, ["russell-hobbs-deals-uk", "tower-kitchen-deals-uk"]),
 ("ninja-foodi-deals-uk", "Ninja Foodi", r"^ninja foodi", None, ["ninja-deals-uk", "ninja-air-fryer-deals-uk", "ninja-foodi-smartlid-deals-uk"]),
 ("brita-deals-uk", "BRITA water filter jugs and cartridges", r"^brita", None, ["kettle-deals-uk"]),
 ("karcher-deals-uk", "Kärcher", r"^k(a|ä)rcher", None, ["vacuum-cleaner-deals-uk", "bosch-deals-uk"]),
 ("vax-deals-uk", "Vax", r"^vax", r"battery", ["vacuum-cleaner-deals-uk", "bissell-deals-uk", "shark-cordless-vacuum-deals-uk"]),
 ("ryobi-deals-uk", "Ryobi 18V ONE+", r"^ryobi", None, ["cordless-drill-deals-uk", "makita-drill-deals-uk", "bosch-deals-uk"]),
 ("stanley-flask-deals-uk", "Stanley flask", r"^stanley (1913 )?classic.*flask", None, ["stanley-cup-deals-uk", "thermos-deals-uk", "yeti-deals-uk"]),
 ("hydro-flask-deals-uk", "Hydro Flask", r"^hydro flask", None, ["stanley-cup-deals-uk", "owala-freesip-deals-uk", "yeti-deals-uk"]),
 ("the-body-shop-deals-uk", "The Body Shop", r"^the body shop", r"advent", ["sanctuary-spa-deals-uk", "molton-brown-deals-uk"]),
 ("baylis-and-harding-deals-uk", "Baylis & Harding", r"^baylis", None, ["sanctuary-spa-deals-uk", "molton-brown-gift-set-deals-uk"]),
 ("cath-kidston-deals-uk", "Cath Kidston beauty", r"^cath kidston", None, ["sanctuary-spa-deals-uk", "baylis-and-harding-deals-uk"]),
 ("braun-shaver-deals-uk", "Braun Series shavers and trimmers", r"^braun series \d.*(shaver|trimmer)", r"head", ["braun-deals-uk", "electric-shaver-deals-uk", "philips-oneblade-deals-uk"]),
 ("garmin-instinct-deals-uk", "Garmin Instinct", r"^garmin instinct", None, ["garmin-deals-uk", "garmin-fenix-deals-uk", "garmin-forerunner-deals-uk"]),
 ("schleich-deals-uk", "Schleich", r"^schleich", None, ["sylvanian-families-deals-uk", "playmobil-deals-uk"]),
 ("needoh-deals-uk", "NeeDoh", r"needoh|nee doh", r"advent", ["squishmallows-deals-uk"]),
 ("xiaomi-pad-deals-uk", "Xiaomi Pad", r"^xiaomi pad", r"mi tablet", ["samsung-galaxy-tab-deals-uk", "lenovo-tablet-deals-uk"]),
 ("lenovo-ideapad-deals-uk", "Lenovo IdeaPad", r"^lenovo idea ?pad", None, ["lenovo-laptop-deals-uk", "asus-laptop-deals-uk"]),
 ("samsung-odyssey-deals-uk", "Samsung Odyssey gaming monitor", r"samsung odyssey", None, ["gaming-monitor-deals-uk", "monitor-deals-uk"]),
 ("lawn-mower-deals-uk", "Lawn mower", r"lawn ?mower", r"manscaped|groin|body hair|blade|toy", ["best-garden-furniture-uk", "bosch-deals-uk"]),
 ("hedge-trimmer-deals-uk", "Hedge trimmer", r"hedge trimmer", None, ["ryobi-deals-uk", "bosch-deals-uk", "cordless-drill-deals-uk"]),
 ("grass-trimmer-deals-uk", "Grass trimmer and strimmer", r"strimmer|grass trimmer", r"line|spool", ["ryobi-deals-uk", "bosch-deals-uk"]),
 ("nappies-deals-uk", "Nappies", r"\bnappies\b", r"bin|bag|cake|changing", ["tommee-tippee-deals-uk", "best-baby-monitor-uk"]),
 ("clothes-steamer-deals-uk", "Clothes steamer", r"clothes steamer|garment steamer", None, ["russell-hobbs-deals-uk", "tefal-pans-deals-uk"]),
 ("upright-vacuum-deals-uk", "Upright vacuum cleaner", r"upright vacuum", r"carpet cleaner|carpet & upholstery|shampoo", ["vacuum-cleaner-deals-uk", "shark-stratos-deals-uk", "vax-deals-uk"]),
  # 30 Dec evening: 30 more all-year families: generic "<product> deals UK" categories with no page yet, electricals/kitchen first
 ("food-processor-deals-uk", "Food processor", r"food processor", r"blade|bowl|disc|lid", ["best-food-processor-uk", "kenwood-deals-uk", "ninja-deals-uk"]),
 ("microwave-deals-uk", "Microwave", r"microwave", r"sterili|plate cover|rice cooker|steamer|egg|bowl|container|cleaner|popcorn|chips|pasta|mitt|food cover|cookware", ["best-microwave-uk", "russell-hobbs-deals-uk"]),
 ("hot-tub-deals-uk", "Hot tub", r"hot tub", r"chemical|chlorine|bromine|thermometer|step|cover|cartridge|pillow|cup holder|tray|cleaner|test strip|float", ["best-hot-tub-uk"]),
 ("external-hard-drive-deals-uk", "External hard drive and portable SSD", r"external (hard drive|ssd)|portable (external )?(hard drive|ssd)", r"enclosure|caddy|docking", ["best-external-hard-drive-uk", "ssd-deals-uk", "samsung-ssd-deals-uk"]),
 ("bathroom-scales-deals-uk", "Bathroom scales", r"scales? for body weight|bathroom scale|body fat scale|smart (weight )?scale|weighing scale", r"kitchen|food|luggage|baby", ["best-bathroom-scales-uk", "best-smart-scale-uk"]),
 ("washing-machine-deals-uk", "Washing machine", r"washing machine", r"cleaner|tablet|descaler|pods?\b|capsule|liquid|stand|feet|pedestal|cover|bag|ball", ["best-washing-machine-uk", "tumble-dryer-deals-uk"]),
 ("fridge-freezer-deals-uk", "Fridge freezer", r"fridge freezer", r"thermometer|magnet|organiser|liner|seal", ["best-fridge-uk", "best-freezer-uk"]),
 ("tumble-dryer-deals-uk", "Tumble dryer", r"tumble dryer", r"ball|sheet|vent|hose|stack|kit|cover", ["best-tumble-dryer-uk", "washing-machine-deals-uk"]),
 ("pressure-washer-deals-uk", "Pressure washer", r"pressure washer", r"lance|nozzle|hose\b|patio cleaner|detergent|surface cleaner|brush", ["karcher-deals-uk", "bosch-deals-uk"]),
 ("sewing-machine-deals-uk", "Sewing machine", r"sewing machine", r"needle|thread|bobbin|foot\b|feet\b|oil|table|bag", ["gifts-for-crafters-uk"]),
 ("oil-filled-radiator-deals-uk", "Oil filled radiator", r"oil.?filled radiator", None, ["electric-heater-deals-uk", "cheapest-way-to-keep-warm-uk"]),
 ("video-doorbell-deals-uk", "Video doorbell", r"video doorbell|doorbell camera", r"chime|mount|wedge|plate|transformer|battery\b.*only|faceplate|sign|outdoor (\d|2k\+?) camera", ["ring-battery-doorbell-deals-uk", "ring-doorbell-black-friday-deals-2026", "home-security-deals-uk"]),
 ("ipl-hair-removal-deals-uk", "IPL hair removal", r"\bipl\b", None, ["beauty-deals-uk"]),
 ("dab-radio-deals-uk", "DAB radio", r"\bdab\b", r"aerial|antenna|car|adapter", ["bluetooth-speaker-deals-uk"]),
 ("beard-trimmer-deals-uk", "Beard trimmer", r"beard trimmer", r"electric shaver", ["braun-shaver-deals-uk", "philips-oneblade-deals-uk", "electric-shaver-deals-uk"]),
 ("gaming-chair-deals-uk", "Gaming chair", r"gaming chair", r"cushion|mat\b|caster|wheel", ["gifts-for-gamers-uk", "office-chair-deals-uk"]),
 ("office-chair-deals-uk", "Office chair", r"office chair|desk chair", r"gaming chair|cushion|mat\b|caster|wheel|cover", ["gaming-chair-deals-uk"]),
 ("graphics-card-deals-uk", "Graphics card", r"graphics card|geforce rtx|radeon rx", r"laptop|desktop pc|gaming pc|riser|bracket|support", ["gaming-monitor-deals-uk"]),
 ("gaming-mouse-deals-uk", "Gaming mouse", r"gaming mouse", r"mat\b|pad\b|skates|feet|bungee", ["logitech-mouse-deals-uk", "gifts-for-gamers-uk"]),
 ("electric-scooter-deals-uk", "Electric scooter", r"electric scooter|e-?scooter", r"kids|children|toy|lock|helmet|tyre|tire|inner tube|bag", ["kids-scooter-deals-uk"]),
 ("exercise-bike-deals-uk", "Exercise bike", r"exercise bike|spin bike|indoor (cycling|cycle|bike)", r"mat\b|seat cover|shoes|turbo trainer", ["treadmill-deals-uk", "best-rowing-machine-uk"]),
 ("dumbbells-deals-uk", "Dumbbells", r"dumbbell", r"rack|stand|bar only|handle|\blbs?\b", ["kettlebell-deals-uk", "yoga-mat-deals-uk"]),
 ("coffee-grinder-deals-uk", "Coffee grinder", r"coffee grinder|burr grinder|bean grinder", r"brush|cleaning", ["bean-to-cup-coffee-machine-deals-uk", "delonghi-coffee-machine-deals-uk"]),
 ("multi-cooker-deals-uk", "Pressure cooker and multi-cooker", r"pressure cooker|multi.?cooker", r"seal|ring|rack|liner|book", ["instant-pot-deals-uk", "ninja-speedi-deals-uk", "ninja-foodi-deals-uk"]),
 ("ice-cream-maker-deals-uk", "Ice cream maker", r"ice cream maker|ice cream machine", r"scoop|mix|book", ["ninja-creami-deals-uk"]),
 ("smart-plug-deals-uk", "Smart plug", r"smart plug|smart socket", None, ["google-nest-deals-uk", "amazon-echo-deals-uk"]),
 ("baby-monitor-deals-uk", "Baby monitor", r"baby monitor", r"mount|holder|shelf|cover", ["best-baby-monitor-uk", "nappies-deals-uk"]),
 ("record-player-deals-uk", "Record player and turntable", r"record player|turntable", r"needle|stylus|mat\b|brush|cleaner|sleeve|crate|storage|stand", ["bluetooth-speaker-deals-uk"]),
 ("dishwasher-deals-uk", "Dishwasher", r"(freestanding|slimline|table ?top|integrated|built.?in|place settings?).*dishwasher|dishwasher.*(freestanding|slimline|place settings)", r"tablet|salt|rinse|cleaner|capsule|proof|safe\b", ["best-dishwasher-uk", "washing-machine-deals-uk", "comfee-deals-uk"]),
 ("stand-mixer-deals-uk", "Stand mixer", r"stand mixer|food mixer|kitchen machine", r"bowl\b.*only|beater|hook|attachment|splash guard|cover|scraper|whisk\b", ["best-stand-mixer-uk", "kitchenaid-artisan-stand-mixer-deals-uk", "kenwood-deals-uk"]),
 ("kenwood-deals-uk", "Kenwood", r"^kenwood", r"^kenwood stand mixer for baking", ["best-stand-mixer-uk", "food-processor-deals-uk", "kitchenaid-artisan-stand-mixer-deals-uk"]),
 ("henry-hoover-deals-uk", "Henry hoover", r"^henry (hetty|pet|quick|hvr|xtra|micro|allergy)|^numatic henry", r"bags?\b|attachment|tool kit", ["best-hoover-uk", "vacuum-cleaner-deals-uk", "upright-vacuum-deals-uk"]),
 ("flymo-deals-uk", "Flymo", r"^flymo", r"blade|spool|line", ["lawn-mower-deals-uk", "grass-trimmer-deals-uk"]),
 ("pro-breeze-deals-uk", "Pro Breeze", r"^pro breeze", None, ["dehumidifier-deals-uk", "meaco-dehumidifier-deals-uk", "electric-heater-deals-uk"]),
 ("black-and-decker-deals-uk", "BLACK+DECKER", r"^black\s*\+\s*decker", None, ["cordless-drill-deals-uk", "hedge-trimmer-deals-uk"]),
 ("einhell-deals-uk", "Einhell 18V Power X-Change", r"^einhell", None, ["ryobi-deals-uk", "cordless-drill-deals-uk"]),
 ("dell-monitor-deals-uk", "Dell monitor", r"^dell .*monitor", None, ["monitor-deals-uk", "gaming-monitor-deals-uk"]),
 ("govee-deals-uk", "Govee smart lights", r"^govee", None, ["smart-plug-deals-uk", "philips-hue-deals-uk"]),
 ("ooni-pizza-oven-deals-uk", "Ooni pizza oven", r"^ooni (koda|karu|fyra|volt|halo)", r"cover|peel|bag|stone|burner", ["best-garden-furniture-uk"]),
 ("victorinox-deals-uk", "Victorinox", r"^victorinox", None, ["knife-set-deals-uk", "gifts-for-him-uk"]),
 ("comfee-deals-uk", "COMFEE'", r"^comfee", None, ["washing-machine-deals-uk", "fridge-freezer-deals-uk"]),
  # rog-xbox-ally left out 29 Dec: listings read like resellers/imports (UK plug, old ASINs, £1,199 vs £799 RRP)
]
existing = {f[6:-5] for f in os.listdir("content/posts") if f.startswith("guide-")}
fmt = lambda x: f"£{x:,.2f}".replace(".00", "") if x >= 100 else f"£{x:.2f}"
P = lambda a: "{{p:" + a + "}}"
GENERIC = set(re.findall(r'"([a-z0-9-]+-deals-uk)"', open("today-lists.mjs").read()))
def plain(name, slug):
    # 30 Dec: category pages said "the cheapest Washing machine product"
    return name[0].lower() + name[1:] if slug in GENERIC and name[1:2].islower() and not re.match(r"(Apple|Samsung|Kindle|Echo|Dyson|Shark|Ninja|Garmin|Lego)", name) else name


def short_name(t):
    # 17 Dec evening: never split inside brackets, and keep adding title parts while the name is still just a brand ("Barbie", "Polaroid").
    t = re.sub(r"\s+", " ", re.sub(r"â„¢|™|®", "", t.replace("\u200b", ""))).strip()  # 28 Dec: drop ™/® and their mis-encoded form
    parts = re.split(r"\s[–|—-]\s|, (?![^()]*\))|,(?=[A-Za-z])(?![^()]*\))|\| |: ", t)
    n = parts[0].strip()
    for x in parts[1:]:
        if len(n) >= 20: break
        if x.strip(): n = f"{n} {x.strip()}"
    if n.count("(") > n.count(")"): n = n[:n.rindex("(")]
    n = n[:72].rstrip(" ,-(") if len(n) <= 72 else n[:72].rsplit(" ", 1)[0].rstrip(" ,-(")
    if re.search(r"nintendo switch 2", t, re.I) and "switch 2" not in n.lower(): n += " (Switch 2)"  # 19 Dec: tell Switch 1 and Switch 2 editions apart
    return n + (" (download code)" if re.search(r"download cod", t, re.I) and "download" not in n.lower() else "")
# 22 Dec evening: generated pages are rewritten every run, so links added to them by hand vanish. Instead, link back from each
# family page to the hand-built "-deals-uk" model pages that link to it (up to 6, newest first).
BACK = {}
for f in sorted(os.listdir("content/posts"), reverse=True):
    if not (f.startswith("guide-") and f.endswith("-deals-uk.json")): continue
    try: q = json.load(open(f"content/posts/{f}"))
    except Exception: continue
    if q.get("generated") == "model_pages": continue
    for t in set(re.findall(r"/guides/([a-z0-9-]+)/", q.get("body", ""))): BACK.setdefault(t, []).append((q.get("date", ""), q["slug"]))
made, skipped = [], []
for slug, name, inc, exc, see in F:
    owned = False
    if slug in existing:
        try: owned = json.load(open(f"content/posts/guide-{slug}.json")).get("generated") == "model_pages"
        except Exception: pass
        if not owned: skipped.append((slug, "exists")); continue
    rows = [v for v in BY.values() if v["asin"] not in DROP and re.search(inc, v["title"], re.I) and not OVR.get(slug, BAD).search(v["title"]) and not (exc and re.search(exc, v["title"], re.I))]
    if len(rows) >= 3:  # drop price outliers (accessory leaks or resellers): keep 0.2x..5x of the median
        med = statistics.median(r["p"] for r in rows); rows = [r for r in rows if med * 0.2 <= r["p"] <= med * 5]
    seen, uniq = set(), []
    for r in sorted(rows, key=lambda r: r["p"]):
        k = re.sub(r"^amazon ", "", short_name(r["title"]).lower())
        if k in seen: continue
        seen.add(k); uniq.append(r)
    if len(uniq) < 3: skipped.append((slug, f"{len(uniq)} products")); continue
    picks = uniq if len(uniq) <= 14 else uniq[:13] + uniq[-1:]
    lo, hi = picks[0], picks[-1]
    deals = [{"name": short_name(r["title"]), "retailer": "Amazon", "price": r["p"], "url": f"https://www.amazon.co.uk/dp/{r['asin']}",
              "verdict": ("Cheapest today" if i == 0 else "Top-priced pick" if i == len(picks) - 1 else "Also on Amazon"),
              "verdictLevel": "great" if i == 0 else "good", "note": "Amazon price refreshed every morning."} for i, r in enumerate(picks)]
    short = (f"the cheapest {plain(name, slug)} we track on Amazon UK today is the {short_name(lo['title'])} at {P(lo['asin'])}. "
             f"We compare {len(picks)} products below, from {P(lo['asin'])} to {P(hi['asin'])}, and re-check every price each morning.")
    lines = "\n".join(f"- **{short_name(r['title'])}:** {P(r['asin'])} on Amazon. Our daily checks: {{{{range:{r['asin']}}}}}." for r in picks)
    faqs = [(f"What's the cheapest {name} in the UK today?", f"On Amazon UK it's the {short_name(lo['title'])} at {P(lo['asin'])} (checked {{{{checked}}}}). Prices change daily; every card on this page refreshes each morning."),
            (f"When are {name} prices lowest?", f"Amazon's biggest cuts usually land in Prime Day (July), Black Friday (late November), Boxing Day and the January sales. Each product's price page shows the lowest price we've tracked, so you can tell whether today's price is a genuine deal."),
            (f"Is it safe to buy {name} on Amazon?", "Buy items sold or dispatched by Amazon for the easiest returns and warranty claims, and avoid unusually cheap listings from unknown sellers. We only list new products and skip refurbished and imported stock."),
            ("How do you check these prices?", "We read each product's Amazon UK price every morning and only show prices dated today or yesterday. If a price looks out of line with the rest of the range, we leave it out.")]
    see = see + [x for _, x in sorted(BACK.get(slug, []), reverse=True) if x not in see][:6]
    body = f"## {name} prices on Amazon UK today\n\n{lines}\n\n" + "\n\n".join(f"### {q}\n\n{a}" for q, a in faqs) + \
           "\n\nSee also: " + ", ".join(f"[{s.replace('-uk','').replace('-',' ').replace(' 2026','')}](/guides/{s}/)" for s in see if s in existing) + ", [all product deals pages](/guides/product-deals-uk/)."
    first = json.load(open(f"content/posts/guide-{slug}.json")).get("date", TODAY) if owned else TODAY  # keep the original publish date
    p = {"type": "guide", "generated": "model_pages", "date": first, "updated": TODAY, "slug": slug, "tags": ["deals"],
         "title": f"{name} deals UK: today's cheapest prices",
         "seoTitle": f"{name} Deals UK: " + ("Cheapest Price Today " if len(name) <= 30 else "From ") + P(lo['asin']),
         "description": f"{name} deals in the UK: today's Amazon prices for {len(picks)} products, cheapest first, checked every morning.",
         "intro": f"**Short answer (checked {{{{checked}}}}): {short}**\n\nAmazon prices on each card refresh every morning.", "body": body, "deals": deals}
    json.dump(p, open(f"content/posts/guide-{slug}.json", "w"), indent=2, ensure_ascii=False); made.append((slug, len(picks), fmt(lo["p"])))
# Index page of every product deals page (generated + hand-written "-deals-uk")
allp = sorted({f[6:-5] for f in os.listdir("content/posts") if f.startswith("guide-") and f.endswith("-deals-uk.json")})
titles = {s: json.load(open(f"content/posts/guide-{s}.json"))["title"].split(":")[0].replace(" deals UK", "").replace(" Deals UK", "") for s in allp}
for s_ in allp:  # 22 Dec: titles that start with a template token ({{until...}}) fall back to the slug
    if "{{" in titles[s_] or not titles[s_].strip(): titles[s_] = s_.replace("-deals-uk", "").replace("-", " ").capitalize()
idx = {"type": "guide", "generated": "model_pages", "date": TODAY, "updated": TODAY, "slug": "product-deals-uk", "tags": ["deals"],
       "title": "Product deals UK: today's Amazon prices, product by product",
       "seoTitle": "Product Deals UK: Today's Amazon Prices A–Z (Checked Daily)",
       "description": f"Every Snapped Up product deals page in one place: {len(allp)} products and ranges with Amazon UK prices checked every morning.",
       "intro": f"**Short answer: pick a product below to see today's Amazon UK prices for every model, cheapest first. {len(allp)} pages, re-checked every morning.**",
       "body": "## All product deals pages\n\n" + "\n".join(f"- [{titles[s]}](/guides/{s}/)" for s in allp) + "\n\n### How often are prices checked?\n\nEvery morning. Each card shows Amazon's price from today or yesterday.\n\n### Why don't you list other shops?\n\nOn these pages we compare Amazon models against each other; our gift and deals guides compare other UK shops too.\n\n### How do I find the lowest price you've tracked?\n\nOpen the product's price page from its card: it shows the lowest and highest prices we've recorded.\n\nSee also: [Apple deals](/guides/apple-deals-uk/), [deals by brand](/brands/).",
       "deals": []}
json.dump(idx, open("content/posts/guide-product-deals-uk.json", "w"), indent=2, ensure_ascii=False)
print("MADE", len(made)); [print(" ", m) for m in made]
print("SKIPPED", len(skipped)); print(" ", skipped)

# 23 Dec: this script rewrites the A-Z index and family pages, so put the evergreen "best X" links back.
import runpy
runpy.run_path("tools/link_new_1223.py")
