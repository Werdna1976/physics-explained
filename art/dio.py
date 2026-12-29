import sys; sys.path.insert(0,'/home/user/render')
from lib import *
a=sys.argv[sys.argv.index('--')+1:]; WHICH=a[0].split(','); SC=float(a[1]); SAM=int(a[2])
def studio(wall,amb,look=(0,0,1.6),loc=(0,-12,3.2),lens=50,p=900,dark=False):
    s=reset(); world(amb,.55 if not dark else .15); sweep(wall,5)
    area((-5,-6,8),look,p,4,'#fff3e2'); area((6,-5,3),look,p*.3,4,'#dbe8ff'); area((0,3,8),look,p*.4,3)
    cam(loc,look,lens); return s
def cradle():
    studio('#e4572e','#ff9d7a',(0,0,1.75),(1.6,-10.5,2.9))
    fr=mat('#fff6ea',.35,coat=.5); st=mat('#e9edf2',.12,1); base=mat('#7d2413',.5)
    box((5,2.6,.35),(0,0,.18),base,None,.12)
    for y in(-1,1):
        curve([(-2.1,y,.3),(-2.1,y,1),(-2.1,y,3.3),(-2.1,y,3.72),(-1.7,y,3.75),(0,y,3.75),(1.7,y,3.75),(2.1,y,3.72),(2.1,y,3.3),(2.1,y,1),(2.1,y,.3)],.085,fr)
    for i in range(5):
        x=(i-2)*.72; ang=math.radians(-42) if i==0 else 0; L=2.55
        bx=x+L*math.sin(ang); bz=3.75-L*math.cos(ang)
        sph(.36,(bx,0,bz),st if i else mat('#ffce3a',.25,coat=.6),seg=64)
        for y in(-1,1): rod((x,y,3.75),(bx,0,bz+.3),.012,mat('#ffe9dc'))
    ap=mat('#d11f2f',.25,coat=.6); A=lathe([(0,.18),(.12,.08),(.3,.0),(.46,.08),(.55,.3),(.52,.6),(.4,.86),(.2,.95),(.06,.86),(0,.8)],(2.9,-1.5,0),ap); A.modifiers.new('s','SUBSURF').render_levels=2
    rod((2.9,-1.5,.8),(2.98,-1.5,1.2),.03,mat('#5a3420')); sph(.2,(3.15,-1.5,1.12),mat('#4f9d45'),None,(1,.5,.25))
def gas():
    studio('#f2a71b','#ffd98a',(0,0,1.8),(-1.8,-10.8,3.3))
    gl=mat('#ffffff',.0,trans=1); gl.node_tree.nodes['Principled BSDF'].inputs['IOR'].default_value=1.12
    g=box((4.6,2.2,3),(0,0,1.75),gl,None,.06); g.visible_shadow=False
    w=mat('#fff6ea',.4,coat=.4)
    for z in(.18,3.32): box((4.9,2.5,.2),(0,0,z),w,None,.08)
    hot=mat('#e5341d',.35,coat=.4); cold=mat('#2b7fd4',.35,coat=.4); random.seed(3); P=[]
    n=0
    while len(P)<95 and n<9000:
        n+=1; c=(random.uniform(-2.05,2.05),random.uniform(-.85,.85),random.uniform(.5,3.0))
        if all((Vector(c)-Vector(q)).length>.37 for q in P): P.append(c)
    for c in P:
        ph=random.random()<.5+.42*max(-1,min(1,-c[0]/1.1)); sph(.17,c,hot if ph else cold,seg=28)
    rod((0,0,3.4),(0,0,4.2),.09,mat('#7a4a00',.4)); sph(.24,(0,0,4.25),mat('#e5341d',.3,coat=.5))
    # candle under left / ice right
    cyl(.28,.9,(-3.3,-.6,.45),w); f=mat('#ff8a1f',.5,emit=5); lathe([(0,0),(.13,.12),(.16,.27),(.08,.5),(0,.68)],(-3.3,-.6,1.0),f)
    ice=mat('#bfe6fb',.12,trans=.6)
    for c,r in(((3.2,-.5,.35),.2),((3.55,.2,.35),.7),((3.35,-.2,1.0),.45)): box((.68,.68,.68),c,ice,None,.09,(0,0,r))
def prism():
    studio('#0f6f63','#3fb8a6',(0,0,1.6),(0,-11.5,2.6),p=620)
    gl=mat('#c4fff2',.04,trans=.9,coat=1); gl.node_tree.nodes['Principled BSDF'].inputs['IOR'].default_value=1.5
    me=D.meshes.new('p'); R=1.45; v=[]
    for y in(-.75,.75):
        for k in range(3): t=math.pi/2+k*2*math.pi/3; v.append((R*math.cos(t),y,R*math.sin(t)))
    me.from_pydata(v,[],[(0,1,2),(5,4,3),(0,3,4,1),(1,4,5,2),(2,5,3,0)]); o=D.objects.new('p',me); C.collection.objects.link(o); o.location=(0,0,1.75); me.materials.append(gl); o.visible_shadow=False
    b=o.modifiers.new('b','BEVEL'); b.width=.05; b.segments=4
    box((3,1.9,.9),(0,0,.45),mat('#083f39',.45,coat=.3),None,.1)
    rod((-8,-.1,.75),(-.62,-.1,1.72),.05,mat('#ffffff',emit=4))
    cols=['#ff2a1f','#ff7a12','#ffd21a','#39c94a','#1fa8ff','#3b52ff','#8b35e0']
    for i,c in enumerate(cols):
        z=1.95-.055*i; a=math.radians(-3-i*4.2)
        me=D.meshes.new('b'); x2=8.5; h=.05; d=math.radians(4.3)
        me.from_pydata([(.55,-.1,z),(.55,-.1,z-.06),(x2,-.1,z-.06+math.tan(a-d)*(x2-.55)),(x2,-.1,z+math.tan(a)*(x2-.55))],[],[(0,1,2,3)]); o=D.objects.new('b',me); C.collection.objects.link(o); me.materials.append(mat(c,emit=1.7))
    pin=mat('#f2a71b',.4,coat=.4); box((.5,.7,.5),(-3.9,.5,.25),pin,None,.08)
def curved():
    s=studio('#2456c7','#7aa2ff',(0,0,1.15),(0,-11,6.2),45)
    f=lambda x,y:2.15-2.7/math.sqrt((x*x+y*y)*1.1+1.0)
    n=44; S=5.2; m=mat('#dfe9ff',.4,coat=.3)
    def line(fixed,axis):
        pts=[]
        for i in range(n+1):
            t=-S+2*S*i/n; x,y=(t,fixed) if axis else (fixed,t)
            pts.append((x,y,f(x,y)))
        curve(pts,.022,m)
    for i in range(23):
        k=-S+2*S*i/22; line(k,0); line(k,1)
    v=[];fc=[];q=70
    for i in range(q+1):
        for j in range(q+1): x=-S+2*S*i/q;y=-S+2*S*j/q; v.append((x,y,f(x,y)-.03))
    for i in range(q):
        for j in range(q): a=i*(q+1)+j; fc.append((a,a+1,a+q+2,a+q+1))
    me=D.meshes.new('g'); me.from_pydata(v,[],fc); o=D.objects.new('g',me); C.collection.objects.link(o); me.materials.append(mat('#16409f',.6)); [setattr(p,'use_smooth',True) for p in me.polygons]
    sph(.95,(0,0,f(0,0)+.92),mat('#ffb52e',.3,coat=.6),seg=96)
    R=2.35; tor(R,.02,(0,0,f(R,0)+.28),mat('#ff7a52',emit=.6))
    a=-1.0; sph(.27,(R*math.cos(a),R*math.sin(a),f(R,0)+.28),mat('#e4572e',.3,coat=.6))
    a=2.6; sph(.17,(3.6*math.cos(a),3.6*math.sin(a),f(3.6,0)+.2),mat('#7cc05a',.3,coat=.6))
def slits():
    studio('#a63d8f','#e79ad3',(.2,0,1.6),(-6.2,-9.6,4.2),46,p=520)
    W=mat('#fbeaf6',.45,coat=.2)
    x=-.6
    for y,w in((-1.72,2.2),(0,.72),(1.72,2.2)): box((.16,w,2.9),(x,y,1.5),W,None,.03)
    for z in(.2,2.9): box((.24,5.7,.34),(x,0,z),W,None,.03)
    # wavy water-like ripple sheet between plate and screen
    n=150; v=[];fc=[]; L=3.6
    for i in range(n+1):
        for j in range(n+1):
            X=x+.1+L*i/n; Y=-2.7+5.4*j/n; r1=math.hypot(X-x,Y-.62); r2=math.hypot(X-x,Y+.62); k=2*math.pi/.52
            v.append((X,Y,1.0+.13*(math.sin(k*r1)/(1+.25*r1)+math.sin(k*r2)/(1+.25*r2))))
    for i in range(n):
        for j in range(n): a=i*(n+1)+j; fc.append((a,a+n+1,a+n+2,a+1))
    me=D.meshes.new('w'); me.from_pydata(v,[],fc); o=D.objects.new('w',me); C.collection.objects.link(o); me.materials.append(mat('#ffcf4a',.22,coat=.7)); [setattr(p,'use_smooth',True) for p in me.polygons]
    xs=x+.1+L+.12; box((.14,5.6,3.1),(xs,0,1.55),mat('#4a1440',.5),None,.04)
    dot=mat('#ffe27a',emit=2.5); random.seed(8); c=0
    bpy.ops.mesh.primitive_uv_sphere_add(radius=.032,segments=10,ring_count=6); d0=C.object; d0.data.materials.append(dot)
    while c<1100:
        Y=random.uniform(-2.6,2.6); r1=math.hypot(L,Y-.62);r2=math.hypot(L,Y+.62)
        if random.random()<math.cos(k*(r1-r2)/2)**2*math.exp(-(Y/1.9)**2):
            o=D.objects.new('d',d0.data); o.location=(xs-.08,Y,random.uniform(.3,2.85)); C.collection.objects.link(o); c+=1
    sph(.26,(-3.7,0,1.55),mat('#ffcf4a',.2,coat=.7)); 
    for i in range(3): sph(.12-.03*i,(-4.2-.3*i,0,1.55),mat('#ffe9a8',.4))
def quarks():
    studio('#4e8a34','#a8dc85',(0,0,1.9),(0,-10.5,2.9))
    gl=mat('#f6fff0',.0,trans=1); gl.node_tree.nodes['Principled BSDF'].inputs['IOR'].default_value=1.07
    g=sph(1.75,(0,0,1.95),gl,seg=128); g.visible_shadow=False
    P=[(-.82,-.1,1.5),(.82,-.2,1.5),(0,.1,2.85)]; cs=['#e5341d','#2b7fd4','#ffce3a']
    for p,c in zip(P,cs): sph(.44,p,mat(c,.25,coat=.7),seg=64)
    sp=mat('#ffffff',.2,.6)
    for i in range(3):
        a,b=Vector(P[i]),Vector(P[(i+1)%3]); d=b-a; u=d.normalized(); n1=u.cross(Vector((0,1,0))).normalized(); n2=u.cross(n1); pts=[]
        for t in range(121): q=t/120; th=q*2*math.pi*9; e=min(1,q*8,(1-q)*8); pts.append(tuple(a+d*q+(n1*math.cos(th)+n2*math.sin(th))*.13*e))
        curve(pts,.03,sp)
    cyl(1.0,.22,(0,0,.11),mat('#234a14',.4,coat=.4),bev=.06)
    for x,y,r,c in((-3,-.6,.5,'#e5341d'),(2.9,-.9,.38,'#2b7fd4'),(3.6,.4,.62,'#ffce3a'),(-3.9,.9,.32,'#fff6ea')): sph(r,(x,y,r),mat(c,.25,coat=.7))
def galaxy():
    s=studio('#141f4d','#3a4fa8',(0,0,1.75),(0,-10,5.2),45,p=420)
    random.seed(1); ms=[mat(c,emit=e) for c,e in(('#fff3cf',2.6),('#ffd27a',2.2),('#8fb8ff',2.2),('#ff9aa8',1.8),('#dfe9ff',2.4))]
    ob=[]
    for m in ms: bpy.ops.mesh.primitive_uv_sphere_add(radius=1,segments=10,ring_count=6,location=(0,0,-50)); ob.append(fin(m).data)
    G=empty((0,0,1.9)); G.scale=(.86,)*3; G.rotation_euler=(math.radians(14),math.radians(-16),0)
    for i in range(7500):
        if i<1900: r=abs(random.gauss(0,.5)); th=random.uniform(0,6.283); z=random.gauss(0,.22)*math.exp(-r); k=random.choice([0,0,1])
        else:
            r=.35+3.9*random.random()**.75; arm=random.choice([0,math.pi]); th=arm+2.35*math.log(r/.3+.4)+random.gauss(0,.2+.1/r); z=random.gauss(0,.05); k=random.choice([0,2,2,3,4,4,2])
        o=D.objects.new('s',ob[k]); sc=random.choice([.012,.016,.02,.028,.04]); o.scale=(sc,)*3; o.location=(r*math.cos(th),r*math.sin(th),z); o.parent=G; C.collection.objects.link(o)
    cyl(.9,.18,(0,0,.09),mat('#0b1230',.35,coat=.5),bev=.05); rod((0,0,.1),(0,0,1.8),.035,mat('#8a97c9',.2,1))
def strings():
    studio('#d8527a','#ffb3c8',(0,0,2.0),(0,-10.5,2.7))
    def knot(p,q,R,r,loc,th,c,rot,n=260):
        pts=[]
        for i in range(n): t=2*math.pi*i/n; w=R+r*math.cos(q*t); pts.append((w*math.cos(p*t),w*math.sin(p*t),r*math.sin(q*t)))
        o=curve(pts,th,mat(c,.18,coat=.8),closed=True); o.location=loc; o.rotation_euler=rot
    knot(2,3,1.0,.45,(0,0,2.15),.15,'#ffce3a',(1.2,.2,.3)); knot(3,5,.55,.22,(-2.7,-.3,1.5),.06,'#2456c7',(1.0,.5,0)); knot(2,5,.55,.22,(2.7,-.2,2.55),.07,'#1b998b',(1.3,-.4,0))
    knot(1,6,.42,.1,(2.5,-1.0,.95),.05,'#fff6ea',(1.1,.3,0)); knot(1,4,.38,.12,(-2.2,.3,3.3),.05,'#e4572e',(1.4,.5,0)); knot(3,4,.33,.14,(-1.5,-1.6,.65),.04,'#fff6ea',(.9,0,0))
def clockface(loc,r,par=None,hand=0.0,rim='#fff6ea',rot=(math.pi/2,0,0)):
    e=empty(loc,par); e.rotation_euler=rot
    cyl(r,.24*r,(0,0,0),mat(rim,.35,coat=.5),e,bev=.05*r); cyl(r*.84,.03,(0,0,.13*r),mat('#ffffff',.5),e,bev=0)
    dk=mat('#1c2340',.4)
    for i in range(12):
        a=i*math.pi/6; o=box((.05*r,(.2 if i%3==0 else .11)*r,.02),(math.sin(a)*r*.68,math.cos(a)*r*.68,.155*r),dk,e,.004,(0,0,-a))
    for L,w,an in((.42,.09,hand),(.62,.055,hand*12)):
        box((w*r,L*r,.03),(math.sin(an)*L*r/2,math.cos(an)*L*r/2,.18*r),dk,e,.008,(0,0,-an))
    sph(.07*r,(0,0,.2*r),mat('#e4572e',.3),e); return e
def mountain():
    studio('#6db3d9','#d5eefc',(0,0,1.9),(0,-11.5,2.8),50)
    import mathutils
    v=[];fc=[];n=110;S=4.2
    for i in range(n+1):
        for j in range(n+1):
            x=-S+2*S*i/n; y=-2.6+5.2*j/n; no=mathutils.noise.fractal(Vector((x*.9+7,y*.9,0)),1,2,5)
            h=max(0,3.35*math.exp(-((x-1.5)**2/1.5+(y-.6)**2/1.4))+1.7*math.exp(-((x-3.2)**2/.9+(y-1)**2/1))+.28*no*math.exp(-((x-1.8)**2/5+y*y/3))); v.append((x+.2,y,h-.01))
    for i in range(n):
        for j in range(n): a=i*(n+1)+j; fc.append((a,a+n+1,a+n+2,a+1))
    me=D.meshes.new('m'); me.from_pydata(v,[],fc); o=D.objects.new('m',me); C.collection.objects.link(o)
    for c in('#6b8f5a','#7d6a5a','#ffffff'): me.materials.append(mat(c,.85))
    for p in me.polygons: z=p.center.z; p.material_index=0 if z<.75 else 1 if z<2.15 else 2; p.use_smooth=False
    clockface((1.7,.5,4.0),.62,None,.9,'#e4572e'); clockface((-2.7,-.6,.72),.7,None,.62,'#2456c7')
    for x,y,h in((-3.9,.3,1.0),(-1.5,.7,.8),(-4.3,-.8,.7),(-.9,-1.3,.6)): rod((x,y,0),(x,y,.3),.06,mat('#6b4a2b')); cyl(.34*h,.95*h,(x,y,.25+.5*h),mat('#3f8a4a',.8),None,bev=0,r2=.01)
def plane():
    studio('#f0a63a','#ffe2ad',(0,0,2.0),(-1.5,-11.5,3.2),50)
    P=empty((0,0,2.3)); P.rotation_euler=(math.radians(-14),math.radians(-8),0); w=mat('#fbf7ef',.3,coat=.6); r=mat('#e4572e',.35,coat=.5); b=mat('#23407f',.3)
    lathe([(0,-2.7),(.12,-2.6),(.4,-1.9),(.66,-.8),(.7,0),(.7,1.1),(.62,1.75),(.42,2.2),(.18,2.45),(0,2.5)],(0,0,0),w,P,(0,math.pi/2,0)).modifiers.new('s','SUBSURF').render_levels=2
    for y in(-1,1):
        o=box((1.05,2.7,.14),(-.25,y*1.6,-.12),r,P,.06,(0,0,-y*.35)); cyl(.24,.75,(.25,y*1.35,-.42),w,P,(0,math.pi/2,0),bev=.06)
        box((.5,1.0,.1),(-2.25,y*.55,.15),r,P,.04,(0,0,-y*.35))
    box((.75,.12,1.2),(-2.25,0,.75),r,P,.05,(0,-.45,0))
    for i in range(8): sph(.1,(-1.25+i*.36,-.68,.16),b,P,(1,.35,1.15))
    sph(.33,(2.02,0,.22),b,P,(1,1.05,.55)); clockface((.1,-.35,1.12),.5,P,.8,'#2456c7')
    cl=mat('#ffffff',.9)
    random.seed(2)
    for cx,cy,cz in((-3.6,1.4,.7),(3.3,.8,.8),(.6,-1.3,.45)):
        for i in range(7): sph(random.uniform(.3,.52),(cx+random.uniform(-.75,.75),cy+random.uniform(-.2,.2),cz+random.uniform(-.1,.2)),cl)
def sat():
    s=studio('#17357f','#5f7fd0',(0,0,2.0),(0,-11,2.9),48,p=800)
    P=empty((.9,0,2.75)); P.rotation_euler=(.25,.18,-.35); g=mat('#ffc23a',.25,.7); b=mat('#1f56c4',.15,.3,coat=1); w=mat('#f4f3ee',.4)
    box((1.05,1.05,1.3),(0,0,0),g,P,.08)
    for x in(-1,1):
        rod((x*.5,0,0),(x*1.0,0,0),.06,w,P)
        for i in range(3):
            for k in range(2): box((.66,.06,.62),(x*(1.35+i*.72),0,(k-.5)*.68),b,P,.015)
    lathe([(0,0),(.25,.05),(.45,.18),(.55,.36)],(0,0,-.75),w,P,(math.pi,0,0)); clockface((0,-.58,.05),.46,P,.95,'#e4572e')
    e=sph(3.4,(-1.6,.8,-1.75),mat('#2f9ed8',.5),seg=128); m=mat('#7cc05a',.7); random.seed(6)
    for i in range(16):
        a=random.uniform(-1.2,1.2); t=random.uniform(.1,.9); d=Vector((math.sin(a)*math.cos(t),-math.sin(t),math.cos(a)*math.cos(t))).normalized(); o=sph(random.uniform(.35,.75),Vector((-1.6,.8,-1.75))+d*3.32,m,None,(1,1,.2)); o.rotation_mode='QUATERNION'; o.rotation_quaternion=d.to_track_quat('Z','Y')
    clockface((-2.2,-1.35,1.55),.42,None,.6,'#ffffff')
    st=mat('#fff1c4',emit=2)
    for i in range(34): sph(random.uniform(.02,.05),(random.uniform(-6,6),3,random.uniform(1.6,6)),st,seg=10)
def cakes():
    studio('#1b998b','#a5ece2',(0,0,1.75),(0,-11,3.3),50)
    def person(x,n,shirt,hair,beard):
        E=empty((x,0,1.15)); t,h,hm=twin(E,(0,0,.9),shirt,hair,1.05); tr=mat('#33415c',.8)
        for k in(-1,1): rod((k*.2,0,.35),(k*.2,0,-.95),.16,tr,E); sph(.2,(k*.2,-.12,-1.0),mat('#f6f3ec',.5),E,(1,1.5,.7)); rod((k*.42,0,1.0),(k*.5,-.55,.45),.12,mat(shirt,.75),E); sph(.14,(k*.48,-.62,.42),mat(SKIN,.5),E)
        if beard:
            bd=mat('#e4e1da',.9); random.seed(2)
            for i in range(70):
                X=random.uniform(-1,1); z=random.uniform(-1,.12)
                if abs(X)>1-.55*max(0,-z): continue
                sph(.095,(X*.34,-.36+abs(X)*.2-random.uniform(0,.06),-.2+z*.6),bd,h,seg=16)
            for k in(-1,1): sph(.1,(k*.12,-.5,-.11),bd,h,(1.5,.7,.7))
        cyl(.78,.06,(0,-1.05,.33),mat('#ffffff',.3,coat=.5),E); cyl(.62,.42,(0,-1.05,.57),mat('#f7b6c8',.5),E,bev=.05); cyl(.64,.1,(0,-1.05,.8),mat('#fffaf2',.4),E,bev=.05)
        for i in range(n):
            a=2*math.pi*i/n; q=(math.cos(a)*.46,-1.05+math.sin(a)*.46); rod((q[0],q[1],.83),(q[0],q[1],1.1),.03,mat(['#e4572e','#2456c7','#f2a71b'][i%3],.4),E); sph(.045,(q[0],q[1],1.17),mat('#ffb52e',emit=6),E,(1,1,1.6),seg=12)
    person(-1.75,10,'#e4572e','#d6d2ca',True); person(1.75,6,'#f2a71b','#5a3420',False)
F=dict(cradle=cradle,gas=gas,prism=prism,curved=curved,slits=slits,quarks=quarks,galaxy=galaxy,strings=strings,mountain=mountain,plane=plane,sat=sat,cakes=cakes)
for w in WHICH: F[w](); C.scene.cycles.adaptive_threshold=.03; render(f'/home/user/render/d_{w}.png',int(1600*SC),int(1100*SC),SAM)
