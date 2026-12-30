# 30 Dec 21:45: Ring doorbell page said "half price again" with Ring back at full price.
import json
f='content/posts/guide-ring-doorbell-black-friday-deals-2026.json'; p=json.load(open(f)); P=lambda a:'{{p:%s}}'%a
p['title']="Ring doorbell deals UK: today's prices, and whether to wait"
p['seoTitle']="Ring Doorbell Deals UK Today: Prices Checked Daily"
p['description']="Ring doorbell prices on Amazon UK (checked {{checked}}): Battery Doorbell 2K "+P('B0FHJ91JY5')+", Wired Doorbell 2K "+P('B0FJJM9R3Z')+". What each has cost before, and whether to buy now or wait."
p['updated']='2026-12-30'; p['tags']=['amazon-devices','home']
p['intro']=("**Short answer (checked {{checked}}): the Ring Battery Video Doorbell 2K is "+P('B0FHJ91JY5')+" on Amazon UK{{below:B0FHJ91JY5:60|, well under its usual £79.99, so it's a good time to buy|, its usual price. It was £39.99 in Amazon's sale in mid-December, so wait for the next sale if you're not in a hurry}}.** The cheapest Ring doorbell is the Wired Doorbell 2K at "+P('B0FJJM9R3Z')+", if you already have doorbell wiring.\n\nNeed one now? The Tapo TD21 battery doorbell is "+P('B0DGLVB89G')+" and the eufy E340 with two cameras is "+P('B0B0')+". Ring needs a paid plan to save recordings. Amazon prices on each card refresh every morning.")
S={}
for v in json.load(open('data/amz-prices.json')).values():
    if v.get('asin') and v.get('p'): S[v['asin']]=v
e340=[a for a,v in S.items() if 'E340' in v['title'] and 'eufy' in v['title'] and v['p']==109.99][0]
p['intro']=p['intro'].replace('B0B0}}',e340+'}}')
D=lambda n,a,v,l,t:{'name':n,'retailer':'Amazon','price':S[a]['p'],'url':'https://www.amazon.co.uk/dp/'+a,'verdict':v,'verdictLevel':l,'note':t}
p['deals']=[D('Ring Battery Video Doorbell 2K (newest gen)','B0FHJ91JY5','Best for most homes','good',"No wiring: fits in minutes with the screws in the box. It has been £39.99 in a sale, so check the price history first."),
D('Ring Wired Video Doorbell 2K (newest gen)','B0FJJM9R3Z','Cheapest Ring doorbell','great',"Needs existing doorbell wiring, and never needs charging."),
D('Ring Battery Video Doorbell 2K and Chime','B0GTZWN1RD','Best with a chime','good',"The plug-in chime rings indoors, so you don't rely on your phone."),
D('Tapo TD21 2K battery doorbell','B0DGLVB89G','Best cheap one','great',"Battery powered, with colour night view."),
D('eufy E340 video doorbell',e340,'Best without a subscription','great',"Two cameras, so you can see parcels on the step. Saves recordings without a monthly plan."),
D('Ring Battery Video Doorbell 2K + Indoor Camera Plus','B0GTZJCSK5','Best bundle','good',"Adds a plug-in camera for inside."),
D('Blink Video Doorbell System','B0DJDT13SC','Best battery life','good',"Up to two years on its batteries as listed.")]
b="""## Which Ring doorbell should I buy?

- **Most homes:** Ring Battery Video Doorbell 2K, {{p:B0FHJ91JY5}}. No wiring needed.
- **Doorbell wiring already there:** Ring Wired Video Doorbell 2K, {{p:B0FJJM9R3Z}}.
- **Want it to ring indoors:** the battery doorbell with a Chime, {{p:B0GTZWN1RD}}.
- **No subscription:** eufy or Tapo. Both can save recordings without a monthly plan.

## Should I buy now or wait?

Our daily checks of the Battery Doorbell 2K: {{range:B0FHJ91JY5}}. Amazon cuts Ring hardest in its own sales, such as Prime Day and Black Friday, and it did it again in mid-December. If the price today is close to the top of that range and you can wait, wait.

## Battery or wired?

A battery doorbell suits most homes and every renter: there's nothing to wire, and you take it with you when you move. The catch is charging the battery every few months, more often in cold weather or on a busy street. If you already have a wired doorbell, a wired Ring costs less and never needs charging.

## Frequently asked questions

### Do I need a Ring subscription?

For live view and alerts, no. To save and replay videos you need a paid Ring plan.

### Ring or Blink: which is better?

Ring has the better app and more accessories. Blink is cheaper to run because it can record without a subscription. Our [Ring vs Blink guide](/guides/ring-vs-blink-uk/) compares them in detail.

### Can I fit a Ring battery doorbell myself?

Yes. The battery models screw to the wall with the bracket in the box and connect over Wi-Fi.

"""
k='body' if p.get('body') else 'bodyMarkdown'; i=p[k].index('See also:'); p[k]=b+p[k][i:].replace(" and today's [Christmas live deals](/guides/black-friday-2026-live-deals-uk/),",",")
json.dump(p,open(f,'w'),ensure_ascii=False,indent=2)
