import json,copy
d=json.load(open('data/amz-prices.json'))
for a in ('B0GR5PGML1','B0GR6CYS31'): print(a,[h[:2] for h in d['asin='+a]['h'][-9:]])
V='B0GX6VQ15Y'; K='B0GR6CYS31'
def ed(slug,pairs,first=None):
    f=f'content/posts/guide-{slug}.json'; raw=open(f).read(); p=json.loads(raw)
    for a,b in pairs:
        assert p['intro'].count(a)==1,(slug,a[:50],p['intro'].count(a)); p['intro']=p['intro'].replace(a,b)
    ds=p['deals']; i=next((k for k,x in enumerate(ds) if V in json.dumps(x)),None)
    if first and not any(K in json.dumps(x) for x in ds):
        n=json.loads(json.dumps(ds[i]).replace(V,K)); n['name']='Dyson V10 Konical'; 
        for k in ('note','blurb','desc','text'): 
            if k in n: n[k]='150 air watts as listed. A step up from the V8, and in stock tonight. Amazon price refreshed every morning.' if k in('note','blurb') else n[k]
        for k in ('badge','tag','label'):
            if k in n: n[k]='Best Dyson in stock'
        v=ds.pop(i); ds.insert(0,n); ds.insert(min(3,len(ds)),v)
        print(slug,json.dumps(n)[:420])
    open(f,'w').write(json.dumps(p,indent=2,ensure_ascii=False)+('\n' if raw.endswith('\n') else ''))
S=lambda yes,no: '{{below:'+V+':9999|'+yes+'|'+no+'}}'
P='{{p:'+V+'}}'; PK='{{p:'+K+'}}'
ed('cordless-vacuum-deals-uk',[(f'the Dyson V8 Cyclone at {P} is our pick for most homes. The Shark PowerPro is {{{{p:B0DSR14R6J}}}}',S(f'the Dyson V8 Cyclone at {P} is our pick for most homes. The Shark PowerPro is {{{{p:B0DSR14R6J}}}}',f'the Shark PowerPro at {{{{p:B0DSR14R6J}}}} is our pick for most homes while the Dyson V8 Cyclone is sold out. For a Dyson, the V10 Konical is {PK}'))],True)
ed('vacuum-cleaner-deals-uk',[(f'the Dyson V8 Cyclone is our cordless pick at {P}',S(f'the Dyson V8 Cyclone is our cordless pick at {P}','the Shark PowerPro is our cordless pick at {{p:B0DSR14R6J}} while the Dyson V8 Cyclone is sold out'))],True)
ed('dyson-deals-uk',[(f'the Dyson V8 Cyclone cordless vacuum is {P}',S(f'the Dyson V8 Cyclone cordless vacuum is {P}',f'the Dyson V10 Konical cordless vacuum is {PK} (the cheaper V8 Cyclone is sold out)'))],True)
ed('dyson-v8-deals-uk',[(f'the cheapest Dyson V8 product on Amazon UK today is the Dyson V8 Cyclone Cordless Vacuum Cleaner at {P}. We compare 4 products below, from {P} to {{{{p:B0CMDFZ213}}}}, and re-check every price each morning.',S(f'the cheapest Dyson V8 on Amazon UK today is the V8 Cyclone at {P}. The V8 Origin is {{{{p:B0C144B7XQ}}}} and the V8 Absolute {{{{p:B0CMDFZ213}}}}.',f'the V8 Cyclone has sold out on Amazon UK. The V8 Origin is {{{{p:B0C144B7XQ}}}} and the V8 Absolute {{{{p:B0CMDFZ213}}}}, but the newer V10 Konical is {PK}, so compare it before you buy a V8.'))],True)
ed('boxing-day-vacuum-deals-uk',[(f'the best vacuum deals on Amazon UK are the Dyson V8 Cyclone at {P}, the Dyson V10',S(f'the best vacuum deals on Amazon UK are the Dyson V8 Cyclone at {P}, the Dyson V10','the best vacuum deals on Amazon UK are the Shark PowerPro at {{p:B0DSR14R6J}}, the Dyson V10'))],True)
ed('amazon-boxing-day-sale-2026',[(f'the Dyson V8 Cyclone at {P} (£259 on Boxing Day), the Tineco',S(f'the Dyson V8 Cyclone at {P} (£259 on Boxing Day), the Tineco','the Tineco'))])
for s in ('amazon-boxing-day-sale-2026','january-sales-2027-uk'):
    f=f'content/posts/guide-{s}.json'; raw=open(f).read(); p=json.loads(raw); i=next(k for k,x in enumerate(p['deals']) if V in json.dumps(x)); v=p['deals'].pop(i); p['deals'].insert(4,v); open(f,'w').write(json.dumps(p,indent=2,ensure_ascii=False)+('\n' if raw.endswith('\n') else ''))
