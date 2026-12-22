from diagrams import box,arr,lab,fig
def d_garden():
    s=box(110,8,200,40,['The gardener (cosmos)','gives only water and breath'],'b')
    s+=arr(150,48,90,76)+arr(270,48,330,76)
    s+=box(10,76,180,54,['Rose','blooms by its own nature'],'g')+box(230,76,180,54,['Cactus','prays for fragrance,','nothing changes'],'r')
    s+=arr(100,130,100,152)+arr(320,130,320,152)
    s+=box(10,152,180,52,['Grace is free','no rules to earn it'],'g')+box(230,152,180,52,['Rules and bargaining','dilute it (his view)'],'r')
    return fig(214,s,'The speaker\'s gardener image: grace is given freely, and rules and bargaining get in the way.','Gardener, rose and cactus diagram')
def d_loop():
    s=box(110,8,200,44,['Hold a problem in mind','worry, replay, complain'],'r')+arr(210,52,210,70)
    s+=box(110,70,200,44,['"Particle": it grows','and keeps manifesting'],'r')+arr(210,114,210,132)
    s+=box(110,132,200,44,['Repeating loop','same trouble returns'],'r')+arr(210,176,210,194)
    s+=box(60,194,300,44,['Let go, be blank in the present','(his advice)'],'b')+arr(210,238,210,256)
    s+=box(60,256,300,48,['"Wave": it dissipates','the loop breaks, a way opens'],'g')
    return fig(314,s,'The speaker\'s particle and wave metaphor for holding and releasing a thought. An analogy, not physics.','Flow from holding a problem to letting go')
def d_give():
    s=box(110,8,200,40,['You help without','being asked'],'n')+arr(210,48,210,66)
    s+=box(60,66,300,44,['His claim: the other\'s sorrow','transfers to the giver'],'r')+arr(210,110,210,128)
    s+=box(60,128,300,44,['His fix: give secretly','and only when asked'],'b')+arr(210,172,210,190)
    s+=box(60,190,300,50,['No open transaction,','no boast, no posting about it'],'g')
    return fig(250,s,'Giving as an energy transaction, as the speaker describes it. His opinion, not endorsed.','Flow of help, transfer and secret giving')
def d_bundle():
    st=[(['1. List every worry','and accept it'],'n'),(['2. Tie them in a','mental bundle'],'n'),(['3. Throw it away','say it aloud'],'b'),(['4. Tell your mind:','"I threw it"'],'b'),(['5. When it returns,','mind recalls it, fades'],'g')]
    s=''
    for i,(l,c) in enumerate(st):
        y=8+i*62
        s+=box(80,y,260,46,l,c)
        if i<4: s+=arr(210,y+46,210,y+62)
    s+=box(80,324,260,46,['Home: yellow box in','south-south-west'],'n')+arr(210,302,210,324)
    return fig(380,s,'The bundle exercise and its home version.','Steps of the bundle exercise')
def d_path():
    s=box(110,8,200,36,['Your problem'],'b')
    items=[(['Old grudge or','repeating loop'],['Be blank in the','present, forgive or erase']),(['Worry keeps','returning'],['Bundle exercise,','yellow box']),(['Someone drains','your energy'],['Accept it, do not','feed it attention']),(['Asked for help'],['Give, you choose','how much']),(['Fear of evil eye'],['Strengthen your','own aura (his view)'])]
    for i,(p,r) in enumerate(items):
        y=60+i*60
        s+=box(5,y,190,48,p,'n')+arr(195,y+24,225,y+24)+box(225,y,190,48,r,'g')
    return fig(366,s,'A quick map from a trouble to the practice the speaker gives for it. Section 12 has the full list.','Map from problem to practice')
D={'garden':d_garden(),'loop':d_loop(),'give':d_give(),'bundle':d_bundle(),'path':d_path()}
