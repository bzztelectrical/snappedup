# 30 Dec 06:30: overnight genuine cuts sold new by Amazon: nutribullet 900 £60 (£74-£89 before), Ninja BN500 £74.99 (£94.95), BlendBoss £89.99 (£109-£111).
import json
d=json.load(open('data/amz-prices.json'))
N9,BN,BB='B01N39HGLD','B0BGQM5XT1','B0G599TG9N'
for a,m in((N9,65),(BN,80),(BB,95)): x=d['asin='+a]; assert x['p']<m and x.get('sl')=='Amazon',(a,x['p'],x.get('sl'))
def ed(slug,a,b,first):
    f=f'content/posts/guide-{slug}.json'; raw=open(f).read(); p=json.loads(raw); assert p['intro'].count(a)==1,(slug,p['intro'][:200]); p['intro']=p['intro'].replace(a,b); p['updated']='2026-12-30'
    ds=p['deals']; 
    for k in reversed(first):
        i=next(i for i,x in enumerate(ds) if k in x['url']); ds.insert(0,ds.pop(i))
    open(f,'w').write(json.dumps(p,indent=2,ensure_ascii=False)+('\n' if raw.endswith('\n') else ''))
ed('blender-deals-uk','the nutribullet 600 at {{p:B01N27W15O}} is our pick for smoothies. The nutribullet 900 is {{p:B01N39HGLD}},','{{below:B01N39HGLD:65|the best buy today is the nutribullet 900 at {{p:B01N39HGLD}}: it was £74 yesterday and £89 on Boxing Day.|the nutribullet 900 is {{p:B01N39HGLD}}.}} The smaller nutribullet 600 is {{p:B01N27W15O}},',[N9])
ed('nutribullet-deals-uk','the cheapest nutribullet product on Amazon UK today is the nutribullet Portable Blender in Black at {{p:B0D264SM2Q}}. We compare 8 products below, from {{p:B0D264SM2Q}} to {{p:B0CSDWRT8N}}, and re-check every price each morning.','{{below:B01N39HGLD:65|the best nutribullet deal today is the 900 Series at {{p:B01N39HGLD}}. It was £74 yesterday and £89 on Boxing Day.|the nutribullet 900 Series is {{p:B01N39HGLD}}.}} The 600 Series is {{p:B01N27W15O}}, and the Portable Blender {{p:B0D264SM2Q}}. Buy the 900 for frozen fruit and family-size cups, or the 600 for one smoothie a day.',[N9])
ed('ninja-blender-deals-uk','the cheapest Ninja blender product on Amazon UK today is the Ninja Blast 530ml Portable Blender at {{p:B0CNH4G2TV}}. We compare 11 products below, from {{p:B0CNH4G2TV}} to {{p:B0H8DYJ141}}, and re-check every price each morning.','{{below:B0BGQM5XT1:80|the best Ninja blender deals today are the Auto-iQ BN500 at {{p:B0BGQM5XT1}} (£94.95 every day from Christmas to yesterday) and the BlendBoss at {{p:B0G599TG9N}}.|the Ninja Auto-iQ BN500 is {{p:B0BGQM5XT1}} and the BlendBoss {{p:B0G599TG9N}}.}} The cheapest here is the portable Blast at {{p:B0CNH4G2TV}}. Buy the BN500 for smoothies at home, and the Blast to take with you.',[BN,BB])
