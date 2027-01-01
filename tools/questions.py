"""Buying searches, scored in rotation.
  python3 tools/questions.py next 8                    the next 8 to ask ChatGPT (never asked first, then oldest; winners and fixed searches come round twice as often)
  python3 tools/questions.py add "<search>" US TOTAL "who else was linked" "our addresses that were linked" 1   (the last number is our place in the list, 1 = first; always give the last two when US is above 0)
  python3 tools/questions.py test                      3 to 10 Jan test: fixed searches against the comparison searches
  python3 tools/questions.py score                     what we win, share, miss"""
import json,sys,datetime
F='data/questions.json'; D=json.load(open(F)); Q=D['questions']; T=datetime.date.today()
def age(x):
    if not x['runs']: return 999
    a=(T-datetime.date.fromisoformat(x['runs'][-1]['d'])).days; return a*(2 if x['group']!='wider' else 1)
c=sys.argv[1] if len(sys.argv)>1 else 'score'
if c=='next':
    for x in sorted(Q,key=lambda x:-age(x))[:int(sys.argv[2])]: print(x['q'],'|',x['page'] or 'NO PAGE','|',x['runs'][-1]['d'] if x['runs'] else 'never asked')
elif c=='add':
    x=next(x for x in Q if x['q'].lower()==sys.argv[2].lower()); us,n=int(sys.argv[3]),int(sys.argv[4]); assert us<=n
    x['runs']=(x['runs']+[{"d":str(T),"on":"chatgpt","us":us,"links":n,"who":sys.argv[5],**({"ours":sys.argv[6]} if len(sys.argv)>6 else {}),**({"pos":int(sys.argv[7])} if len(sys.argv)>7 else {})}])[-12:]; json.dump(D,open(F,'w'),ensure_ascii=False,indent=1); print('saved',x['q'])
elif c=='test':
    for name,g in(('fixed',[x for x in Q if x['group']=='fixed']),('comparison',[x for x in Q if x.get('compare')])):
        r=[y for x in g for y in x['runs'] if '2027-01-03'<=y['d']<='2027-01-10']; print(name,f"{len(g)} searches, linked in {sum(y['us']>0 for y in r)} of {len(r)} runs (want {3*len(g)})")
else:
    done=[x for x in Q if x['runs']]; L=lambda x:x['runs'][-3:]
    rate=lambda x:sum(r['us']>0 for r in L(x))/len(L(x))
    win=[x for x in done if rate(x)>.5]; some=[x for x in done if 0<rate(x)<=.5]; miss=[x for x in done if rate(x)==0]
    print(f"asked {len(done)} of {len(Q)} | linked to us: {len(win)} | sometimes: {len(some)} | not yet: {len(miss)} | asked today: {sum(r['d']==str(T) for x in Q for r in x['runs'])}")
    print('ours:',', '.join(f"{x['q']} ({sum(r['us'] for r in L(x))} of {sum(r['links'] for r in L(x))} links)" for x in win+some))
    for x in miss: print('miss:',x['q'],'->',x['runs'][-1]['who'])
