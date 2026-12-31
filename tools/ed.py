import json
T=lambda a:'{{p:'+a+'}}'
def ed(s,intro,seo=None):
    f=f'content/posts/guide-{s}.json'; d=json.load(open(f)); parts=d['intro'].split('\n\n'); parts[0]='**Short answer (checked {{checked}}):** '+intro; d['intro']='\n\n'.join(parts)
    if seo: d['seoTitle']=seo
    json.dump(d,open(f,'w'),indent=2,ensure_ascii=False)
