// Snapped Up cartoons: "Tag" the price tag and his living room. Everything is drawn here, no outside pictures. draw(t) is pure, so any frame can be rendered alone.
const W=1080,H=1920,INK='#1d1512',RED='#e2462b',RED2='#b9321b',CREAM='#fbf3e6',YEL='#ffc933';
const c=document.getElementById('c').getContext('2d');
const cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),mix=(a,b,k)=>a+(b-a)*k,ease=k=>{k=cl(k);return k*k*(3-2*k)},back=k=>{k=cl(k);const s=1.9;return 1+(s+1)*Math.pow(k-1,3)+s*Math.pow(k-1,2)},TAU=Math.PI*2;
const rnd=i=>{const x=Math.sin(i*127.1+3.7)*43758.5453;return x-Math.floor(x)};
function path(f,fill,lw=9,st=INK){c.beginPath();f();if(fill){c.fillStyle=fill;c.fill()}if(lw){c.lineWidth=lw;c.strokeStyle=st;c.lineJoin=c.lineCap='round';c.stroke()}}
const rr=(x,y,w,h,r)=>c.roundRect(x,y,w,h,r);
function at(x,y,rot,sx,sy,f){c.save();c.translate(x,y);c.rotate(rot);c.scale(sx,sy);f();c.restore()}
function limb(pts,w,col){for(const[lw,s]of[[w+16,INK],[w,col]]){c.beginPath();c.moveTo(...pts[0]);c.quadraticCurveTo(...pts[1],...pts[2]);c.lineWidth=lw;c.strokeStyle=s;c.lineCap='round';c.stroke()}}
function ik(a,b,l,dir){const dx=b[0]-a[0],dy=b[1]-a[1],d=Math.min(Math.hypot(dx,dy),l*2-1),h=Math.sqrt(Math.max(0,l*l-d*d/4)),n=Math.hypot(dx,dy)||1;return[(a[0]+b[0])/2-dy/n*h*dir*1.5,(a[1]+b[1])/2+dx/n*h*dir*1.5]}
function shoe(x,y,r){at(x,y,r,1,1,()=>{path(()=>{c.moveTo(-26,-26);c.lineTo(14,-26);c.quadraticCurveTo(56,-12,60,14);c.lineTo(-32,14);c.closePath()},'#fff');path(()=>rr(-36,8,100,18,8),YEL,8)})}
function hand(x,y){path(()=>c.arc(x,y,21,0,TAU),CREAM,8)}
// p: x,y feet line centre; s scale; lean; feet:[[x,y,rot],[..]]; hands:[[x,y],[x,y]]; eye: 'wide','half','shut','side','happy'; look; mouth; brow; band; str: string swing; sq: squash
function tag(p){const RED=p.col||'#e2462b',RED2=p.col2||'#b9321b',s=p.s||1;c.save();c.translate(p.x,p.y);c.scale(s,s);
 const by=-(p.leg||150)+(p.bob||0),hip=[0,by],L=p.lean||0,rot=q=>[q[0]*Math.cos(L)-q[1]*Math.sin(L),q[0]*Math.sin(L)+q[1]*Math.cos(L)+by];
 const sh=[rot([-72,-120]),rot([72,-120])],hp=[rot([-44,-8]),rot([44,-8])];
 const arm=i=>{const h=p.hands[i];limb([sh[i],ik(sh[i],h,92,p.elb?p.elb[i]:1),h],20,RED2);hand(...h)};
 const leg=i=>{const f=p.feet[i];limb([hp[i],ik(hp[i],[f[0],f[1]-24],92,-1),[f[0],f[1]-24]],24,RED2);shoe(...f)};
 arm(1);leg(1);if(!p.front)leg(0);
 at(0,by,L,1+(p.sq||0),1-(p.sq||0),()=>{
  const sw=p.str||0;c.beginPath();c.moveTo(0,-292);c.bezierCurveTo(-20+sw*40,-360,70+sw*90,-370,60+sw*130,-420);c.lineWidth=18;c.strokeStyle=INK;c.stroke();c.lineWidth=8;c.strokeStyle=CREAM;c.stroke();
  const body=()=>{c.moveTo(-60,-322);c.lineTo(60,-322);c.lineTo(122,-252);c.lineTo(122,-22);c.quadraticCurveTo(122,10,92,10);c.lineTo(-92,10);c.quadraticCurveTo(-122,10,-122,-22);c.lineTo(-122,-252);c.closePath()};
  path(body,RED,0);c.save();c.beginPath();body();c.clip();c.fillStyle=RED2;c.globalAlpha=.55;c.fillRect(-130,-340,44,380);c.globalAlpha=.22;c.fillStyle='#fff';c.fillRect(78,-250,18,210);c.restore();path(body,null,11);
  path(()=>c.arc(0,-286,19,0,TAU),CREAM,8);
  if(p.band){path(()=>{c.moveTo(-122,-238);c.quadraticCurveTo(0,-214,122,-238);c.lineTo(122,-204);c.quadraticCurveTo(0,-180,-122,-204);c.closePath()},'#fff',8);path(()=>{c.moveTo(-121,-221);c.quadraticCurveTo(0,-197,121,-221)},null,7,'#2f6fde')}
  if(p.top)p.top();
  const fx=p.face??22,ey=-150;
  for(const d of[-1,1]){const x=fx+d*43;if(p.eye==='shut'||p.eye==='happy'){path(()=>c.arc(x,ey+(p.eye==='happy'?8:-4),22,p.eye==='happy'?Math.PI*1.1:.3,p.eye==='happy'?Math.PI*1.9:Math.PI-.3),null,10);continue}
   const R=p.eye==='wide'?38:33;path(()=>c.ellipse(x,ey,R,R*1.12,0,0,TAU),'#fff',8);const lk=p.look||[.5,0];c.beginPath();c.arc(x+lk[0]*15,ey+lk[1]*15,p.eye==='wide'?12:16,0,TAU);c.fillStyle=INK;c.fill();c.beginPath();c.arc(x+lk[0]*15+5,ey+lk[1]*15-6,5,0,TAU);c.fillStyle='#fff';c.fill();
   if(p.eye==='half'){c.save();c.beginPath();c.ellipse(x,ey,R+3,R*1.12+3,0,0,TAU);c.clip();c.fillStyle=RED;c.fillRect(x-60,ey-60,120,54);c.restore();path(()=>{c.moveTo(x-R,ey-6);c.lineTo(x+R,ey-6)},null,8)}}
  if(p.brow)for(const d of[-1,1]){const x=fx+d*43;path(()=>{c.moveTo(x-26,ey-58+(p.brow[0])*(d<0?-1:1)*-1*12+p.brow[1]);c.lineTo(x+26,ey-58+(p.brow[0])*(d<0?1:-1)*-1*12+p.brow[1])},null,13)}
  if(p.shades){for(const d of[-1,1])path(()=>rr(fx+d*43-40,ey-30,80,54,20),'#1d1512',8);path(()=>{c.moveTo(fx-10,ey-14);c.lineTo(fx+10,ey-14)},null,12);for(const d of[-1,1]){c.fillStyle='rgba(255,255,255,.55)';c.fillRect(fx+d*43-26,ey-20,20,8)}}
  const my=-78,m=p.mouth||'smile';
  if(m==='sad')path(()=>c.arc(fx,my+26,30,Math.PI+.35,TAU-.35),null,10);
  if(m==='smile')path(()=>c.arc(fx,my-16,34,.25,Math.PI-.25),null,10);
  if(m==='flat')path(()=>{c.moveTo(fx-24,my);c.lineTo(fx+26,my-4)},null,10);
  if(m==='smug')path(()=>{c.moveTo(fx-28,my+2);c.quadraticCurveTo(fx+14,my+18,fx+40,my-16)},null,10);
  if(m==='grit'){path(()=>rr(fx-44,my-22,88,40,14),'#fff',8);path(()=>{for(let i=-1;i<2;i++){c.moveTo(fx+i*22,my-22);c.lineTo(fx+i*22,my+18)}c.moveTo(fx-44,my-2);c.lineTo(fx+44,my-2)},null,5)}
  if(m==='open'){path(()=>{c.moveTo(fx-40,my-20);c.quadraticCurveTo(fx,my-10,fx+40,my-20);c.quadraticCurveTo(fx+34,my+40,fx,my+40);c.quadraticCurveTo(fx-34,my+40,fx-40,my-20)},'#5c0f12',8);c.beginPath();c.ellipse(fx,my+24,20,10,0,0,TAU);c.fillStyle='#ff8a7a';c.fill()}
  if(m==='chew')path(()=>c.ellipse(fx,my,16+6*Math.sin(p.t*22),10+5*Math.cos(p.t*22),0,0,TAU),'#5c0f12',8);
 });
 if(p.front)leg(0);arm(0);if(p.hold)p.hold(p.hands);c.restore()}
function treadmill(x,y,belt,on,back){ // y = top of belt
 if(back){path(()=>{c.moveTo(x+292,y+20);c.lineTo(x+360,y-430)},null,44);path(()=>{c.moveTo(x+292,y+20);c.lineTo(x+360,y-430)},null,26,'#59616e');return}
 path(()=>rr(x-380,y,720,62,26),'#3a404b');c.save();c.beginPath();c.roundRect(x-372,y+6,704,26,12);c.clip();c.fillStyle='#22262d';c.fillRect(x-380,y,720,40);c.strokeStyle='#6b7482';c.lineWidth=9;for(let i=-1;i<12;i++){const bx=x+340-((i*70+belt)%770+770)%770;c.beginPath();c.moveTo(bx,y+4);c.lineTo(bx-16,y+34);c.stroke()}c.restore();
 path(()=>rr(x-372,y+58,66,26,8),'#22262d',8);path(()=>rr(x+236,y+58,86,26,8),'#22262d',8);path(()=>rr(x+230,y-22,122,72,22),RED2)}
function console_(x,y,on,txt){path(()=>{c.moveTo(x+362,y-430);c.lineTo(x+190,y-392)},null,40);path(()=>{c.moveTo(x+362,y-430);c.lineTo(x+190,y-392)},null,22,'#59616e');at(x+372,y-470,.16,1,1,()=>{path(()=>rr(-64,-88,128,150,20),'#3a404b');path(()=>rr(-46,-70,92,70,10),on?'#8ff0b0':'#1a1e24',6);c.fillStyle=on?'#0c3a20':'#4a525e';c.font='800 34px Inter';c.textAlign='center';c.fillText(txt,0,-22);path(()=>c.arc(0,30,16,0,TAU),on?'#37c26b':RED,6)})}
function room(o){const g=c.createLinearGradient(0,0,0,1400);g.addColorStop(0,o.wall[0]);g.addColorStop(1,o.wall[1]);c.fillStyle=g;c.fillRect(-100,-100,W+200,1560);
 c.fillStyle='rgba(255,255,255,.10)';for(let i=-1;i<10;i++)c.fillRect(i*130,-100,62,1540);
 // window
 path(()=>rr(90,470,310,390,16),'#fff',11);c.save();c.beginPath();c.roundRect(114,494,262,342,6);c.clip();const s=c.createLinearGradient(0,490,0,840);s.addColorStop(0,o.sky[0]);s.addColorStop(1,o.sky[1]);c.fillStyle=s;c.fillRect(100,480,300,380);if(o.sun){c.beginPath();c.arc(300,585,42,0,TAU);c.fillStyle='#ffd95a';c.fill()}c.fillStyle=o.hill;c.beginPath();c.ellipse(170,860,190,90,0,0,TAU);c.ellipse(360,870,170,70,0,0,TAU);c.fill();
 if(o.rain){c.strokeStyle='rgba(255,255,255,.75)';c.lineWidth=5;for(let i=0;i<34;i++){const x=100+rnd(i)*300,y=480+((rnd(i+50)*400+o.t*760)%400);c.beginPath();c.moveTo(x,y);c.lineTo(x-7,y+28);c.stroke()}}c.restore();path(()=>{c.moveTo(245,494);c.lineTo(245,836);c.moveTo(114,665);c.lineTo(376,665)},null,13,'#fff');path(()=>rr(114,494,262,342,6),null,7);path(()=>rr(70,852,350,32,8),'#fff',9);
 // goals poster
 at(836,660,.03,1,1,()=>{path(()=>rr(-118,-150,236,300,8),CREAM,9);c.fillStyle=INK;c.textAlign='center';c.font='800 44px Bric';c.fillText('GOALS',0,-88);(o.goals||[]).forEach((g,i)=>{const y=-28+i*58;c.textAlign='left';c.font='700 31px Bric';c.fillStyle=INK;c.fillText(g[0],-66,y+10);path(()=>rr(-100,y-14,24,24,5),'#fff',5);if(g[1])path(()=>{const w=c.measureText(g[0]).width;c.moveTo(-70,y);c.lineTo(-62+w*g[1],y-3)},null,7,RED)})});
 // floor
 c.fillStyle='#c98d58';c.fillRect(-100,1400,W+200,640);c.fillStyle='#b87b48';for(let i=0;i<5;i++)c.fillRect(-100,1462+i*92,W+200,7);c.fillStyle='#fff';c.fillRect(-100,1356,W+200,46);path(()=>{c.moveTo(-100,1356);c.lineTo(W+100,1356);c.moveTo(-100,1402);c.lineTo(W+100,1402)},null,7);
 // plant droops as the month goes on
 const d=o.droop||0;at(112,1350,0,1,1,()=>{for(let i=0;i<7;i++){const a=-Math.PI/2+(i-3)*(.28+d*.22)+Math.sin(o.t*1.6+i)*.02,l=190-Math.abs(i-3)*16;const x=Math.cos(a)*l,y=Math.sin(a)*l*(1-d*.35)-40;path(()=>{c.moveTo(0,-20);c.quadraticCurveTo(x*.4-22,y*.8,x,y);c.quadraticCurveTo(x*.4+26,y*.55,0,-20)},d>.6?'#a79a45':'#3e9a5b',7)}path(()=>{c.moveTo(-62,-34);c.lineTo(62,-34);c.lineTo(46,74);c.lineTo(-46,74);c.closePath()},'#f0a13a',9)});
 c.fillStyle='rgba(60,25,5,.22)';c.beginPath();c.ellipse(560,1530,470,44,0,0,TAU);c.fill()}
const CLO={tee(a){path(()=>{c.moveTo(-46,-62);c.quadraticCurveTo(0,-34,46,-62);c.lineTo(108,-22);c.lineTo(78,26);c.lineTo(56,12);c.lineTo(58,86);c.lineTo(-58,86);c.lineTo(-56,12);c.lineTo(-78,26);c.lineTo(-108,-22);c.closePath()},a,9)},
 pants(a){path(()=>{c.moveTo(-58,-92);c.lineTo(58,-92);c.lineTo(76,94);c.lineTo(16,94);c.lineTo(0,-18);c.lineTo(-16,94);c.lineTo(-76,94);c.closePath()},a,9);path(()=>{c.moveTo(-58,-68);c.lineTo(58,-68)},null,6)},
 sock(a){path(()=>{c.moveTo(-26,-64);c.lineTo(24,-64);c.lineTo(24,10);c.quadraticCurveTo(70,20,64,50);c.quadraticCurveTo(56,70,10,62);c.quadraticCurveTo(-28,56,-26,10);c.closePath()},a,9);path(()=>{c.moveTo(-26,-40);c.lineTo(24,-40);c.moveTo(-26,-20);c.lineTo(24,-20)},null,8,'#fff')},
 towel(a){path(()=>rr(-90,-60,180,120,12),a,9);path(()=>{c.moveTo(-90,28);c.lineTo(90,28);c.moveTo(-90,42);c.lineTo(90,42)},null,6,'#fff')},
 shorts(a){path(()=>{c.moveTo(-62,-44);c.lineTo(62,-44);c.lineTo(84,48);c.lineTo(12,52);c.lineTo(0,10);c.lineTo(-12,52);c.lineTo(-84,48);c.closePath()},a,9);for(const[x,y]of[[-40,0],[36,-8],[52,26],[-52,30]]){path(()=>c.arc(x,y,7,0,TAU),'#fff',0)}}};
function endcard(t,head,items,o={}){c.fillStyle=o.bg||RED;c.fillRect(0,0,W,H);c.save();c.translate(W/2,1060);c.rotate(t*.06);for(let i=0;i<8;i++){c.rotate(TAU/8);c.fillStyle='rgba(255,255,255,.09)';c.beginPath();c.moveTo(0,0);c.lineTo(-318,-1600);c.lineTo(318,-1600);c.fill()}c.restore();title(head,400,o.size||112);
 items.forEach(([name,icon],i)=>{const d=t-(.3+i*.45);if(d<0)return;const k=back(d/.3);at(mix(W+500,W/2-20,cl(k)),712+i*236,(1-cl(k))*.2,1,1,()=>{c.fillStyle='rgba(30,10,0,.35)';c.beginPath();c.roundRect(-390,-94,800,216,40);c.fill();path(()=>rr(-400,-108,800,216,40),CREAM,10);c.save();c.translate(-250,0);icon(d);c.restore();c.fillStyle=INK;let z=84;do{c.font=`800 ${z}px Bric`;z-=2}while(c.measureText(name).width>465);c.textAlign='left';c.fillText(name,-110,28)})});
 if(t>1.8){const u=back((t-1.8)/.3);tag({x:856,y:1640+(1-u)*700,s:.66,lean:-.06+Math.sin(t*5)*.02,feet:[[-50,0,0],[54,0,0]],hands:[[-150,-330-Math.abs(Math.sin(t*9))*14],[120,-170]],elb:[-1,-1],str:Math.sin(t*6)*.4,t,face:-22,eye:'happy',mouth:'open',...(o.tag||{})});const k=back((t-1.95)/.25);at(400,1420,-.02,k,k,()=>{path(()=>rr(-320,-58,640,116,58),YEL,10);c.fillStyle=INK;c.font=`800 ${CTA.length>20?43:54}px Bric`;c.textAlign='center';c.fillText(CTA,0,19)})}
 c.font='600 27px Inter';c.textAlign='center';c.fillStyle='#fff';c.fillText('Ad: we may earn commission',400,1530);c.fillText('from links on our site',400,1564)}
// words
function title(txt,y,size,o={}){c.save();c.textAlign='center';c.font=`800 ${size}px Bric`;c.lineJoin='round';const ls=txt.split('\n');ls.forEach((l,i)=>{const yy=y+i*size*1.02;c.lineWidth=size*.26;c.strokeStyle=o.edge||INK;c.strokeText(l,W/2+(o.x||0),yy);c.fillStyle=o.col||'#fff';c.fillText(l,W/2+(o.x||0),yy)});c.restore()}
function stamp(txt,t,x=250,y=400){const k=back(t/.22),r=-.07+Math.sin(t*3)*.012;if(t<0)return;at(x,y,r,k,k,()=>{c.font='800 92px Bric';const w=c.measureText(txt).width+84;c.fillStyle='rgba(29,21,18,.9)';c.beginPath();c.roundRect(-w/2+10,-62+12,w,132,26);c.fill();path(()=>rr(-w/2,-62,w,132,26),YEL,10);c.fillStyle=INK;c.textAlign='center';c.fillText(txt,0,36)})}
function say(txt,t,y=1660){if(t<0)return;const k=back(t/.2);c.save();c.font='800 62px Bric';const ls=txt.split('\n'),w=Math.max(...ls.map(l=>c.measureText(l).width))+90,h=ls.length*72+52;at(W/2-30,y,0,k,k,()=>{path(()=>rr(-w/2,-h/2,w,h,34),'#fff',10);c.fillStyle=INK;c.textAlign='center';ls.forEach((l,i)=>c.fillText(l,0,-h/2+78+i*72))});c.restore()}
