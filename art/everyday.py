# covers for Everyday world
import sys; sys.path.insert(0,'/home/user/render')
from lib import *
import random
a=sys.argv; WHICH=a[1].split(','); SC=float(a[2]); SAM=int(a[3])
def studio(wall,amb,look,loc,lens,p=900,st=.45):
    reset(); world(amb,st); sweep(wall,7)
    area((-5,-7,8),look,p,4,'#fff3e2'); area((7,-5,4),look,p*.35,4,'#dbe8ff'); area((0,4,8),look,p*.4,3); cam(loc,look,lens)
def glow(p,e,col=(1,.8,.4)):
    l=D.lights.new('p','POINT'); l.energy=e; l.color=col; l.shadow_soft_size=.25; q=D.objects.new('p',l); q.location=p; C.collection.objects.link(q)

W,A='#0b7fa6','#a8e0f4'
def puff(cx,cy,cz,s,m,R,n=9):
    for k in range(n): t=k/(n-1)*2-1; r=s*(.62-.30*abs(t)+R.uniform(-.04,.05)); sph(r,(cx+t*s*1.05,cy+R.uniform(-.25,.25)*s,cz+r*.55+R.uniform(0,.10)*s),m)
def poly(P,d,m,par=None,y=0,bev=.02):
    n=len(P); V=[(a,y+s*d/2,b) for s in(-1,1) for a,b in P]
    F=[tuple(range(n)),tuple(range(2*n-1,n-1,-1))]+[(k,k+n,(k+1)%n+n,(k+1)%n) for k in range(n)]
    me=bpy.data.meshes.new('p'); me.from_pydata(V,[],F); o=bpy.data.objects.new('p',me); C.collection.objects.link(o); me.materials.append(m); o.parent=par
    q=o.modifiers.new('b','BEVEL'); q.width=bev; q.segments=3; return o
def bow():
    studio(W,A,(0,0,1.55),(0,-11,2.6),50,1000,.6)
    w=mat('#ffffff',.65,sss=.2); R=random.Random(3); gr=mat('#5fae4c',.8)
    sph(3.0,(0,.3,-2.62),gr,None,(1.15,.7,1))
    for k,c in enumerate(['#ff3a2e','#ff8a1e','#ffd82e','#38c060','#2a9af0','#3a4ae0','#8a3ad8']):
        r=2.35-k*.155; tor(r,.082,(0,.35,.35),mat(c,.3,coat=.5,emit=.25),None,(math.pi/2,0,0))
    for s in(-1,1): puff(s*1.9,0,.12,.95,w,R)
    gl=mat('#d8f2ff',.02,trans=1); lathe([(0,-.62),(.22,-.60),(.44,-.46),(.56,-.20),(.54,.08),(.40,.38),(.20,.72),(.05,1.02),(0,1.08)],(0,-1.5,1.02),gl)
    for x,yy,s in((-.95,-1.2,.8),(1.0,-1.0,.9)):
        e=empty((x,yy,.30)); e.scale=(s,s,s); e.rotation_euler=(0,0,.4 if x<0 else 2.7)
        for k in range(16): a=k*2.4; sph(.13,(math.cos(a)*.20,math.sin(a)*.12,.30+.10*math.sin(k*1.7)),w,e)
        bk=mat('#2a2c38',.6); sph(.12,(.34,0,.42),bk,e,(1.25,.85,.9))
        for q in((-.15,-.08),(.15,-.08),(-.15,.08),(.15,.08)): rod((q[0],q[1],.2),(q[0],q[1],-.05),.03,bk,e)
def windmill():
    studio(W,A,(0,0,1.85),(1.2,-11.6,2.9),52,1000,.6)
    w=mat('#fff4e2',.55); rd=mat('#d9431c',.45,coat=.4); wd=mat('#8a4e20',.5); cl=mat('#fff8ea',.7); wh=mat('#ffffff',.65,sss=.2); gr=mat('#5fae4c',.8)
    sph(3.0,(0,.3,-2.55),gr,None,(1.2,.75,1))
    cyl(.82,2.2,(0,.2,1.45),w,None,(0,0,0),.03,.55,8); cyl(.86,.16,(0,.2,.45),rd,None,(0,0,0),.02,.84,8)
    lathe([(.66,0),(.66,.10),(.52,.42),(.25,.66),(0,.72)],(0,.2,2.52),rd); box((.34,.06,.60),(0,-.62,.72),wd,None,.02)
    for z in(1.45,2.0): box((.24,.06,.26),(0,-.50+(z-1.45)*.09,z),mat('#ffe08a',.4,emit=2),None,.02)
    e=empty((0,-.62,2.75)); e.rotation_euler=(-.05,.42,0); cyl(.12,.6,(0,.2,0),wd,e,(math.pi/2,0,0),.02); sph(.13,(0,-.12,0),rd,e)
    for k in range(4):
        q=empty((0,0,0),e); q.rotation_euler=(0,k*math.pi/2,0); box((.06,.06,1.95),(0,0,.98),wd,q,.01); box((.44,.025,1.45),(.25,0,1.16),cl,q,.01)
        for j in range(7): box((.46,.04,.028),(.25,-.02,.48+j*.226),wd,q,.004)
        for x in(.02,.25,.47): box((.026,.04,1.45),(x,-.02,1.16),wd,q,.004)
    R=random.Random(5); puff(-2.6,1.6,3.1,.85,wh,R); puff(2.7,1.4,3.4,.7,wh,R)
    for z,x0,l in((1.15,-3.0,1.7),(1.75,1.35,1.8),(.85,1.5,1.5)):
        P=[(x0+l*k/30,-.4,z+.05*math.sin(k*.3)) for k in range(31)]+[(x0+l+math.sin(a)*r,-.4,z+.22-math.cos(a)*r) for a,r in [(j*.35,.22-.012*j) for j in range(15)]]; curve(P,.035,wh)
    T=['#ff5a4a','#ffc23a','#ff8ad0']
    for k in range(26): x=R.choice((-1,1))*R.uniform(.9,1.75); y=R.uniform(-.9,.1); z=.42-.08*x*x-.05*y*y; rod((x,y,z-.2),(x,y,z+.16),.015,mat('#2f7a3a',.7)); sph(.075,(x,y,z+.2),mat(T[k%3],.4),None,(.85,.85,1.2),16)
def kite():
    studio('#38486e','#a4b8e0',(0,0,1.85),(0,-11,2.6),50,850,.5)
    g=mat('#7a88a8',.65,sss=.2); g2=mat('#a4b0cc',.65,sss=.2); rd=mat('#e03a22',.5,coat=.2); y=mat('#ffc23a',.45); wd=mat('#b87a3c',.5); st=mat('#f6f1e6',.7); br=mat('#e8b03a',.2,1); bl=mat('#fff0a0',.3,emit=14)
    R=random.Random(4); puff(-1.1,.9,3.05,1.15,g,R,11); puff(1.4,1.2,3.25,1.0,g2,R,9)
    e=empty((-.55,-.2,2.55)); e.rotation_euler=(.15,.38,.12)
    poly([(0,.95),(.66,.22),(0,.22)],.03,rd,e); poly([(-.66,.22),(0,.95),(0,.22)],.03,y,e); poly([(0,.22),(.66,.22),(0,-1.15)],.03,y,e); poly([(-.66,.22),(0,.22),(0,-1.15)],.03,rd,e)
    rod((0,-.04,-1.15),(0,-.04,.95),.022,wd,e); rod((-.66,-.04,.22),(.66,-.04,.22),.022,wd,e); rod((0,-.04,.95),(0,-.04,1.25),.012,br,e)
    T=[(.42*math.sin(k*.42)*min(1,k/8)-.02*k,0,-1.15-k*.052) for k in range(24)]; curve(T,.018,st,e)
    for k in(5,10,15,20):
        x,_,z=T[k]
        for s in(-1,1): poly([(x,z),(x+s*.18,z+.10),(x+s*.18,z-.10)],.03,[rd,y][k//5%2],e,-.02)
    S=[(-.60,-.35,2.6),(-.1,-.8,2.1),(.55,-1.0,1.65),(1.05,-1.0,1.30),(1.15,-1.0,1.02)]; curve(S,.016,st)
    k=empty((1.15,-1.0,.72)); k.rotation_euler=(0,.12,.3); tor(.17,.048,(0,0,.14),br,k,(math.pi/2,0,0)); rod((0,0,-.02),(0,0,-.66),.045,br,k); box((.20,.06,.08),(.10,0,-.60),br,k,.01); box((.15,.06,.08),(.08,0,-.44),br,k,.01)
    for a,l in((.5,.4),(1.3,.32),(2.4,.42),(-.4,.34),(3.4,.36)):
        P=[(1.15+math.cos(a)*(.28+l*j/4)+(.05 if j%2 else -.05),-1.05,.55+math.sin(a)*(.28+l*j/4)+(.04 if j%2 else -.04)) for j in range(5)]
        for p,q in zip(P,P[1:]): rod(p,q,.013,bl)
    glow((1.15,-1.6,.6),16,(1,.85,.5))
def tucked():
    studio(W,A,(0,0,1.25),(-1.3,-10.4,4.4),54,1000,.6)
    wd=mat('#b8703a',.45,coat=.4); w=mat('#ffffff',.7,sss=.2); sea=mat('#1f86d8',.3,coat=.6); ld=mat('#4fae4a',.7); ice=mat('#ffffff',.5)
    for x,h in((-2.15,1.9),(2.15,1.15)): box((.16,2.5,h),(x,0,h/2),wd,None,.06); [sph(.15,(x,s*1.15,h+.10),wd) for s in(-1,1)]
    box((4.3,2.3,.30),(0,0,.45),wd,None,.04); box((4.1,2.2,.42),(0,0,.78),w,None,.14)
    box((.95,1.75,.42),(-1.45,0,1.15),w,None,.19,(0,-.35,0))
    e=empty((-.90,-.05,1.72)); e.rotation_euler=(.2,-.3,.5); sph(.72,(0,0,0),sea,e)
    R=random.Random(12)
    for c in((.2,-.9,.35),(.45,-.75,-.25),(-.75,-.5,.35),(-.5,-.8,-.3),(-.1,.5,.9),(.95,-.1,.3)):
        v=Vector(c).normalized()
        for k in range(12): u=(v+Vector([R.uniform(-.34,.34) for _ in range(3)])).normalized(); sph(R.uniform(.13,.22),u*.60,ld,e,(1,1,1),20)
    for s in(1,-1): sph(.30,(0,0,s*.505),ice,e,(1,1,.8))
    P=['#e4572e','#ffb52e','#2f8f9e','#f6e4c8','#8a5ad0','#3aa86a']; M=[mat(c,.85,sss=.05) for c in P]
    nx,ny=8,9
    for i in range(nx):
        for j in range(ny):
            x=-.42+i*.335; yy=-1.36+j*.34; z=1.10+.16*math.exp(-((x-.1)**2)/.5-((yy)**2)/.35)+.10*math.exp(-((x-1.1)**2)/.4-(yy**2)/.2); dy=0
            if j==0 or j==ny-1: z-=.12
            box((.335,.34,.15),(x,yy,z),M[(i*2+j*3)%6],None,.06,(R.uniform(-.05,.05),R.uniform(-.05,.05),0))
        for s in(-1,1):
            for q in range(2): box((.335,.13,.34),(-.42+i*.335,s*1.46,.82-q*.33),M[(i*2+q+(3 if s>0 else 0))%6],None,.05)
    box((.22,2.72,.18),(-.62,0,1.17),w,None,.08)
    t=empty((-.52,-.72,1.72)); t.rotation_euler=(.9,.25,-.3); rod((0,0,0),(0,0,.85),.055,mat('#eef6ff',.08,coat=1),t); rod((0,-.045,.05),(0,-.045,.62),.018,mat('#ff2a1a',.3,emit=2),t)

def fault():
    studio(W,A,(0,0,1.15),(-3.6,-9.8,5.4),54,1000,.6)
    gr=mat('#5fae4c',.8); so=mat('#a8693a',.85); dk=mat('#6a4024',.85); rk=mat('#c98a5a',.85); hot=mat('#ff6a1e',.4,emit=5); w=mat('#fff4e2',.6); rd=mat('#d9431c',.45,coat=.3); rn=mat('#59617a',.7); wd=mat('#b87a3c',.5); ln=mat('#ffe9a0',.5)
    for s,dy in((-1,.55),(1,-.55)):
        x=s*1.36
        for z,h,m in((.22,.42,dk),(.58,.30,rk),(.90,.34,so),(1.14,.14,gr)): box((2.6,3.0,h),(x,dy*.6,z),m,None,.03)
        box((2.6,.62,.03),(x,dy*.6+.15,1.22),rn,None,.005)
        for k in range(5): box((.30,.05,.02),(x-1.04+k*.52,dy*.6+.15,1.245),ln,None,.004)
        for k in range(6): xx=x-1.1+k*.44; cyl(.035,.34,(xx,dy*.6-1.05,1.36),wd,None,bev=.005)
        for z in(1.36,1.46): box((2.45,.03,.05),(x,dy*.6-1.05,z),wd,None,.005)
        for px,py,sz in(((s*2.2),1.0,.9),((s*1.0),1.15,.7)): 
            cyl(.05,.3,(px,dy*.6+py,1.32),dk,None,bev=.005)
            for q in range(3): cyl(.30*sz*(1-q*.22),.40*sz,(px,dy*.6+py,1.55+q*.24*sz),mat('#2f7a4a',.7),None,(0,0,0),.02,.02,20)
    box((.09,3.6,.9),(0,0,.52),hot,None,.02); glow((0,-1.9,.6),30,(1,.45,.15))
    for s,dy in((-1,.33),(1,-.33)):
        e=empty((s*.36,dy-.55,1.21)); e.rotation_euler=(0,s*.13,0); box((.60,.62,.55),(0,0,.27),w,e,.02)
        P=[(-.36*s,.50),(.34*s,.96),(.34*s,.84),(-.36*s,.40)] if s>0 else [(.36*-1,.50),(.30,.96),(.30,.84),(-.36,.40)]
        o=box((.86,.80,.09),(s*.06,0,.76),rd,e,.02,(0,s*.62,0)); box((.16,.03,.18),(s*.10,-.32,.32),ln,e,.005)
def nursery():
    studio('#161f45','#8a9ae8',(0,0,1.35),(0,-10.2,6.0),50,520,.32)
    e=empty((0,.2,1.25)); e.rotation_euler=(.10,.10,0); st=mat('#ffd25a',.4,emit=9); sph(.52,(0,0,0),st,e); glow((0,.2,1.9),260,(1,.72,.35)); glow((0,-.9,1.7),60,(1,.72,.35))
    R=random.Random(2); C=['#ffb060','#f08a4a','#d86a5a','#b86a8a','#8a78b8','#6a8ad0','#7ab0e0']
    M=[mat(c,.8,emit=.12) for c in C]
    for i in range(1500):
        r=R.uniform(.85,3.3)
        if abs(r-1.55)<.13 or abs(r-2.45)<.17: continue
        a=R.uniform(0,6.283); k=min(6,int((r-.85)/2.45*7)); sph(R.choice((.022,.03,.04,.055,.075)),(math.cos(a)*r,math.sin(a)*r,R.gauss(0,.035)),M[k],e,seg=8)
    sph(.15,(math.cos(-1.2)*1.55,math.sin(-1.2)*1.55,0),mat('#4aa8f0',.35,coat=.5),e)
    p=(math.cos(-2.2)*2.45,math.sin(-2.2)*2.45,0); sph(.29,p,mat('#f0b070',.45,coat=.3),e); tor(.45,.035,p,mat('#ffe2b0',.5),e,(.5,.2,0))

for n in WHICH: globals()[n](); render(f'/home/user/render/o_{n}.png',int(900*SC),int(675*SC),SAM)
