# 26 Dec 21:31: Boxing Day has happened. "Will it be cheaper on Boxing Day?" answers now point at the January sales; no "buy before Christmas" advice on product guides.
import json,re,glob
PC="[Boxing Day price check](/boxing-day-price-check-2026/)"
GEN=f"It might be, but don't count on it. On 26 December only about 2% of the 1,753 Amazon products we checked were at least 3% below their lowest December price ({PC}). Compare today's price with its price history, and buy when it's near the low."
OLD=("Possibly by 10–20%, but stock","Sometimes: Amazon's Boxing Day sale starts","Boxing Day (26 December) and the January sales are the next","Sometimes, but not always: Amazon's Boxing Day sale usually starts")
def qa(body):
    out=[]
    parts=re.split(r'(?m)^(?=##)',body)
    for s in parts:
        m=re.match(r'(#{2,3} )([^\n]+)\n+(.*)',s,re.S)
        if m:
            h,q,a=m.groups()
            first,_,rest=a.partition("\n")
            if q.startswith(("Will","Is it worth waiting")) and "than Black Friday" not in q and re.search(r'Boxing Day',q):
                nq=re.sub(r"(in|on) (the )?Boxing Day( (sales?|2026))?( 2026)?","in the January sales",q)
                if first.startswith(OLD): first=GEN
                s=f"{h}{nq}\n\n{first}\n{rest}"
            elif q.startswith("Will") and "than Black Friday" in q:
                nq=re.sub(r"be cheaper on Boxing Day than Black Friday","be cheaper in the January sales than on Black Friday",q)
                s=f"{h}{nq}\n\n{first}\n{rest}"
            elif q=="When does the Amazon Boxing Day sale start?":
                s=f"{h}Are Amazon's Boxing Day deals still on?\n\nSome are. Amazon's prices change daily and some deals carry on into January, so go by today's price. Our {PC} is updated every morning.\n{rest}"
            elif q=="Should I wait for the Boxing Day sale?":
                s=f"{h}Should I spend my gift card now or wait?\n\nThere's no rush: an Amazon gift card balance doesn't expire for years. Buy when today's price is near the lowest on its price history.\n{rest}"
        out.append(s)
    return "".join(out)
SENT=[r" ?If it's a Christmas present, [^.\n]*\.", r" ?If it's for Christmas Day, [^.\n]*\.", r" ?If you need it for (Christmas|Christmas Day|the 25th),? [^.\n]*\.", r" The \w+ at today's price is close to its best; buy now if it's for Christmas morning[^.\n]*\."]
n=0; left=[]
for f in glob.glob("content/posts/guide-*.json"):
    p=json.load(open(f)); o=json.dumps(p,ensure_ascii=False); sl=p["slug"]
    if re.search(r"gifts?-|stocking|christmas|last-minute|posting",sl) and "amazon-gift-card" not in sl: continue
    if p.get("body"): 
        b=qa(p["body"])
        for r in SENT: b=re.sub(r,"",b)
        b=b.replace(", updated with Boxing Day prices on 26-27 December","").replace("we re-check every morning through Boxing Day","we re-check every morning")
        p["body"]=b
    for k in ("title","seoTitle","description","intro"):
        t=p.get(k)
        if not t: continue
        t=re.sub(r" \(Christmas 2026\)","",t); t=re.sub(r" (deals|picks|prices) for Christmas 2026",r" \1",t)
        t=t.replace("We re-check these every morning through the Boxing Day sale.","We re-check these every morning through the January sales.").replace("we re-check every morning through Boxing Day","we re-check every morning")
        for r in SENT: t=re.sub(r,"",t)
        p[k]=t
    if json.dumps(p,ensure_ascii=False)!=o:
        n+=1; json.dump(p,open(f,"w"),indent=2,ensure_ascii=False)
    for k in ("title","description","intro","body"):
        for s in re.split(r"(?<=[.?!])\s+|\n",re.sub(r"\{\{until:2026-12-25\|.*?\|.*?\}\}","",p.get(k) or "",flags=re.S)):
            if re.search(r"starts? on 26 December|before Christmas|by Christmas|Christmas (morning|Day|present)|wait for Boxing|on Boxing Day|Boxing Day (sale|and January sales) (may|will|usually)|on the 25th|for the 25th|Christmas Eve|under the tree|for tomorrow",s): left.append((sl,k,s[:210]))
print("changed",n,"left",len(left))
for x in left: print(*x,sep=" | ")
