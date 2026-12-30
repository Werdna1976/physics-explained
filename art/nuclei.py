import sys; sys.path.insert(0,'/home/user/render')
from lib import *
a=sys.argv; WHICH=a[1].split(','); SC=float(a[2]); SAM=int(a[3])
PL='#2f5a20'; PA='#a4c48e'
def studio(wall,amb,look,loc,lens,p=900,st=.45):
    reset(); world(amb,st); sweep(wall,7)
    area((-5,-7,8),look,p,4,'#fff3e2'); area((7,-5,4),look,p*.35,4,'#dbe8ff'); area((0,4,8),look,p*.4,3); cam(loc,look,lens)
def glow(p,e,col=(1,.8,.4)):
    l=D.lights.new('p','POINT'); l.energy=e; l.color=col; l.shadow_soft_size=.25; q=D.objects.new('p',l); q.location=p; C.collection.objects.link(q)
def nucleus():
    studio(PL,PA,(0,0,2.2),(0,-11.6,3.4),50,860,.45)
    red=mat('#e0421c',.22,coat=1); blu=mat('#cfdcf2',.25,coat=1); br=mat('#d9a548',.22,.95); wd=mat('#5a2f1c',.35,coat=.6)
    lathe([(0,0),(1.0,0),(1.05,.1),(.75,.28),(.2,.36),(0,.36)],(0,0,0),wd); rod((0,0,.3),(0,0,1.2),.06,br)
    random.seed(8); P=[]; R=.36; c=Vector((0,0,2.35)); T=[(random.gauss(0,1),random.gauss(0,1),random.gauss(0,1)) for _ in range(46)]; P=[Vector(t)*.5 for t in T]
    for it in range(400):
        for i in range(len(P)):
            P[i]*=.985
            for j in range(i):
                d=P[i]-P[j]; L=d.length
                if L<2*R: u=d/(L or 1)*(2*R-L)*.5; P[i]+=u; P[j]-=u
    for i,p in enumerate(P): sph(R,c+p,red if i%5 in(0,2) else blu)
    el=mat('#4fb0ff',.2,emit=2.6,coat=1)
    for t,rx,ry in((.5,.5,.3),(2.7,-.5,.4)):
        tor(2.45,.018,c,br,None,(math.pi/2+rx,ry,0)); from mathutils import Euler
        v=Vector((2.45*math.cos(t),2.45*math.sin(t),0)); v.rotate(Euler((math.pi/2+rx,ry,0))); sph(.12,c+v,el); glow(c+v+Vector((0,-.3,0)),12,(.4,.7,1))
def stretch():
    studio(PL,PA,(0,0,1.3),(0,-10.4,3.2),50,560,.38)
    r=mat('#e0321c',.2,coat=1,emit=.25); g=mat('#1fb8c8',.2,coat=1,emit=.25)
    sph(.85,(-2.6,0,1.5),r); sph(.85,(2.6,0,1.5),g)
    go=mat('#ffd24a',.3,emit=2.2)
    for k in range(7):
        ph=k*6.283/7; P=[]
        for i in range(61):
            u=-1+2*i/60; rr=.33*(1-.25*(1-u*u)); P.append((u*2.2,math.cos(ph+u*5)*rr,1.5+math.sin(ph+u*5)*rr))
        curve(P,.045,go)
    glow((0,-.8,1.6),110,(1,.75,.3)); wd=mat('#5a2f1c',.35,coat=.6); br=mat('#d9a548',.22,.95)
    for x in(-2.6,2.6): lathe([(0,0),(.8,0),(.85,.1),(.55,.3),(.5,.72),(0,.72)],(x,0,0),wd); tor(.52,.05,(x,0,.74),br)
def banana():
    studio(PL,PA,(0,0,1.3),(-.6,-10.6,4.6),50,640,.42)
    bd=mat('#d8a21c',.35,coat=.6); dk=mat('#20242e',.4,coat=.5); wh=mat('#fff6e2',.4,emit=.35); ch=mat('#c9d0da',.2,1.0); rd=mat('#e0321c',.3)
    box((2.7,1.7,1.35),(-1.75,.6,.75),bd,None,.14); 
    e=empty((-2.15,-.26,.86)); cyl(.5,.06,(0,0,0),dk,e,(math.pi/2,0,0),.02); cyl(.44,.05,(0,-.03,0),wh,e,(math.pi/2,0,0),0)
    for i in range(9): t=math.radians(-60+i*15); rod((math.sin(t)*.3,-.065,math.cos(t)*.3-.08),(math.sin(t)*.38,-.065,math.cos(t)*.38-.08),.012,rd if i>5 else dk,e)
    t=math.radians(44); rod((0,-.075,-.12),(math.sin(t)*.36,-.075,math.cos(t)*.36-.08),.02,rd,e); sph(.045,(0,-.08,-.12),dk,e)
    for x in(-1.3,-.85): cyl(.15,.2,(x,-.3,.62),dk,None,(math.pi/2,0,0),.03)
    sph(.07,(-1.08,-.27,1.08),mat('#ff5a2a',.3,emit=6)); curve([(-2.7,.6,1.4),(-2.7,.6,1.95),(-1.75,.6,2.05),(-.8,.6,1.95),(-.8,.6,1.4)],.1,ch)
    curve([(-.5,.2,.7),(.1,-.2,.2),(.3,-.9,.1),(.2,-1.3,.25),(.35,-1.35,.6)],.05,dk)
    q=empty((.75,-1.3,.8)); q.rotation_euler=(0,math.radians(80),math.radians(12)); cyl(.17,1.1,(0,0,0),ch,q,(0,0,0),.05); tor(.18,.03,(0,0,.5),dk,q); rod((.35,-1.35,.1),(.6,-1.3,.68),.05,ch)
    y=mat('#f6c81e',.45,coat=.3,emit=.05); bn=mat('#4a3216',.7)
    for k,(dx,dy,ro) in enumerate(((0,0,0),(.12,.42,.1),(.1,.8,.22))):
        V=[];F=[];n=30;m=6; eb=empty((2.45+dx,-.6+dy,.98)); eb.rotation_euler=(math.radians(-62),0,ro+.1)
        for i in range(n+1):
            a=math.radians(200+140*i/n); u=i/n; r=.29*(math.sin(math.pi*min(1,max(0,.06+u*.88)))**.45); cx,cz=1.35*math.cos(a),1.35*math.sin(a)+.6
            for j in range(m*4): b=2*math.pi*j/(m*4); rr=r*(1+.05*math.cos(5*b)); V.append((cx+math.cos(a)*rr*math.cos(b),rr*math.sin(b),cz+math.sin(a)*rr*math.cos(b)))
        M=m*4
        for i in range(n):
            for j in range(M): F.append((i*M+j,i*M+(j+1)%M,(i+1)*M+(j+1)%M,(i+1)*M+j))
        me=D.meshes.new('b'); me.from_pydata(V,[],F); me.update(); o=D.objects.new('b',me); C.collection.objects.link(o); me.materials.append(y); o.parent=eb
        for p in me.polygons: p.use_smooth=True
        for s,rad in((200,.12),(340,.1)):
            a=math.radians(s); c=(1.35*math.cos(a),0,1.35*math.sin(a)+.6); d=Vector((-math.sin(a),0,math.cos(a)))*(-1 if s==200 else 1); rod(Vector(c)-d*.03,Vector(c)+d*(.32 if s==340 else .09),rad*.85,bn if s==200 else y,eb)
def traps():
    studio(PL,PA,(0,.4,.9),(-1.6,-9.4,5.6),46,760,.45)
    wd=mat('#c99a5c',.6); ch=mat('#c9d0da',.2,1.0); ba=mat('#ff8a1f',.3,coat=.6); go=mat('#ffd24a',.3,emit=1.2)
    random.seed(6)
    for j in range(5):
        for i in range(-3,4):
            x=i*1.25+(j%2)*.3; y=-1.7+j*1.45; sp=(i+3+j*2)%7 in(1,4) or (j==1 and i==0)
            e=empty((x,y,.07)); e.rotation_euler=(0,0,random.uniform(-.12,.12)); box((.95,1.25,.12),(0,0,0),wd,e,.03)
            for s in(-1,1): 
                P=[(s*(.06+.02*k),math.cos(k*1.57)*.07,.12+math.sin(k*1.57)*.07) for k in range(0,14)]; curve(P,.018,ch,e)
            a=-1 if not sp else 1; q=[(-.36,0,.1),(-.36,a*.5,.12),(.36,a*.5,.12),(.36,0,.1)]
            for u,v in zip(q,q[1:]): rod(u,v,.028,ch,e)
            box((.22,.2,.04),(0,.4 if not sp else -.35,.1),mat('#d9a548',.3,.9),e,.01)
            if not sp: sph(.21,(0,-.1,.34),ba,e)
            else:
                z=random.uniform(1.0,2.7); X=x+random.uniform(-.5,.5); Y=y+random.uniform(-.4,.4); sph(.21,(X,Y,z),ba); rod((X,Y,z-.35),(X-.12*(1 if X>0 else -1),Y,z-.8),.02,go)
for n in WHICH: globals()[n](); render(f'/home/user/render/o_{n}.png',int(900*SC),int(675*SC),SAM)
