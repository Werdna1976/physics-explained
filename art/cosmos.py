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
for n in WHICH: globals()[n](); render(f'/home/user/render/o_{n}.png',int(900*SC),int(675*SC),SAM)
