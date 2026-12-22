from diagrams import box,arr,lab,fig
def d_eclipse():
    s=box(110,8,200,40,['Something blocks a light'],'n')
    s+=arr(150,48,90,76)+arr(270,48,330,76)
    s+=box(10,76,170,64,['RAHU','blocks the Sun','vision, status, clarity'],'r')+box(240,76,170,64,['KETU','blocks the Moon','mother, ancestors, water'],'r')
    s+=arr(95,140,95,164)+arr(325,140,325,164)
    s+=box(10,164,170,64,['Wants more, doubts','fights, worries','"I see X, I think Y"'],'n')+box(240,164,170,64,['Cuts, leaves, drops','scissors, needles','"nothing in this world"'],'n')
    s+=arr(95,228,185,254)+arr(325,228,235,254)
    s+=box(60,254,300,56,['Witness mind (sakshi bhav) and a guru','Rahu sets, Ketu follows'],'g')
    return fig(320,s,'Rahu and Ketu as two eclipses, and the speaker\'s way out: witness the mind.','Diagram of Rahu and Ketu eclipses and the witness mind')
def d_loop():
    s=box(110,8,200,40,['Wants more: money, love','promotion (Rahu)'],'r')+arr(210,48,210,66)
    s+=box(110,66,200,40,['Crying and comparing','"his is more than mine"'],'n')+arr(210,106,210,124)
    s+=box(110,124,200,40,['Thing slips away','loss, cut, quarrel (Ketu)'],'r')+arr(210,164,210,182)
    s+=box(110,182,200,40,['Exhaustion','"cut it, throw it"'],'n')
    s+=arr(160,222,90,250)+arr(260,222,330,250)
    s+=box(10,250,170,70,['Let go with knowledge','"it was never mine"','10 come back'],'g')+box(240,250,170,70,['Let go with crying','"my money, mine"','the loss repeats'],'r')
    return fig(330,s,'The Rahu then Ketu loop as the speaker describes it.','Flowchart of the Rahu Ketu loop')
def d_time():
    s=''
    ev=[('5 Dec 2026','Rahu to sign 10','Ketu to sign 4','r'),('25 Jan 2027','Jupiter back','in sign 4','g'),('Jun 2027','Jupiter leaves','Saturn to sign 1','n'),('Jul 2028','Jupiter in 6','Rahu to sign 9','b')]
    for i,(d,a,b,c) in enumerate(ev):
        y=8+i*62
        s+=box(5,y,110,48,[d],c)+arr(115,y+24,140,y+24)+box(140,y,275,48,[a,b],'n')
        if i<3: s+=arr(60,y+48,60,y+62)
    return fig(260,s,'Dates as spoken in the video. The captions are noisy, so check an ephemeris.','Timeline of the transit dates')
def d_orb():
    s=box(110,8,200,40,['Ketu or Rahu enters','a sign at 29 degrees'],'b')+arr(210,48,210,66)
    s+=box(90,66,240,40,['Is your point within about 10 degrees?'],'b')
    s+=arr(130,106,80,134)+arr(290,106,330,134)+lab(95,126,'no','end')+lab(325,126,'yes','start')
    s+=box(10,134,150,64,['Little or no effect','on that point','(wait)'],'n')+box(260,134,150,64,['Effect starts','as the node','comes close'],'r')
    s+=box(10,216,400,50,['Not the same for all 18 months.','Read houses, planets joined, aspects and the dasha too.'],'g')
    return fig(276,s,'The degree rule the speaker gives for when a transit touches a natal point.','Decision tree for the degree rule')
def d_stone():
    s=box(110,8,200,40,['Ketu cat\'s eye or','Rahu gomed?'],'b')
    s+=arr(150,48,90,76)+arr(270,48,330,76)
    s+=box(10,76,170,64,['Cat\'s eye 4 to 6 ratti','sign 12 free, not in','6, 8, 12. Grey thread'],'g')+box(240,76,170,64,['Gomed 5 to 6 ratti','Ceylon, not Gaya','Blue thread'],'g')
    s+=arr(95,140,95,166)+arr(325,140,325,166)
    s+=box(10,166,170,64,['Middle finger','index if yellow','sapphire needed'],'n')+box(240,166,170,64,['Middle finger','ring finger if blue','sapphire has middle'],'n')
    s+=box(10,246,400,50,['Case specific. Get a chart check first.','Cheap "hypodite" cat\'s eye is useless, he says.'],'r')
    return fig(306,s,'Stone and thread choice as the speaker gives it. Not general advice.','Decision chart for cat\'s eye and gomed')
def d_start():
    s=box(110,8,200,36,['Which trouble?'],'b')
    items=[(['Mind quarrels,','doubt'],['Write it, say it,','forgive, witness']),(['Enemies,','court'],['Make peace, sweets,','Hanuman']),(['Stuck work,','admission'],['Start cutting and','sewing work']),(['Cuts, injuries,','half-done'],['Sharp scissors,','dog, fish, grandparents']),(['Everything','at once'],['Give to a true','stranger, no return'])]
    for i,(p,r) in enumerate(items):
        y=60+i*60
        s+=box(5,y,190,48,p,'n')+arr(195,y+24,225,y+24)+box(225,y,190,48,r,'g')
    s+=box(10,366,400,56,['A guru or a trusted elder matters more','than any stone. Section 16 has timestamps.'],'b')
    return fig(432,s,'A starting path through the remedies in this video.','Flowchart for choosing a remedy')
D=dict(eclipse=d_eclipse(),loop=d_loop(),time=d_time(),orb=d_orb(),stone=d_stone(),start=d_start())
