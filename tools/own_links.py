"""Product links in guides that still show Amazon's address to ChatGPT instead of our own page. Should be under 40. See PLAYBOOK.md, 8 Jan test."""
import re,glob,collections
C=collections.Counter()
for f in glob.glob('dist/**/index.html',recursive=True):
    if '/price/' not in f: C.update(re.findall(r'href="https://www.amazon.co.uk/dp/([A-Z0-9]{10})',open(f,encoding='utf8').read()))
own=sum(len(re.findall(r'href="/price/',open(f,encoding='utf8').read())) for f in glob.glob('dist/guides/*/index.html'))
print('own pages',own,'| straight to Amazon',sum(C.values()),C.most_common(8))
