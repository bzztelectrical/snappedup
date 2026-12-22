# 22 Dec 12:31: sweep batch 2 links.
import json, re
L = {
 "apple-pencil-pro-vs-apple-pencil-usb-c-vs-2nd-gen-uk": ("Apple Pencil Pro vs USB-C vs 2nd gen", ["apple-pencil-deals-uk", "apple-pencil-pro-deals-uk", "ipad-accessories-uk", "ipad-deals-uk", "apple-pencil-vs-logitech-crayon-uk"]),
 "bose-soundlink-flex-vs-jbl-flip-7-uk": ("Bose SoundLink Flex vs JBL Flip 7", ["bose-soundlink-flex-deals-uk", "jbl-flip-7-deals-uk", "bluetooth-speaker-deals-uk", "jbl-speaker-deals-uk", "jbl-flip-7-vs-charge-6-uk"]),
 "echo-spot-vs-echo-dot-uk": ("Echo Spot vs Echo Dot", ["echo-spot-deals-uk", "echo-dot-deals-uk", "echo-dot-max-deals-uk", "amazon-echo-deals-uk", "echo-dot-vs-echo-dot-max-uk"]),
 "kindle-colorsoft-vs-kindle-paperwhite-uk": ("Kindle Colorsoft vs Paperwhite", ["kindle-colorsoft-deals-uk", "kindle-paperwhite-deals-uk", "kindle-deals-uk", "kindle-vs-kindle-colorsoft-uk", "boxing-day-kindle-deals-uk"]),
 "garmin-forerunner-55-vs-165-uk": ("Garmin Forerunner 55 vs 165", ["garmin-forerunner-deals-uk", "garmin-forerunner-165-deals-uk", "garmin-forerunner-55-deals-uk", "garmin-deals-uk", "gifts-for-runners-uk"]),
 "dualsense-edge-vs-dualsense-uk": ("DualSense Edge vs DualSense", ["dualsense-edge-deals-uk", "dualsense-controller-deals-uk", "ps5-accessories-uk", "boxing-day-ps5-deals-uk"]),
}
n = 0
for slug, (text, hosts) in L.items():
    for h in hosts:
        f = f"content/posts/guide-{h}.json"; p = json.load(open(f)); b = p.get("body", "")
        if f"/guides/{slug}/" in b: continue
        link = f"[{text}](/guides/{slug}/)"
        m = list(re.finditer(r"See also: (.*)$", b, re.M))
        if m:
            x = m[-1]; line = x.group(1).rstrip()
            new = (line[:-1] if line.endswith(".") else line) + f", {link}."
            b = b[:x.start(1)] + new + b[x.end(1):]
        else:
            b = b.rstrip() + f"\n\nSee also: {link}."
        p["body"] = b; open(f, "w").write(json.dumps(p, indent=2, ensure_ascii=False) + ("\n" if open(f).read().endswith("\n") else "")); n += 1
print("links added:", n)
