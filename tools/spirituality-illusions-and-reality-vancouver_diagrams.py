from diagrams import box,arr,lab,fig
def d_hypno():
    s=box(110,8,200,40,['I want a lottery','(a shortcut in life)'],'b')+arr(210,48,210,64)
    s+=box(60,64,300,40,['Unknown power exists','so I try to please God'],'n')+arr(210,104,210,120)
    s+=box(60,120,300,40,['Names, rounds, rituals, bribes','at a popular place'],'r')+arr(210,160,210,176)
    s+=box(60,176,300,40,['Nothing changes','Story: "your sins are many"'],'r')+arr(210,216,210,232)
    s+=box(60,232,300,40,['More ritual at MY place','the loop repeats for years'],'r')
    s+=arr(160,272,100,300)+arr(260,272,320,300)
    s+=box(10,300,190,52,['Speaker\'s exit:','observe, forgive, learn','how the cosmos works'],'g')+box(220,300,190,52,['Stay in the loop','"lottery" never lands'],'r')
    return fig(362,s,'The speaker\'s chain for how a wish for a shortcut turns into a loop of ritual. The chain is his opinion.','Flowchart of the hypnosis loop and the exit he proposes')
def d_forgive():
    s=box(110,8,200,40,['You were wronged or','you wronged someone'],'n')+arr(210,48,210,64)
    s+=box(60,64,300,40,['It stays registered as energy','in both minds, and never fades alone'],'r')+arr(210,104,210,120)
    s+=box(60,120,300,40,['Ask forgiveness from the PERSON','not only from the cosmos'],'b')
    s+=arr(160,160,100,190)+arr(260,160,320,190)
    s+=box(10,190,190,64,['They forgive from the heart','it washes off that second','(his claim)'],'g')+box(220,190,190,64,['Only "God forgive me"','he says: carry on','nothing washed'],'r')
    s+=arr(105,254,105,276)
    s+=box(10,276,190,52,['Harder: forgive them','hardest: forgive yourself'],'b')
    return fig(338,s,'How he says sin washes: observation and real forgiveness, not ritual.','Flowchart of forgiveness washing a sin')
def d_pipe():
    s='<path d="M20,70 C120,70 140,150 210,150 C290,150 310,70 400,70" class="ln" stroke-width="14" fill="none" opacity="0.35"/>'
    s+=lab(210,26,'FATE: a fixed rubber pipe (his "12 percent")')
    s+=box(10,190,190,76,['Push against it','it stretches, then','bounces back and throws','you: "God punished me"'],'r')+box(220,190,190,76,['Turn with it','"Come to terms"','it takes you where','you must go'],'g')
    s+=arr(105,266,105,288)+arr(315,266,315,288)
    s+=box(10,288,190,52,['Energy drained by','fighting 4 places'],'r')+box(220,288,190,52,['Energy gathers, and','"jugaad" happens'],'g')
    return fig(350,s,'His central image: fate is a pipe you can bend with, not break out of.','Diagram of fighting versus accepting fate')
def d_bodies():
    s=box(10,8,190,40,['PHYSICAL BODY'],'n')+box(220,8,190,40,['ENERGY BODY (soul)'],'b')
    s+=arr(105,48,105,66)+arr(315,48,315,66)
    s+=box(10,66,190,64,['Needs things','car, house, medicine','Work and doctors'],'g')+box(220,66,190,64,['Needs peace, love, joy','the power to enjoy','Prayer, forgiving, a guide'],'g')
    s+=arr(105,130,105,150)+arr(315,130,315,150)
    s+=box(10,150,190,64,['Fate\'s pipe decides','what arrives','God does not hand it out'],'n')+box(220,150,190,64,['God works here,','in his teaching:','gives the ability to enjoy'],'n')
    s+=box(60,230,300,40,['Ask the right "doctor" for each','tyre fitter for the tyre'],'b')
    return fig(280,s,'The talk splits life into two bodies. What he says God does and does not do follows from this split.','Two column diagram of physical body and energy body')
def d_karela():
    s=box(110,8,200,40,['Your life plate (quota)'],'b')+box(110,56,200,40,['Bitter karela + sweet paneer'],'n')
    s+=arr(160,96,100,126)+arr(260,96,320,126)
    s+=box(10,126,190,64,['Eat karela FIRST','struggle in early life','then paneer'],'g')+box(220,126,190,64,['Eat paneer FIRST','honeymoon, ease early','karela still waits'],'r')
    s+=arr(105,190,105,212)+arr(315,190,315,212)
    s+=box(10,212,190,64,['Later life easier','e.g. he cites a leader','who sold tea first'],'g')+box(220,212,190,64,['Later life harder','e.g. dreamy marriage','then years of fights'],'r')
    s+=box(60,292,300,52,['With knowledge you even enjoy','the karela (like with paratha)'],'b')
    return fig(354,s,'His quota story. It is a teaching story, not a rule that fits everyone.','Diagram of eating bitter first or sweet first')
def d_ask():
    s=box(110,8,200,40,['What do you want?'],'b')
    s+=arr(160,48,100,76)+arr(260,48,320,76)
    s+=box(10,76,190,64,['A THING','house, job, money, car'],'n')+box(220,76,190,64,['A FEELING','peace, love, calm'],'n')
    s+=arr(105,140,105,162)+arr(315,140,315,162)
    s+=box(10,162,190,64,['Effort in the body','skill, a teacher,','a doctor if it is illness'],'g')+box(220,162,190,64,['Inner work + a deity','or guru who suits you','forgive, observe, thank'],'g')
    s+=box(60,244,300,52,['Do not ask God for what He can','take back (his rule)'],'r')
    return fig(306,s,'What to ask whom, as he divides it. A doctor is for illness, effort is for things.','Decision diagram: things versus feelings')
def d_guru():
    s=''
    steps=[(['Learn that','you do not know'],'n'),(['A guide who fits','your readiness appears'],'b'),(['You are tested','and humbled'],'r'),(['A sharper student','a tougher teacher'],'b'),(['Bow with real','acceptance'],'g')]
    y=8
    for i,(t,c) in enumerate(steps):
        s+=box(80,y,260,48,t,c)
        if i<4: s+=arr(210,y+48,210,y+62)
        y+=62
    return fig(y,s,'His picture of how a student meets a series of gurus. Read it with the caution given in section 29.','Staircase of guru and disciple stages')
D=dict(hypno=d_hypno(),forgive=d_forgive(),pipe=d_pipe(),bodies=d_bodies(),karela=d_karela(),ask=d_ask(),guru=d_guru())
