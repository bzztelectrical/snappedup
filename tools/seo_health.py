"""Google health check on dist/ (ideas from AgriciDaniel/claude-seo, MIT). Run after a build.
Sitemaps: how many pages, noindexed or redirected pages listed, same-date share. Guides: how much text is shared template, near-twins."""
import re,glob,html,collections,sys,os,json
def txt(p):
    t=open(p,encoding='utf8').read(); m=re.search(r'<article class="post[\s\S]*',t); a=m[0] if m else t; e=a.find('class="disclosure'); a=a[:e] if e>0 else a
    a=re.sub(r'<(script|style|aside class="(?:signup|bounty|wn-|how-we))[\s\S]*?</(script|style|aside)>',' ',a)
    return t,re.sub(r'\s+',' ',html.unescape(re.sub('<[^>]+>',' ',a))).lower()
tot=0
for sm in sorted(glob.glob('dist/sitemap*.xml')):
    s=open(sm).read(); L=re.findall(r'<loc>https://snappedupdeals\.co\.uk(/[^<]*)</loc>(?:\s*<lastmod>([^<]*))?',s); tot+=len(L)
    bad=[u for u,_ in L if os.path.exists('dist'+u+'index.html') and 'content="noindex' in open('dist'+u+'index.html').read(6000)]; miss=[u for u,_ in L if u.endswith('/') and not os.path.exists('dist'+u+'index.html')]
    d=collections.Counter(x[:10] for _,x in L); print(sm[5:],len(L),'pages | noindexed:',len(bad),'| missing:',len(miss),'| commonest date:',d.most_common(1), bad[:2], miss[:3])
G={os.path.basename(os.path.dirname(p)):txt(p) for p in glob.glob('dist/guides/*/index.html')}
idx={k:v[1] for k,v in G.items() if 'content="noindex' not in v[0]}
sh=lambda w,n=6:{' '.join(w[i:i+n]) for i in range(len(w)-n+1)}
S={k:sh(re.sub(r'£?\d[\d.,]*%?','#',v).split()) for k,v in idx.items()}
C=collections.Counter(x for v in S.values() for x in v)
U={k:sum(C[x]==1 for x in v)/max(1,len(v)) for k,v in S.items()}; T={k:sum(C[x]>20 for x in v)/max(1,len(v)) for k,v in S.items()}
o=sorted(U.items(),key=lambda x:x[1]); n=len(o)
print(f"guides indexable: {n} | own text: middle page {o[n//2][1]:.0%} | under 40%: {sum(v<.4 for _,v in o)} | under 30%: {sum(v<.3 for _,v in o)} | template text (on 20+ pages), middle page {sorted(T.values())[n//2]:.0%}")
print('commonest shared lines:'); seen=0; last=''
for x,c in C.most_common(4000):
    if seen<14 and x[8:30] not in last: print('  ',c,x); last=x; seen+=1
print('least own text:',[f'{k} {v:.0%}' for k,v in o[:25]])
json.dump(U,open('/tmp/unique.json','w'))

if '--skip' in sys.argv:  # weak pages Google should skip; never the ones we care about or that Google already sends people to
    keep={q['page'] for q in json.load(open('data/questions.json'))['questions']}|{r['page'] for r in json.load(open('data/demand.json'))['terms'] if r.get('page')}
    g=[k for k,v in o if v<.33 and k not in keep and not re.search('january-sales|airwrap|kindle-unlimited|hampers|gift-card',k)]
    json.dump({"_note":"Guides with under a third of their own wording. They carry googlebot noindex and leave the guide sitemaps; people, Bing and ChatGPT still get them. Improve one, rerun with --skip and it comes back.","slugs":sorted(g)},open('data/google-skip.json','w'),indent=0); print('google skip list:',len(g))
