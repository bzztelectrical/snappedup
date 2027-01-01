"""Shared sound kit: from sfx import *; setup(seconds, music style); add(time, effect, volume); save(path)"""
import sys,wave,subprocess,numpy as np
SR=44100; R=np.random.default_rng(4); here=__import__('os').path.dirname(__import__('os').path.abspath(__file__))
def setup(T,style):
    global N,mix,M
    N=int(SR*T); mix=np.zeros(N+SR)
    subprocess.run(["ffmpeg","-v","error","-y","-f","lavfi","-i","color=black:s=64x64:r=5:d=20","-c:v","libx264","/tmp/blank.mp4"],check=True)
    subprocess.run([sys.executable,here+"/../reel_music.py","/tmp/blank.mp4","/tmp/blank2.mp4",str(style)],check=True)
    w=wave.open("/tmp/reel.wav"); M=np.frombuffer(w.readframes(w.getnframes()),np.int16).reshape(-1,2).mean(1)/32768
def lp(x,c): X=np.fft.rfft(x); f=np.fft.rfftfreq(len(x),1/SR); return np.fft.irfft(X/np.sqrt(1+(f/c)**4),len(x))
def add(t,s,g=1.):
    i=int(t*SR); s=s[:len(mix)-i]; mix[i:i+len(s)]+=s*g
def music(t,d,sp,g,src=0,cut=None,stop=0):
    n=int(d*SR); v=np.full(n,sp)
    if stop: k=int(stop*SR); v[-k:]=sp*np.linspace(1,.02,k)
    pos=src*SR+np.cumsum(v); s=np.interp(pos,np.arange(len(M)),M)
    if cut: s=lp(s,cut)
    f=int(.012*SR); s[:f]*=np.linspace(0,1,f); s[-f:]*=np.linspace(1,0,f); add(t,s,g)
tt=lambda d:np.arange(int(d*SR))/SR
def thud(f=90,d=.16,n=.35): t=tt(d); x=np.sin(2*np.pi*np.cumsum(f*(1+1.4*np.exp(-t*45)))/SR)*np.exp(-t/(d*.3)); return x+n*lp(R.standard_normal(len(t)),900)*np.exp(-t/.03)*3
def flump(f): t=tt(.28); return lp(R.standard_normal(len(t)),700+f*3)*np.exp(-t/.06)*5*np.minimum(1,t/.006)+.7*np.sin(2*np.pi*f*t)*np.exp(-t/.05)
def whoosh(d=.26): t=tt(d); x=R.standard_normal(len(t)); return (lp(x,3800)-lp(x,500))*np.sin(np.pi*t/d)**2*1.3
def pop(f=420): t=tt(.12); return np.sin(2*np.pi*np.cumsum(f*(1+2.2*t/.12))/SR)*np.exp(-t/.035)
def boing(f=170,d=.55): t=tt(d); return np.sin(2*np.pi*np.cumsum(f*(1+.35*np.sin(2*np.pi*13*t)*np.exp(-t*4)))/SR+.8*np.sin(2*np.pi*f*2*t))*np.exp(-t/.16)
def crunch(): t=tt(.09); x=R.standard_normal(len(t))*(R.random(len(t))>.8); return (lp(x,5200)-lp(x,900))*np.exp(-t/.03)*3.2
def slurp(d=.5): t=tt(d); x=R.standard_normal(len(t)); return (lp(x,2600)-lp(x,900))*(.55+.45*np.sin(2*np.pi*(24+22*t)*t))*np.sin(np.pi*t/d)*1.5
def voice(f0,f1,d,v=(520,1100)): # cartoon hum
    t=tt(d); f=np.interp(t,[0,d],[f0,f1]); ph=2*np.pi*np.cumsum(f*(1+.02*np.sin(2*np.pi*6*t)))/SR; s=sum(np.sin(k*ph)/k*(np.exp(-((k*f.mean()-v[0])/220)**2)+.6*np.exp(-((k*f.mean()-v[1])/300)**2)+.12) for k in range(1,14)); return s*np.sin(np.pi*np.minimum(1,t/d))**.5*.8
def save(path):
    a=mix[:N]; a-=lp(a,70)*.8; a=np.tanh(a*1.15); a*=.9/abs(a).max(); k=int(.008*SR); a[-k:]*=np.linspace(1,0,k)
    o=wave.open(path,"wb"); o.setnchannels(1); o.setsampwidth(2); o.setframerate(SR); o.writeframes((a*32767).astype(np.int16).tobytes()); o.close()
    print([round(float(a[int(j*.5*SR):int((j+1)*.5*SR)].std()),2) for j in range(int(N/SR*2))])
