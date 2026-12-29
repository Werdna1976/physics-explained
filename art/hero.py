import sys; sys.path.insert(0,'/home/user/render')
from lib import *
s=reset(); world('#5f7fd0',.55)
W=mat('#17357f',.85); 
bpy.ops.mesh.primitive_plane_add(size=80,location=(0,4.2,0),rotation=(math.pi/2,0,0)); fin(W)
thread=mat('#c9d6ff',.5)
# hanging little stars
random.seed(11); st=mat('#fff1c4',.4,emit=2.2)
for i in range(46):
    x,z=random.uniform(-11,11),random.uniform(-5.5,5.8); y=random.uniform(1.2,3.8)
    sph(random.choice([.04,.05,.07,.1]),(x,y,z),st,seg=16)
    if i%5==0 and x<4: rod((x,y,z),(x,y,9),.006,thread)
# EARTH
E0=empty((-5.7,0,-2.0)); E0.scale=(.9,)*3
e=sph(1.75,(0,0,0),None,E0,seg=128)
m=D.materials.new('earth'); m.use_nodes=True; n=m.node_tree; p=n.nodes['Principled BSDF']; p.inputs['Roughness'].default_value=.6
no=n.nodes.new('ShaderNodeTexNoise'); no.inputs['Scale'].default_value=.85; no.inputs['Detail'].default_value=3
tc=n.nodes.new('ShaderNodeTexCoord'); n.links.new(tc.outputs['Object'],no.inputs['Vector'])
r=n.nodes.new('ShaderNodeValToRGB'); r.color_ramp.interpolation='CONSTANT'; r.color_ramp.elements[0].color=lin('#2f9ed8'); r.color_ramp.elements[1].position=.52; r.color_ramp.elements[1].color=lin('#7cc05a')
q=r.color_ramp.elements.new(.63); q.color=lin('#e9cf83')
n.links.new(no.outputs[0],r.inputs[0]); n.links.new(r.outputs[0],p.inputs['Base Color'])
r2=n.nodes.new('ShaderNodeValToRGB'); r2.color_ramp.elements[0].position=.515; r2.color_ramp.elements[1].position=.53; n.links.new(no.outputs[0],r2.inputs[0])
b=n.nodes.new('ShaderNodeBump'); b.inputs['Strength'].default_value=.7; b.inputs['Distance'].default_value=.12; n.links.new(r2.outputs[0],b.inputs['Height']); n.links.new(b.outputs[0],p.inputs['Normal'])
e.data.materials.append(m)
sn=mat('#ffffff',.7); 
rod((-5.7,.9,0),(-5.7,1.2,9),.012,thread)
# armchair + home twin
A=empty((0,-.1,2.02),E0); ch=mat('#1b998b',.8); 
box((1.35,1.0,.4),(0,0,0),ch,A,.12); box((1.35,.32,1.25),(0,.42,.45),ch,A,.14)
for x in(-1,1): box((.3,1.05,.72),(x*.66,-.02,.18),ch,A,.13); sph(.09,(x*.5,-.4,-.25),mat('#5a3420'),A)
H,hh,hmat=twin(A,(0,-.12,.72),'#e4572e',s=.92)
# legs
tr=mat('#33415c',.8)
for x in(-1,1): rod((x*.2,-.2,.3),(x*.22,-.72,.28),.13,tr,A); sph(.13,(x*.22,-.72,.28),tr,A); rod((x*.22,-.72,.28),(x*.22,-.76,-.1),.12,tr,A); sph(.17,(x*.22,-.85,-.16),mat('#f2a71b',.6),A,(1,1.5,.75))
# beard grows
bd=mat('#d9d6d0',.9); BE=empty((0,-.3,-.2),hh)
random.seed(2)
for i in range(60):
    x=random.uniform(-1,1); z=random.uniform(-1,.12)
    if abs(x)>1-.55*max(0,-z): continue
    sph(.095,(x*.34,-.06+abs(x)*.2-random.uniform(0,.06),z*.62),bd,BE,seg=16)
for x in(-1,1): sph(.1,(x*.12,-.2,.09),bd,BE,(1.5,.7,.7))
# growing plant
P=empty((-1.05,-.35,1.42),E0); cyl(.2,.3,(0,0,0),mat('#c8553d',.7),P,r2=.27,bev=.02)
G=empty((0,0,.1),P); gm=mat('#4f9d45',.6); rod((0,0,0),(0,0,1.25),.045,mat('#6b4a2b'),G)
for i in range(16):
    a=i*2.4; z=.45+i*.06; rr=.36*(1-i/22); sph(.17,(math.cos(a)*rr,math.sin(a)*rr,z+.15),gm,G,(1,1,.55),seg=20)
# STAR
S=empty((5.9,.3,-.4)); S.scale=(.92,)*3; sm=mat('#ff9d0a',.5,emit=.35); sph(1.15,(0,0,0),sm,S)
random.seed(5)
for i in range(26):
    ph=math.acos(1-2*(i+.5)/26); th=math.pi*(1+5**.5)*i; d=Vector((math.cos(th)*math.sin(ph),math.sin(th)*math.sin(ph),math.cos(ph)))
    if d.y<-.6: continue
    o=cyl(.17,.5,d*1.33,sm,S,r2=.02,bev=0,seg=20); o.rotation_mode='QUATERNION'; o.rotation_quaternion=d.to_track_quat('Z','Y')
rod((5.9,1.2,.5),(5.9,1.3,9),.012,thread)
for x in(-1,1): sph(.09,(x*.3,-1.1,.12),mat('#3a2200',.2),S,(1,.5,1.3))
curve([(-.25,-1.1,-.15),(-.1,-1.13,-.28),(.1,-1.13,-.28),(.25,-1.1,-.15)],.03,mat('#3a2200',.4),S)
# ROCKET (points +x)
R=empty((0,0,0)); R.scale=(.8,)*3; K=empty((0,0,0),R)
wh=mat('#f6f3ec',.35,coat=.4); red=mat('#e4572e',.4,coat=.4); dk=mat('#2b3a63',.4)
lathe([(0,-1.25),(.42,-1.25),(.5,-1.15),(.66,-.6),(.7,0),(.62,.6),(.45,1.05)],(0,0,0),wh,K,(0,math.pi/2,0)).modifiers.new('s','SUBSURF').render_levels=2
lathe([(.452,1.05),(.3,1.4),(.14,1.65),(0,1.72)],(0,0,0),red,K,(0,math.pi/2,0)).modifiers.new('s','SUBSURF').render_levels=2
tor(.655,.05,(-.62,0,0),red,K,(0,math.pi/2,0)); lathe([(.3,-1.55),(.42,-1.25)],(0,0,0),dk,K,(0,math.pi/2,0))
for a in(math.pi/2,-math.pi/2+.0,math.pi):
    f=empty((0,0,0),K); f.rotation_euler=(a,0,0); box((.7,.1,.5),(-1.02,0,.72),red,f,.05,(0,-.5,0))
for x in(-.25,.35): tor(.15,.035,(x,-.66,-.12),dk,K,(math.pi/2,0,0)); sph(.14,(x,-.6,-.12),mat('#8fd3f0',.1),K,(1,.5,1))
T,th,thm=twin(K,(.12,0,.62),'#f2a71b',s=.78)
gl=mat('#f4fbff',.0,trans=1); gl.node_tree.nodes['Principled BSDF'].inputs['IOR'].default_value=1.18
GL=lathe([(.62,0)]+[(.62*math.cos(a),.05+.98*math.sin(a)) for a in [i*math.pi/2/14 for i in range(15)]],(.12,0,.5),gl,K); GL.visible_shadow=False; tor(.62,.055,(.12,0,.5),red,K)
FL=empty((-1.5,0,0),K); fm=mat('#ffb52e',.5,emit=5); f2=mat('#ff6a2b',.5,emit=2.5)
lathe([(0,-1.1),(.12,-.7),(.27,-.25),(.24,0),(0,.05)],(0,0,0),f2,FL,(0,math.pi/2,0)); lathe([(0,-.7),(.1,-.35),(.18,0)],(-.0,-.05,0),fm,FL,(0,math.pi/2,0))
area((-5,-9,9),(-1,0,0),1500,5,'#fff2df'); area((9,-7,2),(1,0,0),420,5,'#cfe0ff'); area((0,-3,-8),(0,0,0),160,6,'#8fb0ff')
l=D.lights.new('p','POINT'); l.energy=110; l.color=lin('#ffc25a')[:3]; l.shadow_soft_size=1; lo=D.objects.new('p',l); C.collection.objects.link(lo); lo.location=(4.4,-1.6,-.2)
cam((0,-19,.9),(0,0,.1),44)
# --- timing: 216 frames @24. launch 18, star 90, home 162, hold
F0,F1,F2,N=18,90,162,216
def key(o,p,f,v): setattr(o,p,v); o.keyframe_insert(p,frame=f)
def path(u): # u 0..1 out, 1..2 back
    if u<=1: x=-3.2+u*(6.9); z=.35+1.75*math.sin(math.pi*u)**.9 if 0<u<1 else .35
    else: w=u-1; x=3.7-w*6.9; z=.35-2.75*math.sin(math.pi*w)**.9 if 0<w<1 else .35
    return x,z
pre=None
for f in range(1,N+1,1):
    u=0 if f<F0 else 2 if f>F2 else (f-F0)/(F1-F0) if f<=F1 else 1+(f-F1)/(F2-F1)
    x,z=path(u); bob=.05*math.sin(f*2*math.pi/N*6)
    e1=1e-3; 
    if 0<u<2:
        a,b=path(max(.001,u-.02) if u!=1 else .98),path(min(1.999,u+.02) if u!=1 else 1)
        if u>1 and u-.02<1: a=path(1.0001)
        if u<=1 and u+.02>1: b=path(1)
    # direction flip with a quick turn around the star
    turn=0
    if f>=F1-6: turn=min(1,(f-(F1-6))/12)
    if f>=F2+2: turn=1-min(1,(f-F2-2)/14)
    turn=turn*turn*(3-2*turn)
    slope=0
    if 0<u<1: slope=-math.atan2(path(min(.999,u+.02))[1]-path(max(.001,u-.02))[1],7.1*.04)*.8
    if 1<u<2: slope=math.atan2(path(min(1.999,u+.02))[1]-path(max(1.001,u-.02))[1],-7.1*.04)
    if 1<u<2: 
        dz=path(min(1.999,u+.02))[1]-path(max(1.001,u-.02))[1]; slope=-math.atan2(dz,7.1*.04)*.8
    edge=min(1,abs(f-F0)/8,abs(f-F1)/8,abs(f-F2)/8) if 0<u<2 else 0
    key(R,'location',f,(x,-1.0,z+bob)); key(R,'rotation_euler',f,(0,0,math.pi*turn)); key(T,'rotation_euler',f,(0,0,-math.pi*turn+.35*(1-2*turn))); key(K,'rotation_euler',f,(0,slope*edge,0))
    on=1 if F0-4<f<F2 else .01
    fl=on*(.85+.25*math.sin(f*2.1)+.12*math.sin(f*5.3)); key(FL,'scale',f,(max(.01,fl),max(.01,on*.95),max(.01,on*.95)))
    # home twin ages
    g=0 if f<F0 else min(1,(f-F0)/(F2-F0))
    if f>N-10: g=(N-f)/10*g
    key(BE,'scale',f,(max(.01,min(1,g*2.2)),max(.01,min(1,g*2)),max(.01,g)))
    key(G,'scale',f,(.25+.95*g,)*3)
    key(hh,'rotation_euler',f,(.12*math.sin(f/N*2*math.pi*3)-.05,0,math.radians(32)*(x+3)/7))
hc=hmat.node_tree.nodes['Principled BSDF'].inputs['Base Color']
for f,c in((1,'#5a3420'),(F0,'#5a3420'),(F2,'#cfcac2'),(N-10,'#cfcac2'),(N,'#5a3420')): hc.default_value=lin(c); hc.keyframe_insert('default_value',frame=f)
a=sys.argv[sys.argv.index('--')+1:]
s.render.use_persistent_data=True
if a[0]=='still':
    for f in a[1:]: s.frame_set(int(f)); render(f'/home/user/render/hero_{f}.png',960,540,24)
else:
    import os
    s.cycles.samples=int(a[1]); s.render.resolution_x,s.render.resolution_y=1280,720; s.cycles.adaptive_threshold=.05
    os.makedirs('/home/user/render/hero',exist_ok=True)
    s.render.use_overwrite=False; s.render.use_placeholder=True
    s.frame_start,s.frame_end=1,N; s.render.image_settings.file_format='PNG'; s.render.filepath='/home/user/render/hero/f'
    s.frame_step=2; bpy.ops.render.render(animation=True)
    s.frame_start=2; bpy.ops.render.render(animation=True)
