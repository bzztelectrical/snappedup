# 7 Dec 2026 (trend: "christmas jumper day" +200% on Google Trends UK Shopping): jumper pages, Amazon prices checked 7 Dec.
import importlib.util,sys
spec=importlib.util.spec_from_file_location("np","tools/new_pages_1207.py")
src=open("tools/new_pages_1207.py").read().split('BOX="Will it')[0]
exec(src)
JD="Christmas Jumper Day is Thursday 10 December 2026 (Save the Children). Order by Tuesday 8 December for Prime next-day delivery in time; check the delivery date on each Amazon page."
SEE=[("Christmas Jumper Day 2026","christmas-jumper-day-2026-uk"),("Christmas gifts for men","christmas-gifts-for-men-2026"),("stocking fillers","stocking-fillers-for-adults-uk")]
page("christmas-jumpers-for-men-uk","Christmas jumpers for men UK 2026: best on Amazon today",
 "Men's Christmas Jumpers UK 2026: Best on Amazon From £18.99 (Jumper Day 10 Dec)",
 "Men's Christmas jumpers on Amazon UK, checked 7 Dec 2026: fair isle £18.99, funny slogan £24.99, reindeer quarter-zip £27.99, light-up £27.98, XXL £28.99.",
 "the best men's Christmas jumpers on Amazon today are a classic fair isle knit at £18.99 and the Xact reindeer quarter-zip at £27.99; for a laugh, the 'Merry Chrithmith' slogan jumper is £24.99.",
 ["**Smart enough for the office:** Xact reindeer quarter-zip, £27.99.","**Classic knit:** fair isle crew neck, £18.99.","**Funny:** 'Merry Chrithmith' slogan, £24.99.","**Light-up:** £27.98.","**Big sizes:** COOFANDY quarter-zip in XXL, £28.99."],
 [("When is Christmas Jumper Day 2026?",JD),("Do Christmas jumpers come up small?","Many on Amazon are cut small; check the size chart and go a size up if in doubt.")],SEE,
 [("Xact men's reindeer quarter-zip Christmas jumper","B08JMB4MDC",27.99,"Office-smart","good","A proper knit that works beyond Jumper Day."),
  ("Fanient men's fair isle knitted jumper","B0FJQRSJJL",18.99,"Classic & cheap","great","Traditional fair isle pattern under £20."),
  ("HotScamp 'Merry Chrithmith' Christmas Jumper Day sweatshirt","B0G4BG38HT",24.99,"Funny","good","The slogan jumper for the office photo."),
  ("Unisex light-up Christmas jumper","B0FJRR5NJZ",27.98,"Light-up","good","Built-in lights for maximum effect."),
  ("COOFANDY men's Christmas quarter-zip (XXL)","B0FK92FNVL",28.99,"Big sizes","good","Comes in larger sizes.")],("christmas","fashion"))
page("christmas-jumpers-for-women-uk","Christmas jumpers for women UK 2026: best on Amazon today",
 "Women's Christmas Jumpers UK 2026: From £12.90 on Amazon (Jumper Day 10 Dec)",
 "Women's Christmas jumpers on Amazon UK, checked 7 Dec 2026: fleece knit £12.90, funny 'Hands off my puddings' £12.99, tree & bow knit £19.91, oversized £24.99, jumper dress £17.99.",
 "the best-value women's Christmas jumper on Amazon is a fleece knit at £12.90; the oversized reindeer jumper is £24.99 and a Christmas jumper dress £17.99.",
 ["**Under £13:** fleece knitted jumper, £12.90, or the 'Hands off my puddings' funny jumper, £12.99.","**Pretty knit:** tree & bow design, £19.91.","**Oversized and cosy:** reindeer crew, £24.99.","**Party:** Christmas jumper dress, £17.99.","**Cardigan:** open-front Christmas cardigan, £21.99."],
 [("When is Christmas Jumper Day 2026?",JD),("What size should I get?","Check each size chart; oversized styles are meant to be roomy, novelty knits often run small.")],SEE[:1]+[("Christmas gifts for women","christmas-gifts-for-women-2026"),("Secret Santa gifts for women","secret-santa-gifts-for-women")],
 [("NetSetUK women's Christmas fleece knitted jumper","B0CLDYNFR2",12.9,"Cheapest","great","Soft and warm for under £13."),
  ("'Hands off my puddings' women's Christmas jumper","B0HM9GTNJ6",12.99,"Funny","great","Office-friendly joke jumper."),
  ("Women's knit Christmas jumper, tree & bow design","B0H8TSD5W5",19.91,"Pretty knit","good","A festive knit you'd wear all December."),
  ("Yihelian women's oversized Christmas jumper","B0HB49ZGW9",24.99,"Oversized","good","Cosy, relaxed fit."),
  ("Litherday Christmas jumper dress","B0FL28QW21",17.99,"Party","good","Knitted dress for the Christmas do."),
  ("Open-front Christmas cardigan","B0H2XHC549",21.99,"Cardigan","good","Throw-on alternative to a jumper.")],("christmas","fashion"))
page("kids-christmas-jumpers-uk","Kids' Christmas jumpers UK 2026: best on Amazon today",
 "Kids' Christmas Jumpers UK 2026: From £9.99 on Amazon (Jumper Day 10 Dec)",
 "Kids' Christmas jumpers on Amazon UK, checked 7 Dec 2026: baby 'My First Christmas' £9.99, toddler £9.99, girls' reindeer knit £12.45, kids' slogan jumper £12.99.",
 "kids' Christmas jumpers on Amazon start at £9.99 for babies and toddlers; for school Jumper Day, the girls' reindeer knit is £12.45 and the kids' slogan jumper £12.99.",
 ["**Baby's first Christmas:** 'My First Christmas' chunky knit, £9.99.","**Toddlers:** tractor and reindeer sweatshirt, £9.99.","**Girls:** snowflake reindeer knit, £12.45.","**Boys and girls:** 'Merry Christmas Ya Filthy Animal' jumper, £12.99."],
 [("When is Christmas Jumper Day 2026 for schools?",JD),("Should I size up?","Yes for children: they'll wear it again next December.")],SEE[:1]+[("stocking fillers for kids","stocking-fillers-for-kids"),("Christmas gifts for kids under £20","christmas-gifts-for-kids-under-20")],
 [("'My First Christmas' baby jumper","B0FQCDX88R",9.99,"Baby","great","Embroidered chunky knit."),
  ("Little Hand toddler tractor Christmas sweatshirt","B0DFYFMKKN",9.99,"Toddler","great","Soft cotton, tractor and Santa design."),
  ("Hamishkane girls' snowflake reindeer knitted jumper","B0FTT5YFM3",12.45,"Girls","good","Classic knit for school."),
  ("Kids' 'Merry Christmas Ya Filthy Animal' jumper","B0DMWFW663",12.99,"Boys & girls","good","Home Alone joke, kid-sized.")],("christmas","kids"))
page("light-up-christmas-jumpers-uk","Light-up Christmas jumpers UK 2026",
 "Light-Up Christmas Jumpers UK 2026: From £26.99 on Amazon (Jumper Day 10 Dec)",
 "Light-up Christmas jumpers on Amazon UK, checked 7 Dec 2026: JOYIN LED reindeer £26.99, unisex light-up £27.98, ugly Christmas hoodie £34.99.",
 "the best light-up Christmas jumper on Amazon today is the JOYIN LED reindeer jumper at £26.99; the unisex light-up jumper is £27.98.",
 ["**Most lights for the money:** JOYIN LED reindeer, £26.99.","**Unisex:** light-up jumper, £27.98.","**Ugliest (in a good way):** novelty hoodie, £34.99."],
 [("When is Christmas Jumper Day 2026?",JD),("Can you wash a light-up jumper?","Remove the battery pack first and hand wash; check the label on each one.")],SEE,
 [("JOYIN LED light-up reindeer Christmas jumper","B08KVSXN3M",26.99,"Best light-up","good","Built-in bulbs, battery pack removable."),
  ("Unisex light-up Christmas jumper","B0FJRR5NJZ",27.98,"Unisex","good","Fits men and women."),
  ("Unisex ugly Christmas jumper hoodie","B0B76FKQ7C",34.99,"Ugly sweater","good","Reindeer, Santa and elves all at once.")],("christmas","fashion"))
page("matching-family-christmas-jumpers-uk","Matching family Christmas jumpers UK 2026 (and one for the dog)",
 "Matching Family Christmas Jumpers UK 2026: From £12.99 on Amazon + Dog Jumpers £9.99",
 "Matching family Christmas jumpers on Amazon UK, checked 7 Dec 2026: Aottori family jumpers from £12.99, dog Christmas jumpers 2-pack £9.99, adult reindeer onesie £19.99.",
 "matching family Christmas jumpers on Amazon start at £12.99 per person (Aottori), and a 2-pack of dog Christmas jumpers is £9.99.",
 ["**Whole family:** Aottori matching jumpers, from £12.99 each.","**The dog:** 2-pack of dog jumpers, £9.99.","**Christmas Eve:** adult reindeer onesie, £19.99.","**Accessories:** Santa hat £4.31, reindeer antlers £4.99."],
 [("How do you order matching jumpers?","Each size is a separate listing; pick every size from the same design so colours match."),("When is Christmas Jumper Day 2026?",JD)],SEE[:1]+[("Christmas gifts under £20","christmas-gifts-under-20-uk")],
 [("Aottori matching family Christmas jumpers","B0HHDYQN6P",12.99,"Family","great","Same design in adult and kids' sizes."),
  ("Dog Christmas jumpers, pack of 2","B0F4RG5NLT",9.99,"For the dog","great","Red and green, stretchy."),
  ("Adult reindeer onesie","B0H7SQLSY4",19.99,"Christmas Eve","good","Hooded flannel onesie."),
  ("Deluxe plush Santa hat","B0BNQSWR6K",4.31,"Accessory","good","Fits adults and kids."),
  ("Reindeer antlers headband","B0H19HYFWN",4.99,"Accessory","good","Fluffy antlers for the photo.")],("christmas","fashion"))
print("ok")
