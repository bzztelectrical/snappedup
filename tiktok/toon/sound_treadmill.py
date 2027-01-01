from sfx import *
setup(15.0,0)
# day 1 sprint
music(0,2.5,1.16,.62)
for i in range(18): add(.05+i*.1379,thud(105,.09,.25),.24)
x=R.standard_normal(int(2.5*SR)); add(0,(lp(x,420)-lp(x,120))*.35)
for i in range(4): add(.25+i*.55,voice(330,250,.16,(700,1300)),.13)
# day 4 stroll
add(2.42,whoosh(),.55); music(2.5,2.4,.8,.5,3.0,stop=.35)
for i in range(4): add(2.75+i*.667,thud(80,.13,.2),.26)
for q in (3.62,3.78,4.02,4.18,4.34): add(q,crunch(),.55)
# day 9, one sock
add(4.82,whoosh(),.5)
for i in range(5): t=tt(.03); add(5.0+i*.5,np.sin(2*np.pi*(1500 if i%2 else 1150)*t)*np.exp(-t/.006),.16)
add(5.95,boing(),.42); add(6.36,voice(210,300,.17),.3); add(6.56,voice(300,215,.3),.3)
# day 30, laundry avalanche
add(7.22,whoosh(),.6)
for i in range(16): add(7.3+i*.085+.26,flump(95+R.integers(0,70)),.5+.02*i)
add(9.05,pop(300),.55); add(9.06,boing(210,.4),.3); add(9.66,slurp(),.6); add(10.14,voice(330,210,.34,(750,1250)),.34)
# advice
add(10.42,whoosh(),.6); music(10.5,3.5,1,.62,0)
for i,q in enumerate((10.85,11.35,11.85)): add(q+.1,pop(330+i*90),.6); add(q-.05,whoosh(.18),.35)
add(12.4,boing(260,.35),.35); add(12.55,pop(620),.4)
# next January
add(13.92,whoosh(),.6); music(14,1.0,1.16,.62,2.9*1.0)
for i in range(7): add(14.03+i*.1379,thud(105,.09,.25),.24)
save(sys.argv[1])
