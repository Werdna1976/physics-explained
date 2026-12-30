import sys; sys.path.insert(0,'/home/user/render')
from lib import *
a=sys.argv; WHICH=a[1].split(','); SC=float(a[2]); SAM=int(a[3])
PL='#1f2a62'; PA='#97a3dc'
def tube(P,m,r=.065): curve(P,r,m)
def studio(wall,amb,look,loc,lens,p=900,st=.45):
    reset(); world(amb,st); sweep(wall,7)
    area((-5,-7,8),look,p,4,'#fff3e2'); area((7,-5,4),look,p*.35,4,'#dbe8ff'); area((0,4,8),look,p*.4,3); cam(loc,look,lens)
def glow(p,e,col=(1,.8,.4)):
    l=D.lights.new('p','POINT'); l.energy=e; l.color=col; l.shadow_soft_size=.25; q=D.objects.new('p',l); q.location=p; C.collection.objects.link(q)
def cone(r,d,loc,m,par=None): return cyl(r,d,loc,m,par,bev=0,r2=0)
def rungs():
    studio(PL,PA,(0,0,2.1),(0,-11.6,3.4),50,850,.4)
    wd=mat('#b98a52',.5,coat=.4); 
    for s in(-1,1): rod((s*1.0,.2,0),(s*.45,2.4,4.6),.09,wd)
    C=['#ffd050','#7ab8ff','#ff9a5a','#e8f0ff','#ff7ab8']
    for i in range(6):
        u=.1+i*.155; z=4.6*u; y=.2+2.2*u; w=1.0-.55*u; rod((-w,y,z),(w,y,z),.075,wd)
    for i,c in enumerate(C):
        u=.18+i*.155; z=4.6*u; y=.0+2.2*u-.25; x=(-1.5+.25*i)*(1 if i%2 else -1); r=.34-.03*i
        star(r,(x,y,z+.1),mat(c,.3,emit=1.7)); glow((x,y-.7,z+.1),10,lin(c)[:3])
def star(r,p,m):
    import bmesh; me=bpy.data.meshes.new('s'); bm=bmesh.new(); F=[];B=[]
    for k in range(10):
        a=k*math.pi/5+math.pi/2; q=r if k%2==0 else r*.48; F.append(bm.verts.new((math.cos(a)*q,-.0,math.sin(a)*q)))
    c1=bm.verts.new((0,-r*.34,0)); c2=bm.verts.new((0,r*.34,0))
    for k in range(10): bm.faces.new((F[k],F[(k+1)%10],c1)); bm.faces.new((F[(k+1)%10],F[k],c2))
    bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(me); o=bpy.data.objects.new('s',me); o.location=p; o.data.materials.append(m); bpy.context.collection.objects.link(o); b=o.modifiers.new('b','BEVEL'); b.width=r*.05; b.segments=3; return o
def raisins():
    studio(PL,PA,(-.1,0,.8),(-5.6,-8.2,4.8),50,900,.5)
    import random; random.seed(11); cr=mat('#c07a34',.6,coat=.15); cu=mat('#f0d29a',.8); rs=mat('#3a1520',.35,coat=.5); bd=mat('#8a5a34',.45,coat=.5)
    cyl(3.3,.16,(0,.2,.08),bd,None,(0,0,0),.04)
    o=sph(1.0,(.45,.3,1.0),cr,None,(2.0,1.25,1.0)); 
    cyl(1.0,.1,(-1.35,.3,1.0),cr,None,(0,math.pi/2,0),.03).scale=(.92,1.18,1)
    cyl(.94,.11,(-1.38,.3,1.0),cu,None,(0,math.pi/2,0),.02).scale=(.9,1.17,1)
    for k in range(26):
        a=random.uniform(0,6.28); t=.35+1.05*((k*.618)%1); a=k*2.4; x=.45+2.0*math.cos(a)*math.sin(t)*1.0; y=.3+1.25*math.sin(a)*math.sin(t); z=1.0+math.cos(t); 
        if x<-1.1: continue
        sph(.11,(x,y,z),rs,None,(1.3,1,.8))
    for s,(px,py,ro) in enumerate(((-2.15,-1.3,.35),)):
        e=empty((px,py,.24)); e.rotation_euler=(0,0,ro)
        c=cyl(1.0,.22,(0,0,0),cr,e,(0,0,0),.05); c.scale=(1.1,.86,1); c=cyl(.92,.24,(0,0,.01),cu,e,(0,0,0),.03); c.scale=(1.1,.86,1)
        for k in range(11): a=k*2.4; r=.24+.055*k; sph(.1,(math.cos(a)*r,math.sin(a)*r*.8,.13),rs,e,(1.3,1,.6))
def reel():
    studio(PL,PA,(0,0,1.9),(1.4,-10.6,3.0),50,850,.45)
    al=mat('#c8d0dc',.25,1.0); bk=mat('#15161c',.35,coat=.6); wh=mat('#e8e6da',.5,emit=.25); gd=mat('#d9a548',.25,.95)
    for y in(-.28,.28):
        for r in(1.75,1.1): tor(r,.07,(0,y,2.0),al,None,(math.pi/2,0,0))
        for k in range(5): a=k*6.283/5+.3; rod((math.cos(a)*.3,y,2.0+math.sin(a)*.3),(math.cos(a)*1.72,y,2.0+math.sin(a)*1.72),.1,al)
        cyl(.36,.08,(0,y,2.0),gd,None,(math.pi/2,0,0),.02)
    cyl(1.45,.46,(0,0,2.0),bk,None,(math.pi/2,0,0),.01)
    P=[]
    for i in range(161):
        u=i/160; a=u*6.283; P.append((2.9*math.cos(a)+.2,-1.4+1.15*math.sin(a),.12+.0*math.sin(a*2)))
    n=len(P)-1
    for i in range(n):
        x0,y0,_=P[i]; x1,y1,_=P[i+1]; c=Vector(((x0+x1)/2,(y0+y1)/2,.3)); d=math.atan2(y1-y0,x1-x0); L=math.hypot(x1-x0,y1-y0)
        b=box((L*1.06,.03,.56),tuple(c),bk,None,.0); b.rotation_euler=(0,0,d)
        if i%4==1: q=box((L*2.6,.045,.32),tuple(c),wh,None,.0); q.rotation_euler=(0,0,d)
        for z in(.07,.53): q=box((L*.45,.045,.05),(c.x,c.y,z),wh,None,.0); q.rotation_euler=(0,0,d)
def egg():
    studio(PL,PA,(0,0,1.6),(0,-10.4,3.1),50,560,.32)
    sh=mat('#f0e4d0',.4,coat=.3); go=mat('#ffd070',.3,emit=9); wd=mat('#5a2f1c',.4,coat=.5)
    import bmesh,random; random.seed(2)
    def half(top):
        me=bpy.data.meshes.new('h'); bm=bmesh.new(); n=72; m=26; V=[]
        for j in range(m+1):
            row=[]
            for i in range(n):
                a=i/n*6.283; zz=.10+.17*(abs((i/n*13)%1-.5)*4-1)+.08*math.sin(a*5); t0=math.acos(max(-1,min(1,zz)))
                t=t0*j/m if top else math.pi-(math.pi-t0)*j/m
                r=1.12*math.sin(t)*(1-.13*math.cos(t)); row.append(bm.verts.new((math.cos(a)*r,math.sin(a)*r,1.5*math.cos(t))))
            V.append(row)
        for j in range(m):
            for i in range(n): bm.faces.new((V[j][i],V[j][(i+1)%n],V[j+1][(i+1)%n],V[j+1][i]))
        bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=1e-4); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(me); o=bpy.data.objects.new('h',me); o.data.materials.append(sh); bpy.context.collection.objects.link(o)
        for p in me.polygons: p.use_smooth=True
        s=o.modifiers.new('s','SOLIDIFY'); s.thickness=.06; return o
    b=half(False); b.location=(0,0,1.5); t=half(True); t.location=(.42,0,2.2); t.rotation_euler=(0,.42,0)
    sph(.82,(0,0,1.55),go,None,(1,1,1.05)); glow((0,-.6,2.0),90,(1,.7,.3)); glow((0,-2.4,1.2),30,(1,.75,.4))
    tor(.72,.13,(0,0,.14),wd)
    for k in range(30):
        a=random.uniform(-.2,3.4); r=random.uniform(1.5,3.4); p=(math.cos(a)*r,-.5,1.7+math.sin(a)*r*.62); sph(random.uniform(.03,.08),p,mat(random.choice(['#ffd070','#ffb0d0','#a8c8ff','#ffffff']),.3,emit=3))
def horn():
    studio(PL,PA,(0,0,1.9),(-3.0,-11.6,3.2),50,900,.5)
    al=mat('#c8ced8',.35,.9); inn=mat('#5a6480',.5,.6); wd=mat('#8a5a34',.55); gy=mat('#7d8698',.5); wh=mat('#e8eaf0',.5); dk=mat('#39405a',.5); og=mat('#ff8a2a',.4)
    import bmesh
    me=bpy.data.meshes.new('h'); bm=bmesh.new(); S=[(-2.3,1.35,1.3),(2.4,.16,.16)]; V=[]
    for x,h,w in S: V.append([bm.verts.new((x,sy*w,2.6+sz*h)) for sy,sz in((-1,-1),(1,-1),(1,1),(-1,1))])
    for i in range(4): bm.faces.new((V[0][i],V[0][(i+1)%4],V[1][(i+1)%4],V[1][i]))
    bm.to_mesh(me); o=bpy.data.objects.new('h',me); o.data.materials.append(al); bpy.context.collection.objects.link(o); m=o.modifiers.new('s','SOLIDIFY'); m.thickness=.07; m.offset=0
    o.rotation_euler=(0,.0,-.35)
    for k in range(1,5):
        u=k/5; x=-2.3+4.7*u; h=1.35+(.16-1.35)*u; w=1.3+(.16-1.3)*u; P=[(x,sy*(w+.04),2.6+sz*(h+.04)) for sy,sz in((-1,-1),(1,-1),(1,1),(-1,1))]
        e=empty((0,0,0)); e.rotation_euler=(0,0,-.35)
        for i in range(4): rod(P[i],P[(i+1)%4],.045,gy,e)
    e=empty((0,0,0)); e.rotation_euler=(0,0,-.35); box((1.1,1.1,1.2),(2.9,0,2.5),wh,e,.05); box((.5,.05,.4),(2.8,-.57,2.6),dk,e,.02); box((1.3,1.3,.08),(2.9,0,3.14),gy,e,.02)
    for x,y in((-1.4,-.9),(-1.4,.9),(2.6,-.7),(2.6,.7)): rod((x,y,0),(x,y*.75,1.9 if x>0 else 1.35),.07,wd,e)
    tor(2.2,.06,(0,0,.06),gy)
    def pig(p,ro,s):
        q=empty(p); q.scale=(s,)*3; q.rotation_euler=(0,0,ro); b=mat('#8a94ac',.55); nk=mat('#4a8a7a',.3,.4)
        sph(.36,(0,0,.42),b,q,(1.45,.95,.95)); sph(.2,(.4,0,.82),b,q); sph(.2,(.3,0,.66),nk,q,(1,1,1.1)); o=cone(.06,.16,(.63,0,.81),og,q); o.rotation_euler=(0,math.pi/2,0)
        for sy in(-1,1): sph(.035,(.49,sy*.155,.87),mat('#ff7a2a',.3),q); sph(.3,(-.12,sy*.27,.46),mat('#6a7590',.55),q,(1.4,.3,.7)); rod((.02,sy*.12,.14),(.04,sy*.14,-.02),.025,og,q)
        box((.42,.3,.07),(-.62,0,.4),mat('#5a657e',.55),q,.03)
    pig((-3.0,-2.3,0),.5,1.0); pig((-1.7,-2.9,0),2.5,1.0)
def fourstars():
    studio(PL,PA,(.3,0,1.6),(0,-11.8,3.2),50,520,.3)
    wd=mat('#5a2f1c',.35,coat=.6); br=mat('#d9a548',.22,.95)
    for x,r,c,e,g in((-2.7,.34,'#ff5a2a',2.6,(1,.4,.2)),(-1.25,.55,'#ffb63a',3.2,(1,.75,.3)),(.55,.85,'#fff0d8',3.0,(1,.95,.85)),(2.75,1.2,'#7ab0ff',2.8,(.5,.7,1))):
        lathe([(0,0),(r*.75,0),(r*.78,.08),(r*.4,.2),(.09,.28),(.09,.5),(r*.4,.58),(0,.6)],(x,0,0),br); sph(r,(x,0,.52+r),mat(c,.4,emit=e)); glow((x,-r-.5,.6+r),14*r,g)
def onion():
    studio(PL,PA,(0,0,1.95),(2.2,-10.4,4.0),50,820,.45)
    C=['#b8602a','#f0d090','#c878c8','#7a5ad8','#3f7ae0','#38b0a0','#e8e8f0']; R=[1.7,1.42,1.16,.92,.7,.48,.27]; import bmesh
    for i,(c,r) in enumerate(zip(C,R)):
        m=mat(c,.35,coat=.4,emit=.55 if i else .0) if i<6 else mat(c,.2,1.0)
        me=D.meshes.new('o'); bm=bmesh.new(); bmesh.ops.create_uvsphere(bm,u_segments=96,v_segments=48,radius=r); bm.to_mesh(me); o=D.objects.new('o',me); o.data.materials.append(m); C_=bpy.context.collection; C_.objects.link(o); o.location=(0,0,1.75)
        for p in me.polygons: p.use_smooth=True
        if i<6:
            bpy.ops.mesh.primitive_cube_add(size=4,location=(2.0+.014*i,-2.0-.014*i,3.75+.014*i)); k=C.object if hasattr(C,'object') else bpy.context.object; k=bpy.context.object; k.hide_render=True; k.display_type='WIRE'
            b=o.modifiers.new('b','BOOLEAN'); b.operation='DIFFERENCE'; b.object=k; b.solver='EXACT' if 'EXACT' in [e.identifier for e in b.bl_rna.properties['solver'].enum_items] else b.solver
    curve([(0,0,3.4),(.05,.02,3.8),(-.08,0,4.2)],.12,mat('#b8602a',.6)); curve([(-.05,0,3.4),(-.2,.05,3.8),(-.45,0,4.1)],.09,mat('#c8743a',.6)); glow((1.6,-2.2,3.2),30,(1,.9,.7))
def beacon():
    studio(PL,PA,(0,0,2.2),(0,-12.4,3.0),50,520,.3)
    wh=mat('#f0f2f8',.4,coat=.3); rd=mat('#d8321c',.35,coat=.4); dk=mat('#2a3350',.4,.3); rk=mat('#4a5270',.8); gl=mat('#bfe0ff',.05,trans=1)
    import random; random.seed(3)
    for k in range(16): a=k*.42; r=random.uniform(.9,1.9); sph(random.uniform(.25,.6),(math.cos(a)*r,math.sin(a)*r*.7,.05),rk,None,(1.2,1,.7),16)
    for i in range(6): r0=.78-.055*i; cyl(r0,.5,(0,0,.5+.5*i),rd if i%2 else wh,None,(0,0,0),0,r0-.055)
    cyl(.72,.1,(0,0,3.28),dk); cyl(.36,.62,(0,0,3.62),gl,None,(0,0,0),0); sph(.24,(0,0,3.62),mat('#dff0ff',.3,emit=14)); lathe([(.52,0),(0,.42)],(0,0,3.94),rd); sph(.07,(0,0,4.42),dk)
    for k in range(10): a=k*6.283/10; rod((math.cos(a)*.66,math.sin(a)*.66,3.3),(math.cos(a)*.66,math.sin(a)*.66,3.55),.018,dk)
    tor(.66,.022,(0,0,3.55),dk)
    b=D.materials.new('b'); b.use_nodes=True; t=b.node_tree; t.nodes.clear(); o=t.nodes.new('ShaderNodeOutputMaterial'); e=t.nodes.new('ShaderNodeEmission'); e.inputs[0].default_value=(.55,.75,1,1); e.inputs[1].default_value=1.1; tr=t.nodes.new('ShaderNodeBsdfTransparent'); mx=t.nodes.new('ShaderNodeMixShader'); mx.inputs[0].default_value=.09; t.links.new(tr.outputs[0],mx.inputs[1]); t.links.new(e.outputs[0],mx.inputs[2]); t.links.new(mx.outputs[0],o.inputs[0])
    for s in(-1,1): lathe([(.1,0),(.75,5.4)],(0,0,3.62),b,None,(0,s*math.radians(83),0))
    glow((0,-1.0,3.7),30,(.7,.85,1))
def disc(r,z0,z1,a0,a1,m,ofs=(0,0),n=64):
    import bmesh; me=D.meshes.new('d'); bm=bmesh.new(); P=[(0,0)]+[(r*math.cos(a0+(a1-a0)*i/n),r*math.sin(a0+(a1-a0)*i/n)) for i in range(n+1)]
    lo=[bm.verts.new((x+ofs[0],y+ofs[1],z0)) for x,y in P]; hi=[bm.verts.new((x+ofs[0],y+ofs[1],z1)) for x,y in P]; k=len(P)
    bm.faces.new(hi); bm.faces.new(lo[::-1])
    for i in range(k): bm.faces.new((lo[i],lo[(i+1)%k],hi[(i+1)%k],hi[i]))
    bm.to_mesh(me); o=D.objects.new('d',me); me.materials.append(m); C.collection.objects.link(o); b=o.modifiers.new('b','BEVEL'); b.width=.035; b.segments=3; b.limit_method='ANGLE'; return o
def vinyl():
    studio(PL,PA,(.35,0,.5),(-2.6,-9.4,6.8),48,800,.45)
    import random; random.seed(4); wd=mat('#8a5a34',.4,coat=.5); bk=mat('#0c0e1c',.22,coat=.6); st=mat('#c8ced8',.25,.95); lab=mat('#ffe2a0',.4,emit=1.4)
    box((6.0,4.8,.5),(.35,0,.35),wd,None,.12)
    for x in(-2.2,2.9):
        for y in(-1.9,1.9): cyl(.2,.12,(x,y,.05),mat('#20243c',.6))
    cyl(2.2,.1,(-.3,0,.68),st); cyl(2.12,.06,(-.3,0,.76),bk); 
    for r in(1.0,1.3,1.6,1.9): tor(r,.008,(-.3,0,.79),mat('#2a2f50',.3))
    cyl(.5,.03,(-.3,0,.80),lab); cyl(.05,.16,(-.3,0,.86),st)
    for k in range(2400):
        s=k%2; r=.5+1.55*(random.random()**.8); a=s*math.pi+2.6*math.log(r/.5+.6)+random.gauss(0,.2 if k%3 else .5); c=random.choice(['#a8c8ff','#ffffff','#ffd9a0','#ff9ac8']); sph(random.uniform(.006,.022),(-.3+math.cos(a)*r,math.sin(a)*r,.80),MM.setdefault(c,mat(c,.3,emit=4)),None,(1,1,.6),8)
    cyl(.3,.3,(2.6,1.5,.75),st); rod((2.6,1.5,.98),(2.35,-.6,.98),.05,st); rod((2.35,-.6,.98),(1.45,-1.15,.93),.05,st); o=box((.42,.2,.12),(1.35,-1.2,.9),mat('#d8321c',.35,coat=.4),None,.03); o.rotation_euler=(0,0,.55)
    cyl(.16,.12,(2.75,-1.7,.66),st); glow((-.3,0,1.6),14,(.8,.85,1))
MM={}
def bscale():
    studio(PL,PA,(0,0,1.05),(-1.7,-8.6,4.6),50,850,.45)
    wh=mat('#eef1f8',.35,coat=.4); dk=mat('#2a3350',.5); st=mat('#c8ced8',.25,.95); rd=mat('#d8321c',.35); gl=mat('#e8f0ff',.0,trans=1)
    box((3.4,3.0,.34),(0,0,.24),wh,None,.16); box((2.9,1.7,.05),(0,.45,.43),dk,None,.04)
    for k in range(9): box((2.7,.03,.03),(0,-.3+.19*k,.46),mat('#3d4a78',.5))
    cyl(.62,.1,(0,-.92,.44),st); cyl(.54,.12,(0,-.92,.44),mat('#fffdf3',.5))
    for k in range(13):
        a=math.radians(210-20*k); rod((math.cos(a)*.42,-.92+math.sin(a)*.42,.507),(math.cos(a)*.5,-.92+math.sin(a)*.5,.507),.012,dk)
    a=math.radians(-18); rod((0,-.92,.53),(math.cos(a)*.45,-.92+math.sin(a)*.45,.53),.026,rd); cyl(.06,.05,(0,-.92,.53),rd)
    g=D.materials.new('g'); g.use_nodes=True; b=g.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(.75,.8,1,1); b.inputs['Roughness'].default_value=.02; b.inputs['Transmission Weight'].default_value=1; b.inputs['IOR'].default_value=1.12
    sph(1.15,(0,.45,1.62),g,None,(1,1,1),96)
def wrench():
    studio(PL,PA,(.1,0,1.75),(0,-10.6,3.0),50,850,.45)
    st=mat('#c8ced8',.25,.95); br=mat('#d9a548',.22,.95); dk=mat('#2a3350',.4,.3)
    import bmesh
    e=empty((-.9,0,1.75)); e.rotation_euler=(math.pi/2,0,.0)
    cyl(1.3,.4,(0,0,0),br,e,bev=.05)
    for k in range(16):
        a=k*math.pi/8; q=box((.36,.3,.38),(math.cos(a)*1.42,math.sin(a)*1.42,0),br,e,.05); q.rotation_euler=(0,0,a)
    cyl(1.0,.44,(0,0,0),mat('#a87a28',.3,.95),e,bev=.03)
    me=D.meshes.new('n'); bm=bmesh.new(); bmesh.ops.create_cone(bm,cap_ends=True,segments=6,radius1=.52,radius2=.52,depth=.5); bm.to_mesh(me); o=D.objects.new('n',me); me.materials.append(st); C.collection.objects.link(o); o.parent=e; o.location=(0,0,.4); o.rotation_euler=(0,0,math.radians(30-24)); b=o.modifiers.new('b','BEVEL'); b.width=.04; b.segments=3
    w=empty((0,0,.5)); w.parent=e; w.rotation_euler=(0,0,math.radians(-24+0)); rdm=mat('#d8321c',.35,coat=.5)
    ring=[]
    for k in range(22): a=k*2*math.pi/21; ring.append((math.cos(a)*.68,math.sin(a)*.68,0))
    curve([(-x,y,z) for x,y,z in ring],.17,st).parent=w
    def lnk(o): o.parent=w; return o
    q=box((3.4,.36,.24),(-2.3*-1-0,0,0),rdm,w,.08); q.location=(2.45,0,0)
    w.rotation_euler=(0,0,math.radians(24)); 
    cyl(.34,.3,(4.1,0,0),rdm,w,bev=.05)
    second=empty((-2.95,.1,.0)); 
def speedo():
    studio(PL,PA,(0,0,1.9),(1.6,-9.6,3.1),50,800,.45)
    st=mat('#c8ced8',.22,.95); fa=mat('#0f1536',.5); wh=mat('#ffffff',.4,emit=1.3); rd=mat('#ff4a2a',.35,emit=2.4); yl=mat('#ffc545',.35,emit=2)
    e=empty((0,0,1.95)); e.rotation_euler=(math.radians(80),0,0)
    cyl(1.75,.5,(0,0,0),st,e,bev=.1); cyl(1.58,.52,(0,0,.01),fa,e,bev=.02)
    for k in range(25):
        a=math.radians(215-250*k/24); L=.24 if k%4==0 else .13; m=rd if k>17 else wh
        rod((math.cos(a)*(1.45-L),math.sin(a)*(1.45-L),.29),(math.cos(a)*1.45,math.sin(a)*1.45,.29),.03 if k%4==0 else .018,m,e)
    a=math.radians(-22); rod((-math.cos(a)*.25,-math.sin(a)*.25,.36),(math.cos(a)*1.2,math.sin(a)*1.2,.36),.045,yl,e); cyl(.17,.14,(0,0,.36),st,e)
    import random; random.seed(8)
    for k in range(60): r=random.uniform(.25,1.0); t=random.uniform(0,6.28); sph(.013+.018*random.random(),(r*math.cos(t),r*math.sin(t),.285),mat(random.choice(['#ffffff','#a8c8ff','#ffd9a0']),.3,emit=3),e,(1,1,.5),8)
    box((1.6,.9,.2),(0,.1,.12),mat('#5a2f1c',.35,coat=.6),None,.06); rod((0,.1,.2),(0,.05,.4),.3,st)
def pie():
    studio(PL,PA,(.1,-.1,.5),(-.9,-8.4,5.6),50,800,.45)
    pl=mat('#e8ecf6',.3,coat=.5); cr=mat('#d9964a',.6); a0=math.radians(-100); f=[.05,.27,.68]; cs=['#ffc545','#a04ad8','#24327e']
    cyl(2.7,.1,(0,0,.08),pl,None,(0,0,0),.04); t=a0
    for i,(q,c) in enumerate(zip(f,cs)):
        b=t+2*math.pi*q; m=(t+b)/2; d=.85 if i==0 else .05; ofs=(math.cos(m)*d,math.sin(m)*d)
        disc(1.95,.14,.72,t,b,cr,ofs); disc(1.9,.72,.92,t,b,mat(c,.25,coat=.7,emit=.25 if i<2 else .1),ofs)
        n=max(1,int(26*q))
        for k in range(n): a=t+(b-t)*(k+.5)/n; sph(.13,(ofs[0]+math.cos(a)*1.72,ofs[1]+math.sin(a)*1.72,.98),mat('#fff6e8',.5),None,(1,1,.8))
        if i==0: sph(.17,(ofs[0]+math.cos(m)*1.25,ofs[1]+math.sin(m)*1.25,1.07),mat('#d8182c',.2,coat=.8))
        t=b
def battery():
    studio(PL,PA,(0,0,1.75),(.9,-9.8,3.0),50,620,.38)
    dk=mat('#1a2148',.35,.5,coat=.4); st=mat('#c8ced8',.22,.95); gl=mat('#dfe8ff',.03,trans=1); 
    cyl(1.0,.4,(0,0,.24),dk,None,(0,0,0),.08); cyl(1.0,.4,(0,0,3.0),dk,None,(0,0,0),.08); cyl(.4,.26,(0,0,3.3),st)
    cs=['#6fe0b0','#6fe0b0','#ffc545',None,None]
    for k,c in enumerate(cs):
        m=mat(c,.3,emit=3.2-.6*k) if c else mat('#3a4678',.5); cyl(.78,.36,(0,0,.72+.46*k),m,None,(0,0,0),.08)
    for k in range(4): a=k*math.pi/2+.6; rod((math.cos(a)*.93,math.sin(a)*.93,.4),(math.cos(a)*.93,math.sin(a)*.93,2.9),.045,st)
    glow((0,-2,1.0),30,(.5,1,.75))
def clocks():
    studio(PL,PA,(0,0,1.45),(0,-10.4,2.9),50,850,.45)
    st=mat('#d9a548',.22,.95); fa=mat('#fffdf3',.5); dk=mat('#1d2350',.4)
    for x,c,h,m,ro in((-1.45,'#d8321c',300,65,.12),(1.45,'#2f6fd0',330,185,-.12)):
        g=empty((x,0,1.45)); g.rotation_euler=(0,0,-ro); e=empty((0,0,0)); e.parent=g; e.rotation_euler=(math.pi/2,0,0); bd=mat(c,.3,coat=.6)
        cyl(1.12,.6,(0,0,0),bd,e,bev=.1); cyl(.95,.62,(0,0,.01),fa,e,bev=.02)
        for k in range(12): a=k*math.pi/6; rod((math.cos(a)*.74,math.sin(a)*.74,.33),(math.cos(a)*.86,math.sin(a)*.86,.33),.03 if k%3==0 else .016,dk,e)
        for d,L,w in((h,.5,.05),(m,.72,.035)): a=math.radians(90-d); rod((0,0,.38),(math.cos(a)*L,math.sin(a)*L,.38),w,dk,e)
        cyl(.08,.1,(0,0,.38),st,e)
        for s in(-1,1):
            q=sph(.42,(s*.62,1.12,0),st,e,(1,.72,1)); q.rotation_euler=(0,0,-s*.5); rod((s*.62,-.8,0),(s*.85,-1.38,.0),.08,st,e)
        rod((0,1.1,0),(0,1.42,0),.05,st,e); sph(.12,(0,1.48,0),st,e)
def pump():
    studio(PL,PA,(.1,0,1.75),(0,-11.0,3.1),50,850,.45)
    rd=mat('#ff4a5a',.18,coat=.9); st=mat('#c8ced8',.22,.95); dk=mat('#20243c',.5); bl=mat('#2f6fd0',.3,coat=.5); wd=mat('#8a5a34',.4,coat=.5)
    b=sph(1.45,(1.15,0,2.15),rd,None,(1,1,1.1),96); cone(.16,.22,(1.15,0,.52),rd); tor(.1,.045,(1.15,0,.45),rd)
    import random; random.seed(5)
    for k in range(40):
        a=random.uniform(0,6.28); t=math.acos(random.uniform(-.9,.9)); q=1.47; p=(1.15+q*math.sin(t)*math.cos(a),q*math.sin(t)*math.sin(a),2.15+q*1.1*math.cos(t)); sph(random.uniform(.025,.06),p,mat(random.choice(['#ffffff','#ffe2a0','#c8d8ff']),.3,emit=2),None,(1,1,1),12)
    cyl(.24,1.9,(-1.7,0,1.15),bl); cyl(.29,.12,(-1.7,0,2.1),st); rod((-1.7,0,2.1),(-1.7,0,3.0),.05,st); rod((-2.3,0,3.05),(-1.1,0,3.05),.12,wd)
    box((1.3,.5,.12),(-1.7,0,.12),st,None,.05); box((.5,1.2,.1),(-1.7,0,.1),st,None,.05)
    curve([(-1.5,-.1,.35),(-1.0,-.5,.12),(-.2,-.7,.1),(.7,-.5,.12),(1.1,-.1,.22),(1.15,0,.45)],.06,dk)
def candle():
    studio(PL,PA,(0,0,1.5),(1.2,-9.6,3.0),50,300,.2)
    br=mat('#d9a548',.22,.95); wx=mat('#f4ead6',.45,sss=.3) 
    lathe([(0,0),(1.35,0),(1.4,.1),(1.3,.16),(.5,.2),(.3,.35),(.5,.5),(.62,.62),(.62,.72),(0,.72)],(0,0,.02),br); tor(.3,.05,(1.5,0,.25),br,None,(math.pi/2,0,0))
    cyl(.45,.62,(0,0,1.02),wx,None,(0,0,0),.06)
    for a,l in((.3,.5),(1.4,.3),(2.7,.55),(4.0,.35),(5.2,.45)): rod((math.cos(a)*.44,math.sin(a)*.44,1.3),(math.cos(a)*.47,math.sin(a)*.47,1.3-l),.065,wx); sph(.085,(math.cos(a)*.47,math.sin(a)*.47,1.3-l),wx)
    rod((0,0,1.3),(.03,0,1.52),.025,mat('#20140c',.8)); lathe([(0,0),(.09,.06),(.135,.2),(.1,.4),(.04,.6),(0,.72)],(.03,0,1.46),mat('#ffb040',.3,emit=9)); lathe([(0,0),(.05,.05),(.07,.14),(.04,.28),(0,.36)],(.03,-.09,1.5),mat('#fff2c0',.3,emit=14))
    glow((.03,-.1,1.95),130,(1,.62,.28)); glow((.03,-1.0,1.9),20,(1,.62,.28))
    import random; random.seed(3)
    for k in range(26): sph(random.uniform(.012,.03),(random.uniform(-4,4),random.uniform(1.5,3),random.uniform(1.9,5)),mat('#dfe6ff',.3,emit=random.uniform(1,4)),None,(1,1,1),10)
def globes():
    studio(PL,PA,(0,0,1.3),(0,-10.2,2.8),50,700,.4)
    wd=mat('#5a2f1c',.35,coat=.6); br=mat('#d9a548',.22,.95); import random; random.seed(9)
    g=D.materials.new('g'); g.use_nodes=True; T=g.node_tree; T.nodes.clear(); n=T.nodes.new; O=n('ShaderNodeOutputMaterial'); tr=n('ShaderNodeBsdfTransparent'); gs=n('ShaderNodeBsdfGlossy'); gs.inputs['Roughness'].default_value=.03; em=n('ShaderNodeEmission'); em.inputs[0].default_value=(.55,.7,1,1); em.inputs[1].default_value=.35; lw=n('ShaderNodeLayerWeight'); lw.inputs[0].default_value=.06; ad=n('ShaderNodeAddShader'); mx=n('ShaderNodeMixShader'); L=T.links.new; L(gs.outputs[0],ad.inputs[0]); L(em.outputs[0],ad.inputs[1]); L(lw.outputs['Fresnel'],mx.inputs[0]); L(tr.outputs[0],mx.inputs[1]); L(ad.outputs[0],mx.inputs[2]); L(mx.outputs[0],O.inputs[0])
    for i,(x,s,y) in enumerate(((-2.55,.85,.1),(0,1.15,-.2),(2.55,.85,.1))):
        cyl(.8*s,.36*s,(x,y,.2*s),wd,None,(0,0,0),.05); cyl(.7*s,.1*s,(x,y,.42*s),br); c=(x,y,1.35*s); sph(1.0*s,c,g,None,(1,1,1),96); shell=D.materials
        if i==0:
            for k in range(220): r=.72*s*random.random()**.33; a=random.uniform(0,6.28); t=math.acos(random.uniform(-1,1)); sph(.016,(c[0]+r*math.sin(t)*math.cos(a),c[1]+r*math.sin(t)*math.sin(a),c[2]+r*math.cos(t)),MM.setdefault('fog',mat('#ff9a7a',.3,emit=3)),None,(1,1,1),8)
        elif i==1:
            for k in range(700):
                q=k%2; r=.06+.72*random.random()**.8; a=q*math.pi+2.4*math.log(r/.06+.8)+random.gauss(0,.22); col=random.choice(['#a8c8ff','#ffffff','#ffd9a0','#ff9ac8']); X=math.cos(a)*r*s; Y=math.sin(a)*r*s; sph(random.uniform(.008,.022),(c[0]+X,c[1]+Y*.9,c[2]+Y*.45+random.gauss(0,.015)),MM.setdefault('g'+col,mat(col,.3,emit=5)),None,(1,1,1),8)
            sph(.09,c,mat('#ffe6b0',.3,emit=9)); glow((c[0],c[1]-.1,c[2]),12,(1,.85,.7))
        else:
            sph(.3*s,c,mat('#020204',.2,coat=1)); o=tor(.5*s,.05,c,mat('#ffb050',.3,emit=5),None,(.35,.2,0)); o.scale=(1,1,.35); o=tor(.62*s,.025,c,mat('#ff6a3a',.3,emit=4),None,(.35,.2,0)); o.scale=(1,1,.35)
for n in WHICH: globals()[n](); render(f'/home/user/render/o_{n}.png',int(900*SC),int(675*SC),SAM)
