# 30 Dec 21:31: today's lists on the evening run's category pages, and plain English in their short answers.
import json, re, os
t=open('today-lists.mjs').read()
ext={"microwave":"microwave-deals-uk","pressure washer":"pressure-washer-deals-uk","exercise bike":"exercise-bike-deals-uk","gaming chair":"gaming-chair-deals-uk","office chair":"office-chair-deals-uk","washing machine":"washing-machine-deals-uk","fridge freezer":"fridge-freezer-deals-uk"}
for lab,slug in ext.items():
    m=re.search(r'^  \["%s", .*?(\[")'%re.escape(lab),t,re.M); assert m and os.path.exists(f'content/posts/guide-{slug}.json'),lab
    if slug not in t[m.start():t.index('\n',m.start())]: t=t[:m.start(1)]+'["'+slug+'", "'+t[m.end(1):]
new=[("tumble dryer",r"tumble dryer","ball|sheet|vent hose|stack|cover",100,"tumble-dryer-deals-uk"),
("dishwasher",r"\\bdishwasher\\b","safe|proof|tablet|cleaner|capsul|pods|detergent|salt",100,"dishwasher-deals-uk"),
("food processor",r"food processor","blade|disc|lid|baby food|bowl for",20,"food-processor-deals-uk"),
("coffee grinder",r"coffee grinder|burr grinder","coffee machine|espresso machine|brush",15,"coffee-grinder-deals-uk"),
("multi cooker",r"multi.?cooker|pressure cooker|slow cooker","book|liner|lid|seal",20,"multi-cooker-deals-uk"),
("ice cream maker",r"ice cream (maker|&)|creami|gelato","scoop|book|tub|pint|cup",40,"ice-cream-maker-deals-uk"),
("sewing machine",r"sewing machine","thread|kit|toy|case|table",40,"sewing-machine-deals-uk"),
("oil filled radiator",r"oil.filled radiator","cover|valve",25,"oil-filled-radiator-deals-uk"),
("record player",r"record player|turntable","toy|brush|stylus|microwave|cleaning",35,"record-player-deals-uk"),
("video doorbell",r"doorbell","mount|battery pack|plate|cover|chime for|wireless doorbell kit",25,"video-doorbell-deals-uk"),
("smart plug",r"smart plug","strip|bulb",8,"smart-plug-deals-uk"),
("gaming mouse",r"gaming mouse","mat|\\bpad\\b|bungee",12,"gaming-mouse-deals-uk"),
("dumbbell",r"dumbbell","rack|stand|glove|bench",10,"dumbbells-deals-uk"),
("external hard drive",r"(external|portable) (hard drive|hdd|ssd|solid)","case|cable|enclosure",30,"external-hard-drive-deals-uk"),
("graphics card",r"graphics card","laptop|gaming pc|desktop|holder|bracket|cable",100,"graphics-card-deals-uk"),
("baby monitor",r"baby monitor","mount|holder|shelf|cover",20,"baby-monitor-deals-uk"),
("bathroom scale",r"bathroom scale|smart scale|body.{0,20}scale","kitchen|luggage|food",10,"bathroom-scales-deals-uk"),
("beard trimmer",r"beard trimmer|beard .{0,20}trimmer","oil|comb|blade refill",12,"beard-trimmer-deals-uk"),
("IPL hair removal",r"\\bipl\\b","goggles|glasses|gel",40,"ipl-hair-removal-deals-uk"),
("stand mixer","","",0,"")]
add=''.join('  ["%s", "%s", "%s", %d, ["%s"]],\n'%x for x in new if x[4] and ('["'+x[0]+'",') not in t and os.path.exists(f'content/posts/guide-{x[4]}.json'))
i=t.index('  ["iron", '); t=t[:i]+add+t[i:]; open('today-lists.mjs','w').write(t); print(add.count('\n'),'lists added')
low={s:lab for lab,s in ext.items()}; low.update({x[4]:x[0] for x in new if x[4]}); low['stand-mixer-deals-uk']='stand mixer'
n=0
for s,lab in low.items():
    p=f'content/posts/guide-{s}.json'; r=open(p).read(); r2=re.sub(r'the cheapest [^{}"]{3,40}? product on Amazon UK today is',f'the cheapest {lab} we track on Amazon UK today is',r)
    r2=re.sub(r"What's the cheapest [^\"?]{3,40}? in the UK today\?",f"What's the cheapest {lab} in the UK today?",r2)
    if r2!=r: json.loads(r2); open(p,'w').write(r2); n+=1
print(n,'short answers')
