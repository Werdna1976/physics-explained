import bpy, math, random, sys, time
from mathutils import Vector
D=bpy.data; C=bpy.context
def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    s=C.scene; s.render.engine='CYCLES'
    s.cycles.use_denoising=True; s.cycles.max_bounces=6; s.cycles.caustics_refractive=False; s.cycles.caustics_reflective=False
    s.view_settings.view_transform='AgX'; s.view_settings.look='AgX - Medium High Contrast'
    w=D.worlds.new('w'); s.world=w; w.use_nodes=True
    return s
def lin(h):
    h=h.lstrip('#'); c=[int(h[i:i+2],16)/255 for i in (0,2,4)]
    return tuple(x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4 for x in c)+(1,)
def world(col,st=1):
    b=C.scene.world.node_tree.nodes['Background']; b.inputs[0].default_value=lin(col); b.inputs[1].default_value=st
def mat(col,rough=.55,metal=0,emit=0,trans=0,sss=0,coat=0,name='m'):
    m=D.materials.new(name); m.use_nodes=True; p=m.node_tree.nodes['Principled BSDF']; i=p.inputs
    i['Base Color'].default_value=lin(col); i['Roughness'].default_value=rough; i['Metallic'].default_value=metal
    if emit: i['Emission Color'].default_value=lin(col); i['Emission Strength'].default_value=emit
    if trans: i['Transmission Weight'].default_value=trans; i['IOR'].default_value=1.3
    if sss: i['Subsurface Weight'].default_value=sss; i['Subsurface Radius'].default_value=(.1,.05,.03)
    if coat: i['Coat Weight'].default_value=coat
    return m
def fin(m,par=None,sm=True,name=None):
    o=C.object
    if m: o.data.materials.clear(); o.data.materials.append(m)
    if sm and o.type=='MESH':
        for p in o.data.polygons: p.use_smooth=True
    if par: o.parent=par
    if name: o.name=name
    return o
def sph(r,loc,m,par=None,sc=(1,1,1),seg=48):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=r,location=loc,segments=seg,ring_count=seg//2); o=fin(m,par); o.scale=sc; return o
def box(size,loc,m,par=None,bev=.05,rot=(0,0,0)):
    bpy.ops.mesh.primitive_cube_add(size=1,location=loc,rotation=rot); o=fin(m,par,False); o.scale=size
    bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
    b=o.modifiers.new('b','BEVEL'); b.width=bev; b.segments=5
    for p in o.data.polygons: p.use_smooth=True
    return o
def cyl(r,d,loc,m,par=None,rot=(0,0,0),bev=.02,r2=None,seg=64):
    if r2 is None: bpy.ops.mesh.primitive_cylinder_add(radius=r,depth=d,location=loc,rotation=rot,vertices=seg)
    else: bpy.ops.mesh.primitive_cone_add(radius1=r,radius2=r2,depth=d,location=loc,rotation=rot,vertices=seg)
    o=fin(m,par,False)
    if bev:
        b=o.modifiers.new('b','BEVEL'); b.width=bev; b.segments=4; b.limit_method='ANGLE'
    for p in o.data.polygons: p.use_smooth=True
    return o
def tor(R,r,loc,m,par=None,rot=(0,0,0)):
    bpy.ops.mesh.primitive_torus_add(major_radius=R,minor_radius=r,location=loc,rotation=rot,major_segments=96,minor_segments=20); return fin(m,par)
def rod(a,b,r,m,par=None):
    a,b=Vector(a),Vector(b); d=b-a
    o=cyl(r,d.length,(a+b)/2,m,par,bev=0,seg=20); o.rotation_mode='QUATERNION'; o.rotation_quaternion=d.to_track_quat('Z','Y'); return o
def lathe(prof,loc,m,par=None,rot=(0,0,0),n=72):
    v=[];f=[]
    for k in range(n):
        a=2*math.pi*k/n
        for r,z in prof: v.append((r*math.cos(a),r*math.sin(a),z))
    L=len(prof)
    for k in range(n):
        for j in range(L-1):
            a=k*L+j;b=((k+1)%n)*L+j; f.append((a,b,b+1,a+1))
    me=D.meshes.new('l'); me.from_pydata(v,[],f); me.update(); o=D.objects.new('l',me); C.collection.objects.link(o); o.location=loc;o.rotation_euler=rot
    me.materials.append(m)
    for p in me.polygons:p.use_smooth=True
    if par:o.parent=par
    return o
def curve(pts,r,m,par=None,closed=False):
    c=D.curves.new('c','CURVE'); c.dimensions='3D'; c.bevel_depth=r; c.bevel_resolution=6; c.use_fill_caps=True
    s=c.splines.new('NURBS'); s.points.add(len(pts)-1)
    for p,q in zip(s.points,pts): p.co=(*q,1)
    s.use_endpoint_u=True; s.use_cyclic_u=closed; s.order_u=4; s.resolution_u=6
    o=D.objects.new('c',c); C.collection.objects.link(o); c.materials.append(m)
    if par:o.parent=par
    return o
def empty(loc=(0,0,0),par=None):
    o=D.objects.new('e',None); C.collection.objects.link(o); o.location=loc
    if par:o.parent=par
    return o
def area(loc,tgt,power,size,col='#ffffff'):
    l=D.lights.new('a','AREA'); l.energy=power; l.size=size; l.color=lin(col)[:3]
    o=D.objects.new('a',l); C.collection.objects.link(o); o.location=loc
    o.rotation_euler=(Vector(tgt)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); return o
def cam(loc,tgt,lens=50,dof=None,f=2.8):
    c=D.cameras.new('c'); c.lens=lens; o=D.objects.new('c',c); C.collection.objects.link(o); o.location=loc
    o.rotation_euler=(Vector(tgt)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); C.scene.camera=o
    if dof: c.dof.use_dof=True; c.dof.focus_distance=dof; c.dof.aperture_fstop=f
    return o
def sweep(col,y=6,z=0,w=60):
    # curved studio backdrop
    prof=[(-30,0)]+[(y-3+3*math.sin(a),3-3*math.cos(a)) for a in [i*math.pi/2/16 for i in range(17)]]+[(y,30)]
    v=[];f=[]
    for x in(-w,w):
        for p in prof: v.append((x,p[0],p[1]+z))
    n=len(prof)
    for i in range(n-1): f.append((i,i+1,n+i+1,n+i))
    me=D.meshes.new('s');me.from_pydata(v,[],f);o=D.objects.new('s',me);C.collection.objects.link(o);me.materials.append(mat(col,.8))
    for p in me.polygons:p.use_smooth=True
    return o
def render(path,w,h,sam):
    s=C.scene; s.render.resolution_x=w; s.render.resolution_y=h; s.cycles.samples=sam; s.render.filepath=path
    t=time.time(); bpy.ops.render.render(write_still=True); print('DONE',path,round(time.time()-t,1))
SKIN='#e8a87c'
def twin(par,loc,shirt='#e4572e',hair='#5a3420',s=1,suit=False):
    e=empty(loc,par); e.scale=(s,)*3
    sk=mat(SKIN,.5,sss=.15); hm=mat(hair,.75); sh=mat(shirt,.75); bk=mat('#1a1412',.2); wh=mat('#ffffff',.3)
    lathe([(0,-.62),(.3,-.6),(.42,-.45),(.44,-.2),(.36,.1),(.2,.26),(0,.3)],(0,0,0),sh,e)
    h=empty((0,0,.68),e)
    sph(.46,(0,0,0),sk,h,(1,.95,1))
    sph(.075,(0,-.46,-.05),mat('#dd8f66',.5),h)
    for x in(-1,1):
        sph(.1,(x*.17,-.385,.07),wh,h,(1,.55,1.15)); sph(.052,(x*.165,-.436,.07),bk,h,(1,.6,1.1))
        sph(.1,(x*.46,0,-.02),sk,h,(.5,.8,1.1))
        rod((x*.24,-.42,.23),(x*.1,-.445,.25),.022,hm,h)
    curve([(-.13,-.4,-.2),(-.06,-.435,-.235),(.06,-.435,-.235),(.13,-.4,-.2)],.018,mat('#7a2f1e',.6),h)
    # hair: cap + tufts
    random.seed(4)
    for i in range(46):
        a=random.uniform(0,2*math.pi); t=random.uniform(0,.98)
        x,y,z=math.sin(t)*math.cos(a),math.sin(t)*math.sin(a),math.cos(t)
        if y<-.45 and z<.8: continue
        sph(random.uniform(.13,.18),(x*.42,y*.4+.04,z*.42+.03),hm,h,seg=20)
    return e,h,hm
