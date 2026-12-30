import sys; sys.path.insert(0,'/home/user/render')
from lib import *
a=sys.argv; WHICH=a[1].split(','); SC=float(a[2]); SAM=int(a[3])
def glow(p,e,col=(1,.6,.25),s=.3):
    l=D.lights.new('p','POINT'); l.energy=e; l.color=col; l.shadow_soft_size=s; q=D.objects.new('p',l); q.location=p; C.collection.objects.link(q)
def stars(n,seed=3,y=(14,30),w=22):
    import random; random.seed(seed); m=[mat(c,.5,emit=e) for c,e in(('#ffffff',3),('#a9c8ff',2.5),('#ffd9a0',2.5))]
    for i in range(n):
        Y=random.uniform(*y); sph(random.choice((.02,.03,.03,.055))*(Y+12)/22,(random.uniform(-w,w),Y,random.uniform(-w*.8,w*.8)),random.choice(m),None,(1,1,1),10)
def grid(fn,nx,ny,m,line,every=4,lr=.012):
    v=[fn(i/nx,j/ny) for j in range(ny+1) for i in range(nx+1)]; f=[(j*(nx+1)+i,j*(nx+1)+i+1,(j+1)*(nx+1)+i+1,(j+1)*(nx+1)+i) for j in range(ny) for i in range(nx)]
    me=D.meshes.new('g'); me.from_pydata(v,[],f); me.update(); o=D.objects.new('g',me); C.collection.objects.link(o); me.materials.append(m)
    for p in me.polygons: p.use_smooth=True
    for i in range(0,nx+1,every): poly([v[j*(nx+1)+i] for j in range(ny+1)],lr,line)
    for j in range(0,ny+1,every): poly([v[j*(nx+1)+i] for i in range(nx+1)],lr,line)
def poly(p,r,m):
    c=D.curves.new('c','CURVE'); c.dimensions='3D'; c.bevel_depth=r; c.bevel_resolution=2; s=c.splines.new('POLY'); s.points.add(len(p)-1)
    for a,b in zip(s.points,p): a.co=(*b,1)
    o=D.objects.new('c',c); C.collection.objects.link(o); c.materials.append(m)
def hole(p,r,tilt=1.2):
    bl=mat('#000000',1); bl.node_tree.nodes['Principled BSDF'].inputs['Specular IOR Level'].default_value=0; sph(r,p,bl,None,(1,1,1),64)
    for i,(c,e) in enumerate((('#fff0c0',7),('#ffc04a',5),('#ff8a2a',3),('#d9501a',1.6))): tor(r*(1.16+i*.13),r*.055,p,mat(c,.4,emit=e),None,(tilt,0,.0))
def ripple():
    reset(); world('#0a1030',.6); stars(140)
    m=mat('#1f56e0',.28,coat=.8); ln=mat('#9fc4ff',.4,emit=.5)
    def z(x,y):
        r=math.hypot(x,y); t=math.atan2(y,x); w=min(1,(r/2.4)**2)*math.exp(-r/16)
        d=sum(-.75*math.exp(-((x-px)**2+(y-py)**2)/.55) for px,py in((-1.05,-.35),(1.05,.35)))
        return .62*w*math.cos(2*t-1.55*r+.6)+d
    grid(lambda u,v:((u-.5)*22,-7.5+v*19,z((u-.5)*22,-7.5+v*19)),220,190,m,ln,5,.013)
    for x,y,r in((-1.05,-.35,.5),(1.05,.35,.42)): hole((x,y,.12),r,1.05); glow((x,y-.9,1.2),60)
    area((-8,2,9),(0,0,0),1500,5,'#bcd2ff'); area((8,-6,7),(0,0,0),260,7,'#ffd9c0'); cam((0,-11.5,6.6),(0,.4,-.2),40)
def noodle():
    reset(); world('#0c1238',.7); stars(150)
    hole((1.7,2.2,-2.0),1.75,1.25); glow((1.0,-.3,-.7),260); glow((-.4,-3,2),30)
    e=empty((-1.55,-.6,2.55)); e.rotation_euler=(0,-.55,0)
    k,h,hm=twin(e,(0,0,0),'#2f9a78','#5a3420',.72); h.rotation_euler=(.1,0,.2)
    sh=mat('#2f9a78',.7); sk=mat(SKIN,.5,sss=.15); dk=mat('#33406a',.6); sm=mat('#7a3a1a',.4,coat=.5); g=mat('#ffffff',.1,trans=1); g.node_tree.nodes['Principled BSDF'].inputs['IOR'].default_value=1.02
    lathe([(0,-1.9),(.12,-1.85),(.17,-1.2),(.25,-.7),(.31,-.35),(.3,0),(0,.1)],(0,0,0),sh,e)
    for s in(-1,1):
        curve([(s*.08,0,-1.7),(s*.1,0,-2.1),(s*.13,-.03,-2.7),(s*.08,0,-3.4),(s*.05,0,-4.0)],.075,dk,e); sph(.12,(s*.06,-.07,-4.08),sm,e,(.75,1.2,1.3))
        curve([(s*.24,0,.02),(s*.55,-.1,.22),(s*.7,-.15,.55),(s*.78,-.15,.95)],.075,sh,e); sph(.1,(s*.78,-.15,1.02),sk,e)
    area((-6,-8,7),(0,0,1.5),900,4,'#e8efff'); area((5,-6,-1),(0,0,0),300,4,'#ffb070'); cam((0,-14.2,1.3),(.35,0,.45),46)
def worm():
    reset(); world('#0c1238',.7); stars(120)
    m=mat('#2458e0',.3,coat=.7); ln=mat('#b4d2ff',.4,emit=1.3); vi=mat('#c07aff',.3,emit=2.2); H=1.55; b=.62
    def sheet(s):
        def f(u,v):
            x=(u-.5)*13; y=-4.2+v*9.6; r=math.hypot(x,y)
            return(x,y,s*H)
        v=[];nr=46;na=96
        for j in range(nr+1):
            q=j/nr; r=b+6.6*q**2.3; z=s*H*(1-(1-min(1,q/.62))**2.6)
            v.append([(r*math.cos(2*math.pi*i/na),r*math.sin(2*math.pi*i/na)*.86,z) for i in range(na+1)])
        fl=[p for R in v for p in R]; F=[(j*(na+1)+i,j*(na+1)+i+1,(j+1)*(na+1)+i+1,(j+1)*(na+1)+i) for j in range(nr) for i in range(na) if fl[(j+1)*(na+1)+i][1]>-4.5]
        me=D.meshes.new('g'); me.from_pydata(fl,[],F); me.update(); o=D.objects.new('g',me); C.collection.objects.link(o); me.materials.append(m)
        for p in me.polygons: p.use_smooth=True
        for i in range(0,na,4): poly([R[i] for R in v if R[i][1]>-4.5],.014,ln)
        for j in range(2,nr+1,3): 
            P=[p for p in v[j][na//4:]+v[j][1:na//4+1]]
            if min(p[1] for p in P)>-4.5: poly(P,.014,ln)
    sheet(1); sheet(-1)
    for z in(-.22,0,.22): tor(b+.03,.035,(0,0,z),vi)
    glow((0,-1.6,0),90,(.75,.45,1)); glow((0,0,0),160,(.75,.5,1)); glow((0,0,1.9),60,(.8,.7,1))
    e=empty((-1.5,-.9,2.75)); e.rotation_euler=(0,2.05,.35); e.scale=(.62,)*3; rd=mat('#e4572e',.3,coat=.8); wh=mat('#fffaf0',.3,coat=.7)
    lathe([(0,-.8),(.3,-.8),(.42,-.3),(.4,.3),(.22,.9),(0,1.25)],(0,0,0),wh,e); lathe([(.235,.86),(.23,.9),(.1,1.2),(0,1.32)],(0,0,0),rd,e); lathe([(0,-.98),(.24,-.98),(.2,-.78),(0,-.78)],(0,0,0),mat('#8f9bb8',.3,.9),e)
    for i in range(3): t=i*2.094+.5; box((.5,.05,.55),(math.cos(t)*.5,math.sin(t)*.5,-.68),rd,e,.02,(0,0,t))
    lathe([(0,-1.9),(.09,-1.5),(.17,-1.1),(.12,-.98),(0,-.98)],(0,0,0),mat('#ffb52e',.4,emit=9),e); sph(.17,(0,-.36,.35),mat('#7fb8ff',.1,coat=1),e,(1,.5,1)); tor(.18,.035,(0,-.41,.35),mat('#d9a548',.25,.95),e,(1.5,0,0))
    area((-7,-7,8),(0,0,0),1300,4,'#dbe6ff'); area((7,-6,2),(0,0,0),500,4,'#ffd9c0'); area((0,-8,-1),(0,0,-1.5),350,4,'#bcd2ff'); cam((0,-13,5.6),(0,0,.35),45)
for w in WHICH: globals()[w](); render(f'/home/user/render/o_{w}.png',int(1200*SC),int(900*SC),SAM)
