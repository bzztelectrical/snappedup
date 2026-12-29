# 29 Dec 12:31: "<popular product> deals uk" pages: biggest Bing categories (keyboard 27.3K, microphone 18K, SSD 7.8K, duvet) (see GROWTH_LOG, rival review).
exec(open("tools/_hdr1218b.py").read())
import os
g,o="great","good"
def cat(slug,name,short,picks,faqs,see,tags=("home",)):
    page(slug,f"{name} deals UK: today's best prices compared",f"{name} Deals UK Today: Prices Compared (Checked {{{{checked}}}})",f"{name} deals on Amazon UK today, compared by price and % off.",short,picks,faqs,see,tags)
cat("keyboard-deals-uk","Keyboard",f"the Logitech MX Keys S at {P('B07W4DG9WN')} is our pick for work. For games, the Logitech G213 is {P('B01L6L451Q')} and the mechanical Razer BlackWidow V4 X {P('B0C6MJGRSP')}",
[("Logitech MX Keys S","B07W4DG9WN","Best for work",g,"Wireless, with quiet, low keys."),("Logitech G213 Prodigy","B01L6L451Q","Best cheap gaming keyboard",g,"Wired, UK layout."),("TECKNET RGB gaming keyboard","B0C39ZT2QF","Cheapest here",g,"Wired, UK layout."),("SteelSeries Apex 3","B0831T7JNK","Best quiet gaming keyboard",o,"Wired, with soft keys."),("Razer BlackWidow V4 X","B0C6MJGRSP","Best mechanical",g,"Green switches: clicky, so noisy in a shared room."),("Apple Magic Keyboard","B0DL6LXVY5","Best for a Mac",o,"British English layout.")],
[("Mechanical or membrane?","Mechanical keys feel crisper and last longer, but cost more and can be loud. Membrane keyboards are quieter and cheaper."),("How do I know it's a UK layout?","Look for QWERTY UK or British English in the listing. On a UK keyboard the pound sign is on the 3 key and the Enter key is tall."),("When are keyboards cheapest?","Black Friday, Prime Day and the January sales. The table shows the lowest price we've recorded.")],
[("Best keyboard","best-keyboard-uk"),("Best gaming keyboard","best-gaming-keyboard-uk"),("Logitech keyboard deals","logitech-keyboard-deals-uk"),("Monitor deals","monitor-deals-uk")],("tech",))
cat("ssd-deals-uk","SSD",f"for a portable drive, the 1TB Samsung T9 is {P('B0CGQ466W8')} and the 1TB SanDisk Extreme Portable {P('B0GMWYYRQL')}. To fit inside a PC, the 1TB Samsung 990 is {P('B0H3C6XHGK')}",
[("Samsung T9 Portable, 1TB","B0CGQ466W8","Best portable",g,"Up to 2,000MB/s as listed."),("SanDisk Extreme Portable, 1TB","B0GMWYYRQL","Best portable alternative",o,"Up to 2,000MB/s as listed."),("Samsung T7 Portable, 1TB","B087DFLF9S","Simple everyday portable",o,"Slower than the T9, so only worth it when it's cheaper."),("Samsung 990, 1TB","B0H3C6XHGK","Best to fit inside a PC",g,"M.2 drive."),("Kingston NV3, 500GB","B0DBR9RZLV","Cheapest here",g,"M.2 drive, half the space of the others.")],
[("Portable or internal?","A portable SSD plugs in by USB and works with almost anything. An internal M.2 drive is faster but has to be fitted, so check your PC or laptop has a slot."),("How much space do I need?","1TB suits most people. Choose 2TB for a big game library or video."),("Are SSD prices going up or down?","They move a lot from month to month. Check the lowest price we've recorded in the table before you buy.")],
[("Best SSD","best-ssd-uk"),("Samsung SSD deals","samsung-ssd-deals-uk"),("Laptop deals","laptop-deals-uk")],("tech",))
cat("microphone-deals-uk","Microphone",f"the FIFINE K669B at {P('B06XQ39XCY')} is the cheap pick for calls and first recordings. The Logitech Blue Yeti is {P('B00N1YPXW2')}, and the HyperX QuadCast 2 is {P('B0D9MCK4R8')}",
[("Logitech G Blue Yeti","B00N1YPXW2","Best for most people",g,"USB, for recording and streaming."),("FIFINE K669B","B06XQ39XCY","Best cheap pick",g,"USB, with a metal body."),("HyperX SoloCast","B08KFL3SFV","Best small one for gaming",g,"USB, with tap to mute."),("HyperX QuadCast 2","B0D9MCK4R8","Best for streaming",o,"USB, with controls on the mic."),("Shure MV7+","B0CTJ7PVN1","Best for podcasts",o,"Works by USB-C or XLR.")],
[("USB or XLR?","USB plugs straight into a computer and is right for most people. XLR needs an audio interface, and suits a proper studio setup."),("Condenser or dynamic?","A condenser picks up more detail, and more of the room. A dynamic mic is better if there's noise around you."),("Do I need a microphone for video calls?","A cheap USB one sounds clearly better than most laptop mics, mainly because it sits closer to you.")],
[("Best microphone","best-microphone-uk"),("Headphone deals","headphone-deals-uk")],("tech",))
cat("duvet-deals-uk","Duvet",f"the Silentnight Hotel Collection 10.5 tog double at {P('B01FMHEV0U')} is our all-year pick. For winter, the Silentnight Warm & Cosy 13.5 tog double is {P('B01N0NU0TW')}, and the Slumberdown Feels Like Down double is {P('B086FF1YQH')}",
[("Silentnight Hotel Collection, 10.5 tog double","B01FMHEV0U","Best all year",g,"Double size."),("Silentnight Warm & Cosy, 13.5 tog double","B01N0NU0TW","Best for winter",g,"Double size."),("Slumberdown Feels Like Down, 10.5 tog double","B086FF1YQH","Cheapest here",g,"Double size."),("Silentnight Anti Allergy, 10.5 tog double","B001AH2LKE","Best cheap Silentnight",g,"Double size."),("Night Lark Coverless, 10.5 tog double","B0D9HM519S","Best without a cover",o,"No duvet cover to wrestle with. Check it fits your washing machine.")],
[("What tog duvet do I need?","4.5 tog suits summer, 10.5 tog most of the year, and 13.5 tog a cold bedroom in winter."),("What size is a double duvet?","A UK double duvet is 200 x 200cm. A single is 135 x 200cm and a king 225 x 220cm. Many couples go up a size."),("When are duvets cheapest?","The January sales are the classic time for bedding. The table shows the lowest price we've recorded.")],
[("Best duvet","best-duvet-uk"),("Mattress deals","mattress-deals-uk"),("Best mattress topper","best-mattress-topper-uk")])
# links: reverse of each page's own see-also list
n=0
for s in NEW:
    q=json.load(open(f"content/posts/guide-{s}.json")); t=q["title"].split(":")[0]
    for h in list(dict.fromkeys(re.findall(r"/guides/([a-z0-9-]+)/",q["body"].split("See also:")[-1])))+["product-deals-uk"]:
        f=f"content/posts/guide-{h}.json"
        if not os.path.exists(f): continue
        raw=open(f).read(); p=json.loads(raw); b=p.get("body","")
        if f"/guides/{s}/" in b: continue
        if h=="product-deals-uk": b=b.replace("## Everyday best buys\n\n",f"## Everyday best buys\n\n- [{t}](/guides/{s}/)\n",1)
        else:
            m=list(re.finditer(r"See also: (.*)$",b,re.M))
            if m: x=m[-1]; b=b[:x.start(1)]+x.group(1).rstrip().rstrip(".")+f", [{t}](/guides/{s}/)."+b[x.end(1):]
            else: b=b.rstrip()+f"\n\nSee also: [{t}](/guides/{s}/)."
        p["body"]=b; open(f,"w").write(json.dumps(p,indent=2,ensure_ascii=False)+("\n" if raw.endswith("\n") else "")); n+=1
print(len(NEW),"pages; links",n)
