#!/usr/bin/env python3
"""30 Dec: finds built guides that claim a cut that has ended ("£79.99, down from £79.99"). Run after build; list goes to the morning review."""
import re,html,glob
bad=[]
for f in glob.glob('dist/guides/*/index.html'):
    t=open(f).read()
    if 'noindex' in t[:6000]: continue
    x=re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',re.sub(r'<(script|style)[\s\S]*?</\1>','',t))))
    for m in re.finditer(r'£([\d,]+(?:\.\d\d)?)[ ,)]{0,4}(?:on Amazon(?: UK)?,? |today,? |now,? )?(?:down from|cut from|reduced from|instead of|was) £([\d,]+(?:\.\d\d)?)',x):
        a,b=(float(g.replace(',','')) for g in m.groups())
        if a>=b*0.97: bad.append((f.split('/')[2],x[max(0,m.start()-70):m.end()+30]))
print(len(bad),'ended cuts still claimed on',len({b[0] for b in bad}),'pages')
for s,c in bad[:60]: print('-',s,'|',c)
