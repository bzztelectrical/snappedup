"""python3 shoot.py <script> still t1,t2,.. out.png | python3 shoot.py <script> film out.mp4 "<cta>" """
import sys,base64,subprocess,io,os
from playwright.sync_api import sync_playwright
from PIL import Image
here=os.path.dirname(os.path.abspath(__file__)); s,mode=sys.argv[1:3]
with sync_playwright() as p:
    b=p.chromium.launch(args=["--allow-file-access-from-files"]); pg=b.new_page(); pg.on("pageerror",lambda e:print("ERR",e)); cta=sys.argv[4] if mode=="film" and len(sys.argv)>4 else ""
    from urllib.parse import quote
    pg.goto(f"file://{here}/page.html?s={s}"+(f"&cta={quote(cta)}" if cta else "")); pg.evaluate("Promise.all([document.fonts.load('800 50px Bric'),document.fonts.load('600 30px Inter')])")
    g=lambda t,q=.92:base64.b64decode(pg.evaluate("([t,q])=>{draw(t);return document.getElementById('c').toDataURL('image/jpeg',q).split(',')[1]}",[t,q]))
    if mode=="still":
        ts=[float(x) for x in sys.argv[3].split(",")]; im=[Image.open(io.BytesIO(g(t))).resize((432,768)) for t in ts]; n=min(4,len(im)); S=Image.new("RGB",(432*n,768*((len(im)+n-1)//n)))
        for i,x in enumerate(im): S.paste(x,(432*(i%n),768*(i//n)))
        S.save(sys.argv[4])
    else:
        T=pg.evaluate("TOTAL"); out=sys.argv[3]; ff=subprocess.Popen(["ffmpeg","-v","error","-y","-f","image2pipe","-framerate","30","-c:v","mjpeg","-i","-","-c:v","libx264","-crf","20","-preset","medium","-pix_fmt","yuv420p","-movflags","+faststart",out+".tmp.mp4"],stdin=subprocess.PIPE)
        for i in range(round(T*30)): ff.stdin.write(g(i/30,.94))
        ff.stdin.close(); assert ff.wait()==0; os.rename(out+".tmp.mp4",out)
    b.close()
