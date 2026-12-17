# 17 Dec: link every model_pages page from its "see also" parent guides (hand-written ones only), appending to their See also line.
import json, re, os, importlib.util
spec = importlib.util.spec_from_file_location("mp", "tools/model_pages.py")
src = open("tools/model_pages.py").read()
F = eval(src[src.index("F = [") + 4: src.index("\n]\n") + 2])
n = 0
for slug, name, inc, exc, see in F:
    if not os.path.exists(f"content/posts/guide-{slug}.json"): continue
    for h in see:
        f = f"content/posts/guide-{h}.json"
        if not os.path.exists(f): continue
        p = json.load(open(f))
        if p.get("generated") == "model_pages": continue
        b = p.get("body", "")
        if f"/guides/{slug}/" in b: continue
        link = f"[{name} deals](/guides/{slug}/)"
        m = list(re.finditer(r"See also: (.*)$", b, re.M))
        if m:
            x = m[-1]; line = x.group(1).rstrip()
            b = b[:x.start(1)] + (line[:-1] if line.endswith(".") else line) + f", {link}." + b[x.end(1):]
        else:
            b = b.rstrip() + f"\n\nSee also: {link}."
        p["body"] = b; json.dump(p, open(f, "w"), indent=2, ensure_ascii=False); n += 1
print("links added:", n)
