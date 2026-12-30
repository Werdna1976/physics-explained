import sys; sys.path.insert(0,'/home/user/render')
from lib import *
import random
a=sys.argv; WHICH=a[1].split(','); SC=float(a[2]); SAM=int(a[3])
PL='#5a1c34'; PA='#e0a0b6'
def tube(P,m,r=.065): curve(P,r,m)
def studio(wall,amb,look,loc,lens,p=900,st=.45):
    reset(); world(amb,st); sweep(wall,7)
    area((-5,-7,8),look,p,4,'#fff3e2'); area((7,-5,4),look,p*.35,4,'#ffdbe8'); area((0,4,8),look,p*.4,3); cam(loc,look,lens)
def glow(p,e,col=(1,.8,.4)):
    l=D.lights.new('p','POINT'); l.energy=e; l.color=col; l.shadow_soft_size=.25; q=D.objects.new('p',l); q.location=p; C.collection.objects.link(q)
def gears():
    studio(PL,PA,(0,0,1.9),(0,-11.2,3.0),50,900,.45)
    br=mat('#d9a548',.24,.95); bl=mat('#3f7be0',.25,coat=.7); st=mat('#c8ced8',.25,.95); wd=mat('#6a3a24',.4,coat=.5)
    box((6.4,1.6,.3),(0,.2,.15),wd,None,.08)
    c=(-1.32,0,2.0)
    cyl(1.12,.42,c,br,None,(math.pi/2,0,0),.04)
    for k in range(12):
        t=k*math.pi/6; b=box((.34,.42,.34),(c[0]+math.cos(t)*1.24,0,c[2]+math.sin(t)*1.24),br,None,.03,(0,-t,0))
    for k in range(5): t=k*1.2566+.3; cyl(.2,.46,(c[0]+math.cos(t)*.68,0,c[2]+math.sin(t)*.68),mat('#2a0c18',.6),None,(math.pi/2,0,0),0)
    e=(1.46,0,2.0); v=[];f=[]; n=240; y=(-.21,.21)
    import bmesh; me=bpy.data.meshes.new('w'); bm=bmesh.new(); F=[];B=[]
    for k in range(n):
        t=2*math.pi*k/n; r=1.18+.17*math.sin(7*t); F.append(bm.verts.new((e[0]+math.cos(t)*r,-.21,e[2]+math.sin(t)*r))); B.append(bm.verts.new((e[0]+math.cos(t)*r,.21,e[2]+math.sin(t)*r)))
    bm.faces.new(F); bm.faces.new(B[::-1])
    for k in range(n): bm.faces.new((F[k],B[k],B[(k+1)%n],F[(k+1)%n]))
    bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(me); o=bpy.data.objects.new('w',me); o.data.materials.append(bl); C.collection.objects.link(o); q=o.modifiers.new('b','BEVEL'); q.width=.03; q.segments=4; q.limit_method='ANGLE'
    for x in(c,e): cyl(.2,.7,x,st,None,(math.pi/2,0,0),.03); rod((x[0],.35,x[2]),(x[0],.35,.25),.12,st)
    for k in range(9): t=random.Random(k).uniform(.2,2.9); r=random.Random(k+50).uniform(.35,.95); p=(.1+math.cos(t)*r*.7,-.3,2.05+math.sin(t)*r); rod((.1,-.3,2.05),p,.012,mat('#ffd070',.3,emit=9)); sph(.035,p,mat('#fff0b0',.3,emit=14))
    glow((.1,-.7,2.2),40)
def ruler():
    studio(PL,PA,(.1,0,.9),(-.8,-8.4,5.2),50,850,.45)
    wd=mat('#e6b566',.45,coat=.4); ink=mat('#3a2010',.7); br=mat('#d9a548',.24,.95)
    e=empty((0,0,.2)); e.rotation_euler=(0,0,.12)
    box((4.2,1.15,.16),(-1.5,0,0),wd,e,.03); box((.08,1.17,.19),(-3.58,0,0),br,e,.01)
    for k in range(33): L=.5 if k%8==0 else .34 if k%4==0 else .2; box((.022,L,.02),(-3.4+k*.12,.56-L/2,.085),ink,e,0)
    R=random.Random(4); P=['#e6b566','#f0c880','#d09a4a']
    M=[mat(c,.35,coat=.6) for c in P]+[mat('#ff8ab0',.2,coat=.9),mat('#8ab8ff',.2,coat=.9)]
    for k in range(430):
        u=R.random()**.75; x=.55+u*3.2; s=(.15-.115*u)*R.uniform(.55,1.25); w=.55+u*.55; y=R.uniform(-w,w); z=R.gauss(0,.04+.32*u)+.12*u
        sph(max(.018,s),(x,y,max(-.1,z)),R.choice(M[:3] if R.random()>u*.75 else M[3:]),e,(1,1,1),20)
def teacup():
    studio(PL,PA,(.15,0,1.75),(0,-10.8,3.2),50,850,.4)
    bk=mat('#020204',.12,coat=1); w=mat('#f6f2ea',.18,coat=.9); bl=mat('#2f6fd0',.3,coat=.8); tea=mat('#9a4a14',.1,coat=.8)
    sph(1.15,(-1.05,0,1.45),bk,None,(1,1,1),96)
    for R0,r,c,s in((1.55,.09,'#ffb050',5),(1.9,.05,'#ff7a3a',4),(2.2,.03,'#ff4a4a',3)): o=tor(R0,r,(-1.05,0,1.45),mat(c,.3,emit=s),None,(.28,.16,0)); o.scale=(1,1,.3)
    glow((-1.05,-1.9,1.5),45,(1,.55,.25))
    e=empty((1.55,-.35,2.75)); e.rotation_euler=(.12,-1.0,.1); e.scale=(1.25,1.25,1.25)
    lathe([(0,0),(.3,0),(.33,.05),(.3,.08),(.45,.2),(.62,.5),(.68,.82),(.72,.84),(.70,.88),(.65,.84),(.58,.5),(.42,.24),(0,.16)],(0,0,0),w,e); tor(.655,.028,(0,0,.7),bl,e)
    tor(.2,.055,(.72,0,.5),w,e,(math.pi/2,0,0)); cyl(.55,.03,(0,0,.62),tea,e,(0,0,0),0)
    lathe([(0,0),(.4,0),(.95,.12),(.97,.15),(.4,.05),(0,.05)],(2.55,-.5,.85),w,None,(.3,.5,0))
    R=random.Random(2)
    for k in range(22): u=k/21; x=1.0-1.25*u; z=2.75-.55*u*u+R.gauss(0,.05); sph(.1*(1-u*.72)*R.uniform(.7,1.2),(x,-.55+R.gauss(0,.05),z),tea,None,(1.3,1,1),24)
def book():
    studio(PL,PA,(0,0,1.05),(.6,-9.4,4.4),50,850,.45)
    cv=mat('#2050a8',.4,coat=.4); pg=mat('#f4ead2',.8); gd=mat('#e8b850',.25,.95); ash=mat('#4a4648',.95); a2=mat('#8a8488',.95); w=mat('#f8f4ea',.55); rd=mat('#d02a2a',.6)
    e=empty((-1.55,.15,.42)); e.rotation_euler=(0,0,.28)
    box((2.5,3.0,.09),(0,0,-.36),cv,e,.03); box((2.5,3.0,.09),(0,0,.36),cv,e,.03); box((.1,3.0,.8),(-1.24,0,0),cv,e,.04); box((2.36,2.84,.62),(.02,0,0),pg,e,.02)
    for z in range(9): box((2.38,2.86,.008),(.02,0,-.26+z*.065),mat('#cbbd9c',.9),e,0)
    for y in(-1.1,1.1): box((2.1,.05,.02),(0,y,.41),gd,e,0)
    q=empty((-1.4,-.05,1.38)); q.rotation_euler=(.5,.3,.4); sph(.56,(0,0,0),w,q,(1,1,1),64)
    for s in(-1,1):
        P=[];
        for k in range(61): t=2*math.pi*k/60; y=.0; al=.62+.32*math.cos(2*t); P.append(Vector((s*math.sin(al),math.cos(al)*math.cos(t),math.cos(al)*math.sin(t)))*.565)
        c=[tuple(p) for p in P]
        for k in range(60): rod(c[k],c[k+1],.012,rd,q)
        for k in range(0,60,2):
            d=Vector((.05*s,0,0)); p=P[k]; rod(tuple(p-d-p*.0),tuple(p+d*.6),.01,rd,q)
    R=random.Random(7)
    for k in range(900):
        r=1.25*math.sqrt(R.random()); t=R.uniform(0,6.28); h=.75*(1-r/1.25)**1.1*R.random()**.5; box((R.uniform(.05,.2),R.uniform(.05,.16),.02),(1.75+r*math.cos(t),-.15+r*math.sin(t)*.85,.03+h),R.choice([ash,ash,a2]),None,0,(R.uniform(-.7,.7),R.uniform(-.7,.7),R.uniform(0,3)))
    for k in range(16): r=.9*math.sqrt(R.random()); t=R.uniform(0,6.28); sph(.035,(1.75+r*math.cos(t),-.35+r*math.sin(t)*.7,.1+.72*(1-r/1.25)),mat('#ff7a2a',.3,emit=9))
    glow((1.75,-.9,.9),14,(1,.45,.15))
    for k in range(4):
        P=[(1.75+.16*math.sin(j*.7+k*1.7)*(j/12)+(k-1.5)*.2,.1,.6+j*.2) for j in range(13)]; tube(P,mat('#d8c0c8',.9),.012)
MM={}
def hose():
    studio(PL,PA,(.1,0,1.0),(-2.2,-9.2,4.2),50,900,.45)
    g=mat('#2fa85a',.32,coat=.6); y=mat('#ffd23a',.35,coat=.5); br=mat('#d9a548',.22,.95); an=mat('#1c1014',.25,coat=.8)
    P=[]
    for k in range(150):
        t=k/149; a=t*6.283*2.6+2.2; r=2.0-.42*t*2.2 if False else 1.75+.12*math.sin(a*.5); P.append((.55+r*math.cos(a),.75+r*.8*math.sin(a),.34+t*1.25))
    a=P[-1]; P+=[(a[0]-.5,a[1]-.9,a[2]-.1),(a[0]-1.4,a[1]-1.6,1.1),(-2.2,-1.35,.75),(-3.1,-1.5,.42),(-3.6,-1.55,.34)]
    tube(P,g,.3)
    e=empty((-3.75,-1.56,.33)); cyl(.33,.3,(0,0,0),br,e,(0,math.pi/2,0),.03); cyl(.24,.34,(-.12,0,0),mat('#201014',.8),e,(0,math.pi/2,0),0)
    q=empty((-2.05,-1.52,1.17)); q.scale=(.82,.82,.82); q.rotation_euler=(.1,.36,.1)
    for x,r in((-.36,.17),(-.02,.13),(.36,.24)): sph(r,(x,0,.05),an,q,(1.25,1,.95),40)
    for k in(-1,0,1):
        for s in(-1,1): rod((k*.1,0,.05),(k*.22,s*.3,.2),.022,an,q); rod((k*.22,s*.3,.2),(k*.34,s*.44,-.14),.018,an,q)
    for s in(-1,1): rod((-.48,s*.06,.14),(-.72,s*.2,.32),.014,an,q); sph(.035,(-.5,s*.1,.13),mat('#ffffff',.2),q)
def mail():
    studio(PL,PA,(0,0,1.1),(0,-9.6,5.4),50,950,.5)
    st=mat('#d4dae6',.2,.95); go=mat('#ffc545',.2,.95); pk=mat('#ff5a90',.25,coat=.8)
    R=.27; dx=.40; dy=.38
    for j in range(17):
        for i in range(19):
            x=(i-9+(.5 if j%2 else 0))*dx; y=(j-8)*dy*.92; r=math.hypot(x-.2,y); z=1.0+.85*math.exp(-r*r*.30)*math.cos(r*1.05)+.06*math.sin(x*1.7)
            sx=(-.85*2*.30*(x-.2)*math.exp(-r*r*.30)); 
            m=pk if (i,j)==(9,8) else go if (i*3+j*5)%11==0 else st
            o=tor(R,.045,(x,y,z),m,None,(.55 if j%2 else -.55,-math.atan(sx)*.8,0))
def band():
    studio(PL,PA,(0,0,1.5),(0,-10.0,3.0),50,900,.45)
    rb=mat('#ff5a3a',.4,coat=.4,sss=.2); wd=mat('#8a5a34',.4,coat=.5); st=mat('#c8ced8',.22,.95); bl=mat('#3f7be0',.35,coat=.4); 
    box((6.6,2.0,.3),(0,.1,.15),wd,None,.08)
    for x in(-2.5,.9): cyl(.2,2.3,(x,.5,1.45),st,None,(0,0,0),.05); sph(.27,(x,.5,2.62),st)
    P=[]
    for k in range(80):
        t=k/80; 
        if t<.42: u=t/.42; p=(-2.5+3.4*u,.27,1.7+.0*u)
        elif t<.5: u=(t-.42)/.08; p=(.9+.23*math.sin(u*3.14),.5-.23*math.cos(u*3.14),1.7)
        elif t<.92: u=(t-.5)/.42; p=(.9-3.4*u,.73,1.7)
        else: u=(t-.92)/.08; p=(-2.5-.23*math.sin(u*3.14),.5+.23*math.cos(u*3.14),1.7)
        P.append(p)
    curve(P,.085,rb,None,True)
    for (cx,cy,m,s) in((2.35,-.15,bl,3),(1.75,-.45,rb,8)):
        Q=random.Random(s); Z=[(cx+(.62+.16*math.sin(3*t+s))*math.cos(t),cy+(.40+.12*math.cos(2*t+s))*math.sin(t),.40+.10*(1+math.sin(3*t+s))) for t in[k*6.283/40 for k in range(40)]]; curve(Z,.075,m,None,True)
def can():
    studio(PL,PA,(0,0,1.75),(.4,-10.2,4.3),50,800,.4)
    st=mat('#d4dae6',.2,.95); R=1.45; H=3.0; R1=random.Random(5)
    for z in(.12,H+.12): tor(R,.075,(0,0,z),st)
    cyl(R,.08,(0,0,.1),st,None,(0,0,0),0)
    cols=['#ffc545','#ff5a90','#5a9aff','#f6e8d8','#7a2a4a']; M=[mat(c,.45,coat=.4,emit=.12) for c in cols]
    n=64; m=26
    for i in range(n):
        a=i*2*math.pi/n; d=(a-math.radians(272)+math.pi)%(2*math.pi)-math.pi
        for j in range(m):
            v=j/(m-1); 
            if abs(d)<1.08-.10*math.sin(v*9+1): continue
            f=math.sin(3*a+v*7)+math.sin(7*a-v*5)+math.cos(11*v+2*a); k=int((f+3)/6*4.99); 
            b=box((2*math.pi*R/n*1.02,.04,(H-.1)/m*1.02),(math.cos(a)*R,math.sin(a)*R,.2+(H-.1)*(j+.5)/m),M[k],None,0,(0,0,a+math.pi/2))
    c=(0,-.1,1.65); 
    for k in range(1100):
        q=k%2; r=.05+1.08*R1.random()**.8; t=q*math.pi+2.3*math.log(r/.06+.8)+R1.gauss(0,.2); X=math.cos(t)*r; Y=math.sin(t)*r; sph(R1.uniform(.008,.024),(c[0]+X,c[1]+Y*.75,c[2]+Y*.62+X*.12+R1.gauss(0,.02)),MM.setdefault(k%4,mat(['#a8c8ff','#ffffff','#ffd9a0','#ff9ac8'][k%4],.3,emit=5)),None,(1,1,1),8)
    sph(.12,c,mat('#ffe6b0',.3,emit=9)); glow((0,-.5,1.65),30,(1,.85,.7))
    e=empty((1.75,-.5,.1)); e.rotation_euler=(0,.0,0); cyl(.0,0.01,(0,0,-1),st)
def hammer():
    studio(PL,PA,(.1,0,1.75),(0,-10.8,3.4),50,900,.45)
    gd=mat('#e8b850',.2,.95); st=mat('#c8ced8',.22,.95); wd=mat('#a8662e',.45,coat=.4); bs=mat('#3a1024',.35,coat=.6); sh=mat('#f4ead8',.5,sss=.1); rb=mat('#2f6fd0',.4,coat=.6)
    cyl(.72,.30,(-.75,0,.15),bs,None,(0,0,0),.05); tor(.40,.09,(-.75,0,.36),st)
    lathe([(0,-1)]+[(math.cos(t)*(.70-.13*math.sin(t)),math.sin(t)*.95) for t in[-1.5+k*3.0/30 for k in range(31)]]+[(0,.95)],(-.75,0,1.32),gd)
    e=empty((.05,-.1,3.25)); e.rotation_euler=(0,.42,0)
    cyl(.44,.62,(-.55,0,-.12),st,e,(0,0,0),.06); cyl(.30,.55,(-.55,0,.42),st,e,(0,0,0),.04); cyl(.44,.30,(-.55,0,.76),st,e,(0,0,0),.06)
    lathe([(0,0),(.13,0),(.12,.8),(.15,1.8),(.19,2.7),(.15,3.0),(0,3.05)],(-.45,0,.30),wd,e,(0,math.pi/2,0)); cyl(.2,.9,(1.95,0,.30),rb,e,(0,math.pi/2,0),.05)
    R=random.Random(6)
    for (cx,cy,r,z) in((1.35,-.55,.62,0),(2.35,.25,.52,2.2),(-2.35,-.35,.55,1.1),(.55,-1.25,.40,4)):
        n=48; V=[];F=[]; m=12
        for j in range(m+1):
            for i2 in range(n):
                a=i2*2*math.pi/n; zig=.10*(1 if (i2//2)%2 else -1); top=1.62+zig*(j/m)
                t=top*j/m; V.append((math.sin(t)*math.cos(a)*r,math.sin(t)*math.sin(a)*r,-math.cos(t)*r*1.12))
        for j in range(m):
            for i2 in range(n): F.append((j*n+i2,j*n+(i2+1)%n,(j+1)*n+(i2+1)%n,(j+1)*n+i2))
        me=bpy.data.meshes.new('s'); me.from_pydata(V,[],F); o=bpy.data.objects.new('s',me); C.collection.objects.link(o); o.data.materials.append(sh); o.location=(cx,cy,r*1.02); o.rotation_euler=(R.uniform(.3,.6),R.uniform(-.4,.4),z); q=o.modifiers.new('t','SOLIDIFY'); q.thickness=.04
        for q in me.polygons: q.use_smooth=True
    for k in range(26):
        a=R.uniform(0,6.28); d=R.uniform(1.0,2.6); box((R.uniform(.08,.2),R.uniform(.06,.16),.03),(.9+math.cos(a)*d,-.5+math.sin(a)*d*.55,.03),sh,None,.01,(R.uniform(-.3,.3),R.uniform(-.3,.3),a))
def jar():
    studio(PL,PA,(.1,0,1.55),(0,-10.6,3.0),50,850,.42)
    gl=mat('#e8f4ff',.03,trans=1); wt=mat('#8fd0ff',.02,trans=.92); cu=mat('#d97a3a',.25,.95); pd=mat('#d8dce6',.2,.95); bk=mat('#1c1420',.5,coat=.4); rd=mat('#d9302a',.35,coat=.6); bl=mat('#2f6fd0',.35,coat=.6); gd=mat('#e8b850',.22,.95); w=mat('#f6f2ea',.5)
    c=(-.75,0,0)
    lathe([(0,.06),(.92,.06),(.98,.14),(.98,2.35),(.86,2.6),(.86,2.8),(.80,2.8),(.80,2.58),(.92,2.32),(.92,.16),(.88,.12),(0,.12)],c,gl)
    cyl(.90,1.72,(-.75,0,1.0),mat('#a8dcff',.05,trans=.95),None,(0,0,0),.02)
    cyl(.90,.26,(-.75,0,2.92),bk,None,(0,0,0),.05)
    cyl(.11,1.35,(-.75,0,1.12),mat('#ffd9a0',.3,.4,emit=2.4)); cyl(.05,1.0,(-.75,0,2.4),pd)
    H=[(-.75+.46*math.cos(t),.46*math.sin(t),.45+t*.052) for t in[k*.35 for k in range(72)]]; curve(H,.028,cu)
    glow((-.75,-.3,1.1),45,(1,.7,.35))
    R=random.Random(3)
    for k in range(70):
        t=R.uniform(0,6.28); r=.14+R.random()**2*.5; sph(R.uniform(.012,.035),(-.75+math.cos(t)*r,math.sin(t)*r,R.uniform(.4,1.82)),mat('#ffffff',.05,emit=.6),None,(1,1,1),12)
    box((1.35,.8,.95),(1.7,.05,.5),bl,None,.08); 
    for x,m in((1.35,rd),(2.05,bk)): cyl(.10,.28,(x,.05,1.1),gd,None,(0,0,0),.02); tor(.13,.04,(x,.05,1.02),m)
    cyl(.30,.05,(1.7,-.37,.55),w,None,(math.pi/2,0,0),.01); rod((1.7,-.41,.45),(1.88,-.41,.72),.018,rd)
    curve([(-.75,0,2.9),(-.75,0,3.5),(.2,-.1,3.7),(1.0,-.1,2.7),(1.35,.05,1.9),(1.35,.05,1.2)],.045,rd); curve([(-.30,0,2.95),(-.30,0,3.25),(.5,.1,3.2),(1.7,.1,2.6),(2.05,.05,1.8),(2.05,.05,1.2)],.045,mat('#2a2030',.4,coat=.6))
    for k in range(5):
        o=box((1.1,.5,.045),(.45,-1.15,.03+k*.05),mat('#8ac08a',.7),None,.01,(0,0,R.uniform(-.18,.18)))
    cyl(.14,.02,(.45,-1.15,.27),mat('#3a7a4a',.6),None,(0,0,0),0)
def plug():
    studio(PL,PA,(.1,0,1.5),(0,-10.2,3.5),50,850,.42)
    st=mat('#d4dae6',.18,.95); w=mat('#fbf7ee',.5); rd=mat('#e0302a',.35,coat=.6); bk=mat('#1c1420',.4,coat=.5); bl=mat('#2f6fd0',.35,coat=.7); gd=mat('#e8b850',.2,.95); yl=mat('#ffc545',.4,coat=.6)
    e=empty((-1.35,.3,1.30)); e.rotation_euler=(math.pi/2-.10,0,.16)
    cyl(1.28,.42,(0,0,0),st,e,(0,0,0),.10); cyl(1.10,.04,(0,0,.21),w,e,(0,0,0),0)
    for k in range(60):
        a=k*math.pi/30; L=.16 if k%5==0 else .07; box((.03 if k%5==0 else .014,L,.02),(math.sin(a)*(1.03-L/2),math.cos(a)*(1.03-L/2),.235),bk,e,0,(0,0,-a))
    a=.42; box((.045,.95,.03),(math.sin(a)*.38,math.cos(a)*.38,.26),rd,e,.005,(0,0,-a)); cyl(.09,.06,(0,0,.27),rd,e)
    a=-1.9; box((.05,.6,.03),(math.sin(a)*.25,math.cos(a)*.25,.25),bk,e,.005,(0,0,-a))
    cyl(.16,.3,(0,1.42,0),st,e,(math.pi/2,0,0),.03); cyl(.24,.24,(0,1.66,0),gd,e,(math.pi/2,0,0),.04)
    for s in(-1,1): cyl(.12,.26,(s*.95,1.12,0),st,e,(math.pi/2,0,-s*.7),.03)
    box((1.5,1.0,1.9),(2.2,.35,.97),bl,None,.10); cyl(.36,.14,(2.05,-.20,1.15),bk,None,(math.pi/2,0,0),.03); tor(.30,.05,(2.05,-.28,1.15),gd,None,(math.pi/2,0,0))
    for k in range(3): sph(.065,(1.72+k*.24,-.17,1.66),mat(['#50ff80','#50ff80','#ff4030'][k],.3,emit=5))
    f=empty((.98,-1.35,1.22)); f.rotation_euler=(.10,0,-.95); f.scale=(1.15,)*3
    cyl(.24,.50,(0,0,0),gd,f,(math.pi/2,0,0),.03); cyl(.12,.42,(0,.38,0),w,f,(math.pi/2,0,0),.02); cyl(.035,.12,(0,.62,0),mat('#ff5030',.3,emit=14),f,(math.pi/2,0,0),0); cyl(.19,.40,(0,-.42,0),bk,f,(math.pi/2,0,0),.05)
    for k in range(5): tor(.245,.018,(0,-.18+k*.09,0),gd,f,(math.pi/2,0,0))
    curve([(.42,-1.72,1.16),(.12,-1.95,1.10),(-.25,-2.15,.6),(-.7,-2.1,.12),(-1.1,-1.9,.09),(-1.7,-1.7,.09),(-2.4,-1.4,.09),(-3.4,-.4,.09),(-4.6,.6,.09)],.085,yl)
    glow((1.75,-.75,1.35),12,(1,.4,.25))
def logbook():
    studio(PL,PA,(0,0,.75),(0,-8.6,5.6),50,850,.45)
    cv=mat('#6a1c34',.5,coat=.3); pg=mat('#f8f0dc',.85); ink=mat('#3a4a7a',.8); rd=mat('#d9302a',.7); gd=mat('#e8b850',.22,.95)
    e=empty((0,.1,.1)); e.rotation_euler=(0,0,.09)
    box((4.9,3.3,.09),(0,0,0),cv,e,.03)
    for s in(-1,1):
        n=24; V=[];F=[]
        for i2 in range(n+1):
            u=i2/n; x=s*u*2.3; z=.10+.34*math.sin(math.pi*min(1,u*1.02))**.8*(1-u*.55)+.02
            V+=[(x,-1.52,z),(x,1.52,z),(x,1.52,.04),(x,-1.52,.04)]
        for i2 in range(n): b=i2*4; F+=[(b,b+4,b+5,b+1),(b+3,b+7,b+4,b),(b+1,b+5,b+6,b+2)]
        F.append((n*4,n*4+3,n*4+2,n*4+1)); me=bpy.data.meshes.new('p'); me.from_pydata(V,[],F); o=bpy.data.objects.new('p',me); C.collection.objects.link(o); o.parent=e; o.data.materials.append(pg)
        zz=lambda u: .125+.34*math.sin(math.pi*min(1,u*1.02))**.8*(1-u*.55)+.012
        R=random.Random(8+s)
        for r in range(11):
            y=1.15-r*.225; u0=.14 if s>0 else .10; u1=u0+R.uniform(.45,.76); P=[]
            for k in range(60): u=u0+(u1-u0)*k/59; P.append((s*u*2.3 if s>0 else -(1-u)*2.3,y+.035*math.sin(k*1.9+r)*(1 if k%9 else 0),zz(u if s>0 else 1-u)))
            curve(P,.011,ink,e)
            if (r,s) in((3,1),(7,-1)): curve([(p[0],y+.01+.02*math.sin(i3*.3),p[2]+.012) for i3,p in enumerate(P)],.022,rd,e)
    for k,(cc,y) in enumerate((('#ffc545',1.0),('#ff7aa0',.4),('#7ab0ff',-.25),('#6ad0a0',-.9))): box((.42,.30,.02),(2.42,y,.12+k*.01),mat(cc,.6),e,.005)
    box((.16,3.9,.015),(.25,-.35,.16),gd if 0 else mat('#2f6fd0',.6),e,.004,(.03,0,.03))
    f=empty((1.95,-.15,1.02)); f.rotation_euler=(0,.30,-2.45)
    cyl(.085,2.3,(0,0,0),mat('#ffc21a',.35,coat=.6),f,(0,math.pi/2,0),.01,seg=6); cyl(.085,.24,(1.27,0,0),mat('#e8c090',.7),f,(0,math.pi/2,0),0,.02); cyl(.025,.06,(1.39,0,0),mat('#202028',.4),f,(0,math.pi/2,0),0,.003); cyl(.09,.18,(-1.22,0,0),gd,f,(0,math.pi/2,0),.01); cyl(.085,.2,(-1.4,0,0),mat('#ff7a90',.7),f,(0,math.pi/2,0),.03)
    lathe([(0,0),(.40,0),(.46,.06),(.46,.78),(.42,.8),(.41,.76),(.41,.1),(0,.08)],(-3.0,.8,0),mat('#f6f2ea',.25,coat=.8)); tor(.24,.06,(-3.5,.8,.42),mat('#f6f2ea',.25,coat=.8),None,(math.pi/2,0,0)); cyl(.41,.02,(-3.0,.8,.66),mat('#4a2210',.15,coat=.8),None,(0,0,0),0)
for n in WHICH: globals()[n](); render(f'/home/user/render/o_{n}.png',int(900*SC),int(675*SC),SAM)
