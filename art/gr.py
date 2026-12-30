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
def flt():
    studio('#2a56c0','#8fb0ff',(0,0,2.1),(-2.2,-11.6,2.9),46,1000,.5)
    wh=mat('#f2f5ff',.45,coat=.3); pn=mat('#d5def5',.5,coat=.3); br=mat('#d9a548',.25,.95); st=mat('#8f9bb8',.3,.9); dk=mat('#26304a',.5,coat=.3); sk=mat(SKIN,.5,sss=.15); sh=mat('#2f9a78',.7); sm=mat('#7a3a1a',.4,coat=.5)
    z0=.75
    box((3.0,2.2,.14),(0,0,z0),pn,None,.04); box((3.0,2.2,.14),(0,0,z0+3.1),pn,None,.04); box((3.0,.1,3.1),(0,1.05,z0+1.55),wh,None,.02); box((.1,2.2,3.1),(1.45,0,z0+1.55),wh,None,.02)
    for X in(-1.0,-.33,.33,1.0): box((.03,.03,2.9),(X,.99,z0+1.55),pn,None,.01)
    rod((-1.45,-1.05,z0),(-1.45,-1.05,z0+3.1),.05,br); rod((1.45,-1.05,z0),(1.45,-1.05,z0+3.1),.05,br); rod((-1.45,1.0,z0),(-1.45,1.0,z0+3.1),.05,br)
    rod((-1.4,.8,z0+1.1),(1.4,.8,z0+1.1),.04,br)
    p=[(0,0,z0+3.15),(.08,0,z0+3.45),(-.12,0,z0+3.7),(.18,0,z0+3.95)]
    for q,w in zip(p,p[1:]): rod(q,w,.05,st); sph(.05,w,st)
    for i in range(5): rod(p[-1],(p[-1][0]+(i-2)*.09,(i%2)*.08,p[-1][2]+.22),.012,st)
    for X in(-1.9,1.9): rod((X,.6,0),(X,.6,7),.05,st)
    e=empty((-.35,-.1,z0+1.45)); e.rotation_euler=(.1,.5,0)
    k,h,hm=twin(e,(0,0,0),'#2f9a78','#5a3420',.8); h.rotation_euler=(0,0,.75)
    for s in(-1,1):
        rod((s*.15,-.05,-.3),(s*.28,-.35,-.62),.12,dk,e); rod((s*.28,-.35,-.62),(s*.3,-.05,-.98),.105,dk,e); sph(.14,(s*.3,-.12,-1.06),sm,e,(.8,1.35,.75))
        rod((s*.3,-.1,.2),(s*.72,-.25,.42),.085,sh,e); rod((s*.72,-.25,.42),(s*.95,-.35,.78),.07,sk,e); sph(.11,(s*.96,-.36,.86),sk,e)
    rd=mat('#e0301a',.25,coat=.9); lathe([(0,-.16),(.1,-.19),(.2,-.1),(.23,.04),(.18,.16),(.07,.18),(0,.12)],(.95,-.55,z0+2.15),rd,None,(.3,-.4,0)); rod((.9,-.57,z0+2.28),(.84,-.62,z0+2.45),.02,sm)
    ho=mat('#6a3a1a',.4,coat=.5); cyl(.13,.24,(.7,-.7,z0+.8),mat('#ffffff',.4,coat=.6),None,(.7,.5,0),.02); sph(.075,(.9,-.7,z0+1.1),ho); sph(.05,(1.02,-.75,z0+1.0),ho); sph(.035,(.98,-.7,z0+1.22),ho)
def ants():
    studio('#2f5fc8','#9fc0ff',(0,0,2.15),(0,-11.4,4.8),46,1050,.5)
    sea=mat('#2f78d8',.25,coat=.8); ln=mat('#ffffff',.5,emit=.3); R=1.85; Cc=Vector((0,0,2.0))
    sph(R,Cc,sea,None,(1,1,1),96); br=mat('#d9a548',.25,.95); lathe([(0,0),(.95,.0),(.95,.1),(.3,.2),(.16,.35),(0,.35)],(0,0,0),br)
    def P(lo,la,r=R): a,b=math.radians(lo),math.radians(la); return Cc+Vector((math.cos(b)*math.sin(a),-math.cos(b)*math.cos(a),math.sin(b)))*r
    for lo in range(0,180,30): tor(R,.008,Cc,ln,None,(math.pi/2,0,math.radians(lo)))
    for la in(-30,0,30,60): tor(R*math.cos(math.radians(la)),.008,Cc+Vector((0,0,R*math.sin(math.radians(la)))),ln)
    import re,json
    s=open('/home/user/site/js/land.js').read(); L=json.loads(re.search(r'const LAND=(\[.*?\]\]);',s,re.S).group(1)); gr=mat('#5fb56a',.65)
    import bmesh
    for ring in L:
        pts=[(ring[i],ring[i+1]) for i in range(0,len(ring),2)]
        if min(p[1] for p in pts)<-75 or len(pts)<8: continue
        bm=bmesh.new(); vs=[bm.verts.new((p[0],p[1],0)) for p in pts[:-1]]
        try: bm.faces.new(vs)
        except ValueError: continue
        bmesh.ops.triangulate(bm,faces=bm.faces[:])
        for _ in range(4):
            E=[e for e in bm.edges if e.calc_length()>7]
            if not E: break
            bmesh.ops.subdivide_edges(bm,edges=E,cuts=1); bmesh.ops.triangulate(bm,faces=[f for f in bm.faces if len(f.verts)>3])
        for v in bm.verts: v.co=P(v.co.x+75,v.co.y,R*1.012)
        me=D.meshes.new('l'); bm.to_mesh(me); bm.free(); o=D.objects.new('l',me); C.collection.objects.link(o); me.materials.append(gr); m=o.modifiers.new('s','SOLIDIFY'); m.thickness=.03
    def ant(lo,la,c):
        n=(P(lo,la)-Cc).normalized(); f=(P(lo,la+1)-P(lo,la)).normalized(); r=f.cross(n); from mathutils import Matrix
        e=empty((0,0,0)); M=Matrix((r,f,n)).transposed().to_4x4(); M.translation=P(lo,la,R*1.03); e.matrix_world=M; m=mat(c,.25,coat=.9); dk=mat('#1a1430',.35,coat=.6); ew=mat('#ffffff',.2,coat=1)
        sph(.17,(0,-.33,.2),m,e,(.9,1.25,.9)); sph(.11,(0,-.05,.18),m,e); sph(.15,(0,.2,.24),m,e)
        for s in(-1,1):
            for i in(-1,0,1): rod((s*.06,-.05+i*.05,.17),(s*.26,-.05+i*.16,.26),.018,dk,e); rod((s*.26,-.05+i*.16,.26),(s*.36,-.05+i*.22,.0),.016,dk,e)
            rod((s*.05,.3,.34),(s*.13,.42,.52),.012,dk,e); sph(.025,(s*.13,.42,.52),dk,e); sph(.052,(s*.075,.3,.31),ew,e); sph(.027,(s*.08,.34,.325),dk,e)
    tr=[(-26,'#ff8a3d'),(26,'#ffc21a')]
    for lo,c in tr:
        g=mat(c,.4,emit=.5); q=[P(lo,la,R*1.02) for la in range(0,40,3)]
        for u,v in zip(q,q[1:]): rod(u,v,.028,g); sph(.028,v,g)
        ant(lo,44,c)
def upstairs():
    studio('#20458f','#7fa0e8',(0,0,2.3),(0,-12.4,4.6),46,1000,.45)
    wd=mat('#8a4f2a',.4,coat=.5); br=mat('#d9a548',.22,.95); wh=mat('#fffaf0',.3,coat=.6); dk=mat('#1a2140',.4)
    cyl(.1,4.6,(0,0,2.3),br,None,(0,0,0),.02); sph(.17,(0,0,4.65),br); N=16; tops=[]
    for i in range(N):
        t=math.radians(-160+i*25); z=.18+i*.235; c,s=math.cos(t),math.sin(t); o=box((1.55,.62,.09),(c*.82,s*.82,z),wd,None,.03,(0,0,t)); tops.append((c*1.5,s*1.5,z)); rod((c*1.52,s*1.52,z),(c*1.52,s*1.52,z+.72),.018,br)
    for p,q in zip(tops,tops[1:]): rod((p[0]*1.013,p[1]*1.013,p[2]+.72),(q[0]*1.013,q[1]*1.013,q[2]+.72),.035,br); sph(.035,(q[0]*1.013,q[1]*1.013,q[2]+.72),br)
    cyl(1.9,.12,(0,0,.05),mat('#b9c8ee',.4,coat=.4),None,(0,0,0),.04)
    def clock(p,r,h,m,c):
        e=empty(p); e.rotation_euler=(0,0,math.atan2(p[0],12.4+p[1])*1.0); col=mat(c,.3,coat=.7)
        cyl(r,.26,(0,0,0),col,e,(math.pi/2,0,0),.05); tor(r,.05,(0,-.13,0),br,e,(math.pi/2,0,0)); cyl(r*.88,.03,(0,-.135,0),wh,e,(math.pi/2,0,0),0)
        for i in range(12): t=i*math.pi/6; rod((math.sin(t)*r*.68,-.16,math.cos(t)*r*.68),(math.sin(t)*r*.8,-.16,math.cos(t)*r*.8),.014 if i%3 else .026,dk,e)
        for t,l,w in((h,.42,.035),(m,.64,.024)): rod((0,-.18,0),(math.sin(t)*r*l,-.18,math.cos(t)*r*l),w,dk,e)
        sph(.05,(0,-.18,0),br,e)
        for s in(-1,1): sph(.17,(s*r*.55,0,r*1.02),br,e,(1,1,.75)); rod((s*r*.5,0,-r*.8),(s*r*.72,0,-r*1.18),.045,br,e)
        rod((0,0,r),(0,0,r*1.3),.03,br,e); sph(.06,(0,0,r*1.32),br,e)
    clock((-2.75,-.7,.86),.68,math.radians(300),math.radians(0),'#d9671c'); clock((1.15,-.75,4.35),.62,math.radians(305),math.radians(60),'#2050c0')
    box((1.5,1.2,.1),(1.15,-.75,3.52),wd,None,.03)
def wine():
    studio('#151a44','#4a5aa8',(0,0,1.9),(0,-10.5,2.5),50,300,.25)
    cr=mat('#fff3dc',.45,sss=.3); fl=mat('#ffb52e',.3,emit=9); br=mat('#d9a548',.25,.95); go=mat('#ffd24a',.3,emit=5); go2=mat('#ff9a2f',.3,emit=2)
    g=gmat('#ffffff',1.45,coat=.3)
    X=-2.2; cyl(.3,1.5,(X,1.2,.95),cr,None,(0,0,0),.05); lathe([(0,0),(.7,0),(.74,.12),(.4,.14),(.33,.25),(0,.25)],(X,1.2,0),br); lathe([(0,0),(.1,.1),(.13,.25),(.07,.48),(0,.7)],(X,1.2,1.78),fl); rod((X,1.2,1.68),(X,1.2,1.84),.015,mat('#2a1a14',.8)); glow((X,.9,2.15),170,(1,.72,.35))
    e=empty((.75,-.3,1.95)); e.rotation_euler=(math.pi/2,0,0)
    lathe([(0,.03),(.35,.05),(.9,.0),(1.18,-.02),(1.2,-.05),(.9,-.07),(0,-.07)],(0,0,0),gmat('#ffffff',1.2),e); tor(1.22,.06,(0,0,-.03),br,e)
    f=empty((.75,-.25,1.95))
    tor(.62,.055,(0,.05,0),go,f,(math.pi/2,0,0)); tor(.62,.12,(0,.12,0),go2,f,(math.pi/2,0,0))
    rod((.75,.1,0),(.75,-.25,.72),.06,br); sph(.1,(.75,.1,.68),br); cyl(.6,.12,(.75,.3,.06),br,None,(0,0,0),.04); glow((.75,-.9,1.95),45,(1,.75,.4))
def flower():
    studio('#1b2a78','#6f8ae8',(0,0,1.3),(0,-10.6,7.2),46,600,.4)
    su=mat('#ffc545',.4,emit=2.6); sph(.42,(0,0,1.0),su); glow((0,0,1.6),160,(1,.8,.45)); glow((0,-1.1,1.1),60,(1,.8,.45))
    e=.5; A=1.95; dw=math.radians(27.7); n=13; last=None
    cols=[mat(c,.35,emit=1.3) for c in('#7fd8ff','#8fb4ff','#b9a0ff','#f09ad8')]
    for j in range(n):
        for i in range(48):
            f=(i/48)*2*math.pi; w=dw*(j+i/48); r=A*(1-e*e)/(1+e*math.cos(f)); p=(math.cos(f+w)*r,math.sin(f+w)*r,1.0)
            if last: rod(last,p,.024,cols[int(j*4/n)])
            last=p
    p=Vector((-1.2,-2.35,1.0)); 
    f=math.radians(180); w=dw*8; r=A*(1-e*e)/(1+e*math.cos(f)); p=Vector((math.cos(f+w)*r,math.sin(f+w)*r,1.0)); gr=mat('#b9bfca',.75); dk=mat('#8f96a6',.8); sph(.27,p,gr)
    for v in((-.5,-.8,.35),(.4,-.85,.1),(0,-.7,.75),(-.75,-.45,-.2),(.6,-.5,.6)): v=Vector(v).normalized(); sph(.075,p+v*.225,dk)
for w in WHICH: globals()[{'float':'flt'}.get(w,w)](); render(f'/home/user/render/o_{w}.png',int(1200*SC),int(900*SC),SAM)
