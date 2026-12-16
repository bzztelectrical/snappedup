# 16 Dec: christmas-hampers-2026 (our best Google ranking in November, positions 9-12) had no Amazon card and nothing that earns.
# Adds a "make your own hamper" set with today's Amazon prices, removes the Tesco card (order deadline passed 14 Dec).
import json, sys, importlib.util, re
D = json.load(open("data/amz-prices.json")); BY = {}
for v in D.values():
    a = v.get("asin")
    if a and (a not in BY or v["at"] > BY[a]["at"]): BY[a] = v
def card(n, a, v, l, note):
    assert BY[a]["at"][:10] >= "2026-12-15", a
    return {"name": n, "retailer": "Amazon", "price": BY[a]["p"], "url": f"https://www.amazon.co.uk/dp/{a}", "verdict": v, "verdictLevel": l, "note": note + " Amazon price refreshed every morning."}
f = "content/posts/guide-christmas-hampers-2026.json"; p = json.load(open(f))
new = [card("Baileys Original Irish Cream, 1 litre", "B0049NYI7K", "Hamper filler", "great", "The bottle that makes a home-made hamper feel generous. Over-18s only."),
 card("Ferrero Rocher Christmas box, 24 chocolates", "B016OVH9WK", "Hamper filler", "great", "Looks expensive, costs little."),
 card("Thorntons Classic Christmas chocolate box, 449g", "B07WV5V488", "Hamper filler", "great", "A proper-sized box to go in the middle."),
 card("Freixenet Prosecco DOC, 75cl", "B07YSHB2HX", "Hamper filler", "good", "Swap it for something alcohol-free if you need to. Over-18s only."),
 card("Tony's Chocolonely gift box, 8 small bars", "B0F9FJBN8G", "Ready to give", "good", "Already boxed, so it works on its own.")]
shops = [d for d in p["deals"] if "Tesco" not in d["name"] and "amazon" not in d["url"]]
for d in shops:
    d["pricedOn"] = "2026-11-24"
    if d["verdict"].startswith("Checked"): d["verdict"] = "Good price"
p["deals"] = new[:3] + shops + new[3:]
tot = lambda *a: " + ".join("{{p:%s}}" % x for x in a)
four = sum(BY[a]["p"] for a in ("B0049NYI7K", "B016OVH9WK", "B07WV5V488", "B07YSHB2HX"))
p.update(updated="2026-12-16", seoTitle="Christmas Hampers 2026 UK: Last-Minute Orders & Make Your Own",
 title="Christmas hampers 2026: John Lewis, Waitrose and how to make your own for less",
 description="Christmas hampers 2026: last order dates for John Lewis, M&S and Virginia Hayward, what each costs, and a home-made hamper from Amazon for less.",
 intro=f"**Short answer (Amazon prices checked {{{{checked}}}}): there's still time. John Lewis takes standard orders until 10pm on Sunday 20 December and M&S hampers until Wednesday 23 December, if they're in stock. Tesco's hamper deadline has passed (14 December). If the one you want has sold out, a home-made hamper of Baileys ({{{{p:B0049NYI7K}}}}), Ferrero Rocher ({{{{p:B016OVH9WK}}}}), Thorntons ({{{{p:B07WV5V488}}}}) and Prosecco ({{{{p:B07YSHB2HX}}}}) came to about £{round(four)} on 16 December.**\n\nJohn Lewis's Christmas Delights hamper (£40) was the best value ready-made one, and the Waitrose No.1 Golden hamper (£150) the best big gift. We last checked those shop prices on 24 November, so confirm the price and the delivery date before you pay.")
b = p["body"]
b = re.sub(r"## Are hampers cheaper on Black Friday\?.*?(?=## Order deadlines)", "", b, flags=re.S)
b = re.sub(r"## Order deadlines.*?(?=For more present ideas)", """## Last order dates for Christmas hampers

- **John Lewis:** standard delivery until Sunday 20 December, 10pm. Next or named day until Tuesday 22 December, 8pm. Click & Collect until Wednesday 23 December.
- **M&S:** hampers on a nominated day until Wednesday 23 December, while stocks last.
- **Virginia Hayward:** 2pm on Wednesday 23 December for Christmas Eve delivery on the UK mainland (16 December for the Highlands and Islands).
- **Tesco:** closed. Its deadline was 14 December.

John Lewis dates are from its delivery page (15 December) and M&S dates from thinkmoney's round-up (8 December). Every shop's dates are in our [last order dates guide](/guides/christmas-last-posting-dates-2026-uk/).

""", b, flags=re.S)
b = b.replace("## John Lewis Christmas hampers 2026", f"""## How to make your own Christmas hamper

You get more for your money this way, because you aren't paying for the basket and the packing.

1. **Start with one bottle or one big box** as the centrepiece: Baileys, Prosecco or a large box of chocolates.
2. **Add three or four smaller things** they'd actually eat: biscuits, chutney, coffee, a favourite snack.
3. **Use something they'll keep** instead of a wicker basket: a storage crate, a mixing bowl or a plant pot.
4. **Pack the bottom with shredded paper** so everything sits high, then tie it up in cellophane.

Check the delivery date on each item before you order, and leave out alcohol if you're not sure they drink.

## John Lewis Christmas hampers 2026""", 1)
b = b.replace("Order by 14 December for delivery or collection between 20 and 24 December.", "Its order deadline was 14 December, so it's too late for this year.").replace(", and you need to order by 14 December", ", but the order deadline was 14 December")
p["body"] = b; json.dump(p, open(f, "w"), indent=2, ensure_ascii=False); print(len(p["seoTitle"]), len(p["description"]), four)
