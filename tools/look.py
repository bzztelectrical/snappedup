from playwright.sync_api import sync_playwright
# Phone-size check in light and dark. Serve first: (cd dist && python3 -m http.server 8123 &). Prints low-contrast text and page width (should be 390); pictures in /tmp.
JS="""()=>{const L=c=>{const m=c.match(/[\\d.]+/g).map(Number);const f=m.slice(0,3).map(v=>{v/=255;return v<=.03928?v/12.92:((v+.055)/1.055)**2.4});return [.2126*f[0]+.7152*f[1]+.0722*f[2],m[3]===undefined?1:m[3]]};const o={};document.querySelectorAll('body *').forEach(e=>{if(!e.offsetParent)return;const has=[...e.childNodes].some(n=>n.nodeType==3&&n.textContent.trim())||e.tagName=='INPUT';if(!has)return;let b=e,bg=[1,0];while(b){const s=getComputedStyle(b);if(s.backgroundImage!='none'){return}const l=L(s.backgroundColor);if(l[1]>.9){bg=l;break}b=b.parentElement}const f=L(getComputedStyle(e).color);const r=(Math.max(f[0],bg[0])+.05)/(Math.min(f[0],bg[0])+.05);if(r<4.2){const k=(e.className&&e.className.split?e.tagName+'.'+e.className.split(' ')[0]:e.tagName+'<'+e.parentElement.className);o[k]=r.toFixed(2)+' '+(e.innerText||'input').slice(0,25)}});return JSON.stringify(o)}"""
with sync_playwright() as p:
    b=p.chromium.launch()
    for sch in ['dark','light']:
        c=b.new_context(viewport={'width':390,'height':844},device_scale_factor=1.5,is_mobile=True,color_scheme=sch)
        for n,u in [('home','/'),('guide','/guides/ninja-air-fryer-deals-uk/'),('chk','/amazon-price-checker/')]:
            g=c.new_page(); g.goto('http://localhost:8123'+u,wait_until='domcontentloaded'); g.wait_for_timeout(900); print(sch,n,g.evaluate(JS)[:900], g.evaluate('document.documentElement.scrollWidth'))
            if n!='chk': g.screenshot(path=f'/tmp/{sch}_{n}.png',clip={'x':0,'y':0,'width':390,'height':1300},full_page=True)
    b.close()
