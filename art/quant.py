import sys; sys.path.insert(0,'/home/user/render')
from lib import *
a=sys.argv; WHICH=a[1].split(','); SC=float(a[2]); SAM=int(a[3])
def studio(wall,amb,look,loc,lens,p=900,st=.45):
    reset(); world(amb,st); sweep(wall,7)
    area((-5,-7,8),look,p,4,'#fff3e2'); area((7,-5,4),look,p*.35,4,'#dbe8ff'); area((0,4,8),look,p*.4,3); cam(loc,look,lens)
def glow(p,e,col=(1,.8,.4)):
    l=D.lights.new('p','POINT'); l.energy=e; l.color=col; l.shadow_soft_size=.25; q=D.objects.new('p',l); q.location=p; C.collection.objects.link(q)
def gmat(c,ior=1.1,**k):
    g=mat(c,.04,trans=1,**k); g.node_tree.nodes['Principled BSDF'].inputs['IOR'].default_value=ior; return g

def gradmat(stops,e,axis=0):
    m=mat('#ffffff',.5); n=m.node_tree.nodes; l=m.node_tree.links; p=n['Principled BSDF']; t=n.new('ShaderNodeTexCoord'); s=n.new('ShaderNodeSeparateXYZ'); r=n.new('ShaderNodeValToRGB'); l.new(t.outputs['Generated'],s.inputs[0]); l.new(s.outputs[axis],r.inputs[0])
    c=r.color_ramp
    while len(c.elements)<len(stops): c.elements.new(.5)
    for q,(a,h) in zip(c.elements,stops): q.position=a; q.color=lin(h)
    l.new(r.outputs[0],p.inputs['Base Color']); l.new(r.outputs[0],p.inputs['Emission Color']); p.inputs['Emission Strength'].default_value=e; return m
def poker():
    studio('#4a1c42','#a06a98',(0,0,1.7),(0,-10.6,4.2),50,330,.3)
    ir=mat('#3b3f4a',.38,.85); wd=mat('#6b3f22',.55)
    lathe([(0,0),(1.25,0),(1.3,.1),(1.25,1.0),(1.15,1.05),(0,1.05)],(0,.2,0),wd)
    for z in(.25,.8): tor(1.285,.045,(0,.2,z),ir)
    box((1.7,1.0,.35),(0,.1,1.22),ir,None,.08); box((.9,.65,.5),(0,.1,1.55),ir,None,.12); box((2.6,1.05,.42),(-.1,.1,1.95),ir,None,.06); o=cyl(.42,1.5,(1.75,.1,1.98),ir,None,(0,math.pi/2,0),.02,.04); o.scale=(.5,1,1)
    gm=gradmat([(0,'#ffd873'),(.35,'#ff9a1f'),(.7,'#f2480c'),(1,'#a81a06')],1.9,2)
    P=[]
    for i in range(33): a=math.radians(-62+i*304/32); P.append((math.cos(a+math.pi)*.66,0,math.sin(a+math.pi)*.78))
    e=empty((-.1,-.05,2.98)); e.rotation_euler=(-.12,math.radians(90)*0,.12)
    c=curve(P,.13,gm,e); c.scale=(1,.62,1)
    for i in(5,8,11,21,24,27): p=P[i]; sph(.035,(p[0],-.085,p[2]),mat('#4a0c04',.8),e)
    glow((-.1,-.9,3.0),130,(1,.5,.2)); glow((-.1,.5,2.9),60,(1,.5,.2))
    import random; random.seed(4); sp=mat('#ffc860',.4,emit=9)
    for i in range(46): a=random.uniform(0,6.28); r=random.uniform(.5,2.6); sph(random.choice((.012,.018,.026)),(-.1+math.cos(a)*r,-.5+random.uniform(-.6,.6),2.7+abs(math.sin(a))*r*.75),sp)
    ham=mat('#8a919f',.3,.9); box((.5,.42,.42),(-2.35,-1.0,.24),ham,None,.07); rod((-2.35,-1.0,.24),(-3.7,-2.0,.1),.075,wd)
def zinc():
    studio('#4a1c42','#9a6a98',(0,0,1.7),(0,-11,3.6),50,420,.35)
    zn=mat('#cfd6e2',.18,1.0); br=mat('#d9a548',.25,.95); dk=mat('#3a2036',.4,coat=.5)
    cyl(1.0,.12,(.6,0,.06),br,None,(0,0,0),.04); rod((.6,0,.1),(.6,0,1.0),.09,br); cyl(1.45,.13,(.6,0,1.05),zn,None,(0,0,0),.04)
    e=empty((-2.35,-.2,3.55)); e.rotation_euler=(0,math.radians(128),0)
    lathe([(0,-.9),(.36,-.88),(.42,-.7),(.42,.2),(.58,.45),(.6,.55),(.5,.55),(.36,.3),(0,.3)],(0,0,0),dk,e); tor(.6,.05,(0,0,.53),br,e); cyl(.48,.04,(0,0,.42),mat('#b06aff',.3,emit=9),e,(0,0,0),0); tor(.43,.04,(0,0,-.5),br,e); tor(.43,.04,(0,0,-.1),br,e)
    rod((-2.7,-.2,3.8),(-3.3,-.1,3.1),.06,br); rod((-3.3,-.1,3.1),(-3.3,-.1,.1),.07,br); cyl(.65,.12,(-3.3,-.1,.06),br,None,(0,0,0),.04)
    glow((-1.4,-.4,2.75),160,(.65,.3,1)); pv=mat('#c58aff',.3,emit=4.5)
    d=Vector((.6,0,1.1))-Vector((-1.9,-.2,3.2)); L=d.length; u=d.normalized(); n=Vector((u.z,0,-u.x))
    for off,s in((-.28,.3),(.0,.62),(.3,.12)):
        P=[Vector((-1.9,-.2,3.2))+n*off+u*(L*(s+ i/60*.2))+n*(.11*math.sin(i/60*6.28*4)*math.sin(i/60*math.pi)) for i in range(61)]; curve(P,.028,pv)
    eb=mat('#4fb0ff',.2,emit=1.6,coat=1)
    for p,r in(((.2,-.4,1.75),.13),((.95,-.5,2.3),.14),((1.6,-.1,1.9),.13),((1.3,.2,3.05),.14),((2.35,-.4,2.75),.15),((.5,.2,2.85),.12),((2.1,-.2,3.75),.14)): sph(r,p,eb); glow(p,5,(.4,.7,1))
def bohr():
    studio('#4a1c42','#a878a4',(0,0,2.05),(0,-11.2,3.1),50,800,.45)
    br=mat('#d9a548',.22,.95); wd=mat('#5a2f1c',.35,coat=.6); rd=mat('#e0401c',.25,coat=.9); bl=mat('#c9d4ea',.3,coat=.7)
    lathe([(0,0),(1.15,0),(1.2,.1),(1.05,.25),(.5,.34),(0,.34)],(0,0,0),wd); rod((0,0,.3),(0,0,.95),.07,br); sph(.1,(0,0,.93),br)
    c=(0,0,2.45); tor(1.5,.05,c,br,None,(math.pi/2,0,0))
    a=tor(1.12,.04,c,br,None,(math.pi/2-.55,.35,0)); tor(.74,.035,c,br,None,(math.pi/2+.6,-.5,0)); rod((0,0,3.92),(0,0,2.4),.018,br)
    import random; random.seed(2)
    for i in range(13):
        z=1-2*(i+.5)/13; t=i*2.4; r=math.sqrt(1-z*z); sph(.15,(c[0]+math.cos(t)*r*.2,c[1]+math.sin(t)*r*.2,c[2]+z*.2),rd if i%2 else bl)
    el=mat('#4fb0ff',.2,emit=2.4,coat=1); q=math.radians(38); p=(math.cos(q)*1.5,0,2.45+math.sin(q)*1.5); sph(.17,p,el); glow((p[0],-.5,p[2]),30,(.4,.7,1))
    from mathutils import Euler,Vector as V
    v=V((1.12*math.cos(2.5),1.12*math.sin(2.5),0)); v.rotate(Euler((math.pi/2-.55,.35,0))); sph(.13,V(c)+v,el); glow(V(c)+v+V((0,-.4,0)),12,(.4,.7,1))
def nickel():
    studio('#4a1c42','#a878a4',(0,0,.7),(-3.2,-9.4,6.4),52,700,.5)
    ni=mat('#e2e6ee',.13,1.0); R=.4; s=.8
    for k in range(3):
        for j in range(-5,8):
            for i in range(-7,8): 
                x=i*s+(j%2)*s/2+(k%2)*.2; y=j*s*.866+(k%2)*.35
                if k<2 or (abs(x)<9): sph(R,(x,y,R*.9-(2-k)*.62),ni,None,(1,1,1),28)
    el=mat('#4fb0ff',.2,emit=3,coat=1); sph(.2,(-.4,-.6,2.7),el); glow((-.4,-.6,2.6),90,(.4,.7,1))
    w=mat('#7fd0ff',.3,emit=2.2)
    for i in range(5): 
        r=.55+i*.55; t=tor(r,.035-.004*i,(-.4,-.6,1.12+.02*i),w)

PL='#4a1c42'; PA='#a878a4'
def clockarrow():
    studio(PL,PA,(0,0,2.0),(0,-10.6,3.6),50,620,.4)
    br=mat('#d9a548',.22,.95); wh=mat('#fff6ea',.35,coat=.6); dk=mat('#3a1233',.4); wd=mat('#5a2f1c',.35,coat=.6)
    lathe([(0,0),(1.0,0),(1.05,.1),(.7,.3),(.25,.4),(.2,.6),(0,.6)],(0,.25,0),wd)
    e=empty((0,0,2.25)); R=1.62; q=(math.pi/2,0,0); cyl(R,.16,(0,.05,0),br,e,q,.03); cyl(R*.93,.05,(0,-.05,0),wh,e,q,0); tor(R*.965,.07,(0,-.06,0),br,e,q)
    for i in range(24): t=i*math.pi/12; b=i%6==0; rod((math.sin(t)*R*(.72 if b else .8),-.09,math.cos(t)*R*(.72 if b else .8)),(math.sin(t)*R*.87,-.09,math.cos(t)*R*.87),.035 if b else .016,dk,e)
    cols=['#3a6fd0','#7a5ad8','#b34fc4','#e0508f','#ff8a3d']
    for j,c in enumerate(cols):
        t=math.radians(-78+j*31); m=mat(c,.3,emit=(.5+.55*j),coat=.5); L=R*.66; w=.045+.012*j; y=-.13-.02*j
        rod((0,y,0),(math.sin(t)*L*.8,y,math.cos(t)*L*.8),w,m,e); o=cyl(w*2.9,.34,(math.sin(t)*L*.9,y,math.cos(t)*L*.9),m,e,(0,0,0),0,.0,32); o.rotation_mode='QUATERNION'; o.rotation_quaternion=Vector((math.sin(t),0,math.cos(t))).to_track_quat('Z','Y')
    sph(.13,(0,-.24,0),br,e)
def psi():
    studio(PL,PA,(0,0,.95),(0,-10.8,4.6),50,560,.4)
    g=mat('#b06adf',.12,trans=.75,coat=.6); g.node_tree.nodes['Principled BSDF'].inputs['IOR'].default_value=1.15
    n=90; V=[];F=[]; f=lambda x,y:2.35*math.exp(-((x+.25)**2/1.1+y*y/.8))+.85*math.exp(-((x-2.0)**2/.45+y*y/.55))+.06
    for j in range(n+1):
        for i in range(n+1): x=-3.6+7.2*i/n; y=-1.9+3.8*j/n; V.append((x,y,f(x,y)))
    F=[(j*(n+1)+i,j*(n+1)+i+1,(j+1)*(n+1)+i+1,(j+1)*(n+1)+i) for j in range(n) for i in range(n)]
    me=D.meshes.new('h'); me.from_pydata(V,[],F); me.update(); o=D.objects.new('h',me); C.collection.objects.link(o); me.materials.append(g)
    for p in me.polygons: p.use_smooth=True
    m=o.modifiers.new('s','SOLIDIFY'); m.thickness=.05
    ln=mat('#ffd6f6',.3,emit=1.2)
    for j in range(0,n+1,9): curve([(V[j*(n+1)+i][0],V[j*(n+1)+i][1],V[j*(n+1)+i][2]+.01) for i in range(0,n+1,2)],.012,ln)
    b=mat('#ffd24a',.2,emit=2.2,coat=1); p=(.72,-.42); z=f(*p); sph(.2,(p[0]+.08,p[1]-.08,z+.2),b); 
    
def balloon():
    studio(PL,PA,(0,0,1.75),(0,-10.6,3.0),50,650,.45)
    br=mat('#d9a548',.22,.95); bl=mat('#3f8fe8',.18,coat=1,emit=.35); wd=mat('#5a2f1c',.35,coat=.6)
    P=[]; N=60
    for i in range(N+1):
        u=-1+2*i/N; r=.98*max(0,1-abs(u)**5)**.5*(1-.8*math.exp(-(u/.2)**2)); P.append((r if 0<i<N else 0,u*2.35))
    e=empty((0,0,2.05)); e.rotation_euler=(0,math.pi/2,0); lathe(P,(0,0,0),bl,e); lathe([(0,0),(.05,.02),(.13,.2),(.15,.26),(.1,.28),(0,.26)],(0,0,2.32),bl,e)
    box((.5,1.3,.1),(0,0,.05),wd,None,.03); box((3.4,1.5,.12),(0,0,.06),wd,None,.04)
    for s in(-1,1): box((.34,.8,.16),(0,0,2.05+s*.3),br,None,.05)
    for s in(-1,1): rod((0,s*.33,.1),(0,s*.33,3.1),.05,br)
    box((.4,.9,.14),(0,0,3.12),br,None,.05); rod((0,0,2.4),(0,0,3.6),.07,br); rod((-.42,0,3.6),(.42,0,3.6),.05,br); sph(.09,(-.42,0,3.6),br); sph(.09,(.42,0,3.6),br)
def wall():
    studio(PL,PA,(.2,0,1.65),(-3.4,-10.2,3.7),48,520,.38)
    import random; random.seed(3); mo=mat('#c9b6c4',.9); bs=[mat(c,.8) for c in('#b0522f','#9c4527','#c0623a','#8a3c22')]
    box((.62,3.4,3.3),(.35,.6,1.65),mo,None,.02)
    for r in range(11):
        for i in range(-3,7):
            y=-1.05+i*.62+(r%2)*.31
            if -1.12<y-.0 and y<2.4: box((.7,.56,.24),(.35,y+.02,.17+r*.3),random.choice(bs),None,.025)
    b=mat('#4fb0ff',.2,emit=1.8,coat=1); sph(.42,(-.28,-.55,1.75),b); glow((-.7,-1.2,1.9),70,(.4,.7,1))
    for i,(d,r) in enumerate(((1.25,.4),(1.95,.36),(2.65,.3))): 
        m=mat('#7fc4ff',.2,trans=.9,emit=.55-.12*i); m.node_tree.nodes['Principled BSDF'].inputs['IOR'].default_value=1.03; sph(r,(d,-.55,1.75),m)
    glow((1.6,-.9,1.8),45,(.4,.7,1)); tr=mat('#7fc4ff',.3,emit=1.2)
    for z,l in((1.75,2.2),(1.98,1.6),(1.52,1.6)): rod((-.85-l,-.55,z),(-.85,-.55,z),.014,tr)
def magnet():
    studio(PL,PA,(-.3,.2,1.85),(-7.6,-7.4,3.9),50,650,.42)
    rd=mat('#d9301f',.25,coat=.9); stl=mat('#c9d0da',.2,1.0); wd=mat('#5a2f1c',.35,coat=.6); sv=mat('#f2f5fb',.15,1.0,emit=.25)
    P=[(.25+math.cos(math.radians(a))*1.25,0,1.95+math.sin(math.radians(a))*1.25) for a in range(-90,91,6)]
    def arm(z): return [(-1.0+i*.25,0,z) for i in range(5)]
    c=curve(arm(.7)+P+list(reversed(arm(3.2))),.36,rd)
    for z in(.7,3.2): cyl(.365,.62,(-1.3,0,z),stl,None,(0,math.pi/2,0),.04)
    lathe([(0,.36),(.32,.36),(.36,.3),(.12,-.42),(0,-.5)],(-1.05,0,2.62),stl); box((.62,.62,.3),(-1.05,0,1.2),stl,None,.06)
    box((3.2,1.3,.14),(.2,0,.07),wd,None,.04); rod((1.0,0,.1),(1.0,0,.6),.12,wd)
    for i in range(9): sph(.055,(-1.1,-3.1+i*.34,1.95),sv)
    for s in(-1,1):
        for i in range(10): y=.15+i*.36; sph(.055,(-1.15,y,1.95+s*(.05+.075*i+.012*i*i)),sv)
    
def catbox():
    studio(PL,PA,(.1,0,1.35),(-1.9,-10.4,4.0),50,800,.5)
    stl=mat('#aeb7c6',.32,.9); br=mat('#d9a548',.25,.95); inn=mat('#5d4a68',.7)
    W2,D2,H2=1.75,1.15,1.35; box((3.5,2.3,.1),(0,0,.06),stl,None,.03); box((3.5,.1,H2),(0,1.1,H2/2),stl,None,.03); box((3.3,.03,H2*.95),(0,1.03,H2/2),inn,None,.0)
    for s in(-1,1): box((.1,2.3,H2),(s*1.7,0,H2/2),stl,None,.03)
    box((3.5,.1,.62),(0,-1.1,.31),stl,None,.03); 
    for s in(-1,1):
        for z in(.1,.55): sph(.1,(s*1.66,-1.14,z),br)
        box((.24,.05,.6),(s*1.6,-1.17,.31),br,None,.02)
    l=box((3.5,2.3,.1),(0,2.0,1.95),stl,None,.03,(math.radians(62),0,0))
    og=mat('#f08a2c',.75,sss=.1); dk=mat('#b4520f',.8); wt=mat('#fff4e6',.75); pk=mat('#f2a49a',.6); ey=mat('#9be05a',.1,coat=1); bk=mat('#14101a',.1,coat=1)
    e=empty((-.35,-.1,.1)); e.rotation_euler=(0,0,-.12); lathe([(0,0),(.6,.02),(.68,.35),(.58,.85),(.4,1.25),(.25,1.42),(0,1.45)],(0,0,0),og,e); sph(.3,(0,-.42,.72),wt,e,(.85,.55,1.35))
    h=empty((0,-.12,1.72),e); h.rotation_euler=(.08,0,.12); sph(.52,(0,0,0),og,h,(1.08,.95,.9)); sph(.19,(-.13,-.42,-.16),wt,h,(1,.8,.75)); sph(.19,(.13,-.42,-.16),wt,h,(1,.8,.75)); sph(.055,(0,-.58,-.08),pk,h,(1.2,.8,.8))
    for s in(-1,1):
        o=cyl(.2,.44,(s*.33,.02,.52),og,h,(0,s*.32,0),.01,.02,4); o=cyl(.12,.3,(s*.33,-.09,.5),pk,h,(0,s*.32,0),.0,.01,4)
        sph(.125,(s*.21,-.42,.07),ey,h,(1,.6,1.08)); sph(.085,(s*.21,-.475,.07),bk,h,(.38,.5,1.1)); sph(.02,(s*.21+.03,-.525,.11),mat('#ffffff',.1,emit=2),h)
        for z in(-.03,.05,.12): rod((s*.2,-.5,-.14+z*.4),(s*.78,-.5,-.18+z*2.0),.006,wt,h)
        sph(.17,(s*.24,-.52,.12),wt,e,(.85,1.25,.7))
    for a in(-.16,0,.16): rod((a,-.33,.4),(a*.8,-.05,.49),.03,dk,h)
    for z in(.4,.65,.9): 
        for s in(-1,1): curve([(s*(.64-.1*(z-.4)),.15,z),(s*(.63-.1*(z-.4)),-.15,z),(s*(.48-.12*(z-.4)),-.4,z-.02)],.035,dk,e)
    curve([(.45,.4,.15),(.95,.35,.12),(1.05,-.2,.14),(.75,-.55,.16),(.5,-.66,.17)],.11,og,e)
    gl=mat('#d8ffe6',.05,trans=.95); gl.node_tree.nodes['Principled BSDF'].inputs['IOR'].default_value=1.2; gn=mat('#3fce74',.2,emit=.9,coat=.6)
    lathe([(0,0),(.32,.0),(.34,.05),(.12,.5),(.1,.8),(.13,.82),(.08,.82),(.08,.5),(.3,.06),(0,.04)],(1.1,-.3,.12),gl); lathe([(0,0),(.27,0),(.28,.03),(.19,.24),(0,.24)],(1.1,-.3,.17),gn); cyl(.1,.14,(1.1,-.3,.98),mat('#a86a3a',.8),None,(0,0,0),.02); glow((1.1,-.7,.6),14,(.4,1,.6))

def ior(m,v): m.node_tree.nodes['Principled BSDF'].inputs['IOR'].default_value=v; return m
def dice():
    studio(PL,PA,(0,0,1.6),(0,-10.6,3.6),50,620,.45)
    pip=mat('#fff6e0',.2,emit=1.6)
    def die(x,z,rot,c):
        e=empty((x,0,z)); e.rotation_euler=rot; g=mat(c,.12,trans=.35,coat=1,emit=.12); ior(g,1.25); box((1.35,1.35,1.35),(0,0,0),g,e,.2)
        q=.36
        for a,b in((-q,-q),(q,q),(-q,q),(q,-q),(0,0)): sph(.115,(a,-.68,b),pip,e,(1,.35,1))
        for a in(-q,0,q): sph(.115,(.68,a,a),pip,e,(.35,1,1)); sph(.115,(-.68,a,-a),pip,e,(.35,1,1))
        for a,b in((-q,-q),(q,q)): sph(.115,(a,b,.68),pip,e,(1,1,.35))
    die(-1.95,1.75,(.18,.22,.42),'#c0308f'); die(1.95,1.75,(.18,-.22,-.42),'#c0308f')
    th=mat('#e7a6ff',.3,emit=1.5)
    for ph in(0,math.pi/2,math.pi,3*math.pi/2): curve([(-1.2+2.4*i/60,.12*math.cos(i*.42+ph)*math.sin(math.pi*i/60),1.75+.3*math.sin(i*.42+ph)*math.sin(math.pi*i/60)) for i in range(61)],.02,th)
    glow((0,-.8,1.8),50,(.8,.4,1))
def gloves():
    studio(PL,PA,(.25,0,1.3),(-.6,-11,3.9),56,700,.5)
    st=mat('#aeb7c6',.32,.9); br=mat('#d9a548',.25,.95); inn=mat('#4a3856',.8); rd=mat('#d9301f',.75,sss=.08); wt=mat('#fff4e6',.8)
    def bx(x,y,s,left,pl):
        e=empty((x,y,.02)); e.scale=(s,s,s); e.rotation_euler=(0,0,.12 if left else -.12)
        if pl: e.location=(x,y,.95)
        box((2.1,1.5,.08),(0,0,.05),st,e,.02)
        for a in(-1,1): box((.08,1.5,.95),(a*1.01,0,.5),st,e,.02); box((2.1,.08,.95),(0,a*.71,.5),st,e,.02)
        for a in(-1,1):
            for b in(.12,.86): sph(.09,(a*.97,-.77,b),br,e)
        lid=box((2.14,1.5,.07),(0,1.28,1.5),st,e,.02,(math.radians(64),0,0))
        d=1 if left else -1
        cyl(.36,.4,(0,0,.82),wt,e,(0,0,0),.05); o=sph(.44,(0,0,1.32),rd,e,(1,.55,1.05))
        for i,(a,h,t) in enumerate(((-.33,.62,-.16),(-.12,.78,-.05),(.11,.74,.05),(.32,.56,.16))): rod((a*d,0,1.45),((a+t)*d,0,1.55+h),.125,rd,e); sph(.125,((a+t)*d,0,1.55+h),rd,e)
        rod((.3*d,-.05,1.2),(.74*d,-.12,1.62),.13,rd,e); sph(.13,(.74*d,-.12,1.62),rd,e)
    bx(-1.75,-.3,1.0,True,False)
    pl=mat('#c4552f',.95); sph(1.7,(2.1,1.6,-.8),pl,None); dk=mat('#8f3a20',.95)
    for a,b,c in((1.4,.2,.42),(2.6,.05,.3),(2.2,.25,.02)): sph(.2,(a,b,c),dk,None,(1,.5,.5))
    bx(2.1,1.2,.66,False,True)
def switches():
    studio(PL,PA,(0,0,1.3),(0,-11,4.2),50,650,.45)
    br=mat('#d9a548',.24,.95); wd=mat('#5a2f1c',.35,coat=.6); iv=mat('#fff1dc',.4,coat=.5); dk=mat('#20101e',.4)
    for s,ang,c in((-1,-.62,'#3fe07a'),(1,.62,'#ff4a34')):
        e=empty((s*1.75,0,0)); e.rotation_euler=(0,0,-s*.2); box((2.3,1.5,1.5),(0,0,.8),wd,e,.1); box((2.0,.06,1.2),(0,-.76,.8),br,e,.03)
        cyl(.42,.08,(0,-.82,.72),iv,e,(math.pi/2,0,0),.02)
        for t in(-.62,0,.62): sph(.055,(math.sin(t)*.62,-.82,.72+math.cos(t)*.62),dk if t!=ang else mat('#ffd24a',.3,emit=3),e)
        rod((0,-.9,.72),(math.sin(ang)*.52,-.98,.72+math.cos(ang)*.52),.05,dk,e); sph(.09,(math.sin(ang)*.52,-.98,.72+math.cos(ang)*.52),br,e); sph(.1,(0,-.9,.72),br,e)
        cyl(.3,.16,(0,0,1.62),br,e,(0,0,0),.03); sph(.36,(0,0,1.95),mat(c,.15,trans=.3,emit=1.5,coat=1),e); glow((s*1.75,-.9,2.3),22,(.4,1,.5) if s<0 else (1,.35,.2))
        for a in(-1,1):
            for b in(.3,1.3): sph(.05,(a*.92,-.8,b),dk,e)
    curve([(-.6,.1,.5),(-.3,-.1,.12),(0,-.2,.08),(.3,-.1,.12),(.6,.1,.5)],.05,mat('#c76bff',.3,emit=1.4))
def phone():
    studio(PL,PA,(.1,0,1.2),(-2.6,-10.3,4.3),50,650,.48)
    bk=mat('#1d1420',.18,coat=1); br=mat('#d9a548',.22,.95); iv=mat('#fff1dc',.4)
    lathe([(0,0),(1.35,0),(1.4,.12),(1.2,.35),(.85,.75),(.62,1.1),(.55,1.25),(0,1.28)],(0,0,0),bk); lathe([(1.36,.02),(1.45,.08),(1.38,.16)],(0,0,0),br)
    e=empty((0,-.78,.72)); e.rotation_euler=(math.radians(57),0,0); cyl(.62,.07,(0,0,0),br,e,(0,0,0),.02); cyl(.5,.05,(0,0,.05),bk,e,(0,0,0),.01)
    for i in range(10): t=math.radians(-60+i*30); cyl(.085,.05,(math.sin(t)*.38,math.cos(t)*.38,.075),iv,e,(0,0,0),0)
    cyl(.17,.06,(0,0,.09),br,e,(0,0,0),.02)
    for s in(-1,1): rod((s*.35,0,1.2),(s*.42,0,1.55),.07,br); rod((s*.42,-.22,1.62),(s*.42,.22,1.62),.06,br)
    rod((-.95,0,1.85),(.95,0,1.85),.13,bk); 
    for s in(-1,1): o=lathe([(0,0),(.36,0),(.4,.08),(.22,.3),(.12,.42),(0,.42)],(s*1.02,0,1.42),bk); sph(.17,(s*1.0,0,1.85),bk); cyl(.2,.05,(s*1.02,0,1.42),br,None,(0,0,0),.01)
    P=[(1.0,.45,.25)]+[(1.35+.75*i/40+.09*math.cos(i*1.5),.4-.9*i/40,.16+.09*math.sin(i*1.5)) for i in range(41)]; curve(P,.035,bk)
    th=mat('#c76bff',.3,emit=1.6); L=[(2.65+.62*math.cos(t*math.pi/24)*(1),-.55+.5*math.sin(t*math.pi/24)*math.cos(t*math.pi/24)*1.6,.72+.62*math.sin(t*math.pi/24)) for t in range(49)]; curve(L,.045,th); glow((2.65,-1.1,.9),30,(.8,.4,1))
def qchip():
    studio(PL,PA,(0,0,2.1),(-2.2,-10.8,2.9),58,1300,.75)
    br=mat('#e0aa4a',.2,1.0); cu=mat('#c9714a',.25,1.0); dk=mat('#20101e',.4); st=mat('#c9d0da',.2,1.0)
    Z=[3.95,3.2,2.45,1.75,1.15]; R=[1.45,1.25,1.05,.85,.62]
    for z,r in zip(Z,R): cyl(r,.09,(0,0,z),br,None,(0,0,0),.02)
    for a in range(4): t=a*math.pi/2+.5; rod((math.cos(t)*.45,math.sin(t)*.45,3.95),(math.cos(t)*.45,math.sin(t)*.45,1.15),.045,st)
    for i in range(4):
        z0,z1,r=Z[i],Z[i+1],R[i+1]*.86
        for a in range(14):
            t=a*2*math.pi/14; h=z0-z1; P=[]
            for q in range(25):
                u=q/24; w=.09*math.sin(u*math.pi)*math.sin(u*math.pi*6); P.append((math.cos(t+w/r)*r,math.sin(t+w/r)*r,z0-u*h))
            curve(P,.02,cu if a%2 else br)
    cyl(.2,.5,(0,0,.88),br,None,(0,0,0),.02); box((.72,.72,.07),(0,0,.6),br,None,.02); box((.46,.46,.06),(0,0,.55),mat('#8b5cff',.2,emit=3.5),None,.01); box((.5,.05,.4),(0,-.3,.75),dk,None,.01)
    P=[(math.cos(t*.42)*.5,math.sin(t*.42)*.5,2.05-t*.004) for t in range(60)]; curve(P,.035,st); glow((0,-.7,.2),40,(.6,.35,1))
def meter():
    studio(PL,PA,(0,0,1.75),(-1.4,-10.8,3.3),50,650,.45)
    br=mat('#d9a548',.22,.95); wd=mat('#5a2f1c',.35,coat=.6); iv=mat('#fff4e0',.5); dk=mat('#20101e',.4)
    box((3.5,1.2,2.9),(0,.2,1.6),wd,None,.16); box((3.9,1.6,.2),(0,.2,.1),wd,None,.05); box((3.0,.05,2.3),(0,-.42,1.7),br,None,.03); box((2.8,.05,2.1),(0,-.45,1.7),iv,None,.02)
    c=(0,-.5,.95)
    for i in range(13): t=math.radians(-54+i*9); b=i%3==0; rod((math.sin(t)*(1.32 if b else 1.4),-.49,.95+math.cos(t)*(1.32 if b else 1.4)),(math.sin(t)*1.52,-.49,.95+math.cos(t)*1.52),.024 if b else .013,dk)
    for t,cl,em in((-38,'#7a3fd0',1.0),(38,'#e0508f',1.0)):
        for d,w in((0,.034),(4,.015),(-4,.015),(8,.008),(-8,.008)): q=math.radians(t+d); rod((0,-.56,.95),(math.sin(q)*1.3,-.56,.95+math.cos(q)*1.3),w,mat(cl,.3,emit=em))
    sph(.14,c,br)
    for s in(-1,1): cyl(.13,.1,(s*1.1,-.5,.85),br,None,(math.pi/2,0,0),.03); lathe([(0,0),(.13,0),(.13,.12),(.05,.16),(.05,.26),(.1,.3),(.1,.36),(0,.38)],(s*1.2,.2,3.04),br)
def branches():
    studio(PL,PA,(0,0,2.0),(0,-11,3.0),50,560,.4)
    import random; random.seed(11); cols=['#ff9a4a','#ff6a8a','#d25cd8','#8f62ff','#4f8dff','#46c4e8']
    lathe([(0,0),(1.1,0),(1.1,.1),(.6,.2),(.2,.34),(0,.34)],(0,0,0),mat('#d9a548',.22,.95))
    def grow(p,a,b,l,n,h,w):
        q=(p[0]+math.sin(a)*l,p[1]+b*l*.5,p[2]+math.cos(a)*l); m=mat(cols[min(5,int(h*6))],.2,emit=.9+.35*(6-n)*.4,coat=.6)
        mid=((p[0]+q[0])/2+.05*random.uniform(-1,1),(p[1]+q[1])/2,(p[2]+q[2])/2+.04); curve([p,mid,q],w,m); sph(w*1.5,q,m)
        if n==0: sph(.06,q,mat('#fff2c8',.3,emit=2.6)); return
        for s,hh in((-1,h-.5/2**(6-n)/1.0),(1,h+.5/2**(6-n)/1.0)): grow(q,a*.86+s*(.2+.052*n),b*.6+random.uniform(-.6,.6),l*.8,n-1,max(0,min(.99,hh)),w*.74)
    grow((0,0,.3),0,0,.98,5,.5,.095)
def rider():
    studio(PL,PA,(0,0,.75),(-1.5,-10.6,5.0),50,620,.42)
    n=130; V=[]; f=lambda x,y:.62+.34*math.cos(3.6*math.hypot(x+3.6,(y-.9)*1.0))*math.exp(-.02*(x+3.6)**2)+.0+.3*math.cos(3.6*math.hypot(x+3.6,(y+.9)))*math.exp(-.02*(x+3.6)**2)*.9
    for j in range(n+1):
        for i in range(n+1): x=-3.3+6.6*i/n; y=-1.9+3.8*j/n; V.append((x,y,f(x,y)*.75))
    F=[(j*(n+1)+i,j*(n+1)+i+1,(j+1)*(n+1)+i+1,(j+1)*(n+1)+i) for j in range(n) for i in range(n)]
    me=D.meshes.new('w'); me.from_pydata(V,[],F); me.update(); o=D.objects.new('w',me); C.collection.objects.link(o); me.materials.append(mat('#6a3fc8',.12,.25,coat=1))
    for p in me.polygons: p.use_smooth=True
    m=o.modifiers.new('s','SOLIDIFY'); m.thickness=.12
    px,py=.95,-.25; z=f(px,py)*.75; sph(.24,(px,py,z+.24),mat('#ffd24a',.15,emit=1.3,coat=1)); glow((px-.2,py-.8,z+1.0),18,(1,.8,.4))
    curve([(-3.2+i*.1,(-.9+.65*(i/41)**.8)+.05*math.sin(i*.6),f(-3.2+i*.1,-.9+.65*(i/41)**.8)*.75+.04) for i in range(42)],.022,mat('#ffe9a8',.3,emit=2.4))
def dominoes():
    studio(PL,PA,(0,0,.85),(-3.0,-10,4.6),50,650,.48)
    N=17; P=[]
    for i in range(N): t=i/(N-1); P.append((-3.0+6.0*t,1.15*math.sin(t*math.pi*1.7)-.2,t))
    iv=mat('#fff1dc',.28,coat=.9); vi=mat('#92307d',.28,coat=.9); gl=mat('#ff7ad0',.25,emit=2.6)
    for i,(x,y,t) in enumerate(P):
        a=P[min(N-1,i+1)]; b=P[max(0,i-1)]; ang=math.atan2(a[1]-b[1],a[0]-b[0]); e=empty((x,y,0)); e.rotation_euler=(0,0,ang); tip=max(0,1.12-i*.2) if i<6 else 0; h=empty((.08,0,.0),e); h.rotation_euler=(0,tip,0)
        m=gl if i==0 else (iv if i%2 else vi); box((.17,.62,1.22),(-.08,0,.62),m,h,.05); box((.18,.5,.025),(-.08,0,.62),mat('#d9a548',.25,.95),h,0)
        for s in(-1,1):
            for q in(-.13,.13): sph(.045,(-.17,q*s,.62+s*.3),mat('#2a1028',.4) if i%2 else iv,h)
for w in WHICH: globals()[w](); render(f'/home/user/render/o_{w}.png',int(1200*SC),int(900*SC),SAM)
