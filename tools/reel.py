#!/usr/bin/env python3
"""Turn a 9:16 carousel (01.jpg…NN.jpg) into an Instagram/TikTok reel with motion and an original soundtrack.

usage: python3 tools/reel.py SLIDES_DIR OUT.mp4 [jingle|deck|wish]
Cover holds 2.6s, other slides 2.2s, each with a slow push-in and a quick slide-in transition; music from tools/music.py.
"""
import sys, os, glob, subprocess, tempfile
here = os.path.dirname(os.path.abspath(__file__))
src, out = sys.argv[1], sys.argv[2]
tune = sys.argv[3] if len(sys.argv) > 3 else "jingle"
slides = sorted(glob.glob(os.path.join(src, "*.jpg")))
dur = [2.6] + [2.2] * (len(slides) - 1)
T = 0.35  # transition
total = sum(dur) - T * (len(slides) - 1)
tmp = tempfile.mkdtemp()
wav = os.path.join(tmp, "m.wav")
subprocess.run([sys.executable, os.path.join(here, "music.py"), wav, tune, f"{total:.2f}"], check=True, stdout=subprocess.DEVNULL)
fps = 30
inputs, f = [], []
for i, (s, d) in enumerate(zip(slides, dur)):
    inputs += ["-loop", "1", "-t", f"{d}", "-i", s]
    n = int(d * fps)
    # slow push-in (1.00 → 1.06), rendered at 2x then scaled for smoothness
    f.append(f"[{i}:v]scale=2160:3840,zoompan=z='1+0.06*on/{n}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={n}:s=1080x1920:fps={fps},setsar=1,format=yuv420p[v{i}]")
prev, off = "v0", dur[0] - T
trans = ["slideleft", "slideup", "smoothleft", "slideleft", "circleopen", "slideup", "smoothleft"]
for i in range(1, len(slides)):
    f.append(f"[{prev}][v{i}]xfade=transition={trans[(i-1) % len(trans)]}:duration={T}:offset={off:.2f}[x{i}]")
    prev = f"x{i}"; off += dur[i] - T
cmd = ["ffmpeg", "-y", "-loglevel", "error", *inputs, "-i", wav, "-filter_complex", ";".join(f),
       "-map", f"[{prev}]", "-map", f"{len(slides)}:a", "-c:v", "libx264", "-preset", "medium", "-crf", "20",
       "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", out]
subprocess.run(cmd, check=True)
print(out, f"{total:.1f}s", len(slides), "slides", tune)
