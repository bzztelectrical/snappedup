"""The auditor's pass or fail tests on the built site. Run after `node build.mjs`. Every line should say PASS."""
import re,glob,collections,html,sys
H=re.compile(r"record low|all-time low|(?:three|six|3|6)[- ]month (?:low|range)|lowest (?:price )?(?:ever|we|since|this (?:month|year|week)|in (?:\w+ )?(?:days|weeks|months))|(?:have|has|had|'ve) been (?:about |around |as low as )?£[\d.,]+ (?:this|last|earlier|in|before|at)|price history|price alerts?\b|since the start of the month|was £[\d.,]+ (?:earlier|last week|yesterday|on \w+day)|cheapest it(?:'s| has) been|(?:fell|dropped) (?:from|to) £[\d.,]+ (?:on|in|last)|our (?:daily |December )?checks\b|CamelCamelCamel|PriceSpy|\bKeepa\b",re.I)
def text(h):
    h=re.sub(r'<(script|style)\b.*?</\1>',' ',h,flags=re.S);h=re.sub(r'</(?:p|li|h\d|div|td|a|span)>',' | ',h)
    return re.sub(r'\s+',' ',html.unescape(re.sub('<[^>]+>','',h))).replace('’',"'")
hist=collections.defaultdict(list);opening=[];oldprice=0;h1=collections.Counter();why=tick=0;n=0
for f in glob.glob('dist/**/index.html',recursive=True):
    raw=open(f,encoding='utf8').read();t=text(raw);n+=1
    for m in H.finditer(t): hist[f[5:-11]].append(t[max(0,m.start()-70):m.end()+30])
    if '/guides/' in f:
        m=re.search(r'Short answer.*?</p>',raw,re.S)
        if m and re.search(r'no price today|not priced today',m[0]): opening.append(f)
    for c in re.findall(r'<article class="deal.*?</article>',raw,re.S):
        if "Check it's in stock" in c.replace('&#39;',"'") and re.search(r'class="price">£',c): oldprice+=1
    if f.startswith('dist/price/') and 'noindex' not in raw[:4000]:
        m=re.search(r'<h1[^>]*>(.*?)</h1>',raw,re.S)
        if m:h1[re.sub(r'( deal: \d+% off at Amazon UK today| price UK today| price UK)$','',html.unescape(re.sub('<[^>]+>','',m[1])))]+=1
        why+='worth buying?' in raw;tick+='class="top-banner"' in raw
d=sum(v for v in h1.values() if v>1)
def p(ok,s): print('PASS' if ok else 'FAIL',s)
p(not hist,f'price history wording: {len(hist)} pages');p(not opening,f'openings saying no price today: {len(opening)}');p(not oldprice,f'out of stock cards showing an old price: {oldprice}');p(d==0,f'product pages sharing a heading: {d}');p(why>=1700,f'product pages with our own note: {why}');p(not tick,f'product pages with the ad ticker: {tick}')
if '-v' in sys.argv:
    for k,v in list(hist.items())[:45]: print(k,'::',v[0])
    print([x for x in h1.most_common(12)])
