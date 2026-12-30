# covers for Matter and Everyday world
import sys; sys.path.insert(0,'/home/user/render')
from lib import *
import random
a=sys.argv; WHICH=a[1].split(','); SC=float(a[2]); SAM=int(a[3])
def studio(wall,amb,look,loc,lens,p=900,st=.45):
    reset(); world(amb,st); sweep(wall,7)
    area((-5,-7,8),look,p,4,'#fff3e2'); area((7,-5,4),look,p*.35,4,'#dbe8ff'); area((0,4,8),look,p*.4,3); cam(loc,look,lens)
def glow(p,e,col=(1,.8,.4)):
    l=D.lights.new('p','POINT'); l.energy=e; l.color=col; l.shadow_soft_size=.25; q=D.objects.new('p',l); q.location=p; C.collection.objects.link(q)
def shard(p,r,h,m,rot):
    V=[(math.cos(k*math.pi/3)*r*(.9 if k%2 else 1.1),math.sin(k*math.pi/3)*r,z) for z in(0,h) for k in range(6)]+[(r*.15,0,h+r*1.5)]
    F=[(k,(k+1)%6,(k+1)%6+6,k+6) for k in range(6)]+[(k+6,(k+1)%6+6,12) for k in range(6)]+[tuple(range(5,-1,-1))]
    me=bpy.data.meshes.new('s'); me.from_pydata(V,[],F); o=bpy.data.objects.new('s',me); C.collection.objects.link(o); me.materials.append(m); o.location=p; o.rotation_euler=rot
    q=o.modifiers.new('b','BEVEL'); q.width=.025; q.segments=2
def crystal():
    studio('#9a5528','#f0c8a4',(0,0,1.65),(0,-10.5,2.9),50,1000,.55)
    M=[mat('#8fd8ff',.06,coat=1,sss=.25),mat('#4aa8f0',.08,coat=1,sss=.25),mat('#c8b0ff',.06,coat=1,sss=.2),mat('#f4f8ff',.05,coat=1,sss=.3)]; rk=mat('#5a2c18',.85)
    R=random.Random(4)
    for k in range(26): t=R.uniform(0,6.28); d=R.uniform(0,1.7); o=sph(R.uniform(.25,.55),(math.cos(t)*d,math.sin(t)*d*.7,.05),rk,None,(1,1,.55),10)
    shard((0,0,.1),.50,2.35,M[0],(0,.04,.2)); shard((-.62,-.1,.1),.36,1.55,M[2],(0,-.28,.5)); shard((.66,-.12,.1),.38,1.75,M[1],(.03,.30,.1)); shard((.15,-.62,.1),.27,.95,M[3],(.28,.06,.7))
    for k in range(17):
        t=R.uniform(0,6.28); s=R.uniform(.11,.24); d=R.uniform(.75,1.45); shard((math.cos(t)*d,math.sin(t)*d*.7,.12),s,R.uniform(.4,1.05),R.choice(M),(-math.sin(t)*.5,math.cos(t)*.55,R.uniform(0,3)))
    glow((0,-2.2,.9),25,(.6,.85,1))
def storm():
    studio('#0b7fa6','#a8e0f4',(0,0,1.75),(0,-11,2.9),50,1000,.55)
    c=mat('#f6fbff',.6,sss=.2); g=mat('#b4cbdc',.6,sss=.2); y=mat('#ffd23a',.35,emit=2.2); w=mat('#fff4e2',.6); rf=mat('#d9431c',.45,coat=.3); gr=mat('#5fae4c',.8); dr=mat('#bfeaff',.05,coat=1)
    for (x,yy,z,r) in((0,0,3.15,.78),(-.72,.05,2.95,.58),(.74,0,2.95,.6),(-1.25,0,2.78,.4),(1.28,0,2.78,.4),(.3,-.35,2.85,.55),(-.32,-.35,2.85,.52)): sph(r,(x,yy,z),c if z>2.86 else g)
    P=[(.02,2.45),(-.36,1.62),(-.06,1.66),(-.30,.98),(.36,1.86),(.06,1.84),(.34,2.45)]; V=[(px,s*.09-.25,pz) for s in(-1,1) for px,pz in P]; n=7
    F=[tuple(range(n)),tuple(range(2*n-1,n-1,-1))]+[(k,k+n,(k+1)%n+n,(k+1)%n) for k in range(n)]; me=bpy.data.meshes.new('b'); me.from_pydata(V,[],F); o=bpy.data.objects.new('b',me); C.collection.objects.link(o); me.materials.append(y); q=o.modifiers.new('b','BEVEL'); q.width=.03; q.segments=3
    sph(2.4,(0,.3,-2.05),gr,None,(1.25,.8,1)); 
    for hx,hs in((-.62,.8),(.72,1)): 
        z=.28 if hs==1 else .30; box((.55*hs,.5*hs,.42*hs),(hx,-.15,z+.18*hs),w,None,.03); cyl(.52*hs,.36*hs,(hx,-.15,z+.57*hs),rf,None,(0,0,math.pi/4),.02,.02,4); box((.13*hs,.04,.22*hs),(hx,-.15-.26*hs,z+.10*hs),mat('#5a2c18',.6),None,.01); box((.12*hs,.04,.12*hs),(hx+.16*hs,-.15-.26*hs,z+.24*hs),mat('#ffe08a',.4,emit=3),None,.005)
    R=random.Random(8)
    for k in range(46):
        x=R.uniform(-1.6,1.6); z=R.uniform(.7,2.35)
        if abs(x)<.45: continue
        s=R.uniform(.035,.06); sph(s,(x,R.uniform(-.8,.5),z),dr,None,(.75,.75,1.7),16)
ML,MA='#9a5528','#f0c8a4'; EL,EA='#0b7fa6','#a8e0f4'
def boat():
    studio(ML,MA,(0,0,1.45),(1.6,-10.6,3.6),50,950,.55)
    wt=mat('#48b4ea',.12,coat=1,emit=.35); gl=mat('#e8f6ff',.15,coat=1); rd=mat('#c23a22',.4,coat=.4); w=mat('#f6f1e6',.45,coat=.3); bk=mat('#22283c',.45); y=mat('#ffc23a',.4)
    box((4.6,2.5,1.25),(0,0,.68),wt,None,.12)
    for x,yy,sx,sy in((-2.36,0,.07,2.69),(2.36,0,.07,2.69),(0,1.31,4.79,.07),(0,-1.31,4.79,.07)): box((sx,sy,.09),(x,yy,1.36),gl,None,.02); box((sx,sy,.12),(x,yy,.06),gl,None,.02)
    V=[];F=[]; N=14
    for k in range(N+1):
        t=k/N; x=-1.55+3.1*t; b=.55*(1-max(0,(t-.6)/.4)**2.2)*(1 if t>.05 else .9)
        V+=[(x,-b,1.75+.18*t**3),(x*.93,-b*.72,1.02),(x*.93,b*.72,1.02),(x,b,1.75+.18*t**3)]
    for k in range(N):
        a=k*4
        for j in range(3): F.append((a+j,a+j+1,a+j+5,a+j+4))
        F.append((a+3,a,a+4,a+7))
    F+=[(3,2,1,0),(N*4,N*4+1,N*4+2,N*4+3)]
    me=bpy.data.meshes.new('h'); me.from_pydata(V,[],F); me.validate(); o=bpy.data.objects.new('h',me); C.collection.objects.link(o); me.materials.append(rd)
    box((1.5,.72,.36),(-.35,0,1.98),w,None,.05); box((.95,.6,.32),(-.45,0,2.30),w,None,.05)
    for k in range(4): cyl(.07,.03,(-.85+k*.32,-.37,2.0),bk,None,(math.pi/2,0,0),.005)
    for x in(-.7,-.25): cyl(.15,.6,(x,0,2.72),y,None,(0,0,0),.02); cyl(.155,.14,(x,0,2.98),bk,None,(0,0,0),.02)
    sph(.3,(1.75,-.55,.30),mat('#c9ced8',.18,1)); 
def levitate():
    studio(ML,MA,(0,0,1.55),(0,-9.8,3.4),50,900,.5)
    bk=mat('#23283a',.5); mg=mat('#f2f5fa',.35,coat=.6); rd=mat('#d8321c',.3,coat=.6); fo=mat('#ffffff',1,sss=.3); di=mat('#f4eee2',.35,coat=.6)
    lathe([(0,0),(1.7,0),(1.95,.18),(2.0,.42),(1.86,.42),(1.75,.25),(0,.22)],(0,0,0),di); cyl(1.05,.34,(0,0,.45),bk,None,(0,0,0),.05)
    e=empty((0,0,1.85)); e.rotation_euler=(.12,-.16,.4); box((1.15,.6,.42),(-.0,0,0),mg,e,.05); box((.575,.61,.43),(-.29,0,0),rd,e,.05)
    R=random.Random(5)
    for k in range(60):
        t=R.uniform(0,6.28); d=R.uniform(1.15,2.7); sph(R.uniform(.12,.3)*(1.15 if d<2 else .8),(math.cos(t)*d,math.sin(t)*d*.9,.42 if d<1.9 else .13),fo,None,(1.5,1.3,.55),20)
    glow((0,-.5,1.05),14,(.55,.8,1))
def chip():
    studio(ML,MA,(0,0,.5),(3.4,-8.2,5.4),50,950,.5)
    g=mat('#1f7a4a',.35,coat=.5); go=mat('#f0b94a',.2,.95); bk=mat('#1b2030',.35,coat=.3); si=mat('#8b7bd8',.08,.8,coat=1); w=mat('#f6f1e6',.6)
    box((5.4,4.2,.16),(0,0,.12),g,None,.06); box((2.1,2.1,.26),(0,0,.36),bk,None,.05); box((1.35,1.35,.05),(0,0,.51),si,None,.01)
    R=random.Random(2)
    for i in range(6):
        for j in range(6):
            if R.random()<.8: box((R.choice([.09,.18]),R.choice([.09,.18]),.02),(-.52+i*.21,-.52+j*.21,.545),R.choice([go,mat('#58d0e8',.2,.6),mat('#e86aa0',.25,.5)]),None,.004)
    for k in range(9):
        q=-.88+k*.22
        for s in(-1,1): box((.34,.09,.05),(s*1.2,q,.24),go,None,.01); box((.09,.34,.05),(q,s*1.2,.24),go,None,.01); 
        rod((1.35,q,.205),(1.7+abs(q)*.35,q*1.45,.205),.022,go); rod((1.7+abs(q)*.35,q*1.45,.205),(2.6,q*1.45,.205),.022,go); rod((-1.35,q,.205),(-2.6,q*1.2,.205),.022,go)
    for (x,y) in((-1.9,1.6),(-1.2,1.65),(1.3,1.65)): cyl(.22,.5,(x,y,.45),mat('#2f58b8',.3,coat=.4),None,(0,0,0),.03); cyl(.2,.02,(x,y,.71),mat('#d6dbe4',.2,1),None,(0,0,0),.005)
    e,h,hm=twin(None,(1.75,-1.35,.62),'#d9431c',s=.62)
def core():
    studio(EL,EA,(0,0,1.95),(2.2,-10.4,4.0),50,850,.5)
    import bmesh
    L=[('#2f86c8',1.75,0),('#7a4a2c',1.68,0),('#c8502a',1.55,.25),('#f08a2a',1.0,.6),('#ffe08a',.45,1.4)]
    for i,(c,r,em) in enumerate(L):
        me=bpy.data.meshes.new('o'); bm=bmesh.new(); bmesh.ops.create_uvsphere(bm,u_segments=96,v_segments=48,radius=r); bm.to_mesh(me); o=bpy.data.objects.new('o',me); me.materials.append(mat(c,.4,coat=.3,emit=em)); C.collection.objects.link(o); o.location=(0,0,1.95)
        for p in me.polygons: p.use_smooth=True
        if i<4:
            bpy.ops.mesh.primitive_cube_add(size=4,location=(2.0+.01*i,-2.0-.01*i,3.95+.01*i)); k=bpy.context.object; k.hide_render=True; b=o.modifiers.new('b','BOOLEAN'); b.operation='DIFFERENCE'; b.object=k; b.solver='EXACT'
    R=random.Random(9); m=mat('#6fbf5a',.7); n=0
    while n<24:
        d=Vector((R.gauss(0,1),R.gauss(0,1),R.gauss(0,1))).normalized()
        if d.x>-.2 and d.y<.2 and d.z>-.2: continue
        n+=1; o=sph(R.uniform(.25,.55),Vector((0,0,1.95))+d*1.71,m,None,(1,1,.13)); o.rotation_mode='QUATERNION'; o.rotation_quaternion=d.to_track_quat('Z','Y')
def ant():
    studio(EL,EA,(0,0,1.5),(0,-10.5,2.7),50,950,.55)
    k=mat('#5a1f14',.25,coat=.8); w=mat('#ffffff',.3); p=mat('#1c1014',.3); g=mat('#5fae4c',.8); st=mat('#c23a22',.3,coat=.6)
    sph(3.2,(0,.2,-2.98),g,None,(1.2,.8,1),96)
    for x,z,r in((-1.05,.95,.52),(-.15,.86,.32),(.62,1.0,.42)): sph(r,(x,0,z),k,None,(1.2,1,.95))
    for i in(-1,0,1):
        for s in(-1,1): rod((-.15+i*.15,s*.1,.85),(-.15+i*.55,s*.55,.98),.05,k); rod((-.15+i*.55,s*.55,.98),(-.15+i*.8,s*.75,.18),.04,k)
    for s in(-1,1): sph(.12,(.86,-.3 if s<0 else .12,1.16),w); sph(.06,(.94,-.39 if s<0 else .06,1.17),p); rod((.8,s*.12,1.35),(1.05,s*.22,1.75),.028,k); rod((1.05,s*.22,1.75),(1.4,s*.26,1.72),.024,k)
    for s in(-1,1): rod((.35,s*.22,1.05),(.1,s*.3,1.95),.05,k)
    e=empty((.05,0,2.42)); e.rotation_euler=(0,0,.35); tor(.62,.33,(0,0,.05),mat('#f4b04a',.5,sss=.1),e,rot=(math.pi/2,0,0)); [sph(.05,(math.cos(t)*.62,-.31,.05+math.sin(t)*.62),mat('#ffffff',.4),e) for t in (.3,1.1,1.9,2.8,3.6,4.4,5.4)]
def oven():
    studio(EL,EA,(0,0,1.35),(1.4,-9.6,2.9),50,900,.5)
    w=mat('#f3efe6',.3,coat=.6); bk=mat('#1b2233',.2,coat=.6); g=mat('#dff4ff',.03,trans=1); y=mat('#ffe2a0',.6,emit=.9); rd=mat('#d9431c',.35,coat=.5)
    for a in(((3.9,2.0,.14),(0,0,.32)),((3.9,2.0,.14),(0,0,2.38)),((.14,2.0,2.1),(-1.9,0,1.35)),((1.05,2.0,2.1),(1.45,0,1.35)),((3.9,.14,2.1),(0,.95,1.35))): box(a[0],a[1],w,None,.05)
    box((2.7,.05,1.9),(-.43,.82,1.35),y,None,.01)
    for a in(((2.8,.12,.2),(-.45,-1.02,.5)),((2.8,.12,.2),(-.45,-1.02,2.2)),((.2,.12,1.9),(-1.75,-1.02,1.35)),((.2,.12,1.9),(.85,-1.02,1.35))): box(a[0],a[1],bk,None,.04)
    cyl(.95,.05,(-.45,0,.52),g,None,(0,0,0),.02); lathe([(0,0),(.28,0),(.36,.55),(.31,.55),(.24,.08),(0,.08)],(-.45,-.1,.56),rd); tor(.17,.045,(-.02,-.1,.85),rd,rot=(math.pi/2,0,0)); cyl(.3,.02,(-.45,-.1,1.03),mat('#5a2c18',.3),None,(0,0,0),.0)
    box((.7,.04,.3),(1.45,-1.02,2.05),bk,None,.02); box((.44,.03,.1),(1.45,-1.05,2.05),mat('#7dffb8',.4,emit=3),None,.01)
    for i in range(3):
        for j in range(3): cyl(.075,.05,(1.22+i*.23,-1.03,1.62-j*.23),rd if (i,j)==(2,2) else mat('#c9d3dd',.4),None,(math.pi/2,0,0),.01)
    glow((-.45,-.3,1.9),30,(1,.85,.55))
    for s in(-1,1): cyl(.1,.25,(s*1.6,-.6,.13),bk,None,(0,0,0),.02)
def guitar():
    studio(EL,EA,(0,0,1.75),(0,-10.6,2.7),50,950,.55)
    wd=mat('#d98a3a',.25,coat=.8); dk=mat('#5a2c18',.4,coat=.4); bl=mat('#1c1410',.8); cr=mat('#fff1dc',.4); go=mat('#e0b050',.2,.95); e=empty((-.35,0,1.35)); e.rotation_euler=(0,.72,0)
    P=[]; 
    for k in range(72):
        t=k/72*2*math.pi; z=math.sin(t); r=1.0+.16*math.cos(2*t)*1.0; x=math.cos(t)*(.98-.18*z-.20*math.exp(-((z-.22)/.28)**2)); P.append((x,1.28*z))
    n=len(P); V=[(x,y,z) for y in(-.2,.2) for x,z in P]; F=[tuple(range(n)),tuple(range(2*n-1,n-1,-1))]+[(k,k+n,(k+1)%n+n,(k+1)%n) for k in range(n)]
    me=bpy.data.meshes.new('g'); me.from_pydata(V,[],F); o=bpy.data.objects.new('g',me); C.collection.objects.link(o); o.parent=e; me.materials.append(wd); q=o.modifiers.new('b','BEVEL'); q.width=.05; q.segments=4
    curve([(x,-.21,z) for x,z in P],.03,cr,e,True); cyl(.34,.02,(0,-.215,.2),bl,e,(math.pi/2,0,0),0); tor(.37,.03,(0,-.215,.2),dk,e,rot=(math.pi/2,0,0)); box((.62,.08,.12),(0,-.24,-.62),dk,e,.02)
    box((.24,.12,1.95),(0,-.24,1.75),dk,e,.02); box((.36,.12,.55),(0,-.2,2.95),dk,e,.05)
    for k in range(9): box((.24,.02,.018),(0,-.31,1.0+k*.2),go,e,.003)
    for k in range(4): x=-.075+k*.05; rod((x,-.33,-.62),(x,-.33,2.72),.006,cr,e); 
    for s in(-1,1):
        for k in range(2): sph(.07,(s*.26,-.2,2.83+k*.24),cr,e)
    c=mat('#ffd23a',.35,coat=.4,emit=.3)
    for (x,z,s) in((-2.15,2.75,1),(1.7,1.0,.8),(-2.35,1.15,.65)): sph(.17*s,(x,-.2,z),c,None,(1.25,.9,.95)); rod((x+.17*s,-.2,z),(x+.17*s,-.2,z+.8*s),.03,c); rod((x+.17*s,-.2,z+.8*s),(x+.45*s,-.2,z+.55*s),.04,c)
def galileo():
    studio('#d9431c','#ff9d7a',(0,0,1.3),(0,-11,2.9),50,950,.55)
    wd=mat('#c98a4a',.45,coat=.4); dk=mat('#6a3a1c',.5); go=mat('#f0b94a',.18,.95); cr=mat('#fff1dc',.4)
    a=math.atan2(1.5,5.2)
    e=empty((0,0,1.18)); e.rotation_euler=(0,a,0); box((5.7,.7,.16),(0,0,0),wd,e,.04)
    for s in(-1,1): box((5.7,.09,.12),(0,s*.28,.13),dk,e,.02)
    box((.18,.55,1.9),(-2.3,0,.95),dk,None,.03); box((.5,.7,.12),(-2.3,0,.06),dk,None,.03); box((.18,.55,.42),(2.1,0,.22),dk,None,.03)
    for i,p in enumerate((0,1,4,9)):
        x=-2.45+p*.52; o=sph(.24,(x,0,.34),go,e) ; tor(.36,.035,(x,0,.30),mat('#d8321c',.35,coat=.4),e,rot=(0,math.pi/2,0)) if False else None
        rod((x,-.36,.1),(x,-.36,.62),.025,cr,e); sph(.075,(x,-.36,.66),cr,e)
def coins():
    studio('#c97a00','#ffd98a',(0,0,1.5),(0,-10.4,3.6),50,950,.55)
    go=mat('#f0b94a',.2,.95); g2=mat('#ffe6a8',.25,.8); R=random.Random(3); H=[1,3,6,8,6,3,1]
    for i,h in enumerate(H):
        for k in range(h): x=(i-3)*.86; cyl(.38,.15,(x+R.uniform(-.03,.03),R.uniform(-.03,.03),.09+k*.165),go,None,(0,0,0),.02); 
        cyl(.27,.01,((i-3)*.86,0,.09+(h-1)*.165+.08),g2,None,(0,0,0),0)
    for (x,z,rx,ry) in((-1.5,2.45,1.1,.3),(1.35,2.7,.7,-.5),(2.35,1.9,1.3,.5),(-2.4,1.75,.9,-.3)): e=empty((x,-.2,z)); e.rotation_euler=(rx,ry,0); cyl(.38,.13,(0,0,0),go,e,(0,0,0),.02); cyl(.27,.15,(0,0,0),g2,e,(0,0,0),0)
def sink():
    studio(ML,MA,(0,0,1.45),(0,-10.6,4.0),66,950,.55)
    wd=mat('#c98a4a',.45,coat=.4); dk=mat('#7a4622',.5); bl=mat('#2f7fd0',.25,coat=.6); wh=mat('#f6f1e6',.3,coat=.4); cf=mat('#4a2412',.12,coat=1)
    cyl(2.35,.26,(0,0,1.62),wd,None,(0,0,0),.05)
    for a in(.8,2.35,3.95,5.5): rod((math.cos(a)*1.55,math.sin(a)*1.55,1.6),(math.cos(a)*1.85,math.sin(a)*1.85,0),.13,dk)
    tor(.80,.05,(0,-.35,1.76),dk); tor(1.08,.035,(0,-.35,1.755),dk); tor(1.38,.022,(0,-.35,1.752),dk)
    e=empty((0,-.35,1.72)); e.rotation_euler=(.10,.17,0)
    lathe([(0,-.62),(.5,-.6),(.60,-.5),(.62,.52),(.60,.57),(.55,.52),(.54,.32),(0,.32)],(0,0,0),bl,e); cyl(.545,.02,(0,0,.40),cf,e,bev=0); tor(.36,.085,(.80,0,.12),bl,e,(math.pi/2,0,0))
    for s in(-1,1): sph(.085,(s*.17,-.60,.27),wh,e,(1,.4,1.2)); sph(.045,(s*.17,-.635,.26),mat('#1a1412',.3),e,(1,.5,1.1))
    tor(.075,.02,(0,-.62,.10),mat('#0c2a50',.4),e,(math.pi/2,0,0))
    e2=empty((-1.45,-.25,1.76)); e2.rotation_euler=(0,0,.5); cyl(.42,.05,(0,0,.03),wh,e2); cyl(.27,.10,(0,0,.10),mat('#d99a4a',.7),e2,bev=.04)
    sph(.24,(1.55,-.2,1.99),mat('#d9321f',.3,coat=.5)); rod((1.55,-.2,2.2),(1.6,-.2,2.36),.02,dk)
def bend():
    studio(ML,MA,(0,0,1.35),(0,-10.6,3.7),64,950,.55)
    st=mat('#d7dde8',.18,1); gl=mat('#a8e4ee',.06,coat=1,sss=.2); g2=mat('#d8f6fa',.05,coat=1)
    P=[(-.35,.55),(-.35,2.35),(-.12,2.62),(.18,2.62),(.42,2.35),(.42,.45),(.18,.12),(-.45,.12),(-.72,.45),(-.72,2.0),(-1.25,2.75),(-2.0,2.55),(-2.25,1.85)]
    e=empty((-.55,0,.1)); e.rotation_euler=(-.12,0,.2); curve([(x,0,z) for x,z in P],.085,st,e)
    R=random.Random(5)
    def sh(x,y,z,r,rot,m):
        n=R.randint(3,5); A=sorted(R.uniform(0,6.28) for _ in range(n)); 
        if max((A[(i+1)%n]-A[i])%6.283 for i in range(n))>3: A=[i*6.283/n for i in range(n)]
        V=[(math.cos(a)*r*R.uniform(.7,1.2),math.sin(a)*r*R.uniform(.7,1.2),h) for h in(-.04,.04) for a in A]; F=[tuple(range(n-1,-1,-1)),tuple(range(n,2*n))]+[(k,(k+1)%n,(k+1)%n+n,k+n) for k in range(n)]
        me=bpy.data.meshes.new('g'); me.from_pydata(V,[],F); o=bpy.data.objects.new('g',me); C.collection.objects.link(o); me.materials.append(m); o.location=(x,y,z); o.rotation_euler=rot; q=o.modifiers.new('b','BEVEL'); q.width=.012; q.segments=2
    for k in range(30):
        a=R.uniform(0,6.28); d=R.uniform(.2,1.25); sh(1.55+math.cos(a)*d,math.sin(a)*d*.8-.2,.08+R.uniform(0,.22),R.uniform(.16,.42),(R.uniform(-.35,.35),R.uniform(-.35,.35),R.uniform(0,3)),R.choice((gl,g2)))
    for k in range(9): sh(1.55+R.uniform(-1.1,1.1),R.uniform(-.6,.4),R.uniform(.9,2.6),R.uniform(.10,.26),(R.uniform(0,3),R.uniform(0,3),R.uniform(0,3)),R.choice((gl,g2)))

def biplane():
    studio('#2f7fb0','#cdeafa',(0,0,1.75),(-3.6,-10.4,3.4),58,950,.7)
    rd=mat('#d8371f',.35,coat=.6); y=mat('#ffc23a',.38,coat=.5); w=mat('#ffffff',.8,sss=.2); dk=mat('#2a2c38',.4); st=mat('#e8ecf4',.2,.6); wd=mat('#b87a3c',.45,coat=.3)
    e=empty((0,0,1.95)); e.rotation_euler=(.12,.13,.42)
    lathe([(0,-1.45),(.30,-1.42),(.42,-1.2),(.45,-.5),(.40,.4),(.22,1.35),(.07,1.95),(0,1.98)],(0,0,0),rd,e,(0,math.pi/2,0))
    for z in(-.34,.72): box((.86,4.3,.10),(-.45,0,z),y,e,.045)
    for yy in(-1.65,-.75,.75,1.65):
        for x in(-.72,-.18): rod((x,yy,-.3),(x,yy,.7),.026,wd,e)
    box((.55,1.5,.06),(1.72,0,.10),y,e,.028); box((.55,.06,.62),(1.76,0,.40),y,e,.028)
    cyl(.13,.24,(-1.55,0,0),st,e,(0,math.pi/2,0),.05); box((.05,.17,1.75),(-1.60,0,0),wd,e,.024,(.6,0,0))
    sph(.24,(.42,0,.50),mat('#e8a87c',.6),e); sph(.255,(.45,0,.56),mat('#7a4622',.6),e,(1,1,.85))
    for s in(-1,1): sph(.085,(.20,s*.10,.53),st,e,(.6,1,1)); rod((-.55,s*.25,-.35),(-.65,s*.5,-.72),.03,dk,e); cyl(.19,.10,(-.65,s*.53,-.76),dk,e,(math.pi/2,0,0),.03)
    curve([(.6,0,.38),(.9,.05,.50),(1.2,-.06,.56),(1.5,.06,.68)],.06,w,e)
    R=random.Random(3)
    for cx,cy,s in((-1.7,.6,1),(1.6,1.1,1.15),(.2,-.5,.8),(-3.2,1.8,1.1),(3.4,2.2,1.2)):
        for k in range(8): sph(s*R.uniform(.26,.50),(cx+R.uniform(-.85,.85)*s,cy+R.uniform(-.3,.3),.30*s+R.uniform(-.05,.22)*s),w)
def coffee():
    studio(ML,MA,(0,0,1.2),(0,-8.6,6.6),52,950,.55)
    tl=mat('#1f8a8a',.25,coat=.7); cf=mat('#3a1a0c',.10,coat=1); cr=mat('#fff2dc',.35,sss=.2,coat=.4); wh=mat('#f6f1e6',.3,coat=.4); st=mat('#dfe4ee',.15,1); wd=mat('#c98a4a',.5,coat=.3)
    lathe([(0,.10),(1.2,.06),(2.35,.26),(2.38,.32),(1.2,.16),(0,.18)],(0,0,0),wh)
    lathe([(0,.2),(.9,.2),(1.35,.5),(1.68,1.2),(1.76,1.92),(1.72,1.98),(1.64,1.92),(1.60,1.72),(0,1.72)],(0,0,0),tl)
    tor(.42,.13,(1.95,0,1.15),tl,None,(math.pi/2,0,0)); cyl(1.61,.03,(0,0,1.72),cf,bev=0)
    def sw(cx,cy,r0,turns,ph,d,w0,n=60):
        P=[]
        for k in range(n):
            t=k/(n-1); a=ph+d*turns*2*math.pi*t; r=r0*(1-t)**.85; P.append((cx+math.cos(a)*r,cy+math.sin(a)*r,1.735))
        curve(P,w0,cr)
    for k in range(2): sw(0,0,1.38,1.6,k*math.pi,1,.085)
    R=random.Random(6)
    for k in range(9):
        a=k*.70; d=1.18+.12*math.sin(k*2.1); sw(math.cos(a)*d,math.sin(a)*d,.25,1.5,a+2,-1 if k%2 else 1,.030,36)
    for k in range(7):
        a=k*.9+.3; sw(math.cos(a)*.62,math.sin(a)*.62,.15,1.4,a,1,.020,30)
    rod((2.0,-1.25,.42),(-.2,-2.25,.30),.055,st); sph(.32,(-.55,-2.4,.24),st,None,(1.35,.85,.3))
    for q in((-2.75,-.9,.24),(-2.65,-1.45,.24)): box((.48,.48,.48),q,wh,None,.05,(0,0,.4*q[1]))

def horseshoe():
    studio(ML,MA,(0,0,1.55),(1.0,-10.6,3.2),58,950,.55)
    rd=mat('#d3260f',.28,coat=.7); st=mat('#dfe4ee',.2,1); cl=mat('#c6ccd8',.22,1); wd=mat('#c98a4a',.5,coat=.3)
    e=empty((-.35,0,2.15)); e.rotation_euler=(0,.10,.32)
    def band(P,m,w=.62,t=.34):
        V=[];n=len(P)
        for k,(x,z) in enumerate(P):
            a=P[max(0,k-1)];b=P[min(n-1,k+1)];dx,dz=b[0]-a[0],b[1]-a[1];l=math.hypot(dx,dz);nx,nz=-dz/l*w/2,dx/l*w/2
            V+=[(x+nx,-t/2-.12,z+nz),(x-nx,-t/2-.12,z-nz),(x-nx,t/2+.12,z-nz),(x+nx,t/2+.12,z+nz)]
        F=[(0,1,2,3),(n*4-1,n*4-2,n*4-3,n*4-4)]
        for k in range(n-1):
            for j in range(4): F.append((k*4+j,k*4+4+j,k*4+4+(j+1)%4,k*4+(j+1)%4))
        me=bpy.data.meshes.new('h'); me.from_pydata(V,[],F); me.validate(); o=bpy.data.objects.new('h',me); C.collection.objects.link(o); me.materials.append(m); o.parent=e; q=o.modifiers.new('b','BEVEL'); q.width=.05; q.segments=4; q.limit_method='ANGLE'
    R0=.92; arc=[(math.cos(a)*R0,math.sin(a)*R0+.35) for a in [math.pi*k/40 for k in range(41)]]
    band([(R0,-.45),(R0,-.1)]+arc+[(-R0,-.1),(-R0,-.45)],rd); band([(R0,-1.0),(R0,-.46)],st); band([(-R0,-.46),(-R0,-1.0)],st)
    def clip(p,r,s=1):
        g=empty(p); g.rotation_euler=r; q=[]
        def ar(cx,cz,rr,a0,a1,n=10): return [(cx+math.cos(a0+(a1-a0)*k/n)*rr,0,cz+math.sin(a0+(a1-a0)*k/n)*rr) for k in range(n+1)]
        q=[(.10,0,-.18)]+ar(0,.20,.10,0,math.pi)+ar(-.0,-.22,.10,math.pi,2*math.pi)[:0]+[(-.10,0,-.26)]+ar(.03,-.28,.13,math.pi,2*math.pi)+[(.16,0,.1)]+ar(.02,.28,.14,0,math.pi)+[(-.12,0,-.12)]
        curve([(x*s,y,z*s) for x,y,z in q],.020*s,cl,g)
    R=random.Random(7)
    for sx,n in((-1,5),(1,5)):
        for k in range(n):
            bx=sx*.92*math.cos(.32)-.35+ (k-2)*.17+(.12 if sx<0 else -.10); L=R.randint(1,3)
            for j in range(L): clip((bx+R.uniform(-.03,.03),-.30*sx*1.0+R.uniform(-.12,.12)-.1,.96-j*.50+(.10*-sx)),(R.uniform(-.25,.25),R.uniform(-.25,.25)+j*.1,R.uniform(-.9,.9)),1.05)
    for k in range(16):
        a=R.uniform(0,6.28); d=R.uniform(.6,2.4); clip((math.cos(a)*d+.1,math.sin(a)*d*.55-.75,.05),(math.pi/2+R.uniform(-.1,.1),R.uniform(-.1,.1),R.uniform(0,6)),1.05)
def helium():
    studio('#1d2c5a','#a8c4ff',(0,0,1.7),(0,-10.4,3.6),56,1000,.5)
    gl=mat('#dff0ff',.03,trans=1); lq=mat('#7fd4ff',.05,coat=1,emit=.55); br=mat('#c98a2a',.25,1); wt=mat('#f6f1e6',.4,coat=.3); dr=mat('#a8e8ff',.04,coat=1,emit=.8)
    cyl(2.2,.12,(0,0,.06),mat('#2a3a6a',.3,coat=.6),None,(0,0,0),.03)
    lathe([(0,.14),(1.55,.14),(1.72,.22),(1.76,.40),(1.72,.40),(1.66,.26),(0,.24)],(0,0,0),wt); cyl(1.58,.05,(0,0,.29),lq,bev=0)
    e=empty((0,0,1.75))
    lathe([(0,-.55),(.62,-.52),(.92,-.25),(1.02,.25),(1.04,.75),(1.0,.78),(.96,.74),(.94,.26),(.84,-.2),(.56,-.44),(0,-.47)],(0,0,0),gl,e)
    lathe([(0,-.455),(.55,-.43),(.83,-.19),(.925,.10),(.93,.16),(0,.16)],(0,0,0),lq,e)
    for a in(.6,2.7,4.71): rod((math.cos(a)*1.0,math.sin(a)*1.0,2.4),(math.cos(a)*.35,math.sin(a)*.35,4.6),.022,br)
    for a in range(10):
        t=a*.63+.2; P=[(math.cos(t)*q,math.sin(t)*q,z) for q,z in((.95,2.25),(1.0,2.50),(1.055,2.54),(1.075,2.40),(1.05,1.95),(.93,1.48),(.62,1.22),(.25,1.17))]; curve(P,.030,dr)
    for z,r in((1.12,.10),(.86,.085),(.60,.07)): sph(r,(0,-.05,z),dr,None,(1,1,1.35))
    sph(.0,(0,0,0),dr); tor(.22,.02,(0,-.05,.325),dr); tor(.42,.015,(0,-.05,.322),dr); glow((0,-1.2,.9),14,(.5,.8,1))

def bulb():
    studio(ML,MA,(0,0,1.6),(0,-10.6,3.3),56,900,.45)
    gl=mat('#fff6dc',.02,trans=1); cu=mat('#e8843a',.22,1); st=mat('#dfe4ee',.2,1); wd=mat('#8a4e20',.45,coat=.4); bk=mat('#22242e',.4,coat=.4); fi=mat('#ffd060',.3,emit=26); si=mat('#6a7890',.12,1)
    box((4.6,2.3,.26),(0,0,.15),wd,None,.07)
    lathe([(0,-.02),(.42,0),(.44,.10),(.40,.16),(.44,.22),(.40,.28),(.44,.34),(.40,.40),(.40,.48),(.34,.52),(0,.52)],(-.95,0,.30),st)
    lathe([(.33,0),(.36,.18),(.62,.62),(.84,1.02),(.86,1.36),(.70,1.72),(.40,1.94),(0,2.02)],(-.95,0,.80),gl)
    rod((-1.10,0,.8),(-1.22,0,1.72),.02,st); rod((-.80,0,.8),(-.68,0,1.72),.02,st); curve([(-1.22+.54*k/40,.05*math.sin(k*1.4),1.72+.10*math.sin(k*1.4+1.5)) for k in range(41)],.022,fi); glow((-.95,-.2,1.75),70,(1,.72,.34))
    P=[(1.10+math.cos(a)*.50,math.sin(a)*.50,.48+a*.052) for a in [k*.22 for k in range(150)]]; curve(P,.085,cu); cyl(.40,2.0,(1.10,0,1.25),bk,None,(0,0,0),.04)
    curve([(1.6,0,.48),(1.75,-.45,.36),(.6,-.75,.34),(-.4,-.6,.34),(-.62,-.3,.38)],.045,cu); curve([P[-1],(1.55,.2,2.3),(1.9,.5,1.6),(1.7,.75,.4),(0,.8,.34),(-.95,.42,.38)],.045,cu)
    e=empty((.10,-.72,.36)); box((.46,.46,.16),(0,0,.10),si,e,.03)
def ruby():
    studio('#5a1830','#ffc4d0',(0,0,1.45),(0,-10.6,3.3),56,900,.4)
    rb=mat('#ff1f44',.04,coat=1,sss=.3,emit=1.6); gl=mat('#e8f4ff',.05,trans=1); st=mat('#e4e9f2',.12,1); bk=mat('#22242e',.35,coat=.4); br=mat('#d8a03a',.22,1); bm=mat('#ff2a4a',.4,emit=22); wt=mat('#ffffff',.3,emit=2.6)
    box((5.6,1.5,.22),(0,0,.12),bk,None,.06)
    for x in(-1.75,1.75): box((.26,.9,1.5),(x,0,.95),br,None,.05); cyl(.42,.30,(x,0,1.5),st,None,(0,math.pi/2,0),.03)
    cyl(.24,3.1,(0,0,1.5),rb,None,(0,math.pi/2,0),.02)
    curve([(-1.35+2.7*k/220,math.cos(k*.19)*.56,1.5+math.sin(k*.19)*.56) for k in range(221)],.075,wt)
    cyl(.05,4.2,(3.95,0,1.5),bm,None,(0,math.pi/2,0),0)
    for x in(-1.2,1.2): rod((x,-.56,1.45),(x,-.72,.22),.03,br)
    glow((0,-1.3,1.6),26,(1,.35,.45)); glow((2.8,-.8,1.6),14,(1,.2,.3))

for n in WHICH: globals()[n](); render(f'/home/user/render/o_{n}.png',int(900*SC),int(675*SC),SAM)
