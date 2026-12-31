# How the site looks (31 Dec 2026)
Worked out with two open-source design skills: Hallmark by Together AI (MIT) and Impeccable by Paul Bakaus (Apache 2.0). Rules in our own words.

Purpose: someone on a phone decides what to buy and taps through. Order: title, one-paragraph answer, products with prices. That order is under test; styling changes must not move it.

- **Type:** headings in Bricolage Grotesque (static/fonts, open font licence), text in the phone's own font. Body 16-17px, small text 13.6px, nothing under 12px. Prices use even-width numbers.
- **Colour:** cream page, white boxes, dark ink. Yellow #ffd814 with near-black text is for buttons that lead to a deal, and nothing else. Red is for "% off" and the logo.
- **Buttons:** one style, 10px corners, at least 44px tall, plain words ("See deal"). No arrows after link text.
- **Boxes:** thin border all round. No coloured stripe down one side, no box inside a box.
- **Labels:** normal sentence case. No small tracked capitals, no small label announcing a heading, no facts strung together with dots.
- **Headings:** no single coloured or italic word.
- **Dark phones:** check every change in dark mode too. A light box needs its own dark text colour. On 31 Dec the menu and the price-checker input were unreadable in dark mode (1.2:1).
- **Words:** say it once. No filler repeated on every card.
- **Photos:** Amazon's own, through their API only.

Before shipping a style change: `python3 tools/look.py` (light and dark, phone size, contrast below 4.2, sideways scroll) and look at the pictures.

## Homepage (31 Dec, owner: "looks like a list of crap")
A shop front: headline and today's top deal with a big photo, picture tiles for 12 departments, 8 price cuts, 3 popular topics, 8 most-asked products, price checker, short guide list, footer. Photos carry it, never text tables. Every shelf fills itself from today's prices, so nothing on it can go stale. The three popular topics (TREND in build.mjs) are updated from the trend look; the guide list (reads) by hand. No adverts above the products, no sticky bar.
