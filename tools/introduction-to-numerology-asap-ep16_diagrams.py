from diagrams import box,arr,lab,fig
def d_map():
    s=box(110,8,200,36,['Date of birth or name total'],'b')
    pl=[('1','Sun','authority'),('2','Moon','emotion'),('3','Jupiter','guru'),('4','Rahu','illusion'),('5','Mercury','friend'),('6','Venus','pleasure'),('7','Ketu','follower'),('8','Saturn','struggle'),('9','Mars','commander')]
    for i,(n,p,m) in enumerate(pl):
        x=5+(i%5)*83; y=70+(i//5)*84
        s+=arr(210,44,x+38,y)if False else ''
        s+=box(x,y,78,72,[n,p,m],'g' if n in '1356' else 'n')
    s+=box(5+4*83,154,78,72,['10','Pluto','end'],'r')
    s+=lab(210,60,'Each number is a planet; green = his four "best" numbers')
    return fig(240,s,'Number to planet map used in the class. Green marks the four numbers he calls best (1, 3, 5, 6).','Grid of numbers 1 to 10 with their planets')
def d_check():
    s=box(110,8,200,40,['Judge a planet'],'b')+arr(210,48,210,66)
    s+=box(60,66,300,40,['First read its helper planet','(Mercury via Moon, Venus via Jupiter)'],'n')+arr(210,106,210,124)
    s+=box(60,124,300,40,['Is the helper strong and calm?'],'b')
    s+=arr(150,164,100,190)+arr(270,164,320,190)
    s+=box(10,190,190,56,['Yes','planet result is held down','or softened'],'g')+box(220,190,190,56,['No','planet shows its full','result'],'r')
    s+=arr(210,246,210,266)+box(30,266,360,44,['Then check the chart: it always has the last word'],'b')
    return fig(320,s,'The check-the-helper rule that explains why the number order is shuffled.','Flowchart of checking a helper planet before judging a planet')
def d_name():
    s=box(110,8,200,36,['Name: MONA'],'b')+arr(210,44,210,62)
    s+=box(60,62,300,40,['M=4  O=7  N=5  A=1  total 17 = 8'],'n')+arr(210,102,210,120)
    s+=box(60,120,300,40,['8 is Saturn: struggle'],'r')+arr(210,160,210,178)
    s+=box(60,178,300,40,['Add one A: MONAA = 18 = 9 (Mars)'],'g')+arr(210,218,210,236)
    s+=box(30,236,360,56,['Born on 1st: 1 with 8 clashes, 1 with 9 is friendly','Chart and dashas still run'],'b')
    return fig(302,s,'The Mona example: change the spelling, change the name total.','Flowchart of the Mona name number example')
def d_house():
    s=box(110,8,200,36,['House number D 1804'],'b')+arr(210,44,210,62)
    s+=box(40,62,340,40,['D=4, 1804 = 13 = 4, total 8 (Saturn)'],'n')+arr(210,102,210,120)
    s+=box(40,120,340,40,['Is 8 bad in your chart?'],'b')
    s+=arr(130,160,95,184)+arr(290,160,325,184)
    s+=box(10,184,190,56,['No','keep it, 8 can be good','if Jupiter aspects'],'g')+box(220,184,190,56,['Yes','add a dash in the middle','toward 9'],'r')
    s+=arr(315,240,315,262)+box(220,262,190,44,['Dot adds 1, oblique counts 1'],'n')
    return fig(316,s,'Reading and adjusting a house number (the speaker\'s own method).','Flowchart for reading a house number')
D=dict(map=d_map(),check=d_check(),name=d_name(),house=d_house())
