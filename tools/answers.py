# After a build: guides whose short answer went missing, starts badly or whose description is too short.
import glob,json,re,html,os
bad=[]
for f in glob.glob('content/posts/guide-*.json'):
    s=json.load(open(f)); p=f"dist/guides/{s['slug']}/index.html"
    if not os.path.exists(p): continue
    t=open(p).read(); a=re.search(r'<article.*</article>',t,re.S)
    if not a: continue
    x=re.sub(r'\s+',' ',html.unescape(re.sub('<[^>]+>',' ',a[0])))
    d=re.search('name="description" content="([^"]*)',t); d=html.unescape(d[1]) if d else ''
    if 'Short answer' in s.get('intro','') and 'Short answer' not in x: bad.append((s['slug'],'no answer',x[60:200]))
    elif re.search(r'(undefined|\{\{|  ,| \.\*|we track|: ?, )',x[:700]): bad.append((s['slug'],'odd text',x[60:360]))
    if len(d)<50: bad.append((s['slug'],'short description',d))
print(len(bad),'guides need a look'); [print('-',*b,sep=' | ') for b in bad]
