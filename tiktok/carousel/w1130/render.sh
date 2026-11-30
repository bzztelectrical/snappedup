set -e
cd "$(dirname "$0")"
for j in *.tt.json *.ig.json; do n=${j%.json}; python3 ../car.py $j out/$n >/dev/null; done
python3 - <<'PY'
import glob,os
from PIL import Image
for d in sorted(glob.glob("out/*.ig")):
    od=d.replace("out/","ig/"); os.makedirs(od,exist_ok=True)
    for f in sorted(glob.glob(d+"/*.jpg")):
        im=Image.open(f).convert("RGB"); bg=im.getpixel((5,5))
        s=1350/1920; r=im.resize((int(1080*s),1350),Image.LANCZOS)
        c=Image.new("RGB",(1080,1350),bg); c.paste(r,((1080-r.width)//2,0)); c.save(od+"/"+os.path.basename(f),quality=92)
PY
