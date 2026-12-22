from diagrams import box,arr,lab,fig
def d_key():
    names=[('1','Sun','leader'),('2','Moon','feeling'),('3','Jupiter','teacher'),('4','Rahu','solutions'),('5','Mercury','talk'),('6','Venus','luxury'),('7','Ketu','follower'),('8','Saturn','justice'),('9','Mars','commander')]
    s=''
    for i,(n,p,k) in enumerate(names):
        x=5+(i%3)*138; y=8+(i//3)*76
        s+=box(x,y,132,66,[n+'  '+p,k],'b' if i%2==0 else 'n')
    s+=box(5,240,410,46,['0 or 10 = Pluto: multiplies, exploits or explodes'],'r')
    return fig(296,s,'Number to planet key used in this class.','Nine numbers and their planets')
def d_pairs():
    s=box(5,8,200,40,['Friendly pairs'],'g')+box(215,8,200,40,['Hard pairs'],'r')
    g=[['1 and 3','3 steadies 1 and 9'],['2 and 7','7 backs 2 strongly'],['5 and most','5 friendly, bad only for 9']]
    r=[['1 and 8','8 can destroy 1'],['2 and 9','9 dominates 2'],['3 and 6','purity vs pleasure']]
    for i in range(3):
        y=60+i*64
        s+=box(5,y,200,54,g[i],'n')+box(215,y,200,54,r[i],'n')
    s+=box(5,258,410,46,['Fix: put a friend number between two enemies'],'b')
    return fig(314,s,'Pairs the speaker stresses. A rough guide only.','Friendly and hard number pairs')
def d_journey():
    s=box(80,8,260,40,['Birth date gives two numbers'],'b')+arr(130,48,90,70)+arr(290,48,330,70)
    s+=box(10,70,170,56,['Start number','(day reduced)'],'n')+box(240,70,170,56,['Total number','(whole date)'],'n')
    s+=arr(95,126,95,148)+arr(325,126,325,148)
    s+=box(10,148,170,56,['Early life','how you begin'],'g')+box(240,148,170,56,['Later life','where you end up'],'g')
    s+=box(10,222,400,70,['Example 15 June 1978: start 6, total 1','Fun and spending first, then duty and leading','8 as start: bitter first, sweet later'],'n')
    return fig(302,s,'Start and total numbers read as an early and a later phase.','Start and total number journey')
def d_fix():
    s=box(60,8,300,40,['Which number is missing or hostile?'],'b')+arr(210,48,210,66)
    s+=box(20,66,380,40,['Pick a friend of your start and total'],'n')+arr(210,106,210,124)
    items=[(['Phone','ending, total'],5),(['House','dash or dot'],110),(['Car, bike','plate dot'],215),(['Name','spelling'],320)]
    for t,x in items:
        s+=box(x-0,124,98,56,t,'g')
    s+=box(30,200,360,60,['Never repeat digits (888, 111, 222)','Zeros wake Pluto: keep them few'],'r')
    s+=arr(210,180,210,200)
    return fig(270,s,'Where the class says to add a friendly number.','Flowchart of where to add a friendly number')
def d_phone():
    rows=[('1','short, to the point'),('2','cannot end the call'),('3','long lecture'),('4','gives a solution'),('5','friendly, defers'),('6','shopping, fashion'),('7','no conclusion'),('9','you ask, they help')]
    s=''
    for i,(n,t) in enumerate(rows):
        x=5+(i%2)*208; y=8+(i//2)*58
        s+=box(x,y,202,50,['Ending '+n,t],'n')
    s+=box(5,248,410,46,['No conclusion? add a 1, 2 or 3 to the number'],'b')
    return fig(304,s,'Call style by ending number, as the speaker describes it.','Phone ending number and call style')
D=dict(key=d_key(),pairs=d_pairs(),journey=d_journey(),fix=d_fix(),phone=d_phone())
