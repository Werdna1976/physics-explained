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
for n in WHICH: globals()[n](); render(f'/home/user/render/o_{n}.png',int(900*SC),int(675*SC),SAM)
