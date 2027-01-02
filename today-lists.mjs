// 29 Dec (owner: "work out why ChatGPT picks these websites over us"). In 7 real ChatGPT searches a rival got 21 product links to our 4. It reads the
// rival's category summary (product, price, % off, one link each) and copies it. These lists put the same, from Amazon's own figures plus our price history, on our category guides.
// [label, include, exclude, minimum price, guide slugs]
const acc = "case|cover|liner|filter|charger|cable|strap|band|protector|replacement|accessor|spare|battery for|stand for|mount|bag for|pods|capsules|descal|cleaning (solution|tablet)|compatible with|brush head|refill|mat for|sleeve|adapter|kit for|remote control for|skin|holder";
const CATS = [
  ["torches", "\\b(torch|torches|flashlight)\\b", "head ?torch|headlamp|blow|weed|lighter|soldering|weld|watch|amazfit|1000000|100000|radio|hellfire|relay|book", 12, ["best-torches-uk"]],
  ["men's trail running shoes", "(?<!wo)men.{0,60}(trail running|peregrine|cascadia|speedgoat|gel-sonoma|gel-venture)|trail running.{0,40}(?<!wo)men", "women|sock|short|jacket|vest|steel|spike|pack", 14, ["mens-trail-running-shoes-uk"]],
  ["women's running shoes", "(women|ladies).{0,60}running (shoe|trainer)|running (shoe|trainer)s?.{0,30}women|clifton 10 women|ride 19 women|adrenaline women", "sock|legging|short|jacket|vest|safety|steel|spike", 18, ["best-running-shoes-for-women-uk"]],
  ["action camera", "gopro hero|osmo action|osmo nano|insta360|action cam|akaso", "mount|battery|\\bcase\\b|strap|selfie|charger|sd card|protector|housing|accessor|\\bgrip\\b|pole|gimbal|tripod|webcam|kids|filter", 45, ["action-camera-deals-uk"]],
  ["winter gloves", "(winter|thermal|ski|waterproof|heated|touch ?screen|etip|insulated).{0,50}\\b(gloves?|mitts?)\\b|\\b(gloves?|mitts?)\\b.{0,40}(thermal|winter|insulated)", "boxing|oven|garden|\\bwork\\b|dish|rubber|nitrile|exfoli|weight|scraper|cricket|goalkeeper|hat and|scarf", 7, ["winter-gloves-deals-uk"]],
  ["snow boots", "snow ?boots?|winter boots?|sorel.{0,40}boot|bugaboot|arctic sport", "liner|sock|dryer|\\bbag\\b|safety", 15, ["snow-boots-deals-uk"]],
  ["robot vacuum", "robot(ic)? vacuum|vacuum robot", "lawn|window", 90, ["robot-vacuum-deals-uk", "boxing-day-robot-vacuum-deals-uk"]],
  ["cordless vacuum", "cordless.{0,40}vacuum|vacuum.{0,60}cordless", "robot|handheld vacuum|car vac|floor one|wet|mattress|wash", 60, ["cordless-vacuum-deals-uk", "best-hoover-uk", "boxing-day-vacuum-deals-uk"]],
  ["air fryer", "air fryer", "microwave|oven liner|cookbook|paper|toaster", 35, ["air-fryer-deals-uk", "boxing-day-air-fryer-deals-uk"]],
  ["coffee machine", "coffee (machine|maker)|espresso machine|bean to cup|barista (express|pro|touch)|nespresso (vertuo|original|essenza)", "grinder only|milk frother|mug|beans", 35, ["coffee-machine-deals-uk", "boxing-day-coffee-machine-deals-uk"]],
  ["bean to cup coffee machine", "bean.to.cup|magnifica|rivelia|eletta|barista (express|pro|touch)|specialista|lattego|luxe caf", "milk frother|mug", 150, ["bean-to-cup-coffee-machine-deals-uk"]],
  ["Apple Watch", "^apple watch", "pencil", 100, ["apple-watch-deals-uk", "boxing-day-apple-watch-deals-uk"]],
  ["iPad", "apple.{0,12}ipad", "keyboard|pencil|folio|stylus", 150, ["ipad-deals-uk", "boxing-day-ipad-deals-uk"]],
  ["AirPods", "apple airpods", "", 60, ["airpods-pro-deals-uk", "airpods-4-deals-uk", "airpods-5-deals-uk", "boxing-day-airpods-deals-uk"]],
  ["headphone", "headphones|earbuds", "kids|children|junior|swim|piano|keyboard", 25, ["headphone-deals-uk", "best-headphones-uk", "boxing-day-headphones-deals-uk"]],
  ["TV", "\\b(4k|oled|qled|smart|mini.led)\\b.{0,60}\\btv\\b|\\btv\\b.{0,60}\\b(4k|oled|qled)\\b", "soundbar|stick|cube|box|projector|bracket|antenna|aerial|light", 120, ["tv-deals-uk", "best-tv-uk", "boxing-day-tv-deals-uk"]],
  ["Samsung TV", "samsung.{0,80}\\btv\\b|samsung.{0,40}\\b(oled|qled|neo)\\b", "soundbar|monitor|bracket|remote|frame bezel|odyssey", 120, ["samsung-tv-deals-uk"]],
  ["laptop", "laptop|macbook|chromebook|notebook pc", "backpack|rucksack|cooler|desk|tray|lock|table|kids|vtech|docking|hub|bag", 150, ["laptop-deals-uk", "best-budget-laptop-uk", "boxing-day-laptop-deals-uk"]],
  ["tablet", "\\btablet\\b|ipad|galaxy tab|fire hd|fire max", "graphic|drawing|vitamin|dishwasher|keyboard|pencil|pen |stylus|pillow|mouse|trackpad", 60, ["tablet-deals-uk", "best-tablet-uk"]],
  ["Kindle", "kindle", "unlimited|cable", 60, ["kindle-deals-uk", "boxing-day-kindle-deals-uk"]],
  ["Echo", "echo (dot|show|pop|spot|studio|auto|hub)", "smart plug|works with|compatible", 15, ["amazon-echo-deals-uk", "boxing-day-echo-deals-uk"]],
  ["electric toothbrush", "electric toothbrush|oral-b (io|pro|vitality)|sonicare", "heads|kids|paste|flosser", 18, ["electric-toothbrush-deals-uk"]],
  ["hair dryer", "hair ?dryer|supersonic", "brush only|diffuser only|holder", 20, ["hair-dryer-deals-uk"]],
  ["Garmin watch", "garmin", "scale|edge|index|dash|hrm|inreach|tacx", 70, ["garmin-deals-uk", "boxing-day-garmin-deals-uk"]],
  ["dehumidifier", "dehumidifier", "moisture absorber|crystals|sachet", 35, ["dehumidifier-deals-uk"]],
  ["electric heater", "heater|radiator", "heated|car |water heater|patio|underfloor|valve|hand warmer|soundbar|speaker", 20, ["electric-heater-deals-uk"]],
  ["electric blanket", "electric (blanket|under|over|heated)|heated (throw|blanket|underblanket|overblanket)", "airer|gilet|vest|jacket|scarf|pad", 20, ["electric-blanket-deals-uk"]],
  ["kettle", "\\bkettle\\b", "toaster set|toy|camping|bell|barbecue|bbq|weber", 15, ["kettle-deals-uk"]],
  ["Ninja", "ninja", "lego|costume|turtle|kidz|toy", 40, ["ninja-deals-uk", "boxing-day-ninja-deals-uk"]],
  ["Dyson", "dyson", "toy|casdon", 90, ["dyson-deals-uk", "boxing-day-dyson-deals-uk"]],
  ["Shark", "\\bshark\\b", "toy|plush|costume|slipper|steak", 60, ["shark-deals-uk", "boxing-day-shark-deals-uk"]],
  ["microwave", "microwave", "steriliser|popcorn|bowl|plate|rice cooker|container", 45, ["microwave-deals-uk", "best-microwave-uk"]],
  ["mattress", "mattress", "topper|vacuum|air ?bed|inflatable|crib|cot|electric", 70, ["mattress-deals-uk", "best-mattress-uk"]],
  ["pressure washer", "pressure washer", "hose|nozzle|detergent|patio cleaner head", 50, ["pressure-washer-deals-uk", "best-pressure-washer-uk"]],
  ["treadmill", "treadmill|walking pad", "", 90, ["best-treadmill-uk", "treadmill-deals-uk"]],
  ["exercise bike", "exercise bike|spin bike", "seat cushion", 70, ["exercise-bike-deals-uk", "best-exercise-bike-uk"]],
  ["LEGO", "^lego", "storage|book|advent", 15, ["best-lego-sets-uk", "boxing-day-lego-deals-uk"]],
  ["security camera", "(security|outdoor|indoor|doorbell).{0,40}camera|video doorbell|blink outdoor|ring (stick|spotlight)", "dash|baby|sign", 18, ["security-camera-deals-uk", "best-indoor-security-camera-uk"]],
  ["Samsung Galaxy S26", "galaxy s26", "watch|buds|tab", 100, ["samsung-galaxy-s26-deals-uk"]],
  ["Samsung Galaxy A", "galaxy a\\d", "watch|buds|tab", 80, ["samsung-galaxy-a-deals-uk"]],
  ["soundbar", "sound ?bar", "", 40, ["soundbar-deals-uk", "best-soundbar-uk"]],
  ["Bluetooth speaker", "bluetooth.{0,30}speaker|speaker.{0,60}bluetooth", "soundbar|kids|tonie|karaoke|echo", 20, ["bluetooth-speaker-deals-uk", "best-bluetooth-speaker-uk"]],
  ["stand mixer", "stand mixer", "", 50, ["stand-mixer-deals-uk", "best-stand-mixer-uk"]],
  ["carpet cleaner", "carpet (cleaner|washer)|spot ?clean|proheat", "solution|shampoo|formula|powder|robot", 60, ["carpet-cleaner-deals-uk", "best-carpet-cleaner-uk"]],
  ["air purifier", "air purifier", "", 40, ["air-purifier-deals-uk", "best-air-purifier-uk"]],
  ["monitor", "(gaming|inch|4k|hz).{0,50}\\bmonitor\\b", "arm|baby|blood|heart|light|laptop|desk", 70, ["monitor-deals-uk", "best-monitor-uk", "best-gaming-monitor-uk"]],
  ["gaming monitor", "gaming.{0,60}\\bmonitor\\b|\\bmonitor\\b.{0,60}gaming|ultragear|odyssey", "arm|light|laptop|desk|chair", 80, ["gaming-monitor-deals-uk"]],
  ["perfume", "eau de (parfum|toilette)|perfume|\\bedp\\b|\\bedt\\b", "\\bmen'?s?\\b|homme|\\bhim\\b|aftershave|sauvage|candle|diffuser|body (lotion|mist|spray|perfume)|mist|lego|refill|roll|sample|dupe|inspired|storage|atomi[sz]er|oil", 15, ["perfume-deals-uk"]],
  ["aftershave", "aftershave|(eau de|edt|edp|cologne).{0,60}(\\bmen\\b|homme|\\bhim\\b)|(\\bmen\\b|homme|\\bhim\\b|sauvage|bleu).{0,60}(eau de|edt|edp)", "balm|women|femme|sample|dupe|inspired|shower|deodorant", 15, ["aftershave-deals-uk"]],
  ["vacuum cleaner", "vacuum cleaner|hoover|cordless vacuum|\\bhenry\\b", "robot|car vac|handheld vacuum|wet|toy|floor one|lawn|leaf", 60, ["vacuum-cleaner-deals-uk"]],
  ["camera", "(mirrorless|digital|compact|dslr|vlogging|action|instant).{0,25}camera|gopro|instax mini|eos r|osmo pocket|osmo action", "security|dash|kids|children|printer|link 3|film pack|baby|webcam|doorbell|binocular|tripod", 60, ["camera-deals-uk", "best-camera-uk"]],
  ["gaming chair", "gaming chair", "mat|wheels|rug", 50, ["gaming-chair-deals-uk", "best-gaming-chair-uk"]],
  ["office chair", "office chair|desk chair", "mat|wheels|gaming|caster", 40, ["office-chair-deals-uk", "best-office-chair-uk"]],
  ["keyboard", "keyboard", "piano|case|ipad|cover|stand|yamaha|casio|toy|lego|wrist|midi|kids|tray", 18, ["keyboard-deals-uk", "best-keyboard-uk", "best-gaming-keyboard-uk"]],
  ["SSD", "\\bssd\\b|solid state", "laptop|mini pc|geekom|surface|playstation 5 console|enclosure|heatsink|desktop", 30, ["ssd-deals-uk", "best-ssd-uk"]],
  ["microphone", "microphone", "karaoke|kids|stand|headset|cover|voice amplif|megaphone", 20, ["microphone-deals-uk", "best-microphone-uk"]],
  ["duvet", "duvet", "cover set|clip", 15, ["duvet-deals-uk", "best-duvet-uk"]],
  ["power bank", "power ?bank", "", 15, ["power-bank-deals-uk"]],
  ["electric shaver", "shaver|electric razor", "head|lady|blade|foil", 25, ["electric-shaver-deals-uk"]],
  ["washing machine", "washing machine|washer dryer", "clean|tablet|pod|ball|stand|toy|bag|descal|salt|hose", 150, ["washing-machine-deals-uk", "best-washing-machine-uk"]],
  ["fridge freezer", "fridge|freezer", "magnet|thermometer|organi|toy|bag|lunch|car ", 90, ["fridge-freezer-deals-uk", "best-fridge-uk", "best-freezer-uk"]],
  ["printer", "\\bprinters?\\b", "printer ink|ink cartridge|paper|3d|label|instant camera|instax|cartridge|toner|link 3", 35, ["printer-deals-uk", "best-printer-for-home-uk"]],
  ["blender", "blender|nutribullet|smoothie maker", "\\bcups?\\b|blade|toy|bottle|food processor and", 20, ["blender-deals-uk"]],
  ["Wi-Fi router", "\\brouter\\b|mesh wi-?fi|\\bdeco\\b", "chair|wood|extender|router bit|palm", 30, ["wifi-router-deals-uk", "best-wifi-router-uk"]],
  ["cordless drill", "\\bdrill\\b|combi drill|impact driver", "drill bit|bit set|toy|kids|sds|drill press", 35, ["cordless-drill-deals-uk", "best-cordless-drill-uk"]],
  ["skincare", "moisturi[sz]er|moisturi[sz]ing factors|face cream|hydro boost|\\bserum\\b|mucin|cleanser", "hair|hand cream|foot|body mist|device", 5, ["skincare-deals-uk", "best-moisturiser-uk"]],
  ["tumble dryer", "tumble dryer", "ball|sheet|vent hose|stack|cover", 100, ["tumble-dryer-deals-uk"]],
  ["dishwasher", "\\bdishwasher\\b", "safe|proof|tablet|cleaner|capsul|pods|detergent|salt", 100, ["dishwasher-deals-uk"]],
  ["food processor", "food processor", "blade|disc|lid|baby food|bowl for", 20, ["food-processor-deals-uk"]],
  ["coffee grinder", "coffee grinder|burr grinder", "coffee machine|espresso machine|brush", 15, ["coffee-grinder-deals-uk"]],
  ["multi cooker", "multi.?cooker|pressure cooker|slow cooker", "book|liner|lid|seal", 20, ["multi-cooker-deals-uk"]],
  ["ice cream maker", "ice cream (maker|&)|creami|gelato", "scoop|book|tub|pint|cup", 40, ["ice-cream-maker-deals-uk"]],
  ["sewing machine", "sewing machine", "thread|kit|toy|case|table", 40, ["sewing-machine-deals-uk"]],
  ["oil filled radiator", "oil.filled radiator", "cover|valve", 25, ["oil-filled-radiator-deals-uk"]],
  ["record player", "record player|turntable", "toy|brush|stylus|microwave|cleaning", 35, ["record-player-deals-uk"]],
  ["video doorbell", "doorbell", "mount|battery pack|plate|cover|chime for|wireless doorbell kit|echo show|outdoor|\\+ .{0,12}chime", 25, ["video-doorbell-deals-uk"]],
  ["smart plug", "smart plug", "strip|bulb", 8, ["smart-plug-deals-uk"]],
  ["gaming mouse", "gaming mouse", "mat|\bpad\b|bungee", 12, ["gaming-mouse-deals-uk"]],
  ["dumbbell", "dumbbell", "rack|stand|glove|bench", 10, ["dumbbells-deals-uk"]],
  ["external hard drive", "(external|portable) (hard drive|hdd|ssd|solid)", "case|cable|enclosure", 30, ["external-hard-drive-deals-uk"]],
  ["graphics card", "graphics card", "laptop|gaming pc|desktop|holder|bracket|cable", 100, ["graphics-card-deals-uk"]],
  ["baby monitor", "baby monitor", "mount|holder|shelf|cover", 20, ["baby-monitor-deals-uk"]],
  ["bathroom scale", "bathroom scale|smart scale|body.{0,20}scale", "kitchen|luggage|food", 10, ["bathroom-scales-deals-uk"]],
  ["beard trimmer", "beard trimmer|beard .{0,20}trimmer", "oil|comb|blade refill", 12, ["beard-trimmer-deals-uk"]],
  ["IPL hair removal", "\\bipl\\b", "goggles|glasses|gel", 40, ["ipl-hair-removal-deals-uk"]],
  ["hair straightener", "straightener|\\bairstrait", "brush|spray|cream|serum|dryer brush|case", 18, ["hair-straightener-deals-uk"]],
  ["walking pad", "walking pad", "lubric|\\bmat\\b", 80, ["walking-pad-deals-uk", "best-walking-pad-uk"]],
  ["slow cooker", "slow cooker|crock-?pot", "book|liner|lid only", 18, ["slow-cooker-deals-uk", "best-slow-cooker-uk"]],
  ["rice cooker", "rice cooker", "microwave|paddle", 18, ["rice-cooker-deals-uk", "best-rice-cooker-uk"]],
  ["epilator", "epilator|lady shaver", "head only", 25, ["epilator-deals-uk", "best-epilator-uk"]],
  ["iron", "steam iron|steam generator|cordless iron|travel iron|\\biron\\b.{0,40}(soleplate|steam)", "hair|curling|cast|waffle|toy|marvel|cover|board|vacuum", 14, ["steam-iron-deals-uk", "best-iron-uk"]],
  ["knife set", "knife (block|set)|knives set|knife.{0,20}\\bset\\b", "cutlery|toy|butter|craft|sharpener only|lego", 18, ["knife-set-deals-uk", "best-knife-set-uk"]],
  ["pan", "frying pan|saucepan|pan set|cookware|always pan|skillet", "lid|dog|toy|protector|handle|air fryer|cake", 18, ["pan-deals-uk", "best-frying-pan-uk"]],
  ["protein", "protein (powder|bar|shake)|\\bwhey\\b|meal powder", "shaker|shampoo|hair|\\bdog|\\bcat\\b|creatine|treatment|moisturis", 10, ["protein-deals-uk", "best-protein-powder-uk"]],
  ["mirror", "\\bmirror\\b", "camera|dash|screen|\\bcar\\b|makeup (set|kit)|microwave|wardrobe|\\btv\\b|speaker|clock", 12, ["mirror-deals-uk"]],
  ["suitcase", "suitcase|luggage set", "scale|\\btag|cover|cubes|strap", 25, ["suitcase-deals-uk", "best-suitcase-uk"]],
  ["bedding", "bedding|duvet (cover )?set|duvet cover", "dog|pet|cot |moses|hamster|rabbit", 9, ["bedding-deals-uk", "best-bedding-uk"]],
  ["jeans", "\\bjeans\\b", "jacket|belt|button", 15, ["jeans-deals-uk", "best-jeans-uk"]],
  ["shampoo", "shampoo", "dog|carpet|\\bpet\\b|dry shampoo|upholstery", 4, ["shampoo-deals-uk", "best-shampoo-uk"]],
  ["men's jacket", "\\bmen.{0,60}(jacket|coat)\\b", "kids|girls|boys|dog|gilet|hi.?vis|noth face", 25, ["mens-jacket-deals-uk"]],
  ["vitamin and supplement", "vitamin|magnesium|omega-?3|collagen peptides", "shampoo|cream|\\bdog\\b|\\bcat\\b|face|lotion|light therapy|bath flakes|gift set|electrolyte", 5, ["vitamin-deals-uk"]],
  ["slipper", "slippers?\\b", "sock|girls|boys|kids", 10, ["best-slippers-uk"]],
  ["running shoe", "running (shoe|trainer)", "sock|kids", 30, ["best-running-shoes-uk"]],
  ["smartwatch", "smart ?watch|galaxy watch|pixel watch|forerunner|venu", "kids|charger|for smartwatch|scale|guitar|amplifier", 30, ["smartwatch-deals-uk"]],
];
// The 10 searches we fight rivals for (STRATEGY.md): up to 48 products each, and pages by price range built from the same rows.
const LONG = new Set(["robot vacuum", "air fryer", "cordless vacuum", "coffee machine", "blender", "dehumidifier", "monitor", "video doorbell", "headphone", "electric toothbrush"]);
const BANDS = [["robot vacuum", 300, "robot-vacuums-under-300-uk"], ["air fryer", 100, "air-fryers-under-100-uk"], ["cordless vacuum", 200, "cordless-vacuums-under-200-uk"], ["coffee machine", 100, "coffee-machines-under-100-uk"], ["coffee machine", 200, "coffee-machines-under-200-uk"], ["blender", 100, "blenders-under-100-uk"], ["dehumidifier", 150, "dehumidifiers-under-150-uk"], ["monitor", 200, "monitors-under-200-uk"], ["video doorbell", 100, "video-doorbells-under-100-uk"], ["headphone", 50, "headphones-under-50-uk"], ["headphone", 100, "headphones-under-100-uk"], ["electric toothbrush", 100, "electric-toothbrushes-under-100-uk"]];
for (const [l, max, slug] of BANDS) { const c = CATS.find((x) => x[0] === l); CATS.push([`${l === "headphone" ? "headphones" : l} under £${max}`, c[1], c[2], c[3], [slug], max]); }
export const TODAY = CATS.map(([label, inc, exc, min, slugs, max]) => ({ label, max: max || 0, cap: 48, inc: new RegExp(inc, "i"), exc: new RegExp(`renewed|refurb|${/Apple Watch|AirPods|cordless drill|Wi-Fi router|skincare/.test(label) ? (/drill|router|skincare/.test(label) ? "compatible with|holder|replacement" : "compatible with|charger|cable|protector") : `\\b(${acc})s?\\b`}${exc ? `|${exc}` : ""}`, "i"), min, slugs: new Set(slugs) }));

const g = (n) => `£${n.toFixed(2).replace(/\.00$/, "").replace(/\B(?=(\d{3})+(?!\d))/g, ",")}`;
export const cleanShort = (t) => String(t).normalize("NFKC").split(/\s[|–-]\s|, (?=[A-Z0-9])|,(?=[A-Z])|\s*[\[(:]|\. | with /)[0].replace(/[™®\u200b-\u200f\ufeff]/g, "").replace(/(Supersonic|Ball|Konical|Dok|Fluffycones|PencilVac)TM\b/g, "$1").replace(/\s+/g, " ").trim().slice(0, 62).replace(/\s+\S{0,3}$/, (m, i, s) => s.length >= 60 ? "" : m).replace(/[ ,-]+$/, "");
const named = (v) => {
  let n = cleanShort(v.title); const t = String(v.title).normalize("NFKC");
  if (n.length < 12) n = cleanShort(t.replace(/[,:|]/, " ").replace(/\s+-\s+/, " ")); 
  if (/apple watch|galaxy watch|garmin/i.test(n)) n = n.replace(/\s+(?:GPS )?Smart ?watch\b.*$/i, (m) => (/GPS/.test(m) ? " GPS" : "")); // 'Apple Watch Series 12 GPS 42mm', not the whole listing title
  if (v.br && v.br.length < 18 && !t.slice(0, 40).toLowerCase().includes(v.br.toLowerCase().split(" ")[0]) && !/generic/i.test(v.br)) n = `${v.br} ${n}`;
  if (/ipad|macbook|galaxy|pixel|iphone|kindle|tablet/i.test(n)) { const g = (t.match(/\b((?:32|64|128|256|512)\s?GB|[12]\s?TB)\b(?! ?RAM| LPDDR| Unified)/i) || [])[1]; if (g && !n.includes(g)) n += ` ${g.replace(/\s/, "")}`; if (/ipad/i.test(n)) { const c = (t.match(/\b(A\d{2}(?: Pro)?|M\d)\b/) || [])[1]; if (c && !n.includes(c)) n += ` (${c})`; } }
  if (!/\d/.test(n)) { const code = (t.match(/^[^,]{4,50},\s*([A-Z]{1,3}\d{1,4}[A-Za-z+]{0,4})\s*,/) || [])[1]; if (code) n += ` ${code}`; } // 'eufy Robot Vacuum Cleaner, C10, ...'
  const full = String(v.tl || v.title).normalize("NFKC"); // 2 Jan: a shopper must see what they get for the money
  if (/toothbrush/i.test(n) && /\b2 handles\b/i.test(full) && !/2 handles|duo/i.test(n)) n += " (2 handles)";
  if (/mattress/i.test(n) && !/topper|protector/i.test(n)) { const z = (full.match(/\b(small double|super king|small single|double|king|single)\b(?! layer| sided)/i) || [])[1]; if (z && !new RegExp(`\\b${z}\\b`, "i").test(n)) n += `, ${z.toLowerCase()}`; }
  return n;
};
// 1 Jan 2027: one page per Apple model, every size and colour, new and sold by Amazon where the seller is known, cheapest first.
const COLOURS = "Space Black|Space Grey|Space Gray|Jet Black|Light Gold|Rose Gold|Radiant Gold|Dark Bronze|Natural Titanium|Black Titanium|Slate Titanium|Sky Blue|Starlight|Midnight|Silver|Blue|Purple|Orange|Pink|Yellow|Indigo|Blush|Citrus|Black|Slate|Gold";
const variant = (v) => {
  const s = String(v.tl || v.title).normalize("NFKC"), m = (re) => (s.match(re) || [])[1] || "", col = m(new RegExp(`\\b(${COLOURS})\\b(?! (?:Sport|Ocean|Milanese))`, "i"));
  const gb = m(/\b((?:128|256|512)\s?GB|[12]\s?TB)\b(?! Unified)/i).replace(/\s/, ""), inch = m(/\b(1[1-6](?:\.\d)?)-inch/i);
  let n;
  if (/apple watch/i.test(s)) n = `Apple Watch ${m(/Watch (SE \d|Series \d+|Ultra \d)/i)} ${m(/\b(4\d)\s?mm/i)}mm ${/cellular/i.test(s) ? "GPS + Cellular" : "GPS"}${/titanium/i.test(s) ? " titanium" : ""}`;
  else if (/macbook/i.test(s)) n = `${m(/(MacBook (?:Neo|Air|Pro))/i)} ${inch}-inch${/macbook neo/i.test(s) ? "" : ` ${m(/\b(M\d(?: Pro| Max)?)\b/)}`} ${gb}${/24GB Unified/i.test(s) ? ", 24GB memory" : ""}`;
  else if (/ipad/i.test(s)) n = `${m(/(iPad (?:Pro|Air|mini))/i) || "iPad"} ${inch ? inch + "-inch " : ""}${m(/\b(M\d|A\d{2}(?: Pro)?)\b/)} ${gb}${/nano-texture/i.test(s) ? " nano-texture glass" : ""}${/cellular|\+ 5G/i.test(s) ? " with 5G" : ""}`;
  else n = m(/(AirPods Max(?: 2)?)/i) || cleanShort(s);
  return `${n}${col ? `, ${/titanium/i.test(n) ? col.replace(/ titanium/i, "") : col}` : ""}`.replace(/\s+/g, " ").replace(/ ,/g, ",").trim();
};
// label, title test, minimum price, guide, one line of advice with no price in it
const MODELS = [
  ["iPad Pro", "^apple ipad pro", 600, "ipad-pro-deals-uk", "Unless you edit video or draw professionally, an iPad Air does almost everything for much less."],
  ["iPad Air", "^apple ipad air.{0,12}\\(M4\\)", 400, "ipad-air-deals-uk", "The 11-inch with 128GB suits most people; pay more only for a bigger screen or offline video."],
  ["Apple Watch SE 3", "^apple watch se 3", 120, "apple-watch-se-3-deals-uk", "It is Apple's cheapest current watch: pick 40mm for a smaller wrist, and GPS alone unless you leave your phone at home."],
  ["Apple Watch Series 11", "^apple watch series 11", 180, "apple-watch-series-11-deals-uk", "It is last year's model, so buy it only when it costs clearly less than the Series 12 in the same size."],
  ["Apple Watch Series 12", "^apple watch series 12", 200, "apple-watch-series-12-deals-uk", "Pick 42mm for a smaller wrist, and GPS alone unless you leave your phone at home."],
  ["MacBook Neo", "^apple macbook neo", 350, "macbook-neo-deals-uk", "It is fine for browsing, study and office work; choose 512GB if you keep photos and video on the laptop."],
  ["MacBook Air", "^apple macbook air.{0,40}M5", 600, "macbook-air-deals-uk", "The 13-inch with 512GB suits most people; the 15-inch has the same chip and a bigger screen."],
  ["AirPods Max", "^apple airpods max", 250, "airpods-max-deals-uk", "Colours are often priced differently, so choose the cheapest one you would be happy to wear."],
];
for (const [label, inc, min, slug, tip] of MODELS) { for (const c of TODAY) c.slugs.delete(slug); TODAY.push({ label, v: true, tip, max: 0, cap: 30, inc: new RegExp(inc, "i"), exc: /compatible with|protector|charger|cable|keyboard|pencil|folio/i, min, slugs: new Set([slug]) }); }
// Names people know. 2 Jan: known makes come before unknown sellers in every list; what we're paid plays no part.
export const KNOWN_BRANDS = /\b(shark|dyson|ninja|philips|tineco|sage|samsung|bose|sony|braun|de.?longhi|bissell|kenwood|roborock|lg|beats|apple|ipad|airpods|macbook|eufy|anker|soundcore|dreame|tefal|tower|russell hobbs|morphy richards|breville|bosch|k[äa]rcher|henry|numatic|vax|hoover|miele|beko|hisense|tcl|panasonic|toshiba|jbl|sennheiser|logitech|razer|corsair|steelseries|hp|dell|lenovo|asus|acer|msi|microsoft|google|garmin|fitbit|amazfit|polar|oral-?b|ghd|remington|babyliss|dyson|wahl|gillette|lego|nutribullet|kitchenaid|smeg|le creuset|cosori|instant pot|ring|blink|tp-link|tapo|philips hue|amazon|echo|kindle|fire tv|meaco\w*|de longhi|dimplex|dreamland|silentnight|emma|simba|levoit|blueair|brabantia|joseph joseph|salter|renpho|withings|crucial|sandisk|western digital|wd|seagate|kingston|nintendo|xbox|playstation|nespresso|tassimo|krups|gtech|nilfisk|stanley|dewalt|makita|ryobi|black\+decker|theragun|withings|brooks|asics|adidas|nike|new balance|hoka|skechers|le creuset|epson|canon|brother|fujifilm|instax|gopro|dji|sonos|marshall|ultimate ears|tommee tippee|graco|joie|maxi-cosi|pro breeze|ecoair|swan|dreo|duux|challenge|comfee|vonhaus|delonghi|melitta|gaggia|jura|lavazza|lelit|magimix|vitamix|haden|dualit|beurer|omron|foreo|einhell|bush|sharp|polaroid|nikon|kodak|insta360|tomtom|nextbase|hive|arlo|reolink|ugreen|belkin|secretlab|hyperx|turtle beach|george foreman|weber|ooni|slumberdown|tempur|ikea|vileda|minky|addis|beldray|honeywell|stihl|flymo|gardena|hozelock|worx|sanctuary|est[eé]e lauder|clinique|olaplex|cerave|boss|dior|chanel|versace|calvin klein|paco rabanne|jean paul gaultier|armani|yves saint laurent|mattel|barbie|hot wheels|playmobil|vtech|fisher-price|hasbro|nerf|pok[eé]mon|bluey|tonies|toniebox|yoto|schleich|puma|under armour|reebok|ugg|crocs|salomon|north face|berghaus|regatta|levi)\b/i;
export function todayRows(cat, facts, day) {
  const out = [];
  for (const v of facts) {
    if (!v.asin || !(v.p >= cat.min) || (cat.max && v.p > cat.max) || (v.at || "").slice(0, 10) !== day || (v.np && v.np > v.at)) continue;
    if (/^mattress$/i.test(cat.label) && !/\b(double|king|single|4ft|5ft|3ft|6ft|\d{2,3}\s?[x×]\s?\d{3})\b/i.test(String(v.tl || v.title))) continue; // no size on Amazon's listing: £143.92 for what?
    const head = String(v.title).normalize("NFKC").slice(0, 110); if (!cat.inc.test(head) || cat.exc.test(head)) continue;
    if (cat.v) { const full = String(v.tl || v.title).normalize("NFKC"); if ((!v.tl && full.length > 78 && !/^amazon/i.test(v.sl || "")) || /renewed|refurb|pre-?owned|excellent condition/i.test(full) || (v.sl && !/^amazon/i.test(v.sl))) continue; }
    const own = (v.h || []).filter((x) => x[2] === v.asin).map((x) => x[1]), lo = Math.min(v.p, ...own), hi = Math.max(v.p, ...own);
    const off = v.was > v.p * 1.02 && v.was < v.p * 3 ? Math.round((1 - v.p / v.was) * 100) : 0;
    out.push({ asin: v.asin, sl: v.sl || "", name: cat.v ? variant(v) : named(v), p: v.p, was: off ? v.was : 0, off, rk: v.rk || 101, img: v.img || "", lo, hi, low: own.length >= 4 && v.p <= lo * 1.005 && hi > lo * 1.05 });
  }
  // a price far above the rest is a marketplace mistake (31 Dec: an air fryer at £8,358)
  const ps = out.map((r) => r.p).sort((a, b) => a - b), mid = ps[ps.length >> 1] || 0; for (let i = out.length - 1; i >= 0; i--) if (out.length > 7 && out[i].p > mid * 12) out.splice(i, 1);
  // popular products with a real cut first, then other cuts, then the rest; the same product in another colour is listed once
  const score = (r) => (KNOWN_BRANDS.test(r.name) ? 1200 : 0) + (r.off >= 8 ? 1000 : r.low ? 700 : 0) + (r.rk <= 100 ? 200 - r.rk : 0) + Math.min(r.off, 50) * 3 + (r.low ? 60 : 0);
  const seen = new Set(), key = (r) => r.name.toLowerCase().replace(/\b(black|white|blue|pink|green|grey|gray|silver|gold|starlight|midnight|purple|red|navy|charcoal|teal|copper|nickel|aluminium|graphite|matte|cream|beige|rose|stone|sand|in)\b/g, "").replace(/[^a-z0-9]+/g, " ").trim();
  if (cat.v) { const by = new Map(); for (const r of out.sort((a, b) => a.p - b.p)) if (!by.has(r.name)) by.set(r.name, r); return [...by.values()].slice(0, cat.cap || 30); }
  const low = {}; for (const r of out) { const k = key(r); if (!low[k] || r.p < low[k].p) low[k] = r; } // 1 Jan: show the cheapest colour, not whichever came first (iPad Pro read £1,299 with a silver one at £1,163)
  return out.sort((a, b) => score(b) - score(a) || a.p - b.p).filter((r) => { const k = key(r); if (seen.has(k)) return false; seen.add(k); return true; }).map((r) => low[key(r)]).slice(0, cat.cap || 30);
}
export const money = g;

// 1 Jan: 469 "-deals-uk" guides had no live table. Each gets one from its own address: every word must be in the product's title.
const SYN = { headphones: "headphones?|earbuds?|headset", headphone: "headphones?|earbuds?", tv: "tv|television", tvs: "tv|television", laptop: "laptops?|notebook|chromebook|macbook", vacuum: "vacuums?|hoover|vac", smartwatch: "smart ?watch", watch: "watch", trainers: "trainers?|shoes?|sneakers?", perfume: "parfum|perfume|toilette", speaker: "speakers?|soundbar", echo: "echo", ps5: "ps5|playstation ?5", playstation: "playstation|ps5", switch: "switch", lego: "lego", coffee: "coffee|espresso" };
const rx = (w) => SYN[w] || (w.length > 3 && /s$/.test(w) && !/ss$/.test(w) ? `${w.replace(/(ies|es|s)$/, "")}\\w*` : w.length > 3 ? `${w}s?` : w);
const AUTO_EXC = { "ugg-slippers": /citycomfort|ugg[- ]?style/i, aftershave: /\bstand\b|organi[sz]er/i, thermos: /thermometer|boots?\b|walking|jacket|sock|glove/i, tonies: /slipper|football|perfume|cologne|jo malone|nike|adidas|puma|shoe|boot/i, crocs: /crock-?pot|slow cooker/i, drone: /landing pad|propeller|battery only/i, "macbook-pro": /macbook (neo|air)|for macbook/i, gin: /vodka|rum\b|whisk/i, "polar-watch": /chest|heart rate sensor|h10|h9|verity/i, "hisense-tv": /freezer|fridge|washing|dishwasher|soundbar/i, "dreamland-electric-blanket": /car\b|toy/i, "levoit-air-purifier": /filter/i, "meaco-dehumidifier": /\bfan\b/i, "philips-baristina": /frother/i, "hot-water-bottle": /cover only|replacement cover/i, "xbox-game-pass": /gift card/i, bosch: /taschen|hieronymus|paperback|hardcover|garden of earthly/i, "printer-ink": /ink tank printer|photo printer|all-in-one|multifunction/i, microphone: /amplifier|megaphone|stand only/i };
export function autoCats(guides, pricesOf) {
  const have = new Set(TODAY.flatMap((c) => [...c.slugs])), out = [];
  for (const p of guides) {
    const s = (p.slug.match(/^(?!boxing|january|amazon-(?!echo|fire)|christmas|black|prime|best)(.+)-deals-uk$/) || [])[1]; if (!s || have.has(p.slug) || p.archived) continue;
    const w = s.split("-").filter((x) => !/^(and|the|for|with|in|of|cheap|uk)$/.test(x)); if (!w.length) continue;
    const ps = pricesOf(p).sort((a, b) => a - b), min = Math.max(8, (ps[ps.length >> 1] || 20) * 0.3), names = (p.deals || []).map((d) => d.name).join(" "), isAcc = new RegExp(`\\b(${acc})s?\\b`, "i").test(s.replace(/-/g, " "));
    out.push({ label: p.title.replace(/\{\{[^}]*\}\}/g, "").split(/[:,(]/)[0].replace(/\s+deals?\b.*$/i, "").trim().slice(0, 40), max: 0, cap: 30, auto: true, inc: { test: (t) => new RegExp(`(?:^|[^a-z0-9])(?:${rx(w[0])})(?![a-z0-9])`, "i").test(t.slice(0, w.length === 1 ? 32 : 60)) && !/works with|compatible|for (?:apple|samsung|dyson|shark|ninja)/i.test(t.slice(0, 60)) && w.every((x) => new RegExp(`(?:^|[^a-z0-9])(?:${rx(x)})(?![a-z0-9])`, "i").test(t)) && (w[0] !== "lego" || w.length === 1 || new RegExp(`lego[®™]?\\s+${w.slice(1).join("[\\s-]+")}`, "i").test(t)) && !(AUTO_EXC[s] && AUTO_EXC[s].test(t)) }, exc: new RegExp(`renewed|refurb${isAcc ? "" : `|\\b(${acc})s?\\b`}|gift card`, "i"), min, slugs: new Set([p.slug]) });
  }
  return out;
}
