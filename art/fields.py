import sys; sys.path.insert(0,'/home/user/render')
from lib import *
import numpy as np
a=sys.argv; WHICH=a[1].split(','); SC=float(a[2]); SAM=int(a[3])
def studio(wall,amb,look,loc,lens,p=900,st=.4):
    reset(); world(amb,st); sweep(wall,7)
    area((-5,-7,8),look,p,4,'#fff3e2'); area((7,-5,4),look,p*.35,4,'#dbe8ff'); area((0,4,8),look,p*.3,3); cam(loc,look,lens)
def boy():
    studio('#0b5a52','#5fb0a0',(.1,0,2.3),(0,-12.5,3.0),47,1250,.7)
    sk=mat(SKIN,.5,sss=.15); sh=mat('#e4572e',.7); pa=mat('#2a3350',.75); shoe=mat('#5a3420',.5); silk=mat('#ffe9a8',.4); z=2.75
    # body level, belly down, head to the right
    rod((-1.0,0,z),(.75,0,z+.05),.42,sh); sph(.44,(.75,0,z+.05),sh); sph(.42,(-1.0,0,z),sh)
    for y in(-.22,.22): rod((-1.1,y,z-.02),(-2.75,y*1.25,z-.05),.2,pa); sph(.24,(-2.9,y*1.25,z-.1),shoe,None,(1.35,.8,.8))
    h,hd,hm=twin(None,(0,0,-20),'#e4572e','#6a3a1a',1.15)
    e=empty((1.55,-.05,z+.38)); hd.parent=e; hd.location=(0,0,0); e.scale=(1.05,)*3; e.rotation_euler=(.0,.0,.55)
    rod((.75,-.38,z),(1.75,-.75,z-.55),.13,sh); rod((1.75,-.75,z-.55),(2.55,-.85,z-.75),.11,sk); sph(.17,(2.68,-.86,z-.78),sk)
    rod((.75,.38,z),(1.9,.7,z-.35),.13,sh); sph(.16,(2.0,.72,z-.4),sk)
    for X in(-2.3,-.7,.6):
        for s in(-1,1): rod((X,s*.44,z-.1),(X+.0,s*.9,8),.026,silk)
        tor(.47,.045,(X,0,z),mat('#ffc545',.5),None,(0,math.pi/2,0))
    random.seed(8); cols=['#ffffff','#ffd76a','#9fe8d8','#ffb09a','#cfe0ff']
    for i in range(46):
        r=random.uniform(.35,2.0); t=random.uniform(-2.7,.15); p=Vector((2.7+r*math.cos(t),-.86+random.uniform(-.5,.4),z-.85+r*math.sin(t)))
        if p.z<.15: p.z=random.uniform(.05,.3)
        s=random.uniform(.05,.1); box((s*2,s*1.5,.012),p,mat(random.choice(cols),.8),None,.002,(random.uniform(0,3),random.uniform(0,3),random.uniform(0,3)))
def needle():
    studio('#123c52','#6fa8b8',(0,0,.8),(0,-9,6.4),50,1050,.7)
    br=mat('#d9a548',.25,.95); face=mat('#fbf3df',.6); red=mat('#e4572e',.35,coat=.5); dk=mat('#26304a',.35,coat=.5); cu=mat('#e08a4a',.25,.95); ink=mat('#26304a',.6)
    c=Vector((-.75,-.3,0)); cyl(1.65,.5,c+Vector((0,0,.25)),br,None,(0,0,0),.08); cyl(1.48,.04,c+Vector((0,0,.51)),face); tor(1.55,.09,c+Vector((0,0,.53)),br)
    for i in range(24):
        q=i*math.pi/12; L=.26 if i%6==0 else .13; d=Vector((math.cos(q),math.sin(q),0)); rod(c+d*(1.38-L)+Vector((0,0,.54)),c+d*1.38+Vector((0,0,.54)),.022 if i%6 else .04,ink)
    q=.38
    for s,m in((1,red),(-1,dk)):
        d=Vector((math.cos(q),math.sin(q),0))*s; n=Vector((-d.y,d.x,0)); me=D.meshes.new('n'); z=Vector((0,0,.68)); T=Vector((0,0,.07)); v=[c+z+d*1.18,c+z+n*.17,c+z-n*.17]; vs=[*v,*[p+T for p in v]]; me.from_pydata(vs,[],[(0,2,1),(3,4,5),(0,1,4,3),(1,2,5,4),(2,0,3,5)]); o=D.objects.new('n',me); C.collection.objects.link(o); o.data.materials.append(m)
    sph(.12,c+Vector((0,0,.75)),br)
    # wire passes over the needle, north to south, down to a battery
    P=[Vector((-.75,3.4,.2)),Vector((-.75,2.4,.5)),Vector((-.75,1.4,1.15)),Vector((-.75,0,1.25)),Vector((-.75,-1.4,1.15)),Vector((-.6,-2.4,.45)),Vector((.4,-2.9,.12)),Vector((1.9,-2.5,.12)),Vector((2.75,-1.7,.5)),Vector((2.75,-1.25,.95))]
    curve(P,.075,cu)
    b=Vector((2.75,.35,.75)); rod(b+Vector((0,-1.4,0)),b+Vector((0,.7,0)),.72,dk); rod(b+Vector((0,.7,0)),b+Vector((0,1.35,0)),.72,mat('#ffc545',.35,.3,coat=.5)); rod(b+Vector((0,1.35,0)),b+Vector((0,1.55,0)),.24,mat('#cfd6e4',.25,1)); rod(b+Vector((0,-1.55,0)),b+Vector((0,-1.4,0)),.5,mat('#cfd6e4',.25,1))
    curve([b+Vector((0,1.55,0)),b+Vector((-.1,2.3,-.2)),Vector((1.5,3.3,.15)),Vector((.3,3.7,.12)),Vector((-.75,3.4,.2))],.075,cu)
def ring():
    studio('#5a2a1a','#c98a6a',(-.25,0,1.75),(-.25,-12.6,3.9),46,1200,.6)
    ir=mat('#5a6270',.35,.9); c1=mat('#f0a050',.25,.95); c2=mat('#ffd76a',.25,.9); wd=mat('#7a4a2a',.5,coat=.3); ctr=Vector((-1.0,0,1.95)); R=1.45; r=.27
    tor(R,r,ctr,ir,None,(math.pi/2,0,0))
    for a0,a1,m,n in((math.pi*.62,math.pi*1.38,c1,15),(-math.pi*.36,math.pi*.36,c2,13)):
        P=[]; N=n*18
        for i in range(N+1):
            u=i/N; q=a0+(a1-a0)*u; w=2*math.pi*n*u; rr=r+.075; o=Vector((math.cos(q),0,math.sin(q))); P.append(ctr+o*(R+rr*math.cos(w))+Vector((0,rr*math.sin(w),0)))
        curve(P,.07,m)
        s=-1 if m is c1 else 1
        for e,k in((P[0],0),(P[-1],1)):
            if s<0: curve([e,e+Vector((-.5,-.3,.1)),Vector((-4.0,-.7,.75+k*.25)),Vector((-4.1,-.7,.55))],.055,m)
            else: curve([e,e+Vector((.5,-.3,0)),Vector((1.6,-.5,.9+k*.2)),Vector((2.1+k*.35,-.55,.3))],.055,m)
    for X in(-1.75,-.25): box((.25,1.0,.42),(X,0,.21),wd,None,.05)
    box((2.0,1.15,.18),(-1.0,0,.09),wd,None,.05)
    box((.95,.75,1.05),(-4.05,-.6,.0),mat('#26304a',.4,coat=.5),None,.08); 
    b=Vector((2.8,-.1,1.35)); cyl(1.02,.42,b,wd,None,(math.pi/2-.12,0,0),.05); f=Vector((0,-.215,.03)); cyl(.88,.05,b+f,mat('#fff6e2',.6),None,(math.pi/2-.12,0,0)); tor(.92,.07,b+f,mat('#ffc545',.25,.9),None,(math.pi/2-.12,0,0)); box((1.5,.9,.3),(2.8,0,.15),wd,None,.06)
    ink=mat('#26304a',.6)
    for i in range(9):
        q=math.pi*(.18+.64*i/8); d=Vector((math.cos(q),-.02,math.sin(q))); rod(b+f+d*.6+Vector((0,-.05,0)),b+f+d*.76+Vector((0,-.05,0)),.018,ink)
    q=math.pi*.27; d=Vector((math.cos(q),0,math.sin(q))); rod(b+f+Vector((0,-.08,-.15)),b+f+d*.68+Vector((0,-.08,0)),.03,mat('#e4572e',.4)); sph(.08,b+f+Vector((0,-.08,-.15)),ink)
def twist():
    studio('#141a4a','#4a5ab0',(0,0,1.9),(1.6,-13.6,4.8),42,1100,.6)
    E=mat('#ff7a3d',.35,coat=.5,emit=.35); B=mat('#38c8e8',.35,coat=.5,emit=.35); ax=mat('#fff3d0',.4,emit=.6); n=66; L=9.4; x0=-4.7; A=1.35; z=1.95
    rod((x0-.4,0,z),(x0+L+.3,0,z),.04,ax); Ep=[];Bp=[]
    for i in range(n):
        u=i/(n-1); X=x0+L*u; s=math.sin(u*2*math.pi*2.25)*A; Ep.append(Vector((X,0,z+s))); Bp.append(Vector((X,-s,z)))
        if abs(s)>.05: rod((X,0,z),(X,0,z+s),.026,E); rod((X,0,z),(X,-s,z),.026,B)
    curve(Ep,.075,E); curve(Bp,.075,B); sph(.2,(x0+L+.45,0,z),mat('#fff7c0',.2,emit=12))
for w in WHICH: globals()[w](); render(f'/home/user/render/o_{w}.png',int(1200*SC),int(900*SC),SAM)
