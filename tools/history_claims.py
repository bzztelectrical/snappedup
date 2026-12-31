"""Amazon policy 6(y): no price history or tracking claims. Lists any sentence on the built site that makes one. Guides must show none of our own ("we've tracked", "record low"); old dated daily posts are archives."""
import re,glob,html,collections,sys
pat=re.compile(r"\b(?:lowest (?:price )?(?:we've|we have|ever|tracked|recorded)|we've (?:recorded|tracked)|price history|all-time low|(?:the )?prices? we(?:'ve)? track|we track(?:ed)? (?:the |every |its |their |amazon )?prices?|see how today compares|recent high|price[- ]drop|cheapest we've|record low|since we started|our (?:own )?(?:price )?(?:records|tracking|tracker)|price alert|usual price|compared with (?:yesterday|last week))",re.I)
C=collections.Counter(); ex=collections.defaultdict(list)
for f in glob.glob('dist/**/index.html',recursive=True):
    t=re.sub(r'<(script|style)\b.*?</\1>',' ',open(f,encoding='utf8').read(),flags=re.S); t=re.sub(r'\s+',' ',html.unescape(re.sub('<[^>]+>','|',t))).replace('’',"'")
    for m in pat.finditer(t):
        a=max(t.rfind(c,0,m.start()) for c in '.!?|')+1; e=min([x for x in (t.find(c,m.end()) for c in '.!?|') if x>0] or [m.end()+80])
        k=re.sub(r'£?\d[\d.,]*','#',t[a:e].strip())[:220]; C[k]+=1; ex[k].append(f[5:-11])
print(sum(C.values()),'mentions,',len(C),'different')
for k,c in C.most_common(int(sys.argv[1]) if len(sys.argv)>1 else 50): print(c,ex[k][0],'|',k)
