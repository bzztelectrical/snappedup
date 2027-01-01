"""Original soundtrack for a reel: bass, drums and soft keys, no bells or sleigh sounds. Owner 1 Jan: the December track still sounded like Christmas.
Usage: python3 tiktok/reel_music.py <in.mp4> <out.mp4> <style 0-6>. Use a different style each day."""
import sys,subprocess,wave,re,numpy as np
inp,out,st=sys.argv[1],sys.argv[2],int(sys.argv[3]); SR=44100
D=float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",inp]))
# bpm, root midi, chord steps (semitones, minor?), swing, bass pattern
S=[(118,45,[(0,0),(7,0),(9,1),(5,0)],0,[0,3,6]),(104,43,[(0,1),(8,0),(3,0),(10,0)],.12,[0,3,7]),(124,41,[(0,0),(9,1),(5,0),(7,0)],0,[0,2,4,6]),
(96,46,[(0,1),(5,1),(10,0),(3,0)],.16,[0,3,5]),(112,48,[(5,0),(7,0),(4,1),(9,1)],0,[0,3,6]),(120,42,[(0,1),(3,0),(10,0),(5,0)],0,[0,2,5,6]),(108,44,[(0,0),(4,1),(5,0),(5,1)],.1,[0,4,7])][st%7]
bpm,root,ch,sw,bp=S; rng=np.random.default_rng(st); N=int(SR*(D+1)); mus=np.zeros((N,2)); dr=np.zeros((N,2)); q=60/bpm; e=q/2
hz=lambda m:440*2**((m-69)/12)
def put(b,t,s,pan=0):
    i=int(t*SR); 
    if i>=N: return
    s=s[:N-i]; b[i:i+len(s),0]+=s*(1-max(0,pan)); b[i:i+len(s),1]+=s*(1+min(0,pan))
def lp(x,c):  # gentle low-pass by FFT
    X=np.fft.rfft(x); f=np.fft.rfftfreq(len(x),1/SR); return np.fft.irfft(X/np.sqrt(1+(f/c)**4),len(x))
def saw(f,n,h=10): t=np.arange(n)/SR; return sum(np.sin(2*np.pi*f*k*t)/k for k in range(1,h))
def env(n,a,r): t=np.arange(n)/SR; return np.minimum(1,t/a)*np.exp(-t/r)
n=int(.28*SR); t=np.arange(n)/SR; kick=np.sin(2*np.pi*np.cumsum(48+110*np.exp(-t*28))/SR)*np.exp(-t/.11)
n=int(.2*SR); clap=lp(rng.standard_normal(n),5200)*env(n,.001,.055); clap-=lp(clap,900); clap/=abs(clap).max()
n=int(.06*SR); hat=rng.standard_normal(n)*env(n,.001,.016); hat-=lp(hat,6500); hat/=abs(hat).max()
bar=4*q; b=0
while b*bar<D:
    T=b*bar; r,mi=ch[b%4]; tri=[0,3 if mi else 4,7,10 if mi else 11]
    n=int(bar*SR); w=np.minimum(1,np.arange(n)/SR/.06)*np.minimum(1,(n-np.arange(n))/SR/.12)
    for k,x in enumerate(tri):
        m=root+12+r+x; m-=12 if m>root+24 else 0
        put(mus,T,lp(saw(hz(m)*1.003,n,7),2600)*w*.11,(-.4,.4,-.2,.2)[k])
    for i in range(8):                     # soft electric-piano stabs off the beat
        if i in ((1,3,6) if st%2 else (1,4,7)):
            n=int(.45*SR); tt=np.arange(n)/SR
            for x in tri[:3]:
                f=hz(root+24+r%12+x-(12 if r%12+x>11 else 0)); put(mus,T+i*e+(sw*e if i%2 else 0),np.sin(2*np.pi*f*tt+1.2*np.exp(-tt/.12)*np.sin(2*np.pi*f*tt))*env(n,.004,.22)*.34,.25)
        if i in bp:
            n=int(e*1.5*SR); f=hz(root-12+r if r<7 else root-24+r); put(mus,T+i*e+(sw*e if i%2 else 0),lp(saw(f,n,8),1400)*env(n,.006,.24)*.3)
        put(dr,T+i*e+(sw*e if i%2 else 0),hat*(.34 if i%2 else .15),.3 if i%2 else -.2)
    for i in range(4): put(dr,T+i*q,kick*.42)
    for i in (1,3): put(dr,T+i*q,clap*.5)
    b+=1
tt=(np.arange(N)/SR)%q; mus*=(.45+.55*np.minimum(1,tt/(q*.6)))[:,None]
a=(mus+dr)[:int(SR*D)]; a-=np.stack([lp(a[:,0],95),lp(a[:,1],95)],1)*.75; a=np.tanh(a*1.5);  # phones cannot play deep bass: most of the sound must sit above 250 Hz
f=int(.9*SR); a[-f:]*=np.linspace(1,0,f)[:,None]**1.5; a*=.8/abs(a).max()
w=wave.open("/tmp/reel.wav","wb"); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((a*32767).astype(np.int16).tobytes()); w.close()
subprocess.run(["ffmpeg","-v","error","-y","-i",inp,"-i","/tmp/reel.wav","-map","0:v","-map","1:a","-c:v","copy","-c:a","aac","-b:a","192k","-af","loudnorm=I=-15:TP=-1.5","-ar","44100","-movflags","+faststart","-shortest",out],check=True)
