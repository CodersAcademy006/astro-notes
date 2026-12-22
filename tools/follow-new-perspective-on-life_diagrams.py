from diagrams import box,arr,lab,fig
def d_loop():
    s=box(110,8,200,40,['You put in effort'],'n')+arr(210,48,210,66)
    s+=box(90,66,240,40,['Work stalls, you feel helpless'],'r')+arr(210,106,210,124)
    s+=box(90,124,240,40,['You hand it to the supreme'],'g')+arr(210,164,210,182)
    s+=box(60,182,300,40,['New idea: "try this too"'],'b')+arr(210,222,210,240)
    s+=box(60,240,300,52,['Attention leaves, you say "I will do it"','and the cycle starts again'],'r')
    s+=box(60,310,300,52,['Speaker: keep trust fixed','through the breaks'],'g')
    return fig(372,s,'The effort and helplessness loop as the speaker describes it (section 8).','Flowchart of the effort, helplessness, idea loop')
def d_mirror():
    s=box(10,10,190,40,['Thought'],'n')+box(220,10,190,40,['Emotion'],'n')+arr(200,30,220,30)
    s+=arr(315,50,315,72)+box(110,72,200,40,['Vibration sent out'],'b')
    s+=arr(210,112,210,134)+box(60,134,300,40,['Other people and events answer'],'n')
    s+=arr(130,174,90,200)+arr(290,174,330,200)
    s+=box(10,200,190,64,['Cheerful vibration','Cheerful reply','(hall of mirrors: girl)'],'g')+box(220,200,190,64,['Sour vibration','Sour reply','(hall of mirrors: man)'],'r')
    return fig(274,s,'Thought to emotion to vibration to reply, as in the hall of mirrors story (sections 15 and 16).','Chain from thought to vibration to the reply from the world')
def d_split():
    s=box(10,10,400,40,['What happens in a life (speaker\'s figures)'],'n')
    s+='<rect x="10" y="70" width="276" height="60" rx="10" class="b"/><text x="148" y="105" text-anchor="middle">72 percent</text>'
    s+='<rect x="290" y="70" width="120" height="60" rx="10" class="r"/><text x="350" y="105" text-anchor="middle">12 percent</text>'
    s+=lab(148,150,'This life: samskaras, what the body does')+lab(350,150,'Prarabdh')
    s+=box(10,170,400,64,['Do not give the body to fights','and few new karmas get added (his view)'],'g')
    s+=box(10,250,400,40,['No source for the figures is given in the talk'],'e')
    return fig(300,s,'The 72 and 12 percent split from section 14. These are his numbers, not a measured result.','Bar showing 72 percent this life and 12 percent prarabdh')
def d_upset():
    s=box(110,8,200,40,['Trouble or anger comes'],'r')
    s+=arr(160,48,100,76)+arr(260,48,320,76)
    s+=box(10,76,180,64,['Complain, fight','predict worse'],'r')+box(230,76,180,64,['Watch, say "dafa kar"','do not give the body'],'g')
    s+=arr(100,140,100,164)+arr(320,140,320,164)
    s+=box(10,164,180,64,['Munna makes copies','more of the same'],'r')+box(230,164,180,64,['Only the 12 remains','no new copies'],'g')
    s+=box(10,246,400,52,['He says: still see a doctor if you are ill','Ease of mind is not a replacement'],'b')
    return fig(308,s,'Two ways to meet trouble, from sections 21 and 30.','Decision flow for trouble: complain versus let go')
def d_yuga():
    s=box(10,10,400,40,['Where you want from decides your level'],'b')
    rows=[(['Kali: 1 dimension','"I want, I want"'],'r'),(['Dvapar: 2','give and take'],'n'),(['Treta: 3','heart level'],'g'),(['Satya: 4','beyond the heart, third eye'],'g')]
    y=70
    for t,c in rows:
        s+=box(10,y,400,48,t,c); y+=60
    s+=lab(210,y+14,'His own framework, loosely tied to chakras and an atom picture')
    return fig(y+26,s,'The four yugas as levels, in the speaker\'s reading (section 33).','Four levels of yuga from one to four dimensions')
D=dict(loop=d_loop(),mirror=d_mirror(),split=d_split(),upset=d_upset(),yuga=d_yuga())
