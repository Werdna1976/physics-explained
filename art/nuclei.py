import sys; sys.path.insert(0,'/home/user/render')
from lib import *
a=sys.argv; WHICH=a[1].split(','); SC=float(a[2]); SAM=int(a[3])
PL='#2f5a20'; PA='#a4c48e'
def tube(P,m,r=.065): curve(P,r,m)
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
def sheet():
    studio(PL,PA,(0,0,.75),(0,-10.4,5.0),50,620,.45)
    g=mat('#2f8fe0',.08,coat=1,emit=.12); n=150; V=[]
    def f(x,y):
        def pk(a,b,s,k,A): r2=((x-a)**2+(y-b)**2)/s; return A*math.exp(-r2)*math.cos(k*(x-a))
        return .8+pk(-1.75,-.1,.75,6.5,.72)+pk(1.75,.25,.75,6.5,.72)+.012*math.sin(5*x+3*y)+.012*math.sin(4*y-3*x)
    for j in range(n+1):
        for i in range(n+1): x=-3.7+7.4*i/n; y=-2+4*j/n; V.append((x,y,f(x,y)))
    F=[(j*(n+1)+i,j*(n+1)+i+1,(j+1)*(n+1)+i+1,(j+1)*(n+1)+i) for j in range(n) for i in range(n)]
    me=D.meshes.new('h'); me.from_pydata(V,[],F); me.update(); o=D.objects.new('h',me); C.collection.objects.link(o); me.materials.append(g)
    for p in me.polygons: p.use_smooth=True
    m=o.modifiers.new('s','SOLIDIFY'); m.thickness=.06
    ln=mat('#d8f0ff',.3,emit=1.1)
    for j in range(0,n+1,10): curve([(*V[j*(n+1)+i][:2],V[j*(n+1)+i][2]+.012) for i in range(0,n+1,1)],.01,ln)
    for i in range(0,n+1,10): curve([(*V[j*(n+1)+i][:2],V[j*(n+1)+i][2]+.012) for j in range(0,n+1,1)],.01,ln)
    br=mat('#d9a548',.22,.95)
    for a in((-3.75,-2.05),(3.75,-2.05),(-3.75,2.05),(3.75,2.05)): cyl(.07,1.0,(*a,.5),br); sph(.12,(*a,1.05),br)
def mirror():
    studio(PL,PA,(.1,0,1.75),(-2.6,-10.6,3.1),50,620,.42)
    br=mat('#d9a548',.22,.95); wd=mat('#5a2f1c',.35,coat=.6)
    e=empty((0,1.1,2.1)); e.rotation_euler=(0,0,math.radians(8))
    box((3.7,.16,3.9),(0,.08,0),br,e,.07); box((3.3,.05,3.5),(0,-.02,0),mat('#5f8f84',.16,1.0),e,.0)
    box((3.9,.7,.18),(0,.1,-2.02),wd,e,.05); 
    for s in(-1,1): sph(.17,(s*1.85,.05,2.05),br,e)
    bl=mat('#2f8fe0',.18,coat=1,emit=.5); wh=mat('#ffffff',.3,emit=.8)
    sph(.62,(-.75,-1.0,1.05),bl); box((.62,.07,.13),(-.79,-1.62,1.05),wh,None,.03); cyl(.42,.4,(-.75,-1.0,.22),wd)
    pk=mat('#e0408f',.18,coat=1,emit=.7); sph(.62,(.7,.72,1.25),pk); box((.6,.07,.14),(.62,.09,1.25),wh,None,.03); box((.14,.07,.6),(.62,.09,1.25),wh,None,.03)
    glow((.4,-.6,1.4),50,(1,.9,.7))
def neon():
    reset(); world('#7a9a68',.25); 
    bk=mat('#5a3326',.9); 
    random.seed(4)
    bs=[mat(c,.85) for c in('#6b3a2a','#5a2f22','#74432f','#633628')]
    for r in range(17):
        for i in range(-8,9): box((.86,.3,.33),(i*.92+(r%2)*.46,1.0,.2+r*.4-.6),random.choice(bs),None,.03)
    box((20,.2,9),(0,1.12,2.4),mat('#8f8478',.95),None,0)
    area((-5,-7,8),(0,0,2),320,4,'#fff3e2'); area((6,-6,3),(0,0,2),120,4,'#dbe8ff'); cam((0,-10,2.5),(0,0,2.45),50)
    b=mat('#2a98ff',.3,emit=2.6); y=mat('#ffae18',.3,emit=2.8); dk=mat('#1d2119',.4,.6)
    def tube(P,m): curve(P,.065,m)
    L=(-1.05,.55,2.45); R=(1.05,.55,2.45)
    tube([(-2.7,.55,.6),(-1.9,.55,1.5),L],b); tube([L,(-1.9,.55,3.4),(-2.7,.55,4.3)],b); tube([(2.7,.55,.6),(1.9,.55,1.5),R],b); tube([R,(1.9,.55,3.4),(2.7,.55,4.3)],b)
    tube([(-1.05+2.1*i/80,.55,2.45+.24*math.sin(i/80*6.283*4)) for i in range(81)],y)
    for s in(-1,1):
        for z,d in((1.42,1),(3.42,1)):
            x=s*1.95; a=(x,.55,z+.12)
            sg=-s if z<2.4 else s; u=Vector((sg*.67,0,.74)); w=Vector((u.z,0,-u.x)); t=Vector(a)+u*.12
            for q in(-1,1): tube([tuple(t),tuple(t-u*.17+w*q*.12),tuple(t-u*.34+w*q*.24)],b)
    for p in(L,R): sph(.13,p,mat('#ffffff',.3,emit=9))
    for p in((-2.4,.95),(2.4,.95),(-2.4,3.95),(2.4,3.95),(0,2.45)): cyl(.05,.4,(p[0],.75,p[1]),dk,None,(math.pi/2,0,0),.0)
    glow((-1.8,-.1,2.4),40,(.3,.65,1)); glow((1.8,-.1,2.4),40,(.3,.65,1)); glow((0,-.1,2.4),40,(1,.7,.2))
def plates():
    studio(PL,PA,(0,0,1.75),(-4.2,-9.8,3.5),50,640,.42)
    ch=mat('#dfe6ee',.08,1.0); br=mat('#d9a548',.22,.95); wd=mat('#5a2f1c',.35,coat=.6); w=mat('#6fe08a',.3,emit=2.2)
    box((4.6,2.2,.2),(0,0,.1),wd,None,.05)
    for s in(-1,1):
        cyl(1.25,.13,(s*.24,0,2.05),ch,None,(0,math.pi/2,0),.02); rod((s*.36,0,2.05),(s*1.0,0,2.05),.09,br); rod((s*1.0,0,.2),(s*1.0,0,2.15),.08,br); sph(.13,(s*1.0,0,2.2),br); cyl(.3,.08,(s*1.0,0,.24),br)
        for k in range(5):
            z=1.0+k*.52; a=.18-.02*(k%2); n=2.2+k*.8; curve([(s*(1.35+1.9*i/70),-.35+.25*(k%3),z+a*math.sin(i/70*6.283*n)*math.sin(i/70*math.pi)**.5) for i in range(71)],.03,w)
    glow((0,-.2,2.05),12,(.5,1,.6))
def candies():
    studio(PL,PA,(0,0,1.7),(0,-11.4,4.4),50,900,.5)
    wd=mat('#6b3f22',.4,coat=.6); cols=['#e0321c','#ff8a1f','#2f8fe0','#1fb8c8']
    for r in range(4): box((7.0,1.0,.5+r*.62),(0,-1.3+r*1.0,(.5+r*.62)/2),wd,None,.05)
    R=[[.2,.2,.26,.2],[.27,.29,.3,.24],[.36,.42,.33,.36]]
    for r in range(4):
        for c in range(4):
            x=-2.6+c*1.45; z=.5+r*.62; y=-1.3+r
            rad=.3+.045*c if c<3 else .33; sph(rad,(x,y,z+rad),mat(cols[3-r] if c<3 else '#ffc530',.14,coat=1))
    g=mat('#b06adf',.1,coat=1,emit=.5); sph(.55,(3.0,.2,2.62),g); cyl(.42,1.9,(3.0,.2,1.15),mat('#d9a548',.22,.95),None,(0,0,0),.05); glow((3.0,-.9,2.9),30,(.8,.5,1))
def dials():
    studio(PL,PA,(0,0,.3),(0,-9.2,7.4),50,700,.45)
    br=mat('#d9a548',.22,.95); wh=mat('#fff6ea',.35,coat=.6); wd=mat('#5a2f1c',.35,coat=.6); box((7.6,5.0,.2),(0,0,.1),wd,None,.06)
    import colorsys
    for j in range(4):
        for i in range(6):
            x=-3.0+i*1.2; y=-1.8+j*1.2; cyl(.5,.16,(x,y,.28),br); cyl(.45,.06,(x,y,.35),wh,None,(0,0,0),0)
            a=.5+i*.55+j*.35+.5*math.sin(i*1.1+j); h=(a/6.283)%1; c='#%02x%02x%02x'%tuple(int(255*v) for v in colorsys.hsv_to_rgb(h,.85,.9)); m=mat(c,.3,emit=.25,coat=.6)
            u=Vector((math.cos(a),math.sin(a),0)); p=Vector((x,y,.43)); rod(p-u*.3,p+u*.18,.045,m); o=cyl(.12,.22,p+u*.27,m,None,(0,0,0),0,.0,32); o.rotation_mode='QUATERNION'; o.rotation_quaternion=u.to_track_quat('Z','Y')
def hat():
    studio('#c98a3a','#e8c890',(0,0,.9),(0,-9.6,7.4),50,760,.5)
    st=mat('#e8c06a',.75); rd=mat('#c9321c',.6); gr=mat('#2c8a3a',.6); P=[]
    for i in range(61): r=3.2*i/60; P.append((r,.62+1.75*math.exp(-(r/.92)**4)*(1-.05*(r/.9)**2)-.5*math.exp(-((r-1.75)/.75)**2)+.45*max(0,(r-2.2))**1.6*.9))
    lathe(P,(0,0,.1),st); f=lambda r:.62+1.75*math.exp(-(r/.92)**4)*(1-.05*(r/.9)**2)-.5*math.exp(-((r-1.75)/.75)**2)+.45*max(0,(r-2.2))**1.6*.9
    for r,m,w in((1.13,rd,.075),(1.24,gr,.05),(3.2,rd,.085),(2.95,gr,.045),(2.55,rd,.03)): tor(r,w,(0,0,f(r)+.12),m)
    for k in range(20): a=k*math.pi/10; r=2.74; q=(math.cos(a)*r,math.sin(a)*r,f(r)+.14); sph(.075,q,mat('#ffffff',.5))
    b=mat('#8f4ad0',.1,coat=1,emit=.4); a=-1.15; r=1.76; sph(.3,(math.cos(a)*r,math.sin(a)*r,f(r)+.38),b); glow((math.cos(a)*r,math.sin(a)*r-1,1.6),20,(.8,.5,1))
def ghost():
    studio(PL,PA,(.1,0,1.4),(0,-10.8,3.3),50,680,.42)
    pb=mat('#6a7080',.35,.9); gh=mat('#eafff0',.25,emit=.55,trans=.0,coat=.4); bk=mat('#10140e',.25)
    for r in range(6):
        for i in range(2 if r%2 else 3): box((.72,1.5,.42),(-.0+(i-1 if r%2==0 else i-.5)*.74,.35,.22+r*.43),pb,None,.05)
    def sp(x,y,z,s,a):
        g=mat('#dfffe8',.3,emit=a); e=empty((x,y,z)); e.scale=(s,)*3; e.rotation_euler=(0,math.radians(14),0)
        lathe([(0,.62),(.2,.59),(.38,.46),(.47,.24),(.5,-.1),(.53,-.5),(.5,-.56),(0,-.5)],(0,0,0),g,e)
        for k in range(9): t=k*6.283/9; sph(.125,(math.cos(t)*.44,math.sin(t)*.44,-.54),g,e)
        for q in(-1,1): sph(.075,(q*.17+.06,-.43,.2),bk,e,(1,.5,1.35))
        sph(.055,(.07,-.49,.0),bk,e,(1.5,.5,1))
    sp(2.35,-.5,1.55,1.15,.75); sp(-2.35,-.4,1.75,.85,.6); sp(-3.4,.3,2.6,.5,.5)
    glow((2.3,-1.4,1.6),16,(.7,1,.8))
def lonely():
    studio(PL,PA,(0,0,1.1),(0,-10.4,4.2),50,820,.45)
    import random; random.seed(5); wd=mat('#5a2f1c',.35,coat=.6); box((7.4,3.6,.25),(0,0,.12),wd,None,.08)
    gl=mat('#cfd6d2',.55,coat=.2); gh=mat('#aeb8b4',.6)
    for k in range(46):
        x=random.uniform(-3.4,3.4); y=random.uniform(-1.5,1.5)
        if abs(x)<1.0 and y<.9: continue
        cyl(random.uniform(.14,.26),.035,(x,y,.265+k*.0012),gl if k%2 else gh,None,(0,0,0),0)
    cyl(.75,.5,(0,-.2,.5),mat('#d9a548',.2,.95),None,(0,0,0),.05); sph(.72,(0,-.2,1.45),mat('#e0321c',.1,coat=1,emit=.35)); glow((0,-1.6,2.4),45,(1,.7,.45))
def fridge():
    studio(PL,PA,(0,0,2.1),(1.2,-11.8,3.2),50,820,.45)
    rd=mat('#d8281c',.25,coat=1); st=mat('#dfe6ee',.12,1.0); bl=mat('#2f74c0',.45,coat=.7); gr=mat('#5fae4c',.6)
    sph(3.4,(0,.2,-2.35),bl)
    import random; random.seed(3)
    for k in range(9):
        a=random.uniform(0,6.283); t=random.uniform(.12,.75); r=3.38; sph(random.uniform(.5,.95),(math.cos(a)*math.sin(t)*r,.2+math.sin(a)*math.sin(t)*r,-2.35+math.cos(t)*r),gr,None,(1,1,.18)) if t<.35 else None
    pts=[(-.8,0,2.9)]+[(.8*math.cos(math.pi-math.pi*i/40),0,3.5+.8*math.sin(math.pi*i/40)) for i in range(41)]+[(.8,0,2.9)]
    tube(pts,rd,.27)
    for s in(-1,1): cyl(.272,.42,(s*.8,0,2.72),st,None,(0,0,0),.02)
    c=[(-.18,0,2.42),(.18,0,2.3)]
    P=[(-.15,-.1,1.55),(-.15,-.1,2.25)]+[(.15*-math.cos(math.pi*i/14),-.1,2.25+.15*math.sin(math.pi*i/14)) for i in range(15)]+[(.15,-.1,1.45)]+[(.05+.1*math.cos(math.pi*i/14),-.1,1.45-.1*math.sin(math.pi*i/14)) for i in range(15)]+[(-.05,-.1,2.12)]
    for s in(-1,1): tube([(x+s*.8,y,z+.16) for x,y,z in P],st,.03)
    glow((0,-2,2.6),25,(1,.8,.6))
def partners():
    studio(PL,PA,(0,0,1.5),(0,-11.4,3.6),50,900,.5)
    wd=mat('#6b3f22',.4,coat=.6); box((7.6,3.4,.3),(0,.3,.15),wd,None,.06); C=['#e0321c','#ff8a1f','#ffc530','#1fb8c8','#8f4ad0']
    gls=mat('#cfe8ff',.03,trans=1.0)
    for i,c in enumerate(C):
        x=-2.9+i*1.45; sph(.26,(x,-.9,.56),mat(c,.12,coat=1)); sph(.66,(x,.75,.96),gls); sph(.2,(x,.75,.96),mat(c,.2,emit=.8))
    glow((0,2.4,2.2),60,(.6,.8,1))
def braid():
    studio(PL,PA,(0,0,1.5),(0,-10.8,4.6),50,820,.45)
    C=['#2f8fe0','#ffc530','#e0321c']; f=lambda t:t*t*(3-2*t)
    for k,c in enumerate(C):
        P=[]
        for i in range(161):
            u=i/160; x=-4.2+7.6*u; q=f(min(1,max(0,(u-.12)/.42))); ph=k*2.094+max(0,u-.4)*17
            P.append((x,(1-q)*(k-1)*1.9+q*.27*math.cos(ph),(1-q)*(1.0+.5*math.sin(u*9+k))+q*(1.5+.27*math.sin(ph))))
        tube(P,mat(c,.2,coat=1),.2)
    sph(.62,(3.6,0,1.5),mat('#fff3c0',.2,emit=5)); glow((3.0,-1.4,2.0),45,(1,.85,.5))
for n in WHICH: globals()[n](); render(f'/home/user/render/o_{n}.png',int(900*SC),int(675*SC),SAM)
