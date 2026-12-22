from diagrams import box,arr,lab,fig
def d_fate():
    s=box(110,8,200,52,['Fate in his model','about 12% fixed (his figure)'],'r')
    s+=arr(160,60,95,86)+arr(260,60,325,86)
    s+=box(10,86,190,60,['Cannot be deleted','face, birth sky, the 12%'],'n')+box(220,86,190,60,['Variable part','body and energy body (72%)'],'b')
    s+=arr(315,146,210,174)
    s+=box(60,174,300,56,['Thread, cloth, colour: protect','the body so it can bear it'],'g')
    s+=box(60,244,300,52,['Result: less damage, not a','perfect fix (his words)'],'n')+arr(210,230,210,244)
    return fig(306,s,'The speaker splits fate into a fixed part and a variable body part. Remedies work on the second.','Diagram of fixed and variable fate')
def d_colors():
    rows=[('Sun','orange','n'),('Moon','white','n'),('Mars','red','r'),('Mercury','green','g'),('Jupiter','yellow','n'),('Venus','off white','n'),('Saturn','black','b'),('Rahu','blue','b'),('Ketu','grey','n'),('Pluto','jet black','b')]
    s=''
    for i,(p,c,k) in enumerate(rows):
        x=5+(i%2)*208; y=8+(i//2)*50
        s+=box(x,y,100,40,[p],k)+arr(x+100,y+20,x+108,y+20)+box(x+108,y,92,40,[c],'n')
    s+=box(60,264,300,40,['Purple = red + blue (Mars + Rahu)'],'g')
    return fig(314,s,'Planet to thread colour, as he lists them at the start of the class.','Planet colour chart')
def d_body():
    s=box(110,6,200,34,['Thread goes on the body spot'],'b')
    s+=arr(100,40,100,56)+arr(320,40,320,56)
    s+=box(10,56,190,30,['Right side: houses 1 to 6'],'n')+box(220,56,190,30,['Left side: houses 8 to 11'],'n')
    L=[('1 forehead','8 left leg, toe'),('2 throat','9 left pocket, hip'),('3 ear, shoulder','10 left wrist'),('4 chest, wrist','11 left ear, shoulder'),('5 right pocket','12 hidden zone'),('6 right ankle, toe','7 waist (centre)')]
    for i,(a,b) in enumerate(L):
        y=96+i*40
        s+=box(10,y,190,32,[a],'g')+box(220,y,190,32,[b],'g')
    s+=box(30,342,360,40,['Rule he gives: 6 treats 12, 8 treats 2'],'r')
    return fig(392,s,'House to body spot, from his rough map. Side labels are noisy in the captions, so check the video.','House to body spot map')
def d_making():
    s=box(110,8,200,36,['Long cotton thread'],'n')+arr(210,44,210,58)
    s+=box(110,58,200,36,['Double it, twist tight'],'b')+arr(210,94,210,108)
    s+=box(110,108,200,36,['Double again, let it curl'],'b')+arr(210,144,210,158)
    s+=box(60,158,300,40,['Tie with a knot, no scissors on the thread'],'g')+arr(210,198,210,212)
    s+=box(60,212,300,40,['Do not trim the knot tail'],'g')+arr(210,252,210,266)
    s+=box(60,266,300,52,['Falls off: tie a new one.','Pain returns: re-tie it.'],'n')
    return fig(328,s,'How he says to make and tie a thread.','Thread making steps')
def d_stone():
    s=box(5,8,200,40,['Thread (about Rs 2)'],'b')+box(215,8,200,40,['Stone'],'r')
    s+=box(5,60,200,76,['Temporary, small fix','must check side effects','re-tie when it falls'],'n')+box(215,60,200,76,['Permanent, strongest','fixes the planet itself','changes how you see'],'n')
    s+=arr(105,136,105,158)+arr(315,136,315,158)
    s+=box(5,158,200,52,['Wrist, waist, toe','by house'],'g')+box(215,158,200,52,['Chart check first','costly'],'g')
    s+=box(60,226,300,52,['Both need body and mind together','"consciousness plus the item"'],'b')
    return fig(288,s,'Thread against stone as he compares them in section 13.','Thread versus stone')
def d_start():
    s=box(110,8,200,36,['Does anything hurt?'],'b')
    s+=arr(160,44,90,64)+arr(260,44,330,64)+lab(110,60,'no','end')+lab(310,60,'yes','start')
    s+=box(10,64,150,44,['Do nothing','body adjusts'],'g')+box(260,64,150,44,['Find the house','and the sign'],'b')
    s+=arr(335,108,335,126)
    s+=box(220,126,190,44,['Pick the planet that','suits that sign'],'b')+arr(315,170,315,188)
    s+=box(220,188,190,44,['Tie its colour on','the body spot'],'g')+arr(315,232,315,250)
    s+=box(220,250,190,52,['Check the side effect','on the other house'],'r')+arr(315,302,315,320)
    s+=box(220,320,190,52,['Side effect found: add','a second remedy'],'n')
    s+=arr(220,276,110,276)+box(10,250,100,52,['Fine: keep','the thread'],'g')
    return fig(382,s,'A starting path for choosing a thread. The cheat sheet has timestamps.','Flowchart for choosing a thread')
D=dict(fate=d_fate(),colors=d_colors(),body=d_body(),making=d_making(),stone=d_stone(),start=d_start())
