import sys; sys.path.insert(0,'/home/user/render')
from lib import *
a=sys.argv; WHICH=a[1].split(','); SC=float(a[2]); SAM=int(a[3])
def studio(wall,amb,look,loc,lens,p=900,st=.4):
    reset(); world(amb,st); sweep(wall,7)
    area((-5,-7,8),look,p,4,'#fff3e2'); area((7,-5,4),look,p*.35,4,'#dbe8ff'); area((0,4,8),look,p*.4,3); cam(loc,look,lens)
def chase():
    studio('#1c2f86','#5f7fe0',(.3,0,2.3),(.3,-12.5,3.2),47,1100,.6)
    rd=mat('#e4572e',.3,coat=.8); wh=mat('#fff6ea',.35,coat=.5); br=mat('#d9a548',.25,.95); dk=mat('#26304a',.4,coat=.5); sh=mat('#2f9a78',.7); sk=mat(SKIN,.5,sss=.15); go=mat('#ffd24a',.3,emit=7); fl=mat('#ff7a1a',.4,emit=1.2)
    e=empty((-1.7,0,1.9)); e.rotation_euler=(0,-.2,0)
    lathe([(0,-1.9),(.42,-1.85),(.62,-1.2),(.68,-.2),(.6,.8),(.36,1.6),(.1,2.05),(0,2.1)],(0,0,0),rd,e,(0,math.pi/2,0))
    tor(.685,.05,(-.3,0,0),wh,e,(0,math.pi/2,0)); tor(.6,.05,(.85,0,0),wh,e,(0,math.pi/2,0)); cyl(.4,.3,(-1.95,0,0),br,e,(0,math.pi/2,0),.04)
    lathe([(0,0),(.3,-.1),(.26,-.6),(.1,-1.2),(0,-1.45)],(-2.05,0,0),fl,e,(0,math.pi/2,0))
    for q in(.5,2.6,-1.57):
        y,z=math.cos(q),math.sin(q); box((.75,.07 if abs(y)<.5 else .75,.75 if abs(y)<.5 else .07),(-1.6,y*.85,z*.75),wh,e,.03)
    k,h,hm=twin(e,(-.1,0,1.15),'#2f9a78','#5a3420',.95)
    h.rotation_euler=(0,0,1.05)
    rod((.12,-.3,1.25),(.85,-.45,1.55),.1,sh,e); rod((.85,-.45,1.55),(1.45,-.45,1.85),.085,sk,e); sph(.13,(1.52,-.45,1.89),sk,e)
    rod((-.1,-.4,.75),(.45,-.66,.35),.14,dk,e); sph(.16,(.55,-.68,.25),br,e,(1.3,.8,.8))
    p=Vector((3.1,-.4,3.75)); sph(.24,p,mat('#fffbe0',.2,emit=5)); d=Vector((-1,.03,-.2)).normalized()
    for i in range(10): sph(.17*(1-i/11),p+d*(.26+i*.17),mat('#ffd24a',.3,emit=1.5*(1-i/11)+.6))
    l=D.lights.new('p','POINT'); l.energy=420; l.color=(1,.82,.4); l.shadow_soft_size=.3; q=D.objects.new('p',l); q.location=p+Vector((-.2,-.6,.1)); C.collection.objects.link(q)
    random.seed(3)
    for i in range(38): sph(random.uniform(.02,.05),(random.uniform(-6,7),random.uniform(3,5),random.uniform(1.4,7)),mat('#ffffff',.4,emit=5))
def bolts():
    studio('#31408f','#6f86dc',(0,0,1.35),(-1.0,-11.5,5.2),47,950,.5)
    cr=mat('#fff3dc',.3,coat=.7); rd=mat('#e4572e',.3,coat=.7); wn=mat('#7fc4ff',.15,emit=.8,coat=1); dk=mat('#26304a',.4,coat=.4); go=mat('#ffc21a',.35,emit=.9); rl=mat('#c3ccdc',.25,.95); wd=mat('#7a4a2a',.6)
    for y in(-.5,.5): rod((-7,y,.2),(7,y,.2),.05,rl)
    for i in range(23): box((.24,1.6,.1),(-6.6+i*.6,0,.1),wd,None,.03)
    for i,X in enumerate((-2.45,-.82,.82,2.45)):
        m=rd if i==3 else cr; box((1.5,1.0,1.0),(X,0,1.0),m,None,.14); box((1.3,.85,.12),(X,0,1.55),rd if i<3 else cr,None,.05)
        for j in(-.42,0,.42): box((.28,.04,.36),(X+j,-.505,1.1),wn,None,.03)
        for j in(-.45,.45):
            for y in(-.45,.45): cyl(.22,.12,(X+j,y,.4),dk,None,(math.pi/2,0,0),.03); cyl(.09,.14,(X+j,y,.4),rl,None,(math.pi/2,0,0),.01)
        if i<3: rod((X+.7,0,.65),(X+.95,0,.65),.06,dk)
    sph(.14,(3.28,-.0,.95),mat('#fff3b0',.2,emit=9))
    for X,s in((-3.35,1),(3.3,-1)):
        P=[(X-.55*s,4.7),(X+.2*s,3.55),(X-.2*s,3.45),(X+.42*s,2.45),(X-.02*s,2.4),(X+.0*s,1.5)]; n=[.34,.27,.27,.2,.2,.02]
        V=[(p+w*.8,-.12,z) for (p,z),w in zip(P,n)]+[(p-w*.8,-.12,z) for (p,z),w in reversed(list(zip(P,n)))]; N=len(V); V2=[(x,.12,z) for x,y,z in V]
        me=D.meshes.new('b'); F=[]
        k=len(P)
        for i in range(k-1): a1,b1=i,i+1; c1,d1=N-1-i,N-2-i; F+= [(a1,b1,d1,c1),(a1+N,c1+N,d1+N,b1+N)]
        F+=[(i,(i+1)%N+N,(i+1)%N) for i in range(N)]+[(i,i+N,(i+1)%N+N) for i in range(N)]
        me.from_pydata(V+V2,[],F); o=D.objects.new('b',me); C.collection.objects.link(o); o.data.materials.append(go)
        l=D.lights.new('p','POINT'); l.energy=260; l.color=(1,.8,.35); l.shadow_soft_size=.3; q=D.objects.new('p',l); q.location=(X,-1.1,2.2); C.collection.objects.link(q)
def lclock():
    studio('#5a2350','#c07ab0',(0,0,1.95),(0,-11.0,2.9),47,900,.5)
    gl=mat('#ffffff',.02,trans=1); gl.node_tree.nodes['Principled BSDF'].inputs['IOR'].default_value=1.06; br=mat('#d9a548',.22,.95); mi=mat('#f4f9ff',.03,1); wd=mat('#6a3a22',.45,coat=.5)
    def ck(X,s,ph,lean=0):
        e=empty((X,0,0)); e.scale=(s,)*3
        cyl(.98,.22,(0,0,.11),wd,e,(0,0,0),.06); cyl(.8,.2,(0,0,.32),br,e,(0,0,0),.05); cyl(.66,.05,(0,0,.45),mi,e); cyl(.7,2.6,(0,0,1.76),gl,e,(0,0,0),.01)
        cyl(.66,.05,(0,0,3.05),mi,e); cyl(.8,.2,(0,0,3.18),br,e,(0,0,0),.05); sph(.17,(0,0,3.4),br,e)
        for q in range(3): t=q*2*math.pi/3+.5; rod((.78*math.cos(t),.78*math.sin(t),.35),(.78*math.cos(t),.78*math.sin(t),3.15),.045,br,e)
        z=.6+2.3*ph; sph(.15,(0,0,z),mat('#ffe88a',.2,emit=5),e)
        for i in range(9): sph(.11*(1-i/10),(0,0,z-.2-i*.13),mat('#ffd24a',.3,emit=1.4*(1-i/10)+.4),e)
        l=D.lights.new('p','POINT'); l.energy=120*s; l.color=(1,.8,.4); l.shadow_soft_size=.2; q=D.objects.new('p',l); q.location=(X,-.5*s,z*s); C.collection.objects.link(q)
    ck(-1.45,1.12,.72); ck(1.75,.86,.9)
for w in WHICH: globals()[w](); render(f'/home/user/render/o_{w}.png',int(1200*SC),int(900*SC),SAM)
