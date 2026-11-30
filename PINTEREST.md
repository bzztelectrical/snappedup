# Pinterest: Snapped Up Deals UK (@snappedupdeals)

Set up 18 Nov 2026 (user: "set up the profile, add our logo and get posting").
- **Profile:** name "Snapped Up Deals UK", username snappedupdeals, website https://snappedupdeals.co.uk, logo = static/logo.png, and an About line that says we use affiliate links.
- It's the user's existing personal account, so it also has 3 old personal boards (Wedding suits, Door, Kitchens). Ask before hiding or deleting them.
- **Boards:** Black Friday 2026 UK Deals · Christmas Gift Ideas UK 2026 · Best Tech Deals UK.
- The extension can't run JavaScript on pinterest.com. Use find/click/type and screenshots.

## Rules from the user
- **Our boards hold only our own pins** (18 Nov: "our content should only be ours"). Never save or repin other people's pins.
- The user deleted the old personal boards (18 Nov).
- **Networking:** on 18 Nov we followed 6 established UK deals accounts (ukdeals, Reward Deals UK, DealsLands UK, CouponNDeal UK, Online Deals Everyday (UK), Cool Gadgets UK). Keep following human-paced and small; no bulk follow/like, because Pinterest suspends that. Growth comes from steady, search-friendly pins of our own.

## How to make and post pins
- **Image:** `pinterest/pin.py <pins.json>` → 1000×1500 JPG: yellow kicker pill, big white title on red, white panel with 1–3 product photos (or "big" text), and a black footer with snappedupdeals.co.uk. Product photos as in TIKTOK.md (Chrome zoom save_to_disk at scale 1; never Amazon images).
- **Link pins to our guides** (`https://snappedupdeals.co.uk/guides/<slug>/`). The guide pages carry the Amazon/Awin links and the disclosure, and their prices stay current. Only use direct Amazon links (`?tag=snappedup-21`) for a deal with a price checked that day, and say "affiliate link" in the description.
- **Every description** ends "Contains affiliate links: we may earn commission."
- **Flow:** commit the image to the laptop → stage → pinterest.co.uk/pin-creation-tool/ → File Upload → Title (keyword-first) → Description → Link → Board → Publish. Pinterest can also schedule pins ("publish later"), which the weekly batch should use.
- **Cadence:** Pinterest rewards steady daily pinning over bursts. Aim for 3–5 pins a day, including new pins for the same guide with a different image or title.

## Pins posted
| Date | Pin | Board | Links to |
|---|---|---|---|
| 18 Nov | Which AirPods to buy this Black Friday | BF 2026 | /guides/airpods-black-friday-deals-2026/ |
| 18 Nov | Kindle vs Kindle Paperwhite | Tech | /guides/kindle-vs-kindle-paperwhite/ |
| 18 Nov | Dyson Airwrap vs Shark FlexStyle | Christmas gifts | /guides/dyson-airwrap-deals-uk/ |
| 18 Nov | When is Black Friday 2026 UK | BF 2026 | /guides/when-is-black-friday-2026-uk/ |

## 23–29 Nov batch (approved 22 Nov, "post all")
The account is personal, so Pinterest has no "publish later" (that's a business-account feature). Instead all 35 pins were created on 22 Nov as **drafts** (Pin drafts panel in pin-creation-tool; drafts last 30 days) with title, description, link and board filled in, and a timed wake-up publishes each day's 5 at 09:00 (23–29 Nov). Titles, descriptions, links and boards: pinterest/pins-w1123-meta.json.
Converting to a free business account would unlock scheduling and bulk CSV upload (and analytics); worth asking the user.
Pin flow that works: Create new → find "File Upload" input → upload one image → title (711,211), description (711,310), link (711,419) → board field (711,519) → Best Tech 293 / Black Friday 344 / Christmas 394 → check with a zoom.

## Published from the 23–29 Nov drafts
| Date | Pins | Notes |
|---|---|---|
| 23 Nov 09:00 | Audible 3 months under £3 · Which Ring doorbell · BF deals we'd actually buy · When is Cyber Monday 2026 · Christmas gifts Dad | Bulk publish: tick the 5 drafts' checkboxes in the Pin drafts panel → red Publish button at the bottom of the panel |
| 24 Nov 09:01 | Which Ninja air fryer · Christmas gifts Mum · Cheapest gift for a book lover · Secret Santa under £10 · Gifts teenage boys | Bulk publish, drafts 30 → 25 |
| 25 Nov 09:02 | Best OLED TV deals this Black Friday · Gifts teenage girls actually want · Kindle vs Paperwhite vs Colorsoft · Gifts every gamer will use · Audiobooks for the Christmas holidays | Bulk publish, drafts 25 → 20. Checked OLED pin: links /guides/tv-black-friday-deals-2026/, BF board |
| 26 Nov 09:02 | Edifier Black Friday deals · Ninja Double Stack: is it worth it? · Which AirPods to buy this Black Friday · Christmas gifts for her under £50 · Christmas gifts for him under £50 | Bulk publish, drafts 20 → 15. Checked Edifier pin: links our /guides/edifier-black-friday-deals-2026-uk/ (not PartnerBoost), BF board |
| 27 Nov 09:02 | It's Black Friday: the deals worth having · Dyson Airwrap or Shark FlexStyle? · Audible's Black Friday deal · PS5 Black Friday deals · Lego Black Friday deals | Bulk publish, drafts 15 → 10. Checked PS5 pin: /guides/ps5-black-friday-deals-2026/, BF board. Business account confirmed: pin form now has a 'Publish at a later date' toggle, so the next batch can be scheduled for evenings. |
| 28 Nov 09:02 | Christmas gifts under £20 · Stocking fillers under £5 · Gifts for men who have everything · Gifts for women who have everything · Home security deals | Bulk publish, drafts 10 → 5. Checked Stocking fillers pin: /guides/stocking-fillers-under-5/, Christmas board. |
| 29 Nov 09:02 | Cyber Monday is tomorrow · Last chance for cheap Audible · Tech gifts under £50 · Christmas hampers 2026 · Kids' Christmas gifts under £20 | Select all + publish, drafts 5 → 0 (batch 23–29 Nov done). Checked Cyber Monday pin: /guides/when-is-cyber-monday-2026-uk/, BF board. |
| 29 Nov 12:08 | EXTRA 10 (15/day starts): Cyber Monday deals still live · Which Kindle to buy this Cyber Monday · Which AirPods are worth it this Cyber Monday? · LG B6 or C6? · Gifts for runners · Gifts for book lovers · Gifts for your girlfriend · Gifts for your boyfriend · LEGO gifts for adults · Secret Santa under £10 | Made with pin.py (pinterest/pins-1129-extra.json), uploaded as 10 drafts in one go, filled each, Select all → Publish. First Publish attempt at 09:40 was blocked by an unanswered app safety prompt; published at 12:08. |
| 30 Nov 08:15–08:25 | 15: Cyber Monday deals still live today · Switch 2 bundles · Gifts for 10-year-olds · LEGO advent calendar · Gifts under £30 · Coffee lovers · Which Fire TV Stick · Electric blanket · Pokémon ETB at RRP · Heated throw · PS5 bundles · Ninja Creami · Airwrap cheapest shop · Secret Santa under £20 · Which AirPods for Christmas | pinterest/pins-1130.json → w1130/. NOTE: an upload only creates 10 drafts at most; upload 10, fill, Select all → Publish, then upload the rest. No prices on pin images. |

## Channel address (from 25 Nov)
Use **snappedupdeals.co.uk/pin** in every caption, slide and link for this channel (not /start). Same page as /start, but it shows up as its own path in Cloudflare Web Analytics, so we can finally see what this channel sends. 98% of visits arrive with no referrer, so this is the only attribution we have. (Already-scheduled 23 to 29 Nov posts and pin drafts still say /start; leave them.)

## Business account (26 Nov)
The user converted Pinterest to a free Business account on 26 Nov. Next run: check the pin form's "More options" for "Publish at a later date" and Pinterest Analytics (outbound clicks per pin). If scheduling works, the 30 Nov batch schedules each day's 5 pins for evening slots (19:00–21:00) instead of 09:00 manual publishing. Still 5 pins a day (user's choice).

## Volume (29 Nov)
15 pins a day from 29 Nov (user: "up the game massively"). Bulk flow: render with pin.py → device_commit to Desktop\snapped-up\pins-<date> → stage → upload all to the 'File Upload' input (creates one draft each) → open each draft (zoom on its image to identify it), fill title (1045,172), description (1045,247), link (1045,342), board picker (1045,417) → Best Tech (962,547) / Black Friday (962,588) / Christmas (962,628) → 'Select all' checkbox (find ref) → Publish (218,735). Coordinates for a 1568x764 viewport.
