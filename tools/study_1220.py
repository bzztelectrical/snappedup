# 20 Dec 2026: digital-PR data study (owner 20 Dec: "aggressive… other AI searches, Google, Bing"). Links from news sites are
# what Google/Bing need before they index our 1,700+ discovered pages; journalists link to original data. Source: our own daily
# Amazon UK price checks (data/amz-prices.json "h" histories, 7-19 Dec 2026), 866 products with a price on/before 9 Dec and
# on/after 18 Dec, excluding accessories/refurbished and listings whose price more than doubled or halved (likely listing swaps).
exec(open("tools/_hdr1218b.py").read())
DROP = [("Amazon Ember 65\" Mini-LED TV", "B0C7STGH6B", "Biggest £ drop", "great", "Was £1,149.99 on 7 Dec."),
        ("Amazon Kindle Scribe Colorsoft 64GB", "B0FC1ZVDRM", "Down £190", "great", "Was £629.99 on 7 Dec."),
        ("Amazon Kindle Scribe (newest gen)", "B0FC254WQH", "Down £151", "great", "Was £499.99 on 7 Dec."),
        ("Amazon Kindle Colorsoft (2024)", "B0CX8MQF7R", "Down £115", "great", "Was £259.99 on 7 Dec."),
        ("Kindle Paperwhite Signature Edition (2024)", "B0CFPN47NY", "Down £90", "great", "Was £229.99 on 7 Dec."),
        ("Dyson Airwrap i.d. Straight+Wavy", "B0CV7FZ7ND", "UP £130", "wait", "Was £349 on 7 Dec."),
        ("Ninja SLUSHi 1.9L", "B0FQPLTRTV", "UP £110", "wait", "Was £199.99 on 7 Dec.")]
page("amazon-christmas-price-changes-2026-study",
 "We tracked 866 Amazon Christmas gifts for 13 days: 59% changed price",
 "Amazon Christmas Prices 2026: 59% of 866 Gifts Changed Price in 13 Days (Study)",
 "Snapped Up checked the Amazon UK price of 866 popular Christmas gifts every day from 7 to 19 December 2026. 59% changed price, 26% got cheaper and 19% got dearer. The biggest drops and rises, and what it means for shoppers.",
 "we checked the Amazon UK price of 866 popular Christmas gifts every day from 7 to 19 December 2026. **59% changed price at least once** (2.5 times on average), **26% are cheaper now** than on 7 December (by a median 10%), **19% are dearer** (by a median 11%) and 55% ended where they started. Amazon's own devices fell furthest: the Ember 65\" Mini-LED TV dropped from £1,149.99 to " + P("B0C7STGH6B") + " and the Kindle Scribe Colorsoft from £629.99 to " + P("B0FC1ZVDRM") + ". Some gifts went the other way: the Dyson Airwrap i.d. rose from £349 to " + P("B0CV7FZ7ND") + " and the Ninja SLUSHi from £199.99 to " + P("B0FQPLTRTV") + ".",
 DROP,
 [("How did you measure this?", "Our price checker reads the Amazon UK price of every product we track each morning (Amazon Product Advertising data). We included 866 products with a price recorded on or before 9 December and on or after 18 December 2026, excluding accessories, refurbished items and listings whose price more than doubled or halved (usually a listing swap rather than a real price change)."),
  ("What does it mean for Christmas shoppers?", "A 'deal' price can disappear in days, and a price that looks high may drop again. Check the price history before you buy: every product we track has a free page in our [Amazon price tracker](/prices/) showing its recent prices."),
  ("Will prices fall again on Boxing Day?", "Some will: Amazon's Boxing Day sale starts on 26 December. Our data shows Amazon's own devices (Kindle, Echo, Fire TV, Ember TV) are already at or near their lowest prices of the month."),
  ("Can I use this data?", "Yes. Journalists and bloggers are welcome to quote these figures with a link to this page as the source (Snapped Up, snappedupdeals.co.uk). Email hello@snappedupdeals.co.uk for the full product list.")],
 [("Amazon price tracker", "prices"), ("Boxing Day sales 2026", "boxing-day-sales-2026-uk"), ("Amazon Boxing Day sale", "amazon-boxing-day-sale-2026"), ("Kindle deals", "kindle-deals-uk")], ("christmas", "study"))
print(NEW)
