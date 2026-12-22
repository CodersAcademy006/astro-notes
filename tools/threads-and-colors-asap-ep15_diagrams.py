from diagrams import box,arr,lab,fig
def d_light():
    s=box(110,8,200,40,['Sunlight (white)'],'b')+arr(210,48,210,66)
    s+=box(90,66,240,40,['Prism: 7 colours = 7 planets'],'n')+arr(210,106,210,124)
    s+=box(60,124,300,40,['Each colour lands on one body portal','(chakra) and its planet'],'n')+arr(210,164,210,182)
    s+=box(10,182,190,52,['Ray reaches portal','solution (idea) arrives'],'g')+box(220,182,190,52,['Ray stuck at a portal','problem stays unsolved'],'r')
    s+=arr(105,234,105,256)+arr(315,234,315,256)
    s+=box(10,256,190,52,['Witness mind on','kundalini awake'],'g')+box(220,256,190,52,['Correct with colour,','thread, stone, charity'],'b')
    return fig(318,s,'The speaker\'s model: sunlight splits into seven colours that map to portals. A stuck ray is the problem, and colour is the correction.','Flow from sunlight to colour correction')
def d_choose():
    s=box(110,8,200,40,['Pain or problem area'],'n')+arr(210,48,210,66)
    s+=box(60,66,300,40,['Map body part to house','head 1, chest 4, legs 11, 12'],'n')+arr(210,106,210,124)
    s+=box(60,124,300,40,['Find the bad planet, sign','and its degree'],'n')+arr(210,164,210,182)
    s+=box(60,182,300,40,['Pick the planet that fights it','Sun: Saturn or Rahu, Mars: blue or yellow'],'b')+arr(210,222,210,240)
    s+=box(60,240,300,40,['Check: is that colour avoid-listed?','Not in 6th, not in the 4th for red'],'r')+arr(210,280,210,298)
    s+=box(60,298,300,40,['Tie on the matching body part','Judge only the relief felt'],'g')+arr(210,338,210,356)
    s+=box(60,356,300,40,['Too strong or side effect?','Make the shade lighter'],'n')
    return fig(406,s,'How the speaker picks a thread in this class. Sections 4, 6 and 7 hold the cases.','Flowchart for choosing a thread colour')
def d_rarity():
    rows=[('Blue, Rahu','most used','g'),('Red, Mars','second','g'),('Yellow, Jupiter','third','g'),('Green, Mercury','not in the 6th','b'),('Brown, Ketu','rare','r'),('White, Moon','rarest of rare','r')]
    s=''
    for i,(a,b,c) in enumerate(rows):
        y=8+i*58
        s+=box(5,y,200,46,[a],c)+arr(205,y+23,225,y+23)+box(225,y,190,46,[b],'n')
    return fig(362,s,'How often the speaker reaches for each thread colour, and the care it needs.','Thread colours ranked by frequency of use')
def d_exam():
    s=box(110,8,200,40,['Exam, interview or court day'],'b')
    s+=arr(160,48,85,76)+arr(260,48,335,76)
    s+=box(5,76,160,52,['Wear remedy colour','or carry cloth'],'g')+box(255,76,160,52,['Skip bad-colour','stationery and dress'],'r')
    s+=arr(85,128,85,152)+arr(335,128,335,152)
    s+=box(5,152,160,64,['5th house: cloth in','right pocket, mirror','in bag'],'g')+box(255,152,160,64,['Rahu 9: no tea, coffee','Moon 1, 8: no white','food or drink'],'r')
    s+=arr(210,216,210,240)
    s+=box(60,240,300,52,['Interview: back to south wall','Court (6th): yellow and blue, no red'],'b')
    return fig(302,s,'The one-day setup the speaker gives for papers, interviews and court dates (sections 16 and 17).','Flowchart of exam day, interview and court day rules')
def d_zones():
    rows=[('North-east small','blue curtain, white or grey','g'),('North too big','green plants, green or off-white pots','g'),('South-west low','yellow wall, grey if bathroom','g'),('Shaft in south-west','fill and make it yellow','b'),('Anywhere','avoid red','r')]
    s=''
    for i,(a,b,c) in enumerate(rows):
        y=8+i*62
        s+=box(5,y,170,50,[a],'n')+arr(175,y+25,195,y+25)+box(195,y,220,50,b.split(', ',1) if ', ' in b else [b],c)
    return fig(322,s,'Colour moves used to correct a zone that is too small or too big (section 20).','Table of house zone problems and colour fixes')
D=dict(light=d_light(),choose=d_choose(),rarity=d_rarity(),exam=d_exam(),zones=d_zones())
