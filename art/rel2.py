import sys; sys.path.insert(0,'/home/user/render')
from lib import *
a=sys.argv; WHICH=a[1].split(','); SC=float(a[2]); SAM=int(a[3])
def studio(wall,amb,look,loc,lens,p=900,st=.45):
    reset(); world(amb,st); sweep(wall,7)
    area((-5,-7,8),look,p,4,'#fff3e2'); area((7,-5,4),look,p*.35,4,'#dbe8ff'); area((0,4,8),look,p*.4,3); cam(loc,look,lens)
def glow(p,e,col=(1,.8,.4)):
    l=D.lights.new('p','POINT'); l.energy=e; l.color=col; l.shadow_soft_size=.25; q=D.objects.new('p',l); q.location=p; C.collection.objects.link(q)
def runner(X,Y,s,shirt='#2f9a78',arm=(.9,-.3,1.35)):
    e=empty((X,Y,0)); e.scale=(s,)*3; sk=mat(SKIN,.5,sss=.15); sh=mat(shirt,.7); dk=mat('#26304a',.5,coat=.3); br=mat('#7a3a1a',.4,coat=.5)
    k,h,hm=twin(e,(0,0,1.35),shirt,'#5a3420',.95); h.rotation_euler=(0,0,1.0)
    rod((-.05,-.2,1.0),(.5,-.25,.75),.15,dk,e); rod((.5,-.25,.75),(.45,-.25,.2),.13,dk,e); sph(.17,(.55,-.27,.14),br,e,(1.4,.8,.75))
    rod((-.08,.2,1.0),(-.45,.2,.65),.15,dk,e); rod((-.45,.2,.65),(-.95,.2,.72),.13,dk,e); sph(.17,(-1.02,.2,.68),br,e,(.75,.8,1.3))
    rod((.1,-.42,1.55),(.45,-.55,1.25),.1,sh,e); rod((.45,-.55,1.25),arm,.085,sk,e); sph(.13,arm,sk,e); return e
def rocket(par,rd,wh,br,wn):
    lathe([(0,-1.6),(.42,-1.55),(.56,-1.0),(.6,-.1),(.5,.8),(.28,1.45),(.08,1.78),(0,1.82)],(0,0,0),rd,par)
    for z in(-.55,.45): tor(.585 if z<0 else .56,.05,(0,0,z),wh,par)
    cyl(.34,.26,(0,0,-1.66),br,par,(0,0,0),.04)
    for i in range(3):
        t=i*2*math.pi/3-.5; o=box((.7,.09,.85),(.78*math.cos(t),.78*math.sin(t),-1.3),wh,par,.04,(0,0,t))
    tor(.2,.05,(0,-.585,.05),br,par,(math.pi/2,0,0)); sph(.19,(0,-.53,.05),wn,par,(1,.5,1))
def muons():
    studio('#24408f','#7f9fe8',(0,0,1.75),(4.2,-11.2,4.6),46,950,.5)
    gr=mat('#4fae5a',.7); wd=mat('#7a4a2a',.55); cr=mat('#fff3dc',.45,coat=.4); rd=mat('#e4572e',.4,coat=.5); dk=mat('#5a3420',.5)
    box((4.2,3.2,.35),(0,0,.17),wd,None,.08); box((4.1,3.1,.16),(0,0,.42),gr,None,.07)
    box((.75,.65,.55),(.3,-.35,.77),cr,None,.03)
    me=D.meshes.new('r'); me.from_pydata([(-.5,-.42,0),(.5,-.42,0),(.5,.42,0),(-.5,.42,0),(-.5,0,.45),(.5,0,.45)],[],[(0,1,5,4),(2,3,4,5),(0,4,3),(1,2,5),(3,2,1,0)]); o=D.objects.new('r',me); o.location=(.3,-.35,1.04); C.collection.objects.link(o); me.materials.append(rd)
    box((.16,.03,.32),(.3,-.69,.67),dk,None,.01)
    for X,Y,s in((-1.2,.5,1),(-1.6,-.4,.75),(1.5,.6,.9)):
        cyl(.06*s,.3*s,(X,Y,.6),wd); cyl(.3*s,.75*s,(X,Y,.75+.35*s),mat('#2f8a4a',.7),None,(0,0,0),.02,.02)
    for i,(c,z) in enumerate((('#9fd0ff',2.0),('#6fa8f0',2.85),('#4a7fd8',3.7))):
        g=mat(c,.12,trans=.75,coat=.6); g.node_tree.nodes['Principled BSDF'].inputs['IOR'].default_value=1.1; box((4.0,3.0,.16),(0,0,z),g,None,.08)
    for X in(-2.0,2.0):
        for Y in(-1.5,1.5): rod((X,Y,.4),(X,Y,3.8),.05,mat('#d9a548',.25,.95))
    go=mat('#ffd24a',.3,emit=2.0); hd=mat('#fff3b0',.2,emit=5)
    random.seed(5)
    for i,(X,Y,z,d) in enumerate(((-1.35,-.9,.95,.1),(1.25,-.9,1.5,-.08),(-.55,-1.0,2.35,.12),(.9,-.2,3.1,.05),(-1.3,.2,3.2,-.1),(.2,-1.0,1.75,.0),(1.6,-.9,2.5,.1),(-.3,.4,4.2,0))):
        p=Vector((X,Y,z)); sph(.085,p,hd); q=Vector((-d,0,1)).normalized(); lathe([(0,0),(.055,.02),(.03,.6),(0,1.15)],p,go,None,(0,-d,0))
    glow((0,-1.6,2.2),110)
def squash():
    studio('#25349a','#6f86e8',(0,0,1.75),(0,-11.8,3.0),47,1050,.5)
    rd=mat('#e4572e',.28,coat=.8); wh=mat('#fff6ea',.35,coat=.5); br=mat('#d9a548',.25,.95); wn=mat('#7fc4ff',.1,emit=.5,coat=1); wd=mat('#6a3a22',.45,coat=.5); fl=mat('#ff8a1f',.4,emit=1.4); go=mat('#ffc545',.4,emit=.8)
    e=empty((-1.75,0,1.15)); e.rotation_euler=(0,math.pi/2,0); rocket(e,rd,wh,br,wn)
    for X in(-2.7,-.95): box((.18,.9,.62),(X,0,.31),wd,None,.04)
    box((3.0,1.1,.12),(-1.75,0,.06),wd,None,.04)
    f=empty((1.75,0,2.65)); f.scale=(.42,1,1); g=empty((0,0,0)); g.parent=f; g.rotation_euler=(0,math.pi/2,0); rocket(g,rd,wh,br,wn)
    lathe([(0,0),(.3,-.1),(.26,-.7),(.1,-1.5),(0,-1.8)],(0,0,-1.75),fl,g)
    for z,L,X in((3.35,.9,.55),(2.95,.6,.3),(2.3,.75,.35),(1.95,1.0,.6)): rod((X-L,0,z),(X,0,z),.03,wh)
def walkway():
    studio('#2a3f9a','#7f97ea',(0,0,1.95),(-3.6,-11.2,4.9),46,1000,.5)
    be=mat('#1c2440',.55,coat=.3); yl=mat('#ffd24a',.4)
    for i,(c,L) in enumerate((('#2050c0',6.4),('#0b8a78',4.8),('#e4672e',3.2))):
        z=.3+i*.62; m=mat(c,.3,coat=.7); box((L,1.9-.2*i,.5),(0,0,z),m,None,.2); box((L-.3,1.6-.2*i,.08),(0,0,z+.26),be,None,.03)
        for j in range(int(L/.62)):
            X=-L/2+.45+j*.62; Y=-(1.9-.2*i)/2-.012
            rod((X-.08,Y,z+.13),(X+.07,Y,z),.032,yl); rod((X+.07,Y,z),(X-.08,Y,z-.13),.032,yl)
        for q in(-L/2+.02,L/2-.02): cyl(.1,1.7-.2*i,(q,0,z),mat('#c3ccdc',.25,.9),None,(math.pi/2,0,0),.02)
    e=runner(0,0,.86,'#ffb52e',(.95,-.6,1.5)); e.location.z=1.84
    wh=mat('#ffffff',.5,emit=.6)
    for z,L in((3.6,.9),(3.1,1.2),(2.6,.8)): rod((-1.1-L,-.1,z),(-1.1,-.1,z),.028,wh)
def cone():
    studio('#1b2668','#5f78d8',(0,0,2.0),(2.6,-11.4,4.2),46,700,.4)
    g=mat('#ffc860',.08,trans=.9,coat=.4); g.node_tree.nodes['Principled BSDF'].inputs['IOR'].default_value=1.08; b=mat('#7fb4ff',.08,trans=.9,coat=.4); b.node_tree.nodes['Principled BSDF'].inputs['IOR'].default_value=1.08
    P=2.0
    lathe([(.02,0),(1.75,1.75),(1.71,1.76),(.01,.05)],(0,0,P),g); lathe([(.02,0),(1.75,-1.75),(1.71,-1.76),(.01,-.05)],(0,0,P),b)
    gg=mat('#ffd24a',.3,emit=1.6); bb=mat('#7fb4ff',.3,emit=1.3)
    for r in(.6,1.2,1.75): tor(r,.03,(0,0,P+r),gg); tor(r,.03,(0,0,P-r),bb)
    for i in range(8):
        t=i*math.pi/4; c,s=math.cos(t)*1.75,math.sin(t)*1.75; rod((0,0,P),(c,s,P+1.75),.012,gg); rod((0,0,P),(c,s,P-1.75),.012,bb)
    ln=mat('#8fa8ff',.4,emit=.5)
    for i in range(-5,6): rod((i*.7,-3.5,P),(i*.7,3.5,P),.008,ln); rod((-3.5,i*.7,P),(3.5,i*.7,P),.008,ln)
    wl=mat('#ff5a3c',.3,emit=1.2); pts=[(.35*math.sin(i*.35)*min(1,abs(i-12)/6),.0,P-1.7+i*3.4/24) for i in range(25)]
    for p,q in zip(pts,pts[1:]): rod(p,q,.045,wl); sph(.045,q,wl)
    sph(.15,(0,0,P),mat('#ffffff',.2,emit=6)); glow((0,-.9,P),130,(1,.85,.6))
def barn():
    studio('#3f7fd0','#a9c8ff',(0,0,1.4),(-2.4,-13.2,4.2),46,1100,.55)
    gr=mat('#5fae5a',.7); rd=mat('#c8361f',.45,coat=.4); wh=mat('#fff6ea',.45,coat=.4); dk=mat('#4a2018',.6); go=mat('#ffc545',.35,coat=.6); po=mat('#ff8a1f',.35,coat=.7)
    cyl(6.2,.12,(0,.6,.0),gr,None,(0,0,0),.05)
    X=1.9
    box((2.3,.14,1.7),(X,1.0,.95),rd,None,.02); box((2.3,.14,.55),(X,-1.0,1.52),rd,None,.02); box((2.2,1.9,.05),(X,0,.09),dk,None,.01)
    for sx in(-1.1,1.1):
        for y in(-.86,.86): box((.12,.4,1.7),(X+sx,y,.95),rd,None,.02)
        box((.12,2.0,.35),(X+sx,0,1.65),rd,None,.02)
        for y,s in((-.68,-1),(.68,1)): box((.05,.62,1.35),(X+sx+(-.28 if sx<0 else .28),y*1.42,.78),wh,None,.02,(0,0,(1 if sx<0 else -1)*s*.9))
        V=[(X+sx,-1.05,1.78),(X+sx,1.05,1.78),(X+sx,.62,2.45),(X+sx,0,2.75),(X+sx,-.62,2.45)]; me=D.meshes.new('g'); me.from_pydata(V,[],[(0,1,2,3,4)]); o=D.objects.new('g',me); C.collection.objects.link(o); me.materials.append(rd)
    for (y1,z1),(y2,z2) in zip([(-1.18,1.7),(-.66,2.5),(0,2.83),(.66,2.5)],[(-.66,2.5),(0,2.83),(.66,2.5),(1.18,1.7)]):
        L=math.hypot(y2-y1,z2-z1); box((2.6,L+.06,.09),(X,(y1+y2)/2,(z1+z2)/2),wh,None,.03,(math.atan2(z2-z1,y2-y1),0,0))
    for sx in(-.75,0,.75): box((.3,.04,.24),(X+sx,-1.08,1.52),wh,None,.02)
    for sx in(-1.1,1.1):
        for q in(-.96,): rod((X+sx,q,.1),(X+sx,q,1.7),.05,wh)
    rod((X-1.1,-1.02,1.25),(X+1.1,-1.02,1.25),.045,wh)
    runner(-2.7,-.05,.62,'#ffb52e',(.75,-.62,1.25))
    rod((-5.2,-.42,.8),(.7,-.42,.8),.075,po)
    for i in range(7): sph(.1 if i in(0,6) else .083,(-5.2+i*5.9/6,-.42,.8),go)
def emc():
    studio('#20306f','#7f92d8',(0,0,1.85),(0,-11.8,3.4),46,850,.42)
    br=mat('#d9a548',.22,.95); wd=mat('#6a3a22',.45,coat=.5); st=mat('#dfe6f2',.18,.95)
    cyl(1.0,.25,(0,0,.12),wd,None,(0,0,0),.06); cyl(.6,.14,(0,0,.3),br,None,(0,0,0),.04); lathe([(.12,0),(.16,.3),(.08,.6),(.08,2.4),(.14,2.7),(.05,2.9),(0,2.95)],(0,0,.3),br)
    t=.16; L=2.3; c,s=math.cos(t)*L,math.sin(t)*L; pl=(-c,0,3.05-s); pr=(c,0,3.05+s); rod(pl,pr,.07,br); sph(.16,(0,-.02,3.05),br)
    def pan(p,d):
        z=p[2]-d; lathe([(0,-.24),(.55,-.18),(.95,.02),(1.0,.08),(.93,.05),(.5,-.12),(0,-.17)],(p[0],0,z),br)
        for q in range(3): u=q*2.094+.5; rod(p,(p[0]+.97*math.cos(u),.97*math.sin(u),z+.06),.012,br)
        sph(.08,p,br); return z
    zl=pan(pl,1.75); zr=pan(pr,1.75)
    P=[(-.34,.1),(-.34,-.62)]+[(-.34+.24*(1-math.cos(q)),-.62-.24*math.sin(q)) for q in [i*math.pi/8 for i in range(1,9)]]+[(.14,.62)]+[(.14-.19*(1-math.cos(q)),.62+.19*math.sin(q)) for q in [i*math.pi/8 for i in range(1,9)]]+[(-.24,-.5)]+[(-.24+.14*(1-math.cos(q)),-.5-.14*math.sin(q)) for q in [i*math.pi/8 for i in range(1,9)]]+[(.04,.45)]
    e=empty((pl[0]+.05,-.1,zl+.72)); e.rotation_euler=(-.25,.35,.0)
    V=[(x*1.05,0,-z*.9) for x,z in P]
    for p,q in zip(V,V[1:]): rod(p,q,.05,st,e); sph(.05,q,st,e)
    sph(.05,V[0],st,e)
    random.seed(8); wn=mat('#ffd76a',.4,emit=2.2)
    cs=[mat(q,.45,coat=.4) for q in('#3a56b8','#4a6ad0','#2f4596','#5f7fe0')]
    for i in range(-3,4):
        for j in range(-3,4):
            x,y=i*.23,j*.23
            if math.hypot(x,y)>.72: continue
            h=.25+random.random()*.45+.75*math.exp(-(x*x+y*y)*5); box((.18,.18,h),(pr[0]+x,y,zr-.1+h/2),random.choice(cs),None,.01)
            for z in range(int(h/.11)-1):
                for q in(-.045,.045):
                    if random.random()<.72: box((.035,.01,.05),(pr[0]+x+q,y-.092,zr+.02+z*.11),wn,None,.002)
    glow((pr[0],-1.0,zr+.7),45)
for w in WHICH: globals()[w](); render(f'/home/user/render/o_{w}.png',int(1200*SC),int(900*SC),SAM)
