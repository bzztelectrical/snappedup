#!/usr/bin/env python3
"""Original backing tracks for Snapped Up reels (3 Dec 2026).

Instagram's web uploader has no music library, so reels carry their own audio. Every note here is synthesised
from scratch: the melodies are public-domain carols (Jingle Bells, 1857; Deck the Halls, traditional;
We Wish You a Merry Christmas, traditional), the arrangement, drums and sound are ours. No samples, no
copyrighted recordings.

usage: python3 tools/music.py OUT.wav [jingle|deck|wish] [seconds]
"""
import sys, numpy as np, wave

SR = 44100
N = {n: i for i, n in enumerate("C C# D D# E F F# G G# A A# B".split())}
def hz(note):  # "E5"
    name, octv = note[:-1], int(note[-1])
    return 440.0 * 2 ** ((N[name] + 12 * (octv + 1) - 69) / 12)

def env(n, a=0.005, d=0.25, s=0.0, r=0.05):
    t = np.arange(n) / SR
    e = np.minimum(1, t / a) * (s + (1 - s) * np.exp(-t / d))
    rel = int(r * SR)
    if rel < n: e[-rel:] *= np.linspace(1, 0, rel)
    return e

def bell(f, n):  # glockenspiel-ish: inharmonic partials, fast decay
    t = np.arange(n) / SR
    x = sum(a * np.sin(2 * np.pi * f * m * t) for m, a in [(1, 1), (2.76, .45), (5.4, .2), (8.9, .08)])
    return x * env(n, d=.35)

def pluck(f, n):  # warm square-ish lead
    t = np.arange(n) / SR
    x = np.sign(np.sin(2 * np.pi * f * t)) * .35 + np.sin(2 * np.pi * f * t) * .65
    return x * env(n, d=.18, s=.25)

def bass(f, n):
    t = np.arange(n) / SR
    return (np.sin(2 * np.pi * f * t) + .3 * np.sin(4 * np.pi * f * t)) * env(n, d=.3, s=.3)

def kick(n):
    t = np.arange(n) / SR
    return np.sin(2 * np.pi * (50 + 90 * np.exp(-t * 30)) * t) * np.exp(-t * 9)

def hat(n, rng):
    return rng.uniform(-1, 1, n) * np.exp(-np.arange(n) / SR * 60) * .5

def sleigh(n, rng):  # jingle shaker
    noise = rng.uniform(-1, 1, n)
    hp = np.diff(noise, prepend=0)
    return hp * np.exp(-np.arange(n) / SR * 25) * .35

TUNES = {  # (melody as note/beats, chord roots per bar, bpm)
    "jingle": ([("E5",1),("E5",1),("E5",2),("E5",1),("E5",1),("E5",2),("E5",1),("G5",1),("C5",1.5),("D5",.5),("E5",4),
                ("F5",1),("F5",1),("F5",1.5),("F5",.5),("F5",1),("E5",1),("E5",1),("E5",.5),("E5",.5),("E5",1),("D5",1),("D5",1),("E5",1),("D5",2),("G5",2)],
               ["C3","C3","F3","C3","F3","C3","D3","G3"], 132),
    "deck":   ([("G5",1.5),("F5",.5),("E5",1),("D5",1),("C5",1),("D5",1),("E5",1),("C5",1),("D5",.5),("E5",.5),("F5",.5),("D5",.5),("E5",1.5),("D5",.5),("C5",1),("B4",1),("C5",4)],
               ["C3","C3","C3","G3","C3"], 120),
    "wish":   ([("G4",1),("C5",1),("C5",.5),("D5",.5),("C5",.5),("B4",.5),("A4",1),("A4",1),("A4",1),("D5",1),("D5",.5),("E5",.5),("D5",.5),("C5",.5),("B4",1),("G4",1),("G4",1),("E5",1),("E5",.5),("F5",.5),("E5",.5),("D5",.5),("C5",1),("A4",1),("G4",.5),("G4",.5),("A4",1),("D5",1),("B4",1),("C5",3)],
               ["C3","F3","D3","G3","E3","A3","F3","C3"], 112),
}

def render(name, seconds):
    mel, roots, bpm = TUNES[name]
    beat = 60 / bpm
    rng = np.random.default_rng(7)
    total = int(seconds * SR)
    out = np.zeros(total + SR)
    # melody (bell doubled with a soft pluck an octave down), looped
    t = 0.0
    while t < seconds:
        for note, b in mel:
            if t >= seconds: break
            i, n = int(t * SR), int(b * beat * SR)
            f = hz(note)
            seg = .55 * bell(f, n) + .25 * pluck(f / 2, n)
            out[i:i + n] += seg[: len(out) - i]
            t += b * beat
    # bass on beats 1 and 3, drums every beat, sleigh bells on the off-beats
    nbeats = int(seconds / beat) + 1
    for k in range(nbeats):
        i = int(k * beat * SR); n = int(beat * SR)
        if i >= total: break
        root = hz(roots[(k // 4) % len(roots)])
        if k % 2 == 0: out[i:i + 2 * n] += .45 * bass(root, 2 * n)[: len(out) - i]
        out[i:i + n] += .7 * kick(n)[: len(out) - i]
        j = i + n // 2
        out[j:j + n // 2] += sleigh(n // 2, rng)[: len(out) - j]
        out[j:j + n // 4] += .25 * hat(n // 4, rng)[: len(out) - j]
    out = out[:total]
    fade = int(1.2 * SR); out[-fade:] *= np.linspace(1, 0, fade); out[: int(.05 * SR)] *= np.linspace(0, 1, int(.05 * SR))
    out = np.tanh(out * 1.2); out /= np.max(np.abs(out)) / 0.89
    return out

if __name__ == "__main__":
    path = sys.argv[1]; name = sys.argv[2] if len(sys.argv) > 2 else "jingle"; secs = float(sys.argv[3]) if len(sys.argv) > 3 else 16
    x = render(name, secs)
    st = np.stack([x, np.roll(x, int(.012 * SR)) * .97], 1)  # slight stereo width
    with wave.open(path, "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((st * 32767).astype("<i2").tobytes())
    print(path, name, secs)
