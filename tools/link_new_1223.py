# 23 Dec: link the evergreen "best X" guides from related pages and from the A-Z product index.
import json, re, os
H = {"best-printer-for-home-uk":["photo-printer-deals-uk","macbook-air-deals-uk"],"best-carpet-cleaner-uk":["bissell-deals-uk","robot-vacuum-deals-uk","shark-vs-dyson-cordless"],"best-steam-mop-uk":["bissell-deals-uk","robot-vacuum-deals-uk"],"best-coffee-grinder-uk":["sage-bambino-vs-delonghi-dedica-uk","boxing-day-coffee-machine-deals-uk"],"best-slow-cooker-uk":["instant-pot-deals-uk","air-fryer-deals-uk"],"best-rice-cooker-uk":["instant-pot-deals-uk","tower-air-fryer-deals-uk"],"best-microwave-uk":["toaster-deals-uk","kettle-deals-uk"],"best-water-filter-jug-uk":["kettle-deals-uk","owala-freesip-deals-uk"],"best-mattress-topper-uk":["electric-blanket-deals-uk","mattress-black-friday-deals-2026"],"best-pillow-uk":["electric-blanket-deals-uk","lumie-deals-uk"],"best-office-chair-uk":["gaming-monitor-deals-uk","mac-mini-deals-uk"],"best-wifi-extender-uk":["fire-tv-stick-vs-roku-uk","tapo-deals-uk"],"best-tyre-inflator-uk":["dash-cam-deals-uk","snow-essentials-uk"],"best-jump-starter-uk":["dash-cam-deals-uk","snow-essentials-uk"],"best-video-doorbell-without-subscription-uk":["ring-vs-blink-uk","tapo-deals-uk","ring-battery-doorbell-deals-uk"],"best-smart-plug-uk":["tapo-deals-uk","cheapest-heater-to-run-uk","echo-dot-deals-uk"],"best-water-flosser-uk":["oral-b-vs-philips-sonicare-uk"],"best-hair-clippers-uk":["electric-shaver-deals-uk"],"best-beard-trimmer-uk":["electric-shaver-deals-uk"],"best-walking-pad-uk":["treadmill-deals-uk","home-gym-equipment-deals-uk","fitness-tracker-deals-uk"],"best-frying-pan-uk":["air-fryer-deals-uk"],"best-pressure-washer-uk":["dash-cam-deals-uk"],"best-cordless-drill-uk":["gifts-for-new-homeowners-uk"],"best-baby-monitor-uk":["gifts-for-new-mums-uk","gifts-for-new-dads-uk"],"best-webcam-uk":["gaming-headset-deals-uk","macbook-air-deals-uk"],"best-micro-sd-card-uk":["samsung-ssd-deals-uk","nintendo-switch-2-console-deals-uk"],"best-suitcase-uk":["backpack-deals-uk","airtag-accessories-uk"]}
N = {k: json.load(open(f"content/posts/guide-{k}.json"))["title"].split(":")[0] for k in H}
def add(h, links):
    f=f"content/posts/guide-{h}.json"
    if not os.path.exists(f): print("no host",h); return 0
    raw=open(f).read(); p=json.loads(raw); b=p.get("body",""); links=[l for l in links if l[1] not in b]
    if not links: return 0
    t=", ".join(l[0] for l in links); m=list(re.finditer(r"See also: (.*)$",b,re.M))
    if m: x=m[-1]; line=x.group(1).rstrip().rstrip("."); b=b[:x.start(1)]+line+", "+t+"."+b[x.end(1):]
    else: b=b.rstrip()+f"\n\nSee also: {t}."
    p["body"]=b; open(f,"w").write(json.dumps(p,indent=2,ensure_ascii=False)+("\n" if raw.endswith("\n") else "")); return len(links)
n=0; by={}
for s,hs in H.items():
    assert s in N, s
    for h in hs: by.setdefault(h,[]).append((f"[{N[s]}](/guides/{s}/)",f"/guides/{s}/"))
for h,l in by.items(): n+=add(h,l)
f="content/posts/guide-product-deals-uk.json"; raw=open(f).read(); p=json.loads(raw)
if "## Everyday best buys" not in p["body"]:
    p["body"]="## Everyday best buys\n\n"+"\n".join(f"- [{t}](/guides/{s}/)" for s,t in sorted(N.items()))+"\n\n"+p["body"]; open(f,"w").write(json.dumps(p,indent=2,ensure_ascii=False)+("\n" if raw.endswith("\n") else ""))
print("links",n,"index",len(N))
